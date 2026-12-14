from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import hashlib,json,shutil,subprocess
W=Path.cwd();R=W/'复核/倒地返修';B=Path(r'C:\Users\Administrator\AppData\Local\CodexBlenderMCP\sessions\01a272f5-b263-77b3-88e6-301f7b0269c2');P=Path(r'D:\やりたい放題\驮春记')
font=lambda n:ImageFont.truetype("C:/Windows/Fonts/msyh.ttc",n)
def label(x,y,s,n=28,c='#f6e5c8'):d.text((x,y),s,font=font(n),fill=c)
bg='#24363f'
out=Image.new('RGB',(1820,980),bg);d=ImageDraw.Draw(out)
label(54,34,'青禾    /    倒地落点',44)
label(1325,50,'右侧正交    ·    同一地面基准',28)
for j,t in enumerate('AB'):
 x=50+874*j
 a=Image.open(B/'exports'/('downSide'+t+'.png')).convert('RGBA')
 a=a.resize((844,358),Image.Resampling.LANCZOS);out.paste(a,(x,178),a)
 line=178+179+round(.284*844/1.85)
 d.line((x,line,x+844,line),'#f2c066',2)
 label(x,127,['首版   /   袖口穿地','修订   /   肘部支撑，手指放松'][j],29)
 a=Image.open(B/'exports'/('downFront'+t+'.png')).convert('RGBA')
 a=a.resize((844,417),Image.Resampling.LANCZOS);out.paste(a,(x,484),a)
 line=484+208+round(.277*844/1.46)
 d.line((x,line,x+844,line),'#f2c066',2)
label(55,905,'Blender 末帧对照    /    金线是脚下原点高度。Unity 副本另测 99% 和 100% 两处，最小间距均约 0.34 毫米。',26)
out.save(R/'落地对照.jpg',quality=97,subsampling=0)
ff=Path.home()/'.codex/tools/claude-motion-deps/bin/ffmpeg.exe'
pipe=subprocess.Popen([str(ff),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x640','-r','30','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(R/'Down.mp4')],stdin=subprocess.PIPE)
for k in range(96):
 out=Image.new('RGB',(960,640),'#13242d');d=ImageDraw.Draw(out)
 out.paste(Image.open(B/'tmp'/f'RevisedDown{k:04}.jpg'),(320,0))
 label(34,52,'驮春记    /    青禾',27);label(34,231,'倒地' if k<36 else '回站' if k<66 else '跑动',49)
 label(34,328,'Unity 副本  ·  单件采样',21,'#bcd3be');label(34,552,'30 帧每秒    /    %02d'%(k+1),20)
 pipe.stdin.write(out.tobytes())
pipe.stdin.close();assert pipe.wait()==0
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((W/'复核/Manifest.json').read_text(encoding='utf8'))
changes={k:sha(P/k)for k,v in before['files'].items()if sha(P/k)!=v}
print('modified',changes)
assert sorted(changes)==['Assets/SpringCast/Motions/Qinghe_Down.anim','Assets/SpringCast/Qinghe.fbx']
records={'updates':changes,'blend':sha(W/'源件/SpringCast.blend'),'before':{k:before['files'][k] for k in changes},'untouched':len(before['files'])-len(changes)}
for n in changes:assert records['before'][n]==sha(R/'首版'/Path(n).name)
assert sha(R/'首版/SpringCast.blend')==before['source']
(R/'Manifest.json').write_text(json.dumps(records,indent=2),encoding='utf8')

