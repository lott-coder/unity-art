from contact import *
import imageio_ffmpeg as ff,hashlib,json,re,subprocess,shutil
engine=Path(sys.argv[2]); here=Path(__file__).parent
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest={f.relative_to(engine).as_posix():digest(f) for f in sorted(engine.rglob('*')) if f.is_file()}
(here/'成品指纹.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),encoding='utf8')
orig=json.loads((here.parent/'交付指纹.json').read_text(encoding='utf8'));back=here.parent/'V1'
for k,h in orig.items():
 if manifest.get(k)!=h:
  assert digest(cache/'First'/k)==h
  (back/Path(k).parent).mkdir(exist_ok=True,parents=True);shutil.copyfile(cache/'First'/k,back/k)
print('changed:',[k for k,h in orig.items() if manifest.get(k)!=h])
print('new',len(manifest)-len(orig),'mismatch', [k for k,h in manifest.items() if h!=digest(cache/'PressRoom/Assets/Resources/Backbeat/UI'/k)])
print('rgba32',sum(Image.open(f).width*Image.open(f).height*4 for f in (engine/'Art').glob('*.png')))
print('nodes/buttons',[(k,(engine/'BackbeatUI.prefab').read_text(encoding='utf8').count(k)) for k in ['GameObject:\n','m_Transition:']])
layers=['1280-720-Title','1280-720-Draft','1280-720-Route','Install-Hold','1280-720-Pause','1280-720-Collection','1280-720-Moves','Training','OpenRoad','FourTriggers']
sheet(layers,2,768,432,'layout')
shutil.copyfile(cache/'layout.jpg',dst/'第二版总览.jpg')
sheet([str(cache/'Frames'/f'{i:04}') for i in [5,11,17,24,35,72,82,89,94,103,116,143,150,154,160,249,252,255,259,266,556,560,564,568,574,884,891,898,905,917]],5,364,205,'depth')
shutil.copyfile(cache/'depth.jpg',dst/'空间动效.jpg')
video=dst/'第二版-地下电台.mp4'
subprocess.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','30','-i',str(cache/'Frames/%04d.jpg'),'-frames:v','1042','-c:v','libx264','-threads','5','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],check=True)
print('frames/seconds:',ff.count_frames_and_secs(str(video)))
