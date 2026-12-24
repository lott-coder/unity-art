"""Offline 60Hz plate test. Frames, proof directory, role Cels, RailImpact, temp directory."""
from Study import *
import subprocess,soundfile as sf,imageio_ffmpeg as ff,re
from PIL import ImageFont
tmp=Path(sys.argv[5])
director={}
for line in (csvpath.parent/'Timeline.txt').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():continue
    who,m,n,*row=line.split()
    director[who,m]=[(int(pair.split(':')[0]),who+pair.split(':')[1]) for pair in row]
def get(who,m,u):
    return [k for t,k in director[who,m] if t<=max(u,0)][-1]
def keyframe(ts,u):
    return -1 if u<0 or u>=ts[-1] else max(j for j,x in enumerate(ts) if x<=u)
@lru_cache(None)
def cel(k):
    m=Image.open(role/('RailCel'+k+'.png')).convert('RGBA')
    return m.resize(tuple(round(x/2.4) for x in m.size),Image.Resampling.LANCZOS)
def character(b,k,x,y,left):
    m=cel(k)
    u,v=(496,784) if k[0]=='X' else (436,666)
    if left:m=ImageOps.mirror(m)
    b.paste(m,(round(x-(m.width-u/2.4 if left else u/2.4)),round(y-v/2.4)),m)
def vector(i,k):
    if k in vectors:return vectors[k][:4]
    return {'JI1':(71,158,14,2),'JI2':(106,161,16,-4),'JC1':(-82,185,21,-12),'JJ0':(5,211,13,-7)}.get(k,deltas[i%3])
@lru_cache(None)
def place(i,k,f,left,dampen):
    x,y,vx,vy=vector(i,k)
    fac=math.hypot(vx,vy)/(200 if i>=3 else 36)
    theta=math.atan2(-vy,vx)
    l,t,w,h=bounds[keys[i]]
    stamps=[]
    for layer in ['Wake','Edge']:
        img=Image.open(a/f'Ink{keys[i]}{layer}_{f}.png').convert('RGBA')
        mot=transform(img,(-1.5*l,-1.5*t),(320,320),fac/1.5,theta,(640,640))
        if left:mot=ImageOps.mirror(mot)
        if dampen:mot.putalpha(mot.getchannel("A").point(lambda n:round(n*(.29 if layer=="Wake" else .66))))
        stamps.append(mot)
    return Image.alpha_composite(*stamps)
@lru_cache(None)
def contact(k,f,left):
    im=Image.open(imp/'Frames'/f'Rail{k}_{f}.png').convert('RGBA')
    n=round(im.width*.76)
    im=im.resize((n,n),Image.Resampling.LANCZOS)
    return ImageOps.mirror(im) if left else im
def put(b,img,x,y):
    b.paste(img,(round(x-img.width/2),round(y-img.height/2)),img)
def voice(k):return sf.read(imp/'Audio'/('Rail'+k+'.wav'))[0]
# Assemble separate fixed-range tests. No combat logic, camera effects or changes to runtime.
cuts=[(0,'MISS',36),(1,'MISS',49),(2,'MISS',39),(3,'MISS',43),(4,'MISS',59),(5,'MISS',39),(0,'CHAIN',70),(4,'GUARD',51),(3,'CHAIN',80),(2,'HIT',43),(5,'HIT',43),(1,'GUARD',47)]
total=sum(d for _,_,d in cuts)
mix=voice('Platform')[:total*800]*.55
def cue(t,k,g=1):
    j=t*800;y=voice(k)[:len(mix)-j]
    mix[j:j+len(y)]+=g*y[:,None]
def font(n):return ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',n)
fo=font(19)
out=tmp/'view.mp4'
proc=subprocess.Popen([ff.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','60','-i','-','-an','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out)],stdin=subprocess.PIPE)
time=0
samples=[]
for shot,(ini,action,length) in enumerate(cuts):
    flip=ini>=3;who='X' if flip else 'J';other='J' if flip else 'X'
    mirror=-1 if flip else 1
    block=action=='GUARD'
    whiff=action=='MISS'
    chain=action=='CHAIN'
    air=ini%3==2
    start=5
    follow=start+[5,12,6,7,17,6][ini]+7 if chain else 1000
    for tick in range(length):
        nxt=tick>=follow
        i=ini+int(nxt);attack=keys[i];move=['Light','Heavy','Air'][i%3]
        launch=tick-(follow if nxt else start)
        pre=[5,12,6,7,17,6][i]
        age=launch-pre
        paused=0 if whiff else 3 if block else [6,10,7][i%3]
        anim=launch-min(paused,max(0,age))
        if age==-3:cue(time,'Swing'+attack,.55)
        if not whiff and age==0:cue(time,'Hit'+('Guard' if block else attack))
        hit=not whiff and age>=0
        active=get(who,move,anim) if anim>=0 else get(who,'Idle',0)
        target=get(other,'Guard' if block else 'Hit',max(0,age-paused)) if (hit or (block and age>-6)) else get(other,'Idle',tick)
        if chain and nxt and age<0:target=get(other,'Hit',min(5,launch))
        tip=vector(i,cels[i])
        distance=565 if whiff else tip[0]+tip[2]+34
        if chain:distance=([160,225,0,187,293,0][ini]+(min(max(launch/9,0),1)*(77 if flip else 38) if nxt else 0))
        push=0 if not hit or block or chain and not nxt else 66*(1-.86**max(0,age-paused))
        ax=800-mirror*(265 if whiff else 121)
        ay=686-(105 if air else 0)
        tx=ax+mirror*(distance+push)
        b=bg.copy()
        character(b,target,tx,686,not flip)
        character(b,active,ax,ay,flip)
        f=keyframe(exposure(attack),age+3)
        if f>=0 and age< [4,5,16,4,6,16][i]+paused:
            px,py,dx,dy=vector(i,active)
            stamp=place(i,active,f,flip,hit)
            put(b,stamp,ax+mirror*px,ay-py)
        if hit:
            f=keyframe([0,1,2,3,4,5,6] if block or i%3==0 else [0,1,3,5,7,9,11] if i%3==1 else [0,1,2,4,5,7,8],age)
            if f>=0:
                x,y,dx,dy=tip
                u=min(1,max(.15,(distance-34-x)/dx))
                put(b,contact('Guard' if block else attack,f,flip),ax+mirror*(x+u*dx),ay-y-u*dy)
        d=ImageDraw.Draw(b)
        d.polygon([(0,0),(453,0),(426,49),(0,49)],fill='#101526')
        d.text((24,13),f"{shot+1:02}    /    {'XI' if flip else 'JIN'}     {move.upper()}     +     {action}",font=fo,fill='#84f6ff' if flip else '#ffcc79')
        if age==0 and (shot in [6,7,8,9,10,11]) and (not chain or nxt):
            samples.append(b.crop((430,238,1170,728)))
        proc.stdin.write(b.tobytes())
        time+=1
proc.stdin.close()
assert proc.wait()==0 and time==total
proof=Image.new('RGB',(1480,1470))
for i,s in enumerate(samples):proof.paste(s,(i%2*740,i//2*490))
proof.save(v/'接触优先.png')
mix[:1000]*=np.linspace(0,1,1000)[:,None];mix[-2200:]*=np.linspace(1,0,2200)[:,None]
assert np.max(abs(mix))<1
sf.write(tmp/'demo.wav',mix,48000)
subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-y','-i',str(out),'-i',str(tmp/'demo.wav'),'-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',str(v/'拳风与刀光.mp4')],check=True)
print(total,time)


