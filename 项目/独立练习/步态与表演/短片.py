"""拼接三路动画作为可直接播放的观察片。"""
from functools import lru_cache
import json
from pathlib import Path
import os
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

root=Path(__file__).resolve().parent
table=json.loads((root/'读数.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
font=Path(os.environ['WINDIR'])/'Fonts'
fmt=(1320,674)
white='#f4f4ed'
teal='#8ce6d6'
gold='#ffc081'
# 步态、视角、中间样本、实模、同步相位、播放倍率、鸣夏循环数、观看提示
shots=[
 ('run','side','B',True,False,1,7,'先看全身。三版步频相同，B 放松摆臂，C 再让身体更早蹬起。'),
 ('run','side','Xbot',True,False,1,6,'各自原速。看肘怎么换向，腿什么时候伸展。'),
 ('run','side','09_01',False,True,.5,4,'看橙色左臂。原版肘尖抬到肩后，手却折回腰边。'),
 ('run','back','35_18',True,True,.5,3,'从后侧看，试样的肘更靠近身体，前臂可以向内摆。'),
 ('run','side','35_22',False,True,.5,4,'看浅蓝色左腿。C 蹬伸后再屈膝回收，原版一直弯着腿换步。'),
 ('walk','side','35_01',True,False,1,4,'改走路后，原版仍端着双手。试样松开肘，让手自然垂下。'),
 ('walk','back','Xbot',False,True,1,3,'步子完全一样。只看橙色手臂怎样经过身体两侧。'),
 ('run','side','B',True,False,1,6,'回到原速。看完双臂，再看后腿能不能把身体送出去。')
]


@lru_cache(maxsize=4)
def atlas(name):
    return Image.open(root/'帧图'/(name+'.webp')).convert('RGBA')


def label(draw,xy,txt,size,color=white,bold=False,anchor='lm'):
    face=ImageFont.truetype(str(font/('msyhbd.ttc' if bold else 'msyh.ttc')),size)
    draw.text(xy,txt,font=face,fill=color,anchor=anchor)


def compose(index,gait,view,ref,real,sync,speed,cycles,tip):
    title=('跑步' if gait=='run' else '行走')+'   /   '+('侧面' if view=='side' else '后侧')
    desc=('实模与动作投影' if real else '统一体型 · 橙色为左臂')+'     '+('同相位' if sync else '各自原速')+('   × 0.5' if speed==.5 else '')
    base=Image.new('RGB',fmt,'#101a24')
    draw=ImageDraw.Draw(base)
    label(draw,(25,36),f'0{index}    鸣夏    /    {title}',27,white,True)
    label(draw,(1292,36),desc,21,teal,False,'rm')
    draw.rectangle((0,74,1319,596),fill='#34495a')
    draw.rectangle((440,74,879,596),fill='#283e4e')
    middle={'Xbot':'Xbot  ·  Three.js','B':'B   只改双臂'}.get(ref,'真人动捕  ·  CMU '+ref)
    if ref=='B':
        draw.rectangle((650,0,1319,73),fill='#101a24')
        label(draw,(1292,36),'原速     /     三版同一拍',21,teal,False,'rm')
    last='C' if ref in ('B','35_22') or (ref=='Xbot' and gait=='run') else 'B'
    for i,(name,c) in enumerate(zip(['A   原版',middle,'C   再改蹬伸与收腿' if last=='C' else 'B   只改双臂'],[white,gold,teal])):
        label(draw,(220+i*440,109),name,24,c,True,'mm')
    label(draw,(26,630),tip,23,white)
    label(draw,(1294,630),'步态与表演     /     0%d    —    0%d'%(index,len(shots)),17,'#b9ccd5',False,'rm')
    duration=table[gait]['A']['count']
    src=[]
    for idx,key in enumerate(['A',ref,last]):
        data=table[gait][key]
        photo=real and key in ('A','B','C')
        name=gait+'-'+('real' if photo else '')+key+'-'+view
        full=atlas(name)
        w,h=(440,480) if photo else (352,384)
        frames=[]
        for i in range(data['count']):
            x,y=w*(i%8),h*(i//8)
            im=full.crop((x,y,x+w,y+h))
            if not photo:
                im=im.resize((440,480),Image.Resampling.LANCZOS)
            tile=base.crop((440*idx,117,440*(idx+1),597))
            tile.paste(im,(0,0),im)
            frames.append(tile)
        src.append((frames,duration if sync or photo else data['period']*30))
    total=round(cycles*duration/speed)
    for i in range(total):
        screen=base.copy()
        for col,(frames,period) in enumerate(src):
            f=int(i*speed*len(frames)/period+.5)%len(frames)
            screen.paste(frames[f],(440*col,117))
        ImageDraw.Draw(screen).rectangle((0,669,round(1319*(i+1)/total),673),fill=teal)
        yield screen.tobytes()


if __name__=='__main__':
    writer=imageio_ffmpeg.write_frames(str(root/'对照.mp4'),fmt,fps=30,codec='libx264',
            macro_block_size=1,output_params=['-crf','17','-movflags','+faststart'],quality=None)
    writer.send(None)
    try:
        for index,spec in enumerate(shots,1):
            for raw in compose(index,*spec):
                writer.send(raw)
    finally:
        writer.close()
