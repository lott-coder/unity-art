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
  for file in ['Review.Roll','Review.Check','Export.Build']:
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
 film=p/'film';frames=sorted(film.glob('*.jpg'));assert len(frames)==840
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 video=v/'炉前对刀.mp4'
 subprocess.run([ff,'-loglevel','error','-y','-framerate','60','-i',str(film/'%04d.jpg'),'-vcodec','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],check=True)
 print(imageio_ffmpeg.count_frames_and_secs(str(video)))
 assert imageio_ffmpeg.count_frames_and_secs(str(video))[0]==840
 board=Image.new('RGB',(1440,270*4))
 for i,num in enumerate([5,62,135,158,249,286,436,469,587,640,712,799]):
  board.paste(Image.open(frames[num]).resize((480,270)),(i%3*480,i//3*270))
 board.save(v/'对刀分镜.jpg',quality=94)
stats();review()
