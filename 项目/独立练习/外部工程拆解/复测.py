"""从锁定提交读取研究材料。默认临时下载，目录退出时清理。传目录则只读本地镜像。"""
import hashlib
import json
import re
import struct
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

import numpy as np
from PIL import Image
from 角色 import Character
from 眼部 import experiment

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / '来源.json').read_text(encoding='utf8'))


def verify(root, download=False):
    def check(job):
        name, cfg, path, digest = job
        rel = cfg['prefix'] + path
        p = root / name / rel
        if download:
            url = f"https://raw.githubusercontent.com/{cfg['repo']}/{cfg['rev']}/{quote(rel)}"
            with urlopen(url, timeout=90) as f:
                data = f.read()
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            raise ValueError(f'哈希不匹配 {rel}')

    with ThreadPoolExecutor(6) as pool:
        list(pool.map(check, [(n, c, p, sha) for n, c in SOURCES.items() for p, sha in c['sha256'].items()]))


def deer_pose(path):
    doc = ET.parse(path)
    frames = {}
    times = None
    for a in doc.findall('.//{*}animation'):
        key = a.find('{*}channel').get('target').split('/')[0]
        x, y = a.findall('{*}source/{*}float_array')[:2]
        t = np.fromstring(x.text, sep=' ')
        if times is None:
            times = t
        assert np.array_equal(t, times)
        frames[key] = np.fromstring(y.text, sep=' ').reshape(len(t), 4, 4)
    pos = {}

    def visit(node, parent):
        key = node.get('id')
        if key not in frames:
            return
        world = parent @ frames[key]
        pos[key.removeprefix('Deer01_').removesuffix('-node')] = world[:, :3, 3]
        for child in node.findall('{*}node'):
            visit(child, world)

    visit(doc.find('.//{*}node[@id="Deer01-node"]'), np.eye(4))
    return times, {k: v-pos['Pelvis'] for k, v in pos.items()}


def deer(folder):
    t, a = deer_pose(folder / 'animation/quadraped/deer_walk_01.dae')
    t2, b = deer_pose(folder / 'animation/quadraped/deer_walk_02.dae')
    assert np.array_equal(t, t2)
    marks = ['Neck', 'Neck1', 'Head', 'L_Finger0', 'R_Finger0', 'L_Toe0', 'R_Toe0']
    diffs = {k: round(float(np.linalg.norm(a[k]-b[k], axis=1).max()), 7) for k in marks}
    faces = [int(ET.parse(p).find('.//{*}triangles').get('count'))
             for p in (folder / 'meshes/skeletal/deer_mesh.dae', folder / 'meshes/props/deer_antlers.dae')]
    return dict(samples=len(t), max_distance=diffs, head_z=[x['Head'][:, 2].round(5).tolist() for x in (a, b)],
                triangles=faces)


def terrain(folder):
    folder = folder / 'images/terrain/water'
    waves = np.array([np.asarray(Image.open(folder / f'water{i:02}.png').convert('RGB'), float)
                      for i in range(1, 18)])
    # 两个裁窗的共同区，换算到共享画布。后两组分别改空间位置或时间。
    a = waves[:, 36:72, 54:72]
    b = waves[:, 36:108, 54:126][:, :36, :18]
    err = [float(np.abs(a-test).mean()) for test in (b, waves[:, :36, :18], np.roll(b, -1, axis=0))]
    kelp = np.array([np.asarray(Image.open(folder / f'seaweed/kelp-{i}.png').convert('RGBA'), float)
                     for i in range(1, 5)])
    rgb = kelp[..., :3]*kelp[..., 3:] / 255
    return dict(overlap_mae=np.round(err, 5).tolist(),
                kelp_mae=np.abs(np.roll(rgb, -1, axis=0)-rgb).mean(axis=(1, 2, 3)).round(5).tolist())


def unity(folder):
    def file(name):
        path, = [folder / p for p in SOURCES['unity']['sha256'] if Path(p).name == name]
        return path

    def read(name):
        return file(name).read_text(encoding='utf-8-sig')

    def guid(name):
        return re.search(r'^guid: (\w+)', read(name+'.meta'), re.M)[1]

    for chain in [['PigChef.prefab', 'PigChef.controller'],
                  ['PigChef.prefab', 'PigChef.mat', 'Pig_Specular.png'],
                  ['PigChef.mat', 'Toon.shadergraph', 'ToonShading.shadersubgraph',
                   'ToonLightingModel.shadersubgraph', 'CustomLighting.hlsl']]:
        for x, y in zip(chain, chain[1:]):
            assert guid(y) in read(x), (x, y)
    ctrl = read('PigChef.controller')
    info = {}
    for name in ['Jump', 'InAir', 'Land']:
        state = next(s for s in ctrl.split('--- !u!') if f'm_Name: {name}\n' in s)
        speed = float(re.search(r'm_Speed: (\S+)', state)[1])
        assert guid(name+'.anim') in state
        clip = read(name+'.anim')
        length = float(re.search(r'm_StopTime: (\S+)', clip)[1])-float(re.search(r'm_StartTime: (\S+)', clip)[1])
        info[name] = dict(speed=speed, ms=round(length*1000/speed, 2), loop='m_LoopTime: 1' in clip)
    events = re.findall(r'- time: (\S+)\s+functionName: (\w+)', clip.split('  m_Events:')[-1])
    info['land_events_ms'] = {k: round(float(v)*1000/speed, 2) for v, k in events}
    pos = clip.split('  m_PositionCurves:')[1].split('    path: Root/Hips\n')[0]
    assert '    path:' not in pos
    keys = re.findall(r'time: (\S+)\s+value: \{x: [^,]+, y: ([^,]+),', pos)
    info['hips_keys_ms_y'] = [[round(float(t)*1000/speed, 2), round(float(y), 6)] for t, y in keys]
    spec = np.asarray(Image.open(file('Pig_Specular.png')))
    info['specular_0_255_pct'] = [round(float((spec == i).mean()*100), 3) for i in (0, 255)]
    panel = read('MainMenu_Panel.prefab')
    info['buttons'] = panel.count('m_SourcePrefab: {fileID: 100100000, guid: ' + guid('ButtonMenu.prefab'))
    assert 'propertyPath: m_Interactable\n      value: 0' in panel
    return info


def characters(folder):
    robot = folder / 'src/addons/gdquest_gdbot'
    girl = folder / 'src/addons/gdquest_sophia'
    bot = Character(robot / 'model/gdbot.glb')
    sophia = Character(girl / 'model/sophia.glb')
    step = (robot / 'custom_animations/step.res').read_bytes()
    # 仅限 SHA-256 已校验的这个 RSRC，其他导出版本应按各自结构定位。
    assert step.count(b'emit_signal') == step.count(b'stepped') == 2
    length, = struct.unpack_from('<d', step, 0x1dd)
    events = struct.unpack_from('<ff', step, 0x272)
    assert abs(length-.8) < 1e-6
    runs = {}
    for name in ('walk', 'run'):
        trace = bot.feet(name, 'hips', ['foot'])
        ratio = length / trace[-1, 0]
        runs[name] = dict(events_ms=[round(1000*x/ratio, 3) for x in events],
                          time_hip_left_right=trace.round(6).tolist())
    tilts = []
    for name in ('RunTiltL', 'RunTiltR'):
        _, matrices = sophia.solve(name)
        tilts.append([matrices[0, sophia.names.index('DEF-'+n), :3, 3].round(6).tolist()
                      for n in ('spine.006', 'hand.L', 'foot.L', 'foot.R')])
    return dict(gdbot=bot.counts(), sophia=sophia.counts(), steps=runs, tilts=tilts,
                eye=experiment(sophia, girl / 'model/textures/eyes_diffuse_map.png'))


def measure(root, download=False):
    verify(root, download)
    result = {}
    for name, method in [('gd', characters), ('adtag', deer), ('unity', unity), ('westag', terrain)]:
        result[name] = method(root / name / SOURCES[name]['prefix'])
    verify(root)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if len(sys.argv) == 2:
        measure(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory(prefix='art-readback-') as tmp:
            measure(Path(tmp), True)
