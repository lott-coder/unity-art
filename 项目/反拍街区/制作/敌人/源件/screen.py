"""Review reel from packed Unity PNGs at 60 fps. Offline viewing only."""
import sys,json,io,subprocess,os
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg
from functools import lru_cache
from ink import *
from atlas import base
project=Path(sys.argv[1])
dst=base/'预览'
assets=project/'Assets/Resources/Backbeat/Enemies/Art'
meta=json.loads((base/'源件/atlas.json').read_text(encoding='utf8'))
sheets={}; cells={}
for sheet in meta['sheets']:
    sheet['pic']=Image.open(assets/sheet['name'])
    for c in sheet['sprites']:cells[c['name']]=sheet,c
tracks={c['name']:c for c in meta['clips']}
@lru_cache(maxsize=620)
def tile(key,rate,flip=False):
    s,c=cells[key]
    f=rate/s['ppu']
    x,y,w,h=c['x'],s['height']-c['y']-c['h'],c['w'],c['h']
    pic=s['pic'].crop((x,y,x+w,y+h)).resize((round(w*f),round(h*f)),Image.Resampling.LANCZOS)
    if flip:pic=pic.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    px,py=round((w-c['px'] if flip else c['px'])*f),round((h-c['py'])*f)
    return pic,px,py
def put(frame,k,clip,t,x,y,rate,flip=False):
    tr=tracks[k+'_'+clip]
    if tr['loop']: t%=tr['length']
    key=next(item['sprite'] for item in reversed(tr['keys']) if t>=item['tick'])
    pic,dx,dy=tile(key,rate,flip)
    frame.paste(pic,(round(x-dx),round(y-dy)),pic)
    return key
def font(size):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size)
typ={n:font(n)for n in [16,18,21,22,25,32,43,48]}
hot='#ff4b57';snow='#fff1d7';dim='#c3b5d4'
names={SK:'板仔',BA:'低音墙',TR:'高音头',DJ:'总控 DROP'}
clips=[
(SK,'轮鞋冲撞','Walk RushWindup RushActive Recovery Idle'),
(BA,'架防 · 重砸','Guard HammerWindup HammerActive Recovery'),
(BA,'挡下 · 破防','Guard:18 Block Guard:14 Break:27 Hurt:25 Idle:15'),
(TR,'锁线 · 低波','Idle:21 WaveWindup WaveActive Recovery'),
(DJ,'整轨指挥 · 双拍','Frenzy TrackWindup TrackActive Feint SecondTrackWindup SecondTrackActive TrackRecovery'),
(DJ,'近身拍地 · 双拍','Frenzy QuakeWindup QuakeActive Feint SecondQuakeWindup SecondQuakeActive QuakeRecovery'),
(DJ,'破势 · 追打','Idle:25 Armored Idle:18 Break:27 Broken Launch Fall Down Idle:24'),
(DJ,'夺台','Frenzy:30 Out:114')]
W,Hh=1280,720
def to_frames(k,recipe):
    for token in recipe.split():
        clip,_,length=token.partition(':')
        duration=tracks[k+'_'+clip]['length'] if not length else int(length)
        for i in range(duration):yield clip,i,duration
def artboard(k,title,index):
    bg=Image.new('RGB',(W,Hh),'#161225');d=ImageDraw.Draw(bg)
    d.polygon([(0,29),(991,14),(966,33),(1258,21),(1198,83),(0,110)],'#251e39')
    for i in range(3):
        x=36+i*20;d.polygon([(x,82),(x+20,36),(x+31,36),(x+10,82)],hot)
    d.text((140,58),'反拍街区',snow,typ[43],anchor='lm')
    d.text((367,60),'BACKBEAT',hot,typ[32],anchor='lm')
    d.text((1226,58),f'{index+1:02}   /   08     •     60 Hz',dim,typ[22],anchor='rm')
    d.polygon([(56,146),(350,146),(331,190),(38,190)],hot)
    d.text((72,166),names[k],snow,typ[25],anchor='lm')
    d.text((49,222),title,snow,typ[32],anchor='lm')
    d.text((49,277),'离线动作回放   /   1×',dim,typ[18],anchor='lm')
    d.polygon([(316,553),(890,191),(815,293),(967,233),(700,475),(873,413),(675,560)],'#2c2039')
    d.line([(49,568),(1230,568)],fill='#70516c',width=2)
    d.text((950,647),'固定脚底    /    角色单件',dim,typ[18],anchor='lm')
    return bg
def movie():
    filename=dst/'巡查与夺台.mp4'
    pipe=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(filename)],stdin=subprocess.PIPE)
    n=0
    for j,(k,title,seq) in enumerate(clips):
        bg=artboard(k,title,j)
        frames=list(to_frames(k,seq))
        for i,(clip,t,dur) in enumerate(frames):
            scene=bg.copy()
            d=ImageDraw.Draw(scene)
            x=637
            if k==SK:x+=(-185+min(94,i*2.6)) if clip=='Walk' else -91+min(221,max(0,i-66)*13.8)
            z=0
            if clip=='Launch':z=96*(1-(1-t/dur)**2)
            if clip=='Fall':z=96*(1-(t/dur)**2)
            d.ellipse((x-139,554,x+139,581),'#0b0914')
            sprite=put(scene,k,clip,t,x,568-z,139)
            d.text((52,634),clip,hot if clip=='Feint' or clip.startswith('Second') else snow,typ[32],anchor='lm')
            d.text((52,678),f'{t+1:02} / {dur:02}',dim,typ[18],anchor='lm')
            d.line((220,680,880,680),'#493d5b',width=4)
            d.line((220,680,220+660*(i+1)/len(frames),680),hot,width=4)
            if (clip,t) in [('Feint',5),('Out',71),('SecondQuakeActive',2),('RushActive',2),('WaveActive',3),('Launch',6)]:
                scene.save(dst/f'片刻-{clip}.png')
            pipe.stdin.write(scene.tobytes())
            n+=1
    pipe.stdin.close(); assert pipe.wait()==0
    print(n,'frames',n/60,'s')
def contrast():
    # Direct readback from the stage team's same-project camera captures. No simulated wave or telegraph.
    for stage,picks in [('Radio',[(DJ,'Feint',7,-5.8,.3),(DJ,'SecondTrackWindup',9,-2.5,.3),(DJ,'SecondQuakeWindup',13,1.55,.3),(DJ,'Break',20,5.4,.3)]),('Platform',[(TR,'WaveWindup',35,5,.5),(SK,'RushWindup',25,-2.6,-.1),(BA,'HammerWindup',36,1.6,-1.2)])]:
        fg=Image.open(base.parent/'横版场景/预览/Unity'/(stage+'.png')).convert('RGB').resize((1280,720),Image.Resampling.LANCZOS)
        sh=Image.open(project/'Assets/Backbeat/Resources/Backbeat/VFX/Art/Shadow.png').convert('RGBA')
        for k,key,t,x,y in picks:
            a=round(640+x*72);b=round(360-(-1.8+.56*y)*72)
            shadow=sh.resize((130 if k in (BA,DJ) else 99,24))
            fg.paste(shadow,(a-shadow.width//2,b-shadow.height//2),shadow)
            put(fg,k,key,t,a,b,72,x>0 and stage=='Platform')
        fg.save(dst/f'镜头对照-{stage}.png')
if __name__=='__main__':
    contrast()
    movie()
