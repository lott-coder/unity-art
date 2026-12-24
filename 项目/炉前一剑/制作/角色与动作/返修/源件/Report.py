"""Consolidate independent readings. Input is the private temporary stage parent directory."""
import sys,csv,shutil,subprocess,imageio_ffmpeg
from pathlib import Path
import numpy as np
from PIL import Image
d=Path(sys.argv[1]);p=d/'Proof';o=Path('验证');v=Path('预览')
def stats():
 with (o/'Readback.txt').open('w',encoding='utf8') as f:
  def show(*s):print(*s,file=f)
  def read(n):return list(csv.DictReader((p/(n+'.csv')).open()))
  for key in ['Shijian','Xuanzhen','Active','Meet','Axis']:
   shutil.copy(p/(key+'.csv'),o)
  for name in ('Shijian','Xuanzhen'):
   data=read(name)
   shutil.copy(p/(name+'Steps.csv'),o)
   steps=read(name+'Steps')
   show(name,'support checks',len(steps),'worst travel mm',max(float(x['plantDeltaMm']) for x in steps),'worst height mm',max(float(x['soleHeightErrorMm']) for x in steps))
   show(name,len(data),'samples',sum(int(x['samples']) for x in data))
   for k in ('rightMaxMm','leftMaxMm','bladeErrorMm','loopErrorMm','tipMinY'):
    show(k,(max if k!='tipMinY' else min)(float(x[k]) for x in data))
  events=read('Axis');active=read('Active')
  show('Total contact samples',len(events))
  for name in ['Slash','Return','PairOne','PairTwo','Crush','Pursuit']:
   cases=[q for q in events if q['move']==name]
   grid=[q for q in active if q['move']==name]
   show(name,len(cases),'active 5ms samples',len(grid),'gripMax',max(float(q['gripErrorMm']) for q in grid),'tipMax before floor',max(float(q['tipErrorMm']) for q in grid if float(q['tipY'])>.0301))
   for k in ('axisSeparationMm','catchAxisMm'):
    a=np.array([float(q[k]) for q in cases]);show(k,'p95/max/mm',round(np.percentile(a,95),3),a.max(),'max starting <=6.10',max(float(q[k]) for q in cases if float(q['startGap'])<=6.10))
  for file in ['Review.Baseline','Review.Losing','Review.Roll','Review.Check','Export.Build']:
   for line in (d/(file+'.log')).read_text(encoding='utf8',errors='replace').splitlines():
    if line.startswith(('CHECK','BUDGET','Exiting batchmode successfully','Initialize engine version')):show(line)
def review():
 for name in ['Ready','Side','Floor','Lift','Broken','Dead','PlayerDown','Pursuit','Counter','Front']:
  shutil.copy(p/(name+'.png'),v)
 board=Image.new('RGB',(2*920,3*576))
 for i,n in enumerate(['Slash','Return','PairOne','PairTwo','Crush','Pursuit']):
  shot=Image.open(p/('Catch'+n+'.png'))
  board.paste(shot.crop((223,87,1143,663)),(i%2*920,i//2*576))
 board.save(v/'六招接刀.jpg',quality=97)
 for version in ('first','return'):
  shutil.copy(p/(version+'.csv'),o)
  if len(list((p/version).glob('*.jpg')))!=858:raise RuntimeError('Missing frames')
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 def render(file,inputs,flt):
  args=[ff,'-y','-loglevel','error']
  for folder in inputs:args+=['-framerate','60','-i',str(p/folder/'%04d.jpg')]
  args+=flt+['-vcodec','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(v/file)]
  subprocess.run(args,check=True)
  frames=imageio_ffmpeg.count_frames_and_secs(str(v/file));print(file,frames);assert frames[0]==(1099 if inputs==['loss'] else 858)
 render('炉前对刀_R2.mp4',['return'],[])
 render('转防与失衡_R2.mp4',['loss'],[]);shutil.copy(p/'loss.csv',o)
 from PIL import ImageDraw,ImageFont
 def title(size):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size)
 bar=Image.new('RGB',(1920,62),'#121724')
 pen=ImageDraw.Draw(bar)
 for x,caption,detail in [(0,'首版','01'),(960,'返修','02')]:
  pen.text((x+25,11),detail,fill='#deac66',font=title(27));pen.text((x+83,10),caption,font=title(27),fill='#f3ecdd')
  pen.line((x+180,31,x+929,31),fill='#43424b',width=1)
 bar.save(p/'title.png')
 chain='[0:v]scale=960:540:flags=lanczos[a];[1:v]scale=960:540:flags=lanczos[b];[a][b]hstack=inputs=2,pad=1920:602:0:62:color=0x121724[top];[top][2:v]overlay=0:0:repeatlast=1'
 render('同场攻防_首版与返修.mp4',['first','return'],['-i',str(p/'title.png'),'-filter_complex',chain])
 marks=[0,80,138,178,206,338,378,508,733,790]
 for v1 in [True,False]:
  tile=Image.new('RGB',(1728,390*5),'#111623')
  for i,num in enumerate(marks):
   im=Image.open(p/('first' if v1 else 'return')/f'{num:04d}.jpg')
   tile.paste(im.crop((136,90,1144,545)).resize((864,390)),(864*(i%2),390*(i//2)))
  tile.save(v/('首版十帧.jpg' if v1 else '返修十帧.jpg'),quality=95)
 board=Image.new('RGB',(1920,62+3*492),'#121724');board.paste(bar)
 for i,num in enumerate([0,138,340]):
  for j,variant in enumerate(['first','return']):
   im=Image.open(p/variant/f'{num:04d}.jpg').crop((160,83,1120,575))
   board.paste(im,(j*960,62+i*492))
 board.save(v/'同帧对比.jpg',quality=95)
 for filename in ('first','return'):
  print(filename,len(list(csv.DictReader((p/(filename+'.csv')).open()))))
 assert [r.split(',')[:11] for r in open(o/'return.csv')]==[r.split(',')[:11] for r in open(o/'first.csv')]
stats();review()
from PIL import ImageDraw,ImageFont
titles=[('Collar','斗笠与衣领'),('Back','背面与巾尾'),('GuardHands','双手接刀'),('Gaze','盔下与肩甲'),('Hands','护臂与握柄'),('Yoke','托刃与肩背')]
for i in (0,1):
 result=Image.new('RGB',(1728,3*540+82),'#191c25')
 draw=ImageDraw.Draw(result)
 for j,h in enumerate(('首版','返修')):
  x=j*864
  draw.text((x+33,25),h,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',26),fill='#e3b67a')
  for n,(shot,title) in enumerate(titles[3*i:3*i+3]):
   block=Image.open(p/(shot+str(1-j)+'.png'))
   result.paste(block.crop((0,32,1536,992)).resize((864,540)),(x,82+540*n))
 result.save(v/('玄砧细节.jpg' if i else '试剑客细节.jpg'),quality=97)
