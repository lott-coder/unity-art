"""Recheck frame pairs and the two rendered clips. Input is the isolated editor's out directory."""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np

folder = Path(sys.argv[1]).resolve()
export = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else folder
export.mkdir(parents=True, exist_ok=True)

def read(name):
    result=cv2.imdecode(np.fromfile(folder/(name+'.png'),np.uint8),cv2.IMREAD_COLOR)
    if result is None:
        raise FileNotFoundError(name)
    return result

def read_snapshot(name):
    return cv2.imdecode(np.fromfile(Path(__file__).resolve().parents[1]/'画面'/(name+'.png'),np.uint8),cv2.IMREAD_COLOR)

def delta(a,b):
    return round(float(np.mean(cv2.absdiff(a,b))),5)

def level(image,area):
    x,y,w,h=area
    return round(float(image[y:y+h,x:x+w].mean()),2)

def summary(seq):
    prev=start=next(seq)
    ds=[]
    for frame in seq:
        ds.append(delta(prev,frame))
        prev=frame
    return dict(frames=len(ds)+1,median=round(float(np.median(ds)),5),
                peak=max(ds),peakPairStart=int(np.argmax(ds)),wrap=delta(start,prev))

def decode(path):
    vid=cv2.VideoCapture(str(path))
    assert abs(vid.get(cv2.CAP_PROP_FPS)-24)<.01
    while True:
        ok,img=vid.read()
        if not ok:
            break
        yield img
    vid.release()

areas={'grey_top_left':[545,486,42,34],'grey_bottom':[569,579,45,34],
       'base_shadow':[541,641,53,19],'sky':[580,28,626,256],
       'mirror':[720,449,180,185]}
data={'rectangles_xywh':areas,'stills':{},'motion':{}}
ref=read('aligned')
for name in ('aligned','wrong','dark','flat','old','skyOnly','repeat','bias','fill','flood'):
    im=read(name)
    assert im.shape==(720,1280,3)
    diff=cv2.absdiff(im,ref)
    xywh=cv2.boundingRect(diff.max(axis=2))
    data['stills'][name]=dict(level={k:level(im,v) for k,v in areas.items()},
                              diff_box=xywh,mae=delta(im,ref))
for name in ('tilt4','downBefore'):
    im=read(name) if (folder/(name+'.png')).exists() else read_snapshot(name)
    area=im[180:460,180:460]
    data[name+'_yellow_pixels']=int(((area[:,:,2]>190)&(area[:,:,1]>150)).sum())

for name,count in (('loop',192),('pan',144)):
    target=export/(name+'.mp4')
    first=read(name+'000')
    end=read(name+str(count))
    stats={'endpoint_mae':delta(first,end),
           'png':summary(read(name+f'{i:03}') for i in range(count))}
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','24',
                    '-i',str(folder/(name+'%03d.png')),'-frames:v',str(count),
                    '-c:v','libx264','-threads','4','-crf',('10' if name=='loop' else '16'),'-pix_fmt','yuv420p',
                    '-movflags','+faststart',str(target)],check=True)
    stats['mp4']=summary(decode(target))
    assert stats['mp4']['frames']==count
    data['motion'][name]=stats
(export/'measure.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
print(json.dumps(data))

