"""1:1 camera crops from the independent Unity Play capture, no retiming except labeled holds."""
import csv,sys,os
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
src=Path(sys.argv[1]);dst=Path(__file__).resolve().parents[1]/'预览'
ink='#171326';gold='#ffbb45';yellow='#daff37';aqua='#59ecec';pale='#fff9e8';dim='#c0b9d4'
@lru_cache(None)
def font(size,mono):return ImageFont.truetype('consolab.ttf' if mono else 'msyhbd.ttc',size)
def txt(im,x,y,label,size=24,c=pale,mono=False):
 ImageDraw.Draw(im).text((x,y),label,font=font(size,mono),fill=c,anchor='lt')
def rule(img,x,y,w,h,c):ImageDraw.Draw(img).rectangle((x,y,x+w-1,y+h-1),c)
def read(n):return list(csv.DictReader((src/(n+'.tsv')).open(encoding='utf-8-sig'),delimiter='\t'))
shots=read('Shots');stats=read('Overlap')
rows={(r['take'],int(r['f'])):r for r in shots}
hits={(r['take'],int(r['age'])):r for r in shots if r['move']!='None' and r['age'] in ['8','24','44'] and r['events']}
assert len(rows)==1584 and len(hits)==48 and len(stats)==96
for (n,t),hit in hits.items():
 old,sample=[r for r in stats if r['take']==n and int(r['age'])==t]
 assert sample['hero']==hit['shown'] and old['hero']==hit['original']
 assert int(sample['mainOverlap'])>0 and (n.startswith('Mio') or t!=24 or int(sample['echoOverlap'])>0)
 if t==8 or n.endswith('Early'):
  assert old['hero']==sample['hero'] and old['echo']==sample['echo']
 elif t>8:assert hit['clip']=='UltimateGround'
 for i in range(int(hit['f']),99):
  cur=rows[n,i]
  if cur['age']!=hit['age']:break
  assert cur['shown']==hit['shown']
print('Contact rows checked:',len(hits))
with (dst/'Contacts.tsv').open('w',encoding='utf-8',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(shots[0]),delimiter='\t');wr.writeheader();wr.writerows(hits.values())
def scene(n,f,old=False):
 key='old'+str(f) if old else '%03d'%f
 return Image.open(src/n/(key+'.jpg')).convert('RGB')
def center(n):return 718 if n.endswith(('Crown','Silence')) else 483 if n.endswith('Left') else 798
def label(n):return '阿拍' if n.startswith('Apai') else '弥音'
def crop(n,f,w,h,old=False,y=345):
 x=center(n)
 return scene(n,f,old).crop((x-w//2,y-h//2,x+w//2,y+h//2))
def event(r):
 cue=r['events'].split('.')[0]
 return ('硬扛   架势 '+r['poise'] if cue=='Armored' else '破势' if cue=='Break' else '追击')+('   击飞' if r['age']=='44' and float(r['vz'])>0 else '   挑起' if float(r['vz'])>0 else '   在地' if r['z']=='0' else '   空中')
def board():
 im=Image.new('RGB',(1440,934),ink)
 txt(im,30,26,'折光仍在地面承力',36)
 txt(im,1020,36,'BACKBEAT    /    O   24F   +   44F',20,aqua,True)
 txt(im,28,91,'原高位追击    /    第 24 帧',21,dim)
 txt(im,504,91,'地面夹击与横抽    /    第 24 帧',21,yellow)
 txt(im,974,91,'地面收尾    /    第 44 帧',21,gold)
 for j,n in enumerate(('ApaiPrism','MioPrism')):
  for i,(t,old) in enumerate(((24,True),(24,False),(44,False))):
   r=hits[n,t];x=26+466*i;y=131+j*365
   im.paste(crop(n,int(r['f']),456,302,old,361),(x,y))
   rule(im,x,y+302,456,3,(dim,yellow,gold)[i])
   txt(im,x,y+317,label(n)+'     '+('旧片    同一受力事件' if old else event(r)),19)
 txt(im,26,878,'独立 Play   /   720p 等比截取   /   共用同一战斗时钟与场景光效   /   仅切换主角原生片段',20,dim)
 im.save(dst/'折光同帧.jpg',quality=96,subsampling=0)
 for suffix,group in (('首领接触',('Prism','Surge','Silence','Crown')),('破势与朝向',('Early','Middle','Left','Hold'))):
  im=Image.new('RGB',(1716,96+388*4),ink)
  names=dict(Prism='折光',Surge='泄洪音闸',Silence='静默',Crown='绝响',Early='首拍挑起',Middle='第二拍破势',Left='面朝左',Hold='全程硬扛')
  txt(im,24,20,'双人 O   /   '+suffix,32)
  txt(im,1015,31,'INDEPENDENT PLAY     1280 x 720    /    60 Hz',19,aqua,True)
  for j,s in enumerate(group):
   for i,who in enumerate(('Apai','Mio')):
    for k,t in enumerate((24,44)):
     n=who+s;r=hits[n,t];x=20+(i*2+k)*420;y=80+j*388
     im.paste(crop(n,int(r['f']),410,324,False,349),(x,y))
     rule(im,x,y+324,410,3,yellow if i==0 else gold)
     txt(im,x,y+337,names[s]+'   '+label(n)+'  '+str(t)+'F   '+event(r),16)
  im.save(dst/(suffix+'.jpg'),quality=95,subsampling=0)
board()
def reel():
 file=dst/'地面承力.mp4'
 stream=ff.write_frames(str(file),(1280,720),fps=60,codec='libx264',quality=8,output_params=['-movflags','+faststart','-threads','4'])
 stream.send(None)
 groups=[('阿拍   /   全频反拍','ApaiPrism','ApaiPrism','第 5 关   ·   折光','夹击压在腰胸之间，前脚踩稳后双拳砸下。'),
 ('弥音   /   满贯终场','MioPrism','MioPrism','第 5 关   ·   折光','第二拍转背横抽，拉回棒头后踩实横挥。'),
 ('折光   /   首拍挑起','ApaiEarly','MioEarly','初始架势调至 1','第 8 帧已经挑起，原高位追身保持不变。'),
 ('折光   /   第二拍破势','ApaiMiddle','MioMiddle','初始架势调至 32','第 24 帧破势后仍在地面，末拍贴身击飞。'),
 ('泄洪音闸   /   双路首领','ApaiSurge','MioSurge','第 5 关','同一场地，阿拍末拍破势，弥音末拍仍被硬扛。'),
 ('零号天井   /   静默','ApaiSilence','MioSilence','第 7 关   ·   第一形态','架势没破时，第二拍留在地面。'),
 ('零号天井   /   绝响','ApaiCrown','MioCrown','第 7 关   ·   第二形态','两人三拍都被硬扛，双拳与棒头落在下排护臂。')]
 def draw(i,f,hold):
  title,n,m,sub,caption=groups[i]
  im=Image.new('RGB',(1280,720),ink)
  txt(im,26,23,'BACKBEAT     /     O      +      %02d    OF    07'%(i+1),18,aqua,True)
  txt(im,26,54,title,35)
  txt(im,1228-font(23,False).getlength(sub),53,sub,23,dim)
  for c,take in enumerate((n,m)):
   x=26+c*620
   old=i<2 and c==0
   color=dim if old else (yellow if take.startswith('Apai') else gold)
   txt(im,x,111,('旧片   /   高位动作' if old else '新片   /   地面动作') if i<2 else label(take),22,color)
   im.paste(crop(take,f,608,412,old,310),(x,145))
   rule(im,x,557,608,4,color)
   r=rows[take,f]
   t=next((a for a in [44,24,8] if int(hits[take,a]['f'])<=f),None)
   if t:txt(im,x,577,'%02d F    '%t+event(hits[take,t]),19,pale)
   if r['move']!='None':txt(im,x+466,577,'AGE  %02d / 60'%int(r['age']),18,color,True)
  txt(im,26,623,caption,23)
  txt(im,26,674,'独立 Play  ·  美术选片     /     同机位等比裁切     /     仅检查角色动作',17,dim)
  txt(im,1080,667,'接触停格' if hold else '原速   60 fps',22,gold if hold else aqua)
  return im
 count=0
 for i,(_,n,m,*_) in enumerate(groups):
  for f in range(14,99):
   stream.send(draw(i,f,False).tobytes());count+=1
  for t in ((24,44) if i<2 else (24,)):
   # Freeze the same combat clock on each side. For the existing airborne case both are at f=48.
   f=int(hits[n,t]['f']);assert hits[n,t]['f']==hits[m,t]['f']
   data=draw(i,f,True).tobytes()
   for _ in range(56):stream.send(data);count+=1
 stream.close()
 decode=ff.read_frames(str(file))
 info=next(decode);assert info['size']==(1280,720) and info['fps']==60
 frames=0
 for j,data in enumerate(decode):
  if j in (87,239,650,1024):
   Image.frombytes('RGB',info['size'],data).save(src.parent/('movie_%d.jpg'%j),quality=94)
  frames+=1
 assert frames==count
 print('Video verified',count,'frames',round(count/60,2),'s')
if len(sys.argv)<3:reel()
