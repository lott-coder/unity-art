"""Collect the Unity captures, keep the uncompressed comparison table, encode one pass and a study reel."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np, sys, shutil, subprocess as sp, csv, hashlib
import imageio_ffmpeg
lab=Path(sys.argv[1])
f=lab/'Frames'
target=Path(__file__).resolve().parent.parent
proof=target/'Proof'
proof.mkdir(exist_ok=True)
pairs=[('Clipped','T16'),('NoSparks','T8'),('NoTrails','T8'),('NoDial','T8'),('NoPan','T8'),
       ('NoWarp','T8'),('NoErosion','T25'),('NoLight','T8'),('NoBloom','T8'),('StrongBloom','T8'),
       ('NoFlare','T3'),('NoSmoke','T39'),('Mist512_160','Mist32768_160'),('Replay','T8'),('PostToggle','T8'),('Rest','T72'),
       ('T8','Seq032'),('Rest','Seq095')]
def im(n):return Image.open(f/(n+'.png')).convert('RGB')
def arr(n):return np.array(im(n)).astype('int16')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with open(proof/'Checks.csv','w',newline='',encoding='utf8') as fp:
    w=csv.writer(fp)
    w.writerow(['A','B','Width','Height','PixelsMaxChannelAbove8','PeakDelta','MeanAbsoluteDelta','A_PNG_SHA256','B_PNG_SHA256'])
    for a,b in pairs:
        d=np.abs(arr(a)-arr(b))
        vals=[a,b,d.shape[1],d.shape[0],(d.max(axis=-1)>8).sum(),d.max(),round(d.mean(),6)]
        print(*vals)
        w.writerow(vals+[sha(f/(x+'.png')) for x in (a,b)])
for k in {n for p in pairs for n in p}|{'T-1','T0','T-10','Dial','Low'}:
    shutil.copy2(f/(k+'.png'),proof/(k+'.png'))
for k in ['Flare','Plume','Flow','Seed']:
    shutil.copy2(lab/('Assets/Star/'+k+'.png'),proof/(k+'.png'))
for k,tag in [('all','STAR '),('last_gpu','PROBE ')]:
    s=[v for v in (lab/(k+'.log')).read_text(encoding='utf-8',errors='replace').splitlines() if v.startswith(tag)]
    (proof/('Study.txt' if k=='all' else 'GPU.txt')).write_text('\n'.join(s)+'\n',encoding='utf8')
ff=imageio_ffmpeg.get_ffmpeg_exe()
args=['-v','error','-y']
opts=['-an','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart']
sp.run([ff,*args,'-framerate','60','-i',str(f/'Seq%03d.png'),'-frames:v','96',*opts,str(proof/'Once.mp4')],check=True)
# Motion and before/after cuts are real Unity renders. Only captions are composited.
font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',21)
small=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',16)
def caption(p,title,sub):
    p=p.copy();d=ImageDraw.Draw(p,'RGBA')
    d.rectangle((37,34,40,85),fill='#76e9df')
    d.text((56,28),title,fill='#e8f7fc',font=font)
    d.text((56,60),sub,fill='#a8bfce',font=small)
    return p.tobytes()
cmd=[ff,*args,'-f','rawvideo','-pix_fmt','rgb24','-s','1152x648','-framerate','60','-i','-',*opts,str(target/'星汐.mp4')]
with sp.Popen(cmd,stdin=sp.PIPE) as proc:
    for speed,label in [(1,'原速'),(3,'三分之一速')]:
        for i in range(96):
            p=caption(im('Seq%03d'%i),'星汐    /    '+label,'Unity 2021.3    ·    URP    ·    60 fps')
            for _ in range(speed): proc.stdin.write(p)
    for i,(name,title,sub) in enumerate([('Clipped','修正前    /    下缘截断','接触后 267 毫秒    ·    面向相机的浪弧穿入地面'),
        ('T16','修正后    /    浪弧完整','接触后 267 毫秒    ·    调整平面朝向并补偿投影'),
        ('NoTrails','关闭拖尾','接触后 133 毫秒    ·    保留相同的金色粒子'),
        ('T8','开启拖尾','接触后 133 毫秒    ·    看金色轨迹与星芒的衔接')]):
        p=caption(im(name),title,sub)
        for _ in range(78):proc.stdin.write(p)
    proc.stdin.close()
    assert proc.wait()==0
for movie in [proof/'Once.mp4',target/'星汐.mp4']:
    print(movie.name,imageio_ffmpeg.count_frames_and_secs(str(movie)))