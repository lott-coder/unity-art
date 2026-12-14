"""用固定版本原件重算读数与投影。第三方文件只进临时目录。"""
import argparse
from contextlib import nullcontext
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from PIL import Image
import numpy as np
from 步态 import angles, bvh, ming, xbot, HERE
from 造型 import paint, standard

XB = 'https://raw.githubusercontent.com/mrdoob/three.js/beab9e845f9e5ae11d648f55b24a0e910b56a85a/examples/'
CMU = 'https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/09a07f54f3bbb58797325f009282d0b2048a2871/'
FILES = {
    'Xbot.glb':(XB+'models/gltf/Xbot.glb','002f8d269de68e5dce3d25195caf390d1aa359bbfaae3fcf4c8dc78ec36c3ba5'),
    'Xbot.html':(XB+'webgl_animation_skinning_additive_blending.html','c931eeea1cb934a8528d2d519d5ed12832c259ccba898817b8668d0e10dda17f'),
    'cmu-mocap-index-text.txt':(CMU+'cmu-mocap-index-text.txt','b611669b7e8e4cb653cbda3b47ebc42c4151d019e4d28f2ed3e052e4e240ffbd'),
    '09_01.bvh':(CMU+'data/009/09_01.bvh','90641ccca814b9d8d59f63576a548bb5612477364462d142a9f741268fbe3b78'),
    '35_01.bvh':(CMU+'data/035/35_01.bvh','91d947f840845d00054dd331cb7e5c6a0195ee56406dc43273dbdc26467bc066'),
    '35_18.bvh':(CMU+'data/035/35_18.bvh','e0a8b366b4cf33b6b97668541f5c8c6bbcaa9a99e14472e195c0939611737989'),
    '35_22.bvh':(CMU+'data/035/35_22.bvh','335c86754e24df60f8d39c55c7d9d293768b55f628825f496e7f61fb07da9801')
}
WINDOWS = {'run':{'09_01':(56,146),'35_18':(3,95),'35_22':(26,114)},'walk':{'35_01':(121,255)}}
SHEETS = HERE/'帧图'


def check(base, download=False):
    for name,(url,expected) in FILES.items():
        target = base/name
        if download:
            with urlopen(url,timeout=60) as response:
                blob = response.read()
            if sha256(blob).hexdigest()!=expected:
                raise ValueError(name)
            target.write_bytes(blob)
        if sha256(target.read_bytes()).hexdigest()!=expected:
            raise ValueError(name)


def sheet(name, images, count):
    for i, im in enumerate(images):
        if not i:
            w,h=im.size
            atlas=Image.new('RGBA',(w*8,h*((count+7)//8)))
        assert im.size==(w,h)
        atlas.paste(im,(i%8*w,i//8*h))
    assert i+1==count
    atlas.save(SHEETS/(name+'.webp'),quality=91,method=4)


def take(base, gait):
    clip='Arc'+gait.title()
    t,a = ming(clip)
    t2,b = ming(clip,True)
    fixed=[i for i in range(18) if i not in (8,9,14,15)]
    assert np.array_equal(t,t2) and np.array_equal(a[:,fixed],b[:,fixed])
    yield 'A', t, a
    yield 'B', t, b
    if gait=='run':
        t3,c=ming(clip,2)
        trunk=[0,1,2,3,7,8,9,13,14,15]
        assert np.array_equal(t,t3) and np.allclose(b[:,trunk]-b[:,:1],c[:,trunk]-c[:,:1],atol=1e-6)
        assert np.allclose(c[0],c[-1],atol=1e-6)
        yield 'C', t3, c
    yield 'Xbot', *xbot(base/'Xbot.glb',gait)
    for k,(lo,hi) in WINDOWS[gait].items():
        # 首尾两次同向交错，BVH 帧从 0 计数。取到下一拍才可计算周期。
        t,p=bvh(base/(k+'.bvh'))
        yield k,t[lo:hi+1],p[lo:hi+1]


def analyze(base,gait,real,draw):
    table={}
    for key,t,full in take(base,gait):
        p=full[:-1]
        hip=(p[:,4]+p[:,10])/2
        arm=p[:,8]-p[:,7]
        spread=np.degrees(np.arcsin(abs(arm[:,0])/np.linalg.norm(arm,axis=1)))
        yaw,twist,elbow,knee=angles(p).T
        sweep=np.ptp(p[:,9,0]-hip[:,0])/np.linalg.norm(p[:,7]-p[:,13],axis=1).mean()
        anchor=int(np.argmax(p[:,6,2]-p[:,12,2]))
        local=key in ('A','B','C')
        first=np.roll(hip[:,1],-anchor)[:len(p)//2]
        dip=int(first.argmin())
        leg=np.roll(knee,-anchor)
        n=len(p)//4 if local else min(len(p),48)
        frames=(anchor+np.rint(np.arange(n)*len(p)/n).astype(int))%len(p)
        if local:
            assert not anchor and not np.any(frames%4)
        table[key]=dict(period=round(float(t[-1]-t[0]),6),count=n,start=anchor,
            elbow=[round(float(i),1) for i in (elbow.min(),elbow.max())],
            spread=round(float(np.median(spread)),1),sweep=round(float(sweep),3),
            yawR=round(float(np.corrcoef(yaw,twist)[0,1]),2),
            above=round(float(arm[:,1].max()),4) if local else None,
            dip=round(100*dip/len(p),1) if gait=='run' else None,
            drive=round(float(leg[dip:len(p)//2+1].max()),1) if gait=='run' else None,
            knees=np.round(knee[frames],1).tolist(),
            sample=np.round(elbow[frames],1).tolist())
        print(gait, key, {k:v for k,v in table[key].items() if k!='sample'},flush=True)
        if not draw:
            continue
        poses=standard(full)[frames]
        for view in ('side','back'):
            sheet(f'{gait}-{key}-{view}', (Image.fromarray(paint(q,view)) for q in poses),n)
            if local and real:
                images=[real/f'Arc{gait.title()}-{view}-{"ABC".index(key)}-{i:02d}.png' for i in range(n)]
                assert len({sha256(f.read_bytes()).digest() for f in images})==n
                sheet(f'{gait}-real{key}-{view}',(Image.open(f).convert('RGBA') for f in images),n)
    return table


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--sources', type=Path,help='已校验的只读原件目录。缺省时下载到临时目录')
    parser.add_argument('--real',type=Path,help='Blender 导出的 Gait 目录。缺省时保留现有实模图集')
    parser.add_argument('--check',action='store_true',help='复算并校验现存读数，不生成图集')
    args=parser.parse_args()
    with (nullcontext(args.sources) if args.sources else TemporaryDirectory()) as d:
        base=Path(d)
        check(base,args.sources is None)
        if not args.check:
            SHEETS.mkdir(exist_ok=True)
        data={g:analyze(base,g,args.real,not args.check) for g in WINDOWS}
        check(base)
    target=HERE/'读数.js'
    js='const takes = '+json.dumps(data,indent=2)+';\n'
    if args.check:
        assert js==target.read_text(encoding='utf8')
    else:
        target.write_text(js,encoding='utf8')


if __name__=='__main__':
    main()
