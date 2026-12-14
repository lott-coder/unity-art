from PIL import Image, ImageDraw,ImageFont, ImageOps
from pathlib import Path
import subprocess,shutil
from math import *
EX=Path(r'C:\Users\Administrator\AppData\Local\CodexBlenderMCP\sessions\01a272f5-b263-77b3-88e6-301f7b0269c2');P=Path("预览");P.mkdir(exist_ok=True);R=Path("复核");R.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def logtxt(d,x,y,msg,z,c='#eadcb9'):d.text((x,y),msg,font=font(z),fill=c)
def obtain(n):
 a=Image.open(EX/'exports'/(n+'.png'));return a.convert('RGBA')
def lineup():
 for n,arr,w,h in [('交种',['Portrait','Palm','Carried','Planted'],2,2),('镇民与信物',['Lipo_UseBowl','Aling_UseKite','Shuo_UseAstrolabe','ChippedBowl','SwallowKite','BrassAstrolabe'],3,2),('探索与战斗',['Qinghe_Idle','Qinghe_Walk','Qinghe_Run','Qinghe_PickUp','Qinghe_Plant','Qinghe_Drink','Qinghe_Brush1','Qinghe_Brush2','Qinghe_Brush3','Qinghe_DodgeL','Qinghe_Recall','Qinghe_Victory'],3,4)]:
  out=Image.new('RGB',(w*640,h*640),'#f0ede0')
  for j,m in enumerate(arr):out.paste(Image.open('Unity_'+m+'.png'),(640*(j%w),640*(j//w)))
  out.save(P/(n+'.jpg'),quality=96,subsampling=0)
 for nm in ['handover','rear','touch','final0','final90','final180','final38']:
  a=obtain(nm);z=Image.new('RGB',a.size,'#20313b');z.paste(a,mask=a);z.save(P/(nm+'.png'))
 out=Image.new('RGB',(2500,2280),'#eee6d0');d=ImageDraw.Draw(out)
 for j,a in enumerate([0,90,180]):
  gray=obtain('fit'+str(a));design=obtain('draft'+str(a));final=obtain('final'+str(a))
  for k,m in enumerate([design,gray,final]):
   if k==1:m=m.resize(design.size);m=Image.blend(m,design,.40)
   m=m.resize((824,335));out.paste(m,(20+820*k,160+j*360),m)
  src=Image.open('定稿/01_Qinghe.png');src=src.crop((52+(j+1)*704,170,52+(j+2)*704,1314));out.paste(src.resize((493,802)),(26+j*819,1395))
  final=final.crop((0,0,576,936)).resize((493,802));out.paste(final,(370+j*807,1395),final)
 for j,s in enumerate(['材料试模','轮廓与试模叠图','精模 · 待机首帧']):logtxt(d,j*820+59,54,s,42,'#523126')
 logtxt(d,60,1296,'青禾   /   设定与实模    ·    静态展臂对照落肩待机，留意衣领、腕口和匣扣。',36,'#523126')
 out.save(R/'多视图对照.jpg',quality=95)
lineup()
rows=[line.split() for line in Path('Readback.txt').read_text(encoding='utf8').splitlines() if line.startswith('VIDEO ')]
people={'Qinghe':'青禾','Lipo':'梨婆','Shuo':'朔','Aling':'阿绫'}
tags=dict(zip('Idle Walk Run TurnL TurnR Brush1 Brush2 Brush3 DodgeL Recall DropSeed DodgeR Drink Hit PickUp Plant Talk Victory ReturnSeed Down UseKite UseBowl UseAstrolabe'.split(),'守候 缓步 奔跑 左转 右转 拂花一 拂花二 拂花三 向左闪 回春 落种 向右闪 饮茶 受击 拾起 种入土中 交谈 胜利 归还春种 倒地 试放燕尾筝 拭洗缺口碗 读铜星盘'.split()))
ff=Path.home()/'.codex/tools/claude-motion-deps/bin/ffmpeg.exe'
pipe=subprocess.Popen([str(ff),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1024x640','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'SpringCast.mp4')],stdin=subprocess.PIPE)
for idx,(_,num,n,a) in enumerate(rows):
 base=Image.new('RGB',(1024,640),'#15252c');d=ImageDraw.Draw(base)
 logtxt(d,45,50,'驮 春 记    /    人物与信物',20);d.line((46,98,328,98),'#7b8e87',1)
 logtxt(d,44,193,people[n],62,'#fbebc6');logtxt(d,47,291,tags[a],32,'#e9a475')
 logtxt(d,48,480,'Unity   /   单件动作采样',20,'#9ebdb3');logtxt(d,48,524,'30 帧每秒     ·     原地片段',18,'#9ebdb3')
 for j in range(int(num),int(rows[idx+1][1]) if idx+1<len(rows) else 1369):
  base.paste(Image.open(EX/'tmp'/('Frame%04d.jpg'%j)),(384,0));d.line((46,594,46+281*j/1369,594),'#e5b071',4);pipe.stdin.write(base.tobytes())
pipe.stdin.close();assert pipe.wait()==0
