"""Recheck uncompressed Unity samples, write short clips and inspect decoded crossings."""
import sys
from pathlib import Path
import subprocess
import json
import numpy as np
import cv2
import imageio_ffmpeg

raw=Path(sys.argv[1]).resolve()
dest=Path(sys.argv[2]).resolve()
dest.mkdir(parents=True,exist_ok=True)
ff=imageio_ffmpeg.get_ffmpeg_exe()
def read(name):
    return cv2.imdecode(np.fromfile(raw/(name+'.png'),dtype=np.uint8),cv2.IMREAD_COLOR)

def area(im,box):
    x,y,w,h=box
    return im[y:y+h,x:x+w]

def avg(im):
    return round(float(im.mean()),4)

def sharp(src):
    v=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
    return round(float(np.abs(cv2.Laplacian(v,cv2.CV_32F)).mean()),4)

def compare(room,variant,box):
    a,b=(area(read(f),box) for f in (room,room+'-'+variant))
    d=cv2.absdiff(a,b)
    return dict(box=box,full=avg(a),control=avg(b),mae=avg(d),
        changed=int(np.sum(d.mean(axis=2)>12)),detailFull=sharp(a),detailControl=sharp(b))

checks=[
    ('forest','raw',[551,320,39,35]),('forest','shafts',[627,105,341,247]),
    ('forest','dof',[605,30,280,182]),('forest','dof',[502,267,92,178]),
    ('forest','ao',[0,330,1280,390]),('rain','wet',[113,485,1110,207]),
    ('rain','lamp',[101,352,338,161]),('rain','bloom',[207,97,174,204]),
    ('ruin','light',[567,381,300,123]),('ruin','caster',[341,453,200,74]),
    ('ruin','rim',[399,251,168,216]),('ruin','unlit',[399,251,168,216]),
    ('ruin','shadow',[0,0,1280,720])]
report={'clips':{},'checks':[]}
for room,opt,box in checks:
    report['checks'].append(dict(scene=room,off=opt,**compare(room,opt,box)))
report['moving_shadow']={}
for name in ['early','ruin','late']:
    a,b=read(name),read(name+'-caster')
    increase=b.astype(np.int16).mean(axis=2)-a.astype(np.int16).mean(axis=2)
    y,x=np.where((increase>12) & (np.arange(720)[:,None]>=464))
    assert len(y)>0
    report['moving_shadow'][name]=dict(pixels=len(y),center=[round(x.mean(),2),round(y.mean(),2)],
         bbox=list(map(int,(x.min(),y.min(),x.max(),y.max()))))
def stats(data):
    it=iter(data)
    first=prev=next(it)
    ds=[]
    for frame in it:
        ds.append(avg(cv2.absdiff(prev,frame)))
        prev=frame
    return dict(frames=1+len(ds),median=round(float(np.median(ds)),4),
                max=max(ds),peakStart=int(np.argmax(ds)),wrap=avg(cv2.absdiff(prev,first)))

def frames(clip):
    v=cv2.VideoCapture(str(clip))
    assert round(v.get(cv2.CAP_PROP_FPS))==24
    while True:
        ok,im=v.read()
        if not ok:break
        yield im
    v.release()

names=['forest','rain','ruin']
for name in names:
    target=dest/(name+'.mp4')
    subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-framerate','24',
        '-i',str(raw/(name+'%03d.png')),'-frames:v','144','-threads','4',
        '-vcodec','libx264','-crf','12','-pix_fmt','yuv420p','-movflags','+faststart',str(target)],check=True)
    src=stats(read(name+f'{i:03}') for i in range(144))
    mp4=stats(frames(target))
    assert mp4['frames']==144
    report['clips'][name]=dict(source=src,decoded=mp4,
        endpoint=avg(cv2.absdiff(read(name+'000'),read(name+'144'))))
# identical stream parameters allow lossless concatenation of the three clips
playlist=dest/'shots.txt'
playlist.write_text(''.join('file '+n+'.mp4\n' for n in names),encoding='utf-8')
subprocess.run([ff,'-v','error','-y','-f','concat','-i',str(playlist),'-c','copy',
                '-movflags','+faststart',str(dest/'study.mp4')],check=True)
assert sum(1 for _ in frames(dest/'study.mp4'))==432
(dest/'measure.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(report['clips'])

