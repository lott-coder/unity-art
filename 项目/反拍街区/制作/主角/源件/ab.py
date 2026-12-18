"""Matched 720p camera. Original Windmill and the revised finish, in place."""
from landing import *
from PIL import ImageDraw,ImageFont
import csv,numpy as np,sys,hashlib,imageio_ffmpeg
from functools import lru_cache
apply()
new=book['Windmill'][2]
def xy(p):
 x,y,a,b=p['body'];h=(x,y);head=at(h,(7,-89),a)
 tag=at(at(h,(-22,-6),a),(-6,37),p.get('drag',0)+a*.46)
 return a,b,h,head,tag
def dif(a,b):return abs((a-b+180)%360-180)
def delta(keys):
 P=[xy(atTick(keys,t)) for t in range(27,40)]+[xy(base)]
 return [[dif(a[j],b[j]) if j<2 else length(a[j],b[j])*.6 for j in range(5)] for a,b in zip(P,P[1:])]
dest=root/'预览'
if __name__=='__main__':
 with open(dest/'落脚测量.tsv','w',encoding='utf-8',newline='') as file:
  out=csv.writer(file,delimiter='\t');out.writerow(['版','帧','躯干变化°','头角变化°','髋位移px','头部位移px','腰牌末端位移px'])
  for version,keys in [('A',old),('B',new)]:
   for t,row in enumerate(delta(keys),28):out.writerow([version,t,*[round(q,2) for q in row]])
   print(version,np.max(delta(keys),axis=0))
 same=sum(draw(atTick(old,t))==draw(atTick(new,t)) for t in range(28));print('identical ticks',same);assert same==28
 print('Contact SHA256',hashlib.sha256(render(atTick(new,11)).tobytes()).hexdigest())
 # Draw each 640-pixel window with the same lighting and the actual 1280x720 scale.
 panel=Image.open(root.parent/'横版场景/预览/Platform.png').convert('RGB').resize((1280,720),Image.Resampling.LANCZOS).crop((320,0,960,720))
 bg=Image.new('RGB',(1280,720),'#100e23')
 title=ImageFont.truetype('msyhbd.ttc',27);cap=ImageFont.truetype('msyh.ttc',18);mono=ImageFont.truetype('consolab.ttf',21)
 text=('#fff6e7','#d6fc21')
 sh=Image.open(Path(sys.argv[1])/'Assets/Backbeat/Resources/Backbeat/VFX/Art/Shadow.png').convert('RGBA').resize((99,24),Image.Resampling.LANCZOS)
 for n,lab in enumerate(('A    原收势','B    手撑、换重、回弹')):
  x=640*n;bg.paste(panel,(x,0));bg.paste(sh,(x+271,477),sh)
  pen=ImageDraw.Draw(bg);pen.rectangle((x,0,x+639,109),fill='#100e23')
  pen.text((x+32,22),lab,font=title,fill=text[n]);pen.text((x+34,69),'BACKBEAT    /    J K K     +     60 Hz',font=mono,fill='#aaa6cc')
 pen.rectangle((0,578,1280,720),fill='#100e23')
 pen.line((639,0,639,578),fill='#6a6389',width=2)
 @lru_cache(None)
 def cel(v,t):
  if t<0:p=atTick(book['Duck'][2],12+t)
  elif t>=40:p=atTick(book['Idle'][2],t-40)
  else:p=atTick([old,new][v],t)
  return render(p).resize((307,230),Image.Resampling.LANCZOS)
 def shot(t,speed):
  scene=bg.copy();pen=ImageDraw.Draw(scene)
  for n in range(2):
   f=cel(n,t);scene.paste(f,(n*640+167,297),f)
  name='Duck' if t<0 else 'Idle' if t>=40 else 'Windmill'
  frame=t+12 if t<0 else t-40 if t>=40 else t
  pen.text((32,600),f'{name.upper()}  /  {frame:02} F',font=mono,fill=text[0])
  pen.text((1130,600),speed,font=mono,fill=text[1])
  for j in range(40):
   color=('#d6fc21' if j>27 else '#908aa9') if j<=t else ('#38583e' if j>27 else '#393454')
   if j==11:color='#43f7fa'
   x=32+j*30.4;pen.rectangle((x,641,x+26,652),fill=color)
  pen.text((32,667),'同版站台、固定机位、原地取样    ·    第 11 帧击中    ·    从第 28 帧开始对照    ·    40 帧收完',font=cap,fill='#c2bfda')
  return scene
 f=imageio_ffmpeg.write_frames(str(dest/'风车落脚对照.mp4'),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=9,output_params=['-preset','veryfast','-movflags','+faststart'])
 f.send(None)
 for rate,reps in [(1,3),(4,1),(1,2)]:
  for i in range(reps):
   for tick in range(-12,52):
    scene=shot(tick,'1.00 x' if rate==1 else '0.25 x')
    for _ in range(rate):f.send(np.asarray(scene).tobytes())
 f.close()
 shot(34,'0.25 x').save(dest/'落脚34.png')

