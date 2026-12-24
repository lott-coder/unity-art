"""60 fps inspection reel. Uses this project's role drawings without modifying them."""
from Stage import *
from functools import lru_cache
import numpy as np,soundfile as sf
def ticks(key):
    if key.endswith('Heavy'):return [0,1,3,5,7,9,11]
    if key.endswith('Air'):return [0,1,2,4,5,7,8]
    return [0,1,2,3,4,5,6]
@lru_cache(None)
def frame(i,name,u):
    states=motion(i)
    if name not in states:return pose(i,'Idle',0)
    at=max(k for k in states[name][1] if k<=u)
    return pose(i,name,at)
# Isolated event studies, fixed spacing per shot. No gameplay simulation.
shots=[(0,184,'Light','Hit',5,6,25),(0,211,'Heavy','Hit',12,10,46),(1,296,'Heavy','Guard',17,3,50),(0,354,'Heavy','Miss',12,0,42),(1,207,'Light','Hit',7,6,27),(1,306,'Heavy','Hit',17,10,53)]
num=sum(q[-1] for q in shots)
audio=lambda k:sf.read(a/'Audio'/('Rail'+k+'.wav'))[0]
sound=audio('Platform')[:num*800]*.55
def cue(i,k,g=1):
    j=i*800
    y=audio(k)[:len(sound)-j]
    sound[j:j+len(y)]+=y[:,None]*g
offset=0
proc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','60','-i','-','-an','-crf','16','-pix_fmt','yuv420p',str(tmp/'motion.mp4')],stdin=subprocess.PIPE)
for j,(i,reach,move,react,at,hold,duration) in enumerate(shots):
    direction=1-2*i
    key=('Jin','Xi')[i]+move
    cue(offset+at-3,'Swing'+key,.55)
    if react=='Guard':key='Guard'
    if react!='Miss':cue(offset+at,'Hit'+key)
    if j==len(shots)-1:cue(offset+at,'KO',.8)
    x=800-reach*direction//2
    target=x+reach*direction
    for tick in range(duration):
        b=bg.copy()
        age=tick-at
        u=min(tick,at)+max(0,age-hold)
        for who,pos in [(1-i,target),(i,x)]:
            img=frame(who,move if who==i else react if age>=0 else 'Idle',u if who==i else max(0,u-at))
            b.paste(img,(pos-(348 if who else 225),686-328),img)
        if react!='Miss' and 0<=age<ticks(key)[-1]:
            f=max(n for n,vv in enumerate(ticks(key)) if vv<=age)
            put(b,fx(key,direction,f),target-direction*47,686-134)
        proc.stdin.write(b.tobytes())
    offset+=duration
proc.stdin.close()
assert proc.wait()==0
sound[:450]*=np.linspace(0,1,450)[:,None]
sound[-1700:]*=np.linspace(1,0,1700)[:,None]
assert np.max(abs(sound))<1
sf.write(tmp/'motion.wav',sound,48000)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-i',str(tmp/'motion.mp4'),'-i',str(tmp/'motion.wav'),'-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',str(v/'接点原速.mp4')],check=True)

