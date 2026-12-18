"""Offline review of the imported sprite cels. No control/logic/FX code enters the game."""
from ink import root
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
from pathlib import Path
import csv,sys,os,math,subprocess,json,yaml,base64
import numpy as np
import imageio_ffmpeg
project=Path(sys.argv[1])/'Assets'
proof=root/'预览'
vfx=project/'Backbeat/Resources/Backbeat/VFX/Art'
patrol=project/'Resources/Backbeat/Enemies/Art'
atlas=project/'Backbeat/Art/Apai'
def tab(name):
 with open(root/'源件'/(name+'.tsv'),encoding='utf-8') as f:return list(csv.reader(f,delimiter='\t'))
def tracks():
 tracks={}
 for name,duration,loop,*keys in tab('timings'):
  keys=[k.split('=') for k in keys]
  tracks[name]=[int(duration),int(loop),[[int(k),c] for k,c in keys]]
 return tracks
def slices():
 cells={}
 for pg,cell,x,y,w,h,ax,ay in tab('sprites'):
  idx,x,y,w,h,ax,ay=map(int,[pg,x,y,w,h,ax,ay])
  cells[cell]=[idx,x,sheets[idx].height-y-h,w,h,ax,ay]
 return cells
sheets=[Image.open(p).convert('RGBA') for p in sorted(atlas.glob("Apai_*.png"))]
clips=tracks();cells=slices()
def skater():
 p=patrol/'Skater_00.png'
 tex=Image.open(p).convert('RGBA')
 entries=yaml.safe_load(p.with_suffix('.png.meta').read_text(encoding='utf-8-sig'))['TextureImporter']
 u=entries['spritePixelsToUnits']
 art={}
 for ob in entries['spriteSheet']['sprites']:
  rect=ob['rect'];x,y,w,h=[rect[k] for k in ['x','y','width','height']]
  sp=tex.crop((x,tex.height-y-h,x+w,tex.height-y))
  a,b=[ob['pivot'][k] for k in ['x','y']]
  art[ob['name']]=(sp,round(w*a),round(h*(1-b)),u)
 return art
def plate(im):
 # emulate the five color plates of Echo.mat for offline viewing
 a=np.asarray(im).astype('float32')/255
 l=(a[:,:,:3]*[.27,.60,.13]).sum(axis=2)[:,:,None]
 out=np.array([.018,.054,.132])
 for v,w,fill in [(.084,.21,[.025,.224,.39]),(.25,.53,[.02,.61,.727]),(.56,.77,[.045,.972,.989]),(.87,.98,[.816,1,1])]:
  t=np.clip((l-v)/(w-v),0,1); t=t*t*(3-2*t)
  out=out*(1-t)+np.array(fill)*t
 side=Image.new('RGBA',im.size,(11,248,252,0));side.putalpha(im.getchannel('A').filter(ImageFilter.MaxFilter(5)))
 shot=Image.fromarray(np.uint8(np.clip(out*255,0,255))).convert('RGBA');shot.putalpha(im.getchannel('A'));side.alpha_composite(shot)
 return side
@lru_cache(None)
def pose(key,flip,echo):
 if key.startswith('Skater'):im,ax,ay,u=enemy[key]
 else:
  pg,x,y,w,h,ax,off=cells[key];im=sheets[pg].crop((x,y,x+w,y+h));ay=h-off;u=120
 if echo: im=plate(im)
 if flip:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT);ax=im.width-ax
 q=108/u
 return im.resize((round(im.width*q),round(im.height*q)),Image.Resampling.LANCZOS),round(ax*q),round(ay*q)
def sample(name,n):
 if name.startswith('Skater'):
  return max((k for k in enemy if k.startswith(name+'_') and int(k.rsplit('_',1)[1])<=n),key=lambda k:int(k.rsplit('_',1)[1]))
 end,loop,keys=clips[name]
 if loop:n%=end
 return [k for t,k in keys if t<=n][-1]
def actor(n,t,x,z=0,flip=False,echo=False,opacity=1,depth=0):
 return (sample(n,t),x,z,flip,echo,opacity,depth)
def actions(program,t,x=0):
 for key,duration in program:
  if t<duration:return key,t
  t-=duration
 return 'Idle',0
def solo(program,t,jump=0):
 move,age=actions(program,t)
 return [actor(move,age,-.3,jump)],move,age
def pace(t,v=10.35):return max(0,t/60*(v-25*(t+1)/120))
def dance(i,t):
 if i==0:
  if t<96:return [actor('Idle',t,-3)],'Idle',t
  t-=96
  if t<64:return [actor('Run',t,-3+5.5*t/60)],'Run',t
  t-=64
  if t<24:return [actor('In',t,2.87,depth=t*5.5/60)],'In',t
  t-=24
  if t<24:return [actor('Out',t,2.87,depth=(24-t)*5.5/60)],'Out',t
  t-=24
  if t<15:return [actor('Slide',t,2.87-(17.8-.46*t)*t/60,flip=True)],'Slide',t
  return [actor('Idle',t-15,.03,flip=True)],'Idle',t-15
 if i==1:
  p=[('Idle',13),('Jab',9),('Elbow',10),('Lift',10),('Chase',11),('AirLeft',9),('AirRight',10),('Bounce',16),('Land',5),('Idle',15)]
  jump=pace(t-42) if 42<=t<=79 else max(0,pace(37)-max(0,t-79)*.23) if t>79 else 0
  return solo(p,t,jump)
 if i==2:return solo([('Idle',10),('Jab',9),('Duck',12),('Windmill',40),('Idle',21)],t)
 if i==3:return solo([('Idle',10),('Sweep',15),('Shoulder',13),('Break',36),('Idle',16)],t)
 if i==4:
  if t<26:
   return [actor('Skater_Idle',t,0,flip=True),actor('Idle',t,-1.33)],'Idle',t
  t-=26
  if t<7:return [actor('Skater_Idle',t,0,flip=True) if t<5 else actor('Skater_Hurt',t-5,0,flip=True),actor('Jab',t,-1.33+.2*t/6)],'Jab',t
  s=t-7;cast=[]
  if s<27:
   key,idx=('Jab',6) if s<=2 else ('Break',int((s-2)*12/7) if s<9 else 12+s-9)
   cast.append(actor(key,idx,-1.13,echo=True,opacity=min(1,(27-s)/11)))
  cast.append(actor('Skater_Hurt',s+2 if s<9 else s-9,0 if s<9 else min(.18,(s-9)*.06),flip=True))
  key,idx=actions([('Swap',7),('Jab',9),('Elbow',21),('Idle',28)],s)
  cast.append(actor(key,idx,1.66 if s<7 else 1.65-.17*min(1,(s-7)/6),flip=True))
  return cast,key,idx
 if i==5:return solo([('Idle',12),('Jump',16),('AirSlide',15),('Slam',10),('Land',5),('Idle',22)],t,pace(t-12) if 12<=t<28 else max(0,pace(16)-.025*max(t-28,0)-.235*max(t-49,0)) if t>=28 else 0)
 if i==6:return solo([('Hurt',21),('Down',26),('Rise',19),('Idle',12),('Win',72)],t)
stages=['Street','Alley','Platform','Roof','Street','Radio','OnAir']
tour=[('踩拍与换线','W A S D    /    L',250),('挑飞追打','J J K    /    SPACE    /    J J K',108),('低潜风车','J K K',92),('转肩破防','K J K',90),('反拍夹击','J    /    I    /    J J',98),('空中掠步与下砸','SPACE    /    L    /    K',80),('受击、起身与夺台','HURT    /    RISE    /    WIN',150)]
def backdrop(stage):
 return Image.open(root.parent/'横版场景'/'预览'/(stage+'.png')).convert('RGB').crop((320,200,1600,920))
cyan='#46f5f8'; lime='#d6fc21';off='#fff9e6'
def movie():
 global enemy
 enemy=skater()
 shadow=Image.open(vfx/'Shadow.png').convert('RGBA').resize((149,36),Image.Resampling.LANCZOS)
 font=ImageFont.truetype('msyhbd.ttc',30);small=ImageFont.truetype('msyh.ttc',17)
 mono=ImageFont.truetype('consolab.ttf',21);tag=ImageFont.truetype('consolab.ttf',17)
 dest=proof/'阿拍-连段.mp4'
 writer=imageio_ffmpeg.write_frames(str(dest),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=8,output_params=['-preset','veryfast','-movflags','+faststart'])
 writer.send(None)
 for i,(text,combo,frames) in enumerate(tour):
  bg=backdrop(stages[i]);pen=ImageDraw.Draw(bg)
  pen.polygon([(0,0),(504,0),(466,110),(0,110)],fill='#100e23')
  pen.polygon([(0,0),(10,0),(10,110),(0,110)],fill=lime)
  pen.text((30,15),f'{i+1:02}   /   {text}',font=font,fill=off)
  pen.text((31,66),combo,font=mono,fill=lime)
  pen.rectangle((0,658,1280,720),fill='#100e23')
  pen.text((33,680),'BACKBEAT    /    A-PAI',font=mono,fill=off)
  pen.text((333,678),'离线动作排演   ·   60 Hz',font=small,fill='#b9b3d5')
  for t in range(frames):
   scene=bg.copy();pen=ImageDraw.Draw(scene)
   cast,key,tick=dance(i,t)
   for c,x,z,flip,echo,alpha,depth in cast:
    X=round(640+x*108);Y=round(534-depth*60.48)
    scene.paste(shadow,(X-74,Y-18),shadow)
   for c,x,z,flip,echo,alpha,depth in cast:
    X=round(640+x*108);Y=round(534-depth*60.48-z*108)
    f,dx,dy=pose(c,flip,echo)
    scene.paste(f,(X-dx,Y-dy),f if alpha>=1 else f.getchannel('A').point(lambda v:v*alpha))
   pen.rectangle((0,655,round(1280*(t+1)/frames),658),fill=cyan if i==4 else lime)
   pen.text((925,680),f'{key.upper():>12}   /  {tick:02d} F',font=mono,fill=cyan if i==4 else lime)
   writer.send(np.asarray(scene).tobytes())
 writer.close()
if __name__=='__main__':movie()


