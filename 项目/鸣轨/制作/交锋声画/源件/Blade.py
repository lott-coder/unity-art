"""python Blade.py <RailImpact> <review> <temporary directory>"""
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw,ImageFilter
import numpy as np, soundfile as sf
import imageio_ffmpeg,sys,subprocess
a,v,tmp=map(Path,sys.argv[1:])
bg=Image.open(Path(__file__).resolve().parents[2]/'终点站与界面'/'源件'/'Seventh.png').convert('RGB').resize((1280,720),Image.Resampling.LANCZOS)
bg=Image.blend(bg,Image.new('RGB',bg.size,'#0b102a'),.65)
def audio(k):return sf.read(a/'Audio'/('Rail'+k+'.wav'))[0]
def marks(k):
    return [0,1,3,5,7,9,11] if k=='XiHeavy' else [0,1,2,4,5,7,8] if k=='XiAir' else [0,1,2,3,4,5,6]
shots=[('XiLight','I    /    QUICK CUT'),('XiHeavy','II    /    CROSS CUT'),('XiAir','III    /    DOWN CUT'),('Guard','IV    /    GUARD'),('Miss','V    /    WHIFF')]
sr=48000
sound=audio('Platform')[:len(shots)*sr]*.55
def cue(i,k,g=1):
    y=audio(k)
    sound[i:i+len(y)]+=y[:,None]*g
ff=imageio_ffmpeg.get_ffmpeg_exe()
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',n)
def scene(k,label):
    im=bg.copy()
    d=ImageDraw.Draw(im)
    d.polygon([(0,0),(325,0),(292,56),(0,56)],fill='#0a0c1b')
    d.text((28,15),'XI   /   TACHI      +      60 FPS',font=font(18),fill='#82edff')
    d.line((72,640,1208,640),fill='#96b0bd',width=1)
    d.text((72,655),label,font=font(27),fill='#fffbdc')
    d.text((1207,660),'RAIL   /   IMPACT     02',font=font(20),fill='#71f7ff',anchor='ra')
    return im
def plate(k,f,sc):
    im=Image.open(a/'Frames'/('Rail'+k+'_'+str(f)+'.png')).convert('RGBA')
    n=round(im.width*sc/2)*2
    return im.resize((n,n),Image.Resampling.LANCZOS)
def paste(b,im,x,y):b.paste(im,(x-im.width//2,y-im.height//2),im)
proc=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-crf','15','-pix_fmt','yuv420p',str(tmp/'solo.mp4')],stdin=subprocess.PIPE)
board=Image.new('RGB',(1280,480),'#121326')
for j,(k,label) in enumerate(shots):
    b=scene(k,label)
    if k!='Miss':
        draw=ImageDraw.Draw(board)
        paste(board,plate(k,1,.82),160+320*j,221)
        draw.text((160+j*320,413),label,font=font(17),fill='#71f7ff',anchor='ma')
    for start in [10,36]:
        cue(j*sr+(start-3)*800,'Swing'+('JinHeavy' if k=='Guard' else 'XiHeavy' if k=='Miss' else k),.55)
        if k!='Miss':cue(j*sr+start*800,'Hit'+k)
    for i in range(60):
        im=b.copy()
        for start in [10,36]:
            age=i-start
            if k!='Miss' and 0<=age<marks(k)[-1]:
                fx=plate(k,max(z for z,h in enumerate(marks(k)) if h<=age),1.5)
                if start==36:fx=fx.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                paste(im,fx,640,349)
        proc.stdin.write(im.tobytes())
proc.stdin.close()
assert proc.wait()==0
board.save(v/'刀刃接点.png')
sound[:1200]*=np.linspace(0,1,1200)[:,None]
sound[-2400:]*=np.linspace(1,0,2400)[:,None]
sf.write(tmp/'solo.wav',sound,sr)
subprocess.run([ff,'-y','-v','error','-i',str(tmp/'solo.mp4'),'-i',str(tmp/'solo.wav'),'-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',str(v/'汐刀刃.mp4')],check=True)

