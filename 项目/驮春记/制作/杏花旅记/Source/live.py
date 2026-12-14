from pathlib import Path
import os,subprocess
import imageio_ffmpeg
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
d=Path('Proof/Live')
assert (d/'0584.jpg').is_file() and (d/'Visible.txt').is_file()
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-framerate','30','-i',str(d/'%04d.jpg'),'-vcodec','libx264','-pix_fmt','yuv420p','-preset','fast','-crf','16','-movflags','+faststart','Proof/Journey.mp4'],check=True)
a=Image.new('RGB',(1440,1620))
frames=[0,105,179,180,226,259,285,342,394,412,440,467,479,508,534,549,557,566]
for i,k in enumerate(frames):
 b=Image.open(d/f'{k:04}.jpg').resize((480,270),Image.Resampling.LANCZOS);a.paste(b,(i%3*480,i//3*270))
a.save('Proof/Journey.jpg',quality=94)


