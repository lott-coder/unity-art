"""统一坐标系，离线比较 Xbot、CMU 与鸣夏。只读源文件。"""
import csv
import io
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'外部工程拆解'))
from 角色 import Character

# 顺序和取姿.py 一致。0/1 躯干只用于定位，肩髋取两侧真实关节连线。
KEYS = ['Hips','Spine1','Neck','Head'] + [s+k for s in ('Left','Right')
        for k in ('UpLeg','Leg','Foot','Arm','ForeArm','Hand')]+['LeftToeBase','RightToeBase']


def bvh(path):
    header, motion = path.read_text(encoding='ascii').split('MOTION')
    lines = motion.strip().splitlines()
    values = np.loadtxt(io.StringIO('\n'.join(lines[2:])))
    assert len(values) == int(lines[0].split(':')[1])
    step = float(lines[1].split(':')[1])
    stack, pos, rot = [], {}, {}
    cursor = 0
    for line in header.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] in ('ROOT','JOINT','End'):
            stack.append(parts[1])
        elif parts[0] == '}':
            stack.pop()
        elif parts[0] == 'OFFSET':
            offset = np.array(parts[1:], float)
        elif parts[0] == 'CHANNELS':
            name = stack[-1]
            count = int(parts[1])
            assert parts[-3:] == ['Zrotation','Yrotation','Xrotation']
            a = values[:, cursor:cursor+count]
            cursor += count
            local = Rotation.from_euler('ZYX', a[:, -3:], degrees=True).as_matrix()
            if count == 6:
                assert len(stack)==1 and parts[2:5]==['Xposition','Yposition','Zposition']
                pos[name] = a[:, :3] + offset
                rot[name] = local
            else:
                parent = stack[-2]
                rot[name] = rot[parent] @ local
                pos[name] = pos[parent] + rot[parent] @ offset
    assert cursor == values.shape[1]
    pts = np.stack([pos[k] for k in KEYS],axis=1)
    # 用横向髋线确定左右，前进方向取实际位移，保留自然转体。
    f = pts[-1,0]-pts[0,0]
    f[1] = 0
    f /= np.linalg.norm(f)
    left = np.cross([0,1,0], f)
    if left @ (pts[:,4]-pts[:,10]).mean(axis=0) < 0:
        left *= -1
    return np.arange(len(pts))*step, pts @ np.stack([left, [0,1,0], f],axis=1)


def xbot(path, clip):
    model = Character(path)
    t, m = model.solve(clip)
    pts = m[:,:,:3,3][:,[model.names.index('mixamorig:'+k) for k in KEYS]]
    assert pts.shape == (len(t),18,3)
    assert np.mean(pts[:,4,0]-pts[:,10,0]) > 0
    return t, pts


def ming(clip, trial=False):
    with (HERE/('pose.csv','trial.csv','push.csv')[int(trial)]).open(encoding='utf8') as f:
        table = np.array([row[1:] for row in csv.reader(f) if row[0] == clip],float)
    return table[:,0], table[:,1:].reshape(-1,18,3)


def angles(p):
    def yaw(a,b):
        d = p[:,a]-p[:,b]
        return np.degrees(np.arctan2(d[:,2],d[:,0]))
    def opening(a,b,c):
        x, y = p[:,a]-p[:,b],p[:,c]-p[:,b]
        cos = (x*y).sum(1)/np.linalg.norm(x,axis=1)/np.linalg.norm(y,axis=1)
        return np.degrees(np.arccos(cos.clip(-1,1)))
    return np.column_stack([yaw(4,10),yaw(7,13),opening(7,8,9),opening(4,5,6)])
