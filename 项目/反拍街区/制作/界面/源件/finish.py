from pathlib import Path
from PIL import Image,ImageDraw
import imageio_ffmpeg as ff,subprocess,sys,hashlib,re,json
scratch=Path(sys.argv[1]);deploy=Path(sys.argv[2]);src=Path(__file__).parent;show=src.parent/'预览'
def grid(paths,w,h,n,fn):
 img=Image.new('RGB',(n*w,(h+4)*((len(paths)+n-1)//n)),(8,8,23))
 for i,f in enumerate(paths):
  p=Image.open(f);p.thumbnail((w,h));img.paste(p,(i%n*w,i//n*(h+4)))
 img.save(fn,quality=94)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest={f.relative_to(deploy).as_posix():digest(f) for f in sorted(deploy.rglob('*')) if f.is_file()}
(src/'交付指纹.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),encoding='utf8')
meter={'total':0,'max':0}
for f in (deploy/'Art').glob('*.png'):
 im=Image.open(f);size=im.width*im.height*4;meter['total']+=size;meter['max']=max(meter['max'],size)
print('RGBA32',meter,'hashes',len(manifest))
s=(deploy/'BackbeatUI.prefab').read_text(encoding='utf8')
print('GameObjects',s.count('\nGameObject:'),'buttons',s.count('m_Transition:'),'raycasts',s.count('m_RaycastTarget: 1'))
print('Guid refs in UI',len(set(re.findall(r'guid: (\w+)',s))))
grid([show/f'1280x720-{n}.jpg' for n in ['Title','Drop','Route','Moves']]+[show/'Radio-Accent.jpg',scratch/'Frames/0567.jpg',show/'1280x720-Victory.jpg',show/'1280x720-Defeat.jpg'],800,450,2,show/'界面总览.jpg')
grid([scratch/'Frames'/('%04d.jpg'%n) for n in [0,90,179,181,192,220,242,248,251,266,278,281,285,292,333,340,356,365,394,469,516,539,568,585,611,622,649,689]],384,216,4,show/'动效排片.jpg')
grid([show/f'Crate-1280-{i}.jpg' for i in range(3)],960,540,1,show/'九张唱片.jpg')
subprocess.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','30','-i',str(scratch/'Frames/%04d.jpg'),'-frames:v','718','-c:v','libx264','-threads','4','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(show/'反拍街区-界面动效.mp4')],check=True)
print(ff.count_frames_and_secs(str(show/'反拍街区-界面动效.mp4')))
