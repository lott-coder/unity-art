from pathlib import Path
import os,subprocess
import imageio_ffmpeg
from PIL import Image,ImageChops
import numpy as np
os.chdir(Path(__file__).resolve().parents[1])
frames=Path('Proof/frames')
def frame(n):return Image.open(frames/f'{n:04}.jpg')
def export():
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-framerate','30','-i',str(frames/'%04d.jpg'),'-vcodec','libx264','-pix_fmt','yuv420p','-preset','fast','-crf','16','-movflags','+faststart','Proof/Apricot.mp4'],check=True)
 samples=[0,52,85,180,216,265,271,297,299,300,309,352,355,369,410,454,467,549]
 board=Image.new('RGB',(1296,243*6))
 for j,k in enumerate(samples):
  b=frame(k).resize((432,243),Image.Resampling.LANCZOS)
  board.paste(b,(j%3*432,j//3*243))
 board.save('Proof/Film.jpg',quality=92)
 if not (Path('Proof/Unity/Report.txt')).exists():return
 with open('Proof/Timing.txt','w',encoding='utf8') as f:
  for k in [1,10,30,65,130,158,178,179]:
   z=ImageChops.difference(frame(k),frame(0));f.write(f'title 0/{k} {z.getbbox()} MAD {np.mean(np.array(z)):.4f}\n')
  for k,l in [(294,298),(295,297),(293,299),(294,305),(296,307),(293,304)]:
   z=ImageChops.difference(frame(k),frame(l));f.write(f'cancel {k}/{l} {z.getbbox()} MAD {np.mean(np.array(z)):.5f}\n')
if __name__=='__main__':export()

