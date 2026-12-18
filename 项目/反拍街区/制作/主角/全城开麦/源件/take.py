"""Offline rehearsal from the delivered sprites. No game simulation or captured input."""
from press import *
from functools import lru_cache
from PIL import ImageDraw,ImageFont,ImageOps
import imageio_ffmpeg,math
atlas=game/'Assets/Backbeat/Art'
frames={};clips={};active={}
tables=json.loads((game/'Assets/Resources/Backbeat/Config/tbaction.json').read_text('utf-8-sig'))
for row in tables:active[row['id']]=(row['strike'],row['stop'])
for src in [old/'timings.tsv',here/'timings.tsv']:
 for line in src.read_text().splitlines():
  a=line.split('\t')
  who='Apai' if src.parent==old else a.pop(0)
  key,n,lp,*tail=a
  clips[who,key]=(int(n),[(int(c.split('=')[0]),c.split('=')[1]) for c in tail])
pages={}
for line in (here/'sprites.tsv').read_text().splitlines():
 pg,tag,*dims=line.split('\t')
 if pg not in pages:pages[pg]=Image.open(atlas/pg.split('_')[0]/(pg+'.png')).convert('RGBA')
 sheet=pages[pg]
 x,y,w,h,ax,ay=map(int,dims)
 frames[tag]=(sheet.crop((x,sheet.height-y-h,x+w,sheet.height-y)),ax,h-ay)
@lru_cache(None)
def resized(tag,scale,mirror,echo):
 im,ax,ay=frames[tag]
 if mirror:ax=im.width-ax;im=ImageOps.mirror(im)
 if echo:
  tint=ImageOps.colorize(im.convert('L'),'#00253f','#34fff9')
  tint.putalpha(im.getchannel('A'));im=tint
 return im.resize((round(scale*im.width),round(scale*im.height)),Image.Resampling.LANCZOS),round(ax*scale),round(ay*scale)
def font(size,bold=True):return ImageFont.truetype('msyhbd.ttc' if bold else 'msyh.ttc',size)
title=font(38);small=font(20);mid=font(26);mono=ImageFont.truetype('consolab.ttf',20)
lime='#D6FC21';sun='#FFB629';milk='#FFF5DB';hint='#bfb5d1';cyan='#28f4ed'
def run(who,seq):
 arr=[]
 for part in seq:
  key,n=(part,None) if isinstance(part,str) else part
  for t in range(n or clips[who,key][0]):
   stop=active.get(key,(-1,0))
   for j in range(1+(stop[1] if t==stop[0] else 0)):arr.append((key,t))
 return arr
def layout(a,b):
 frame=Image.new('RGB',(1280,720),'#161324');d=ImageDraw.Draw(frame)
 d.polygon([(0,0),(690,0),(553,720),(0,720)],fill='#242038')
 for x in range(-640,1760,81):d.line((x,595,x+173,130),fill='#2a2340',width=1)
 d.line((52,132,1228,132),fill='#534777',width=2)
 d.line((52,595,1228,595),fill='#534777',width=2)
 d.text((51,36),'全城开麦',font=title,fill=milk)
 d.text((269,57),'BACKBEAT   /   LIVE SESSIONS',font=mono,fill=hint)
 d.text((1218,56),'双主角动作排演    ·    60 Hz',font=small,fill=hint,anchor='ra')
 for i,(who,name,seq,sc) in enumerate((a,b)):
  c=lime if who=='Apai' else sun
  x=i*613+54
  d.rectangle((x,162,x+7,194),fill=c)
  d.text((x+20,158),name,font=mid,fill=milk);d.text((x+20,207),who.upper(),font=mono,fill=c)
  d.line((x,531,x+555,531),fill='#524566',width=1)
 return frame
def movie():
 scenes=[
 (('Apai','阿拍   /   听声开场',['Select'],.97),('Mio','弥音   /   压帽数拍',['Select'],.97)),
 (('Mio','握柄短击   /   普通横扫',[('Idle',14),('BatJab',11),'BatSweep',('Idle',20)],.76),('Mio','正拍挑月   /   追跳连敲',[('Idle',9),('BatJab',18),('BatBeat',12),('Chase',5),('BatAirJ',10),('BatAirJJ',10),('BatBounce',16),'Land'],.76)),
 (('Mio','低扫   /   近压破防',[('Idle',9),('BatLow',12),('BatPress',11),'BatBreak',('Idle',16)],.76),('Mio','滑入点打   /   返场抽打',[('Idle',8),('Slide',5),('BatDash',12),'BatReturn',('Idle',16)],.76)),
 (('Mio','滑垒扬棒',[('Run',16),('Slide',6),'BatSlide',('Idle',19)],.78),('Mio','低空捞起   /   坠星',[('Run',16),('Slide',6),('BatScoop',13),('Chase',7),('BatDive',19),'Land',('Idle',14)],.75)),
 (('Apai','破浪   /   旋身冲肩',[('Idle',10),('Slide',5),'DriveRush',('Idle',18)],.8),('Mio','横挥   /   失衡回收',[('Idle',14),'BatSwing',('Idle',20)],.8)),
 (('Apai','过载   /   满蓄重拳',[('Charge',37),'DriveCharge',('Idle',19)],.82),('Mio','满蓄   /   全垒打',[('Charge',37),'BatCharge',('Idle',19)],.82)),
 (('Apai','全频反拍   /   交叉夹打',[('Idle',15),('DriveO1',24),('DriveO2',44),('DriveO3',60),('Idle',20)],.6),('Mio','满贯终场   /   翻身追击',[('Idle',15),('BatO1',24),('BatO2',44),('BatO3',60),('Idle',20)],.6)),
 (('Apai','阿拍   /   收场',['Win',('Select',28)],.86),('Mio','弥音   /   举棒谢幕',['Win',('Select',28)],.86))]
 dest=rev/'预览'/'全城开麦.mp4'
 writer=imageio_ffmpeg.write_frames(str(dest),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=8,output_params=['-preset','veryfast','-movflags','+faststart'])
 writer.send(None);nt=0
 for ix,scene in enumerate(scenes):
  tracks=[]
  for who,name,seq,sc in scene:
   arr=run(who,seq)
   arr=[(k,t) for k,t in arr if not (k.endswith('O2') and t<24 or k.endswith('O3') and t<44)]
   tracks.append(arr)
  bg=layout(*scene);count=max(map(len,tracks))
  for n in range(count):
   f=bg.copy();d=ImageDraw.Draw(f)
   for i,(who,name,seq,sc) in enumerate(scene):
    k,t=tracks[i][min(n,len(tracks[i])-1)]
    x=(311 if i==0 else 924);y=531
    if ix==6 and i==0:x-=82
    def stamp(key,px,dy=0,echo=False):
     tag=current(clips[who,key][1],t)
     im,ax,ay=resized(tag,sc,echo,echo)
     f.paste(im,(px-ax,y-ay-dy),im)
    dy=0
    if k in ('BatAirJ','BatAirJJ','BatBounce','BatDive','Chase'):
     dy=round(115*min(1,t/5 if k=='Chase' else 1))
     if k in ('BatDive','BatBounce'):dy=round(dy*max(0,1-(t-10)/10))
    d.ellipse((x-59,y-7,x+59,y+7),fill='#0d0c19')
    if k.startswith('DriveO') and 16<=t<=33:stamp('UltimateEcho',x+191,0,True)
    stamp(k,x,dy)
    c=lime if who=='Apai' else sun
    x0=i*613+54
    d.text((x0,636),f'{k.upper():<16} {t:02d} F',font=mono,fill=milk)
    d.line((x0+280,648,x0+547,648),fill='#3e3655',width=4)
    d.line((x0+280,648,x0+280+int(n*267/count),648),fill=c,width=4)
   if ix==6 and tracks[0][n]==('DriveO2',24):f.save(rev/'预览'/'交叉.png')
   writer.send(f.tobytes());nt+=1
 writer.close();print(nt,nt/60)
if __name__=='__main__':movie()
