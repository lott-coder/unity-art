from Yue import *
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg,subprocess
m=json.loads((out/'cues.json').read_text())
labels={r["id"][4:]:r["title"] for r in json.loads(Path("strikes.json").read_text(encoding="utf-8-sig")) if r['id'].startswith('Yue_')}
labels.update(dict(Intro='入场',Idle='待机',WalkF='前移',WalkB='后移',DashF='前冲',DashB='后冲',CrouchIn='下沉',Crouch='蹲姿',Guard='站防',GuardLow='蹲防',JumpStart='起跳预备',Jump='空中',Land='落地',HitLight='轻受击',HitHeavy='重受击',Caught='被抓',Tech='拆投',Fallen='击倒',Rise='起身',Lose='落败',Win='胜利'))
ff=imageio_ffmpeg.get_ffmpeg_exe()
p=subprocess.Popen([ff,'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','960x600','-r','60','-i','-','-an','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out/'Yue.mp4')],stdin=subprocess.PIPE)
font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',27)
small=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',16)
tiny=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)
ink='#17152c';accent='#e94214'
raw=np.memmap(work/'Yue.rgb','uint8','r').reshape(-1,600,960,3)
sheets=[];counter=0
for row in (out/'Take.csv').read_text(encoding='utf-8-sig').splitlines():
 k,t,n=row.split(',');t=int(t);n=int(n);key=k.rstrip('*');cue=m[key];act=cue.get('start',-1)
 for f in range(n):
  im=Image.fromarray(raw[t+f,::-1]);d=ImageDraw.Draw(im)
  d.rectangle((24,24,30,88),fill=accent)
  d.text((44,20),labels[key],font=font,fill=ink)
  d.text((45,62),k+'  /  %02df'%f,fill=ink,font=small)
  d.text((938,26),'STORM SIGNAL    /    YUE',fill=ink,font=small,anchor='ra')
  d.text((938,49),'UNITY 2021.3    /    CLIP SAMPLE    /    60 Hz',fill=ink,font=tiny,anchor='ra')
  d.rectangle((24,575,936,578),fill='#a8afb9')
  if act>=0:
   d.rectangle((24+int(912*act/n),575,24+int(912*(act+cue['active'])/n),578),fill=accent)
  x=24+int(f*912/n);d.rectangle((x-2,570,x+2,583),fill=ink)
  if key=='Follow' or k.endswith('*'):d.text((45,91),'HIT BRANCH',fill=accent,font=small)
  if f==max(act,n//2 if act<0 else 0) and not k.endswith('*'):sheets.append(im.resize((268,168)))
  p.stdin.write(im.tobytes());counter+=1
p.stdin.close();assert p.wait()==0 and counter==len(raw)
montage(sheets,5).save(out/'UnitySheet.png')
print('OK',counter,len(sheets))
