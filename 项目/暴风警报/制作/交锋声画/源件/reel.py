"""Offline actual pose and audio checks. No input simulation, UI, gameplay, or camera shake."""
from mixcheck import *
import subprocess,imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageFont,ImageOps
p=Path(sys.argv[1]);W,H=1920,1080
# (effect, subject strike, distance at contact, world hit x,y, active, stop, lead in, length, label, sounds)
cases=[
 ('','MP',1.79,.14,.65,9,0,25,42,'横切挥空','AirCut'),
 ('Guard','MP',1.12,.26,.657,9,8,21,44,'横切被防','AirCut Guard'),
 ('Armor','MP',1.16,.245,.626,9,8,21,41,'冲步顶刀','AirCut Armor'),
 ('YueDrive','QH',.84,-.279,.62,21,12,23,43,'撞闸命中','AirRush HitDrive'),
 ('YueSecond','Follow',.99,-.37,.648,5,13,8,45,'活塞二冲','AirSecond HitSecond'),
 ('LanCleave','HP',1.39,.539,.472,16,12,24,56,'沉身重劈','AirCleave HitCleave'),
 ('LanRain','FH',1.53,.545,.563,9,16,57,96,'蓄满断雨','AirRain HitRain'),
 ('FinishYue','Follow',1,-.365,.648,5,13,9,54,'岳 · 终局','AirSecond FinishYue'),
 ('FinishLan','FH',1.49,.573,.567,9,16,16,84,'岚 · 终局','AirRain FinishRan')]
timing={}
for row in (B/'timing.tsv').read_text().splitlines():
 n,s,w,c,t=row.split();timing[n]=(int(s),float(w),int(c),[idx for idx,repeat in enumerate(t.split(',')) for j in range(int(repeat))])
@lru_cache(maxsize=25)
def loadcel(role,key,f,ppu):
 file=p/'reel'/f'{role}_{key}_{f:02d}.png'
 if not file.exists():return loadcel(role,key,f-1,ppu)
 x,y,_,_=json.loads(file.with_suffix('.json').read_text())
 img=Image.open(file).convert('RGBA');ratio=ppu/420
 img=img.resize((round(img.width*ratio),round(img.height*ratio)),Image.Resampling.LANCZOS)
 ox=(x-420*1.27)*ratio;oy=(y-420*2.15)*ratio
 if role=='yue':img=ImageOps.mirror(img);ox=-ox-img.width
 return img,ox,oy
@lru_cache(maxsize=5)
def sheet(n):return Image.open(OUT/'Sheets'/('SSAtlas_'+n+'.png')).convert('RGBA')
def fx(n,t,ppu,mirror):
 s,w,c,keys=timing[n];j=keys[t];u=j%c*s;v=j//c*s
 im=sheet(n).crop((u,v,u+s,v+s))
 if mirror:im=ImageOps.mirror(im)
 return im.resize((round(w*ppu),)*2,Image.Resampling.LANCZOS)
@lru_cache(maxsize=6)
def bg(ppu,base):
 im=Image.new('RGB',(W,H),'#93bac6')
 def put(k,x,y,w,h):
  x=int(W/2+(x-w*.5)*ppu);y=int(base-(y+h*.5)*ppu)
  a=Image.open(p/'harbor'/('SS_'+k+'.png')).convert('RGBA')
  b=a.resize((round(w*ppu),round(h*ppu)),Image.Resampling.LANCZOS)
  im.paste(b,(x,y),b)
 scale=W/ppu/8.6
 put('Eyewall',0,2.47*scale,13.6*scale,5.2*scale)
 put('Deck',0,-.542,10.8,1.435)
 return im
font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',32);mono=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',25)
def render(i,k,hide=False):
 n,move,dist,x,y,start,stop,before,total,caption,snd=cases[i];t=k-before;Y=move in ('QH','Follow')
 ppu=round(H/(2*(1.025+.055*dist)));base=H-round(ppu*.32)
 filename=f'{i}_{k:03d}'+('_bare' if hide else '')
 if 'native' in sys.argv:
  im=Image.open(p/'native'/(filename+'.jpg')).convert('RGB')
  return label(im,i,n,Y,caption)
 planning='plan' in sys.argv
 if planning:
  stage=p/f'stage{ppu}.png'
  if not stage.exists():bg(ppu,base).save(stage)
  fields=[filename,ppu]
 else:im=bg(ppu,base).copy()
 actorT=t+start if t<0 else start+max(0,t-stop)
 data={}
 pre={'MP':.035,'HP':.085,'QH':1.42,'Follow':.18,'FH':.93}[move]
 offset=pre*min(1,max(0,-t/(16 if move=='QH' else start)))
 striker='yue' if Y else 'lan';defender='lan' if Y else 'yue'
 if move=='FH' and actorT<0:
  data[striker]=('Full',actorT+12) if actorT>=-12 else ('Charge',max(0,actorT+48))
 else:data[striker]=(move,actorT) if actorT>=0 else ('Idle',max(0,actorT+15))
 if n=='Guard':data[defender]=('Guard',min(11,k))
 elif n=='Armor':data[defender]=('QH',max(0,16+min(0,t)+max(0,t-stop)))
 elif t<0 or not n:data[defender]=('Idle',min(25,k))
 else:data[defender]=('HitHeavy',min(22,max(0,t-stop)))
 for role in (('lan','yue') if planning else (defender,striker)):
  key,frame=data[role]
  shift=(offset if role==striker else (0 if n=='Armor' else min(.19,max(0,t-stop)*.013) if n else 0))
  X=W*.5+(-1 if role=='lan' else 1)*ppu*(dist/2+shift)
  if role==defender and n=='Armor':X+=max(0,-t)*6-min(100,max(0,t-stop)*14)
  if planning:
   fields.extend([key,frame,round((X-W*.5)/ppu,5)])
   continue
  ov=Image.new('RGBA',(470,84))
  dr=ImageDraw.Draw(ov);dr.ellipse((47,17,424,63),fill=(11,17,47,111));dr.ellipse((100,25,370,58),fill=(9,9,25,95))
  im.paste(ov,(round(X-235),base-42),ov)
  cel,dx,dy=loadcel(role,key,frame,ppu)
  im.paste(cel,(round(X+dx),round(base+dy)),cel)
 if planning:
  scale={'YueSecond':.78,'YueDrive':.87,'LanRain':.86,'Armor':.81,'Guard':.9}.get(n,1)
  use=not hide and n and 0<=t<len(timing[n][3])
  return fields+[n if use else '-',t,x,y,scale*(-1 if Y else 1)]
 if not hide and n and 0<=t<len(timing[n][3]):
  cel=fx(n,t,ppu,Y)
  im.paste(cel,(round(W*.5+x*ppu-cel.width*.5),round(base-y*ppu-cel.height*.5)),cel)
 return label(im,i,n,Y,caption)
def label(im,i,n,Y,caption):
 d=ImageDraw.Draw(im)
 d.polygon([(0,984),(556,984),(528,1054),(0,1054)],fill='#07162d')
 accent='#ff7130' if Y else '#32f4ed'
 d.polygon([(0,984),(14,984),(14,1054),(0,1054)],fill=accent)
 d.text((37,996),f'{i+1:02d}   '+caption,font=font,fill='#fffff3')
 d.text((310,1005),n or 'WHIFF',font=mono,fill=accent)
 d.text((1880,1032),'STORM SIGNAL    /    FX   •   OFFLINE  60',anchor='rs',font=mono,fill='white',stroke_width=2,stroke_fill='#132643')
 return im
def board():
 mosaic=Image.new('RGB',(1440,810))
 for i,c in enumerate(cases):
  f=render(i,c[7]+(3 if c[0].startswith('Finish') else 2))
  mosaic.paste(f.resize((480,270),Image.Resampling.LANCZOS),(480*(i%3),270*(i//3)))
 mosaic.save(V/'交锋九格.jpg',quality=95)
def movie():
 # Show the contact test only. Enter the long rush in frame, cut the two
 # final-impact tests on the recoil instead of showing the test pose reset.
 cuts=[list(range(11 if i==3 else 0,c[8])) for i,c in enumerate(cases)]
 cuts[7]=list(range(41))
 cuts[8]=list(range(48))+[47]*35
 dur=sum(map(len,cuts))/60
 musicbed=music('Battle',47.43,dur)*.51
 musicbed+=music('Harbor',2,dur)*.49
 musicbed*=fade(tm(dur),.11,1.31)[:,None]
 pos=0
 for i,c in enumerate(cases):
  when=(pos+c[7]-cuts[i][0])/60
  events=[(when,n) for n in c[10].split()]
  if i==6:events.extend([(when-.95,'Sheathe'),(when-.35,'Full')])
  if i in (6,8):events.append((when-.15,'Draw'))
  if i in (4,7):events.append((when-5/60,'Relatch'))
  if i==2:events.append((when-16/60,'Prime'))
  for at,n in events:panadd(musicbed,read(n),at,.68 if n.startswith('Air') else .84 if n=='Full' else .78)
  pos+=len(cuts[i])
 musicbed[-4800:]*=np.linspace(1,0,4800)[:,None]
 sf.write(p/'reel.wav',musicbed,S)
 print('reel',dur,measure(musicbed),flush=True)
 cmd=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','60','-i','-','-i',str(p/'reel.wav'),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-threads','5','-crf','16','-c:a','aac','-b:a','256k','-movflags','+faststart',str(V/'交锋原速.mp4')]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i,c in enumerate(cases):
  for z,k in enumerate(cuts[i]):
   shot=render(i,k)
   if i==8 and z>=60:
    shade=(z-60)/22;shot=Image.blend(shot,Image.new('RGB',shot.size,'#09192c'),shade)
   proc.stdin.write(shot.tobytes())
 proc.stdin.close();assert proc.wait()==0
def ab():
 out=Image.new('RGB',(1600,1350))
 for i,j in enumerate([2,4,6]):
  for x,h in enumerate([True,False]):
   f=render(j,cases[j][7]+2,h).resize((800,450),Image.Resampling.LANCZOS)
   out.paste(f,(x*800,i*450))
 out.save(V/'接点开关.jpg',quality=94)
if 'plan' in sys.argv:
 (p/'native').mkdir(exist_ok=True)
 with (p/'plan.tsv').open('w') as log:
  for i,c in enumerate(cases):
   for k in range(c[8]):print(*render(i,k),sep='\t',file=log)
   if i in [2,4,6]:print(*render(i,c[7]+2,True),sep='\t',file=log)
else:
 board()
 if 'render' in sys.argv:ab();movie()
