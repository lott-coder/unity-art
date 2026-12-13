from pathlib import Path
import os,sys,subprocess
from PIL import Image
lab=Path(os.environ['LOCALAPPDATA'])/'TidePrint_01a27045'
sys.path.insert(0,str(lab/'python'))
from imageio_ffmpeg import get_ffmpeg_exe
p=lab/'Proof'/'Frames'
f=get_ffmpeg_exe()
videos=[('Splice',p,'Proof/Splice.mp4'),('Stage',lab/'StageFrames','Proof/Stage.mp4')]
for name,folder,target in videos:
 if name not in sys.argv:continue
 subprocess.run([f,'-loglevel','error','-y','-framerate','30','-i',str(folder/'F%04d.jpg'),'-vcodec','libx264','-threads','2','-pix_fmt','yuv420p','-preset','fast','-crf','17','-movflags','+faststart',target],check=True)
 n=sorted(folder.glob('*.jpg'))
 print(name,len(n),'frames',len(n)/30,'seconds')
 frames=[0,61,90,117,205,241,286,318,322,325,329,333,390,410,420,430,448,462,500,520,569,572,576,586,603,608,626,645] if name=='Splice' else list(range(0,len(n),15))
 a=Image.new('RGB',(4*320,((len(frames)+3)//4)*180))
 for j,t in enumerate(frames):a.paste(Image.open(n[t]).resize((320,180)),((j%4)*320,(j//4)*180))
 a.save('Proof/'+name+'_Frames.jpg',quality=93)
