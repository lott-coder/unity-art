"""Export single-take sampling proof, sequence contacts and delivery manifest check."""
from pathlib import Path
import hashlib,json,subprocess,sys,imageio_ffmpeg as ff
from PIL import Image
root=Path(__file__).parent
out=root.parent.parent/'预览'/'V3'
cache=Path(sys.argv[1]); project=Path(sys.argv[2]);frames=cache/'Frames'
checks=json.loads((root/'成品指纹.json').read_text(encoding='utf8'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for d in (project,cache/'Radio/Assets/Resources/Backbeat/UI'):
 files={f.relative_to(d).as_posix():digest(f) for f in d.rglob('*') if f.is_file()}
 assert checks==files, [k for k in set(files)|set(checks) if checks.get(k)!=files.get(k)]
print(len(files),'files',sum(Image.open(q).width*Image.open(q).height*4 for q in (project/'Art').glob('*.png')),'RGBA32 bytes')
def sheet(name,src,col,width):
 h=round(width*9/16);im=Image.new('RGB',(col*width,((len(src)+col-1)//col)*(h+3)),(8,9,24))
 for i,key in enumerate(src):
  f=frames/(f'{key:04d}.jpg') if type(key)==int else out/(key+'.jpg')
  im.paste(Image.open(f).resize((width,h),Image.Resampling.LANCZOS),(i%col*width,i//col*(h+3)))
 im.save(out/(name+'.jpg'),quality=95,subsampling=0)
sheet('菜单总览',['Title0','Title1','Title2','Pause0','Pause1','Pause2','Pause3','Pause4','Draft1','Route1','Moves0','Collection3','Result0','Result1'],2,700)
sheet('唱盘接续',[44,251,261,267,285,131,137,141,145,150,356,363,367,371,376,424,429,433,437,442,720,725,729,733,738,866,871,875,879,884],5,416)
sheet('反向接续',[465,469,473,475,478,479,482,484,487,490,992,994,996,998,999,1000,1002,1004,1006,1008],5,384)
sheet('标题与暂停',['Title0','Title1','Title2','Pause0','Pause1','Pause2','Pause3','Pause4'],2,640)
sheet('分路往返',[356,366,371,376,423,429,433,442],2,624)
for n,key in [('Launch',261),('Unfold',264),('ForkPeak',367),('Crate',875),('Return',433)]:
 (out/(n+'.jpg')).write_bytes((frames/(f'{key:04d}.jpg')).read_bytes())
video=out/'第三版-唱盘接续.mp4'
subprocess.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','30','-i',str(frames/'%04d.jpg'),'-frames:v','1168','-c:v','libx264','-threads','6','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],check=True)
print('Decoded frames / seconds',ff.count_frames_and_secs(str(video)))
print(digest(video))

