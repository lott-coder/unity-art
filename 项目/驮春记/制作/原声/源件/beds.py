"""Existing two-source bus gets a distant local bed. Preserve dry music for future remixes."""
from loom import *
import shutil
D=P/'纯乐'
layers={'Winter':[('Breath',.379)],'Stage1':[('FrozenStream',.388)],'Stage2':[('PassWind',.31),('TautLine',.36)],
 'Stage3':[('IcePlain',.402)],'Return':[('Breath',.21)],
 'Spring':[('Breath',.179)]}
def mix():
    for k,ls in layers.items():
        src=D/(k+'.wav')
        path=OUT/'JourneyAudio'/src.name
        x=sf.read(src,dtype='float32')[0]
        for key,level in ls:
            a=sf.read(OUT/'Ambience'/(key+'.wav'),dtype='float32')[0]
            y=np.tile(a,(len(x)//len(a)+1,1))[:len(x)]
            # splice one second of ambient tail around the musical downbeat
            n=R
            t=time(1)
            y[-n:]=y[-n:]*np.cos(t[:,None]*np.pi/2)+a[-n:]*np.sin(t[:,None]*np.pi/2)
            x+=y*level
        sf.write(path,x,R,'PCM_16')
        print(path.name)
if __name__=='__main__':mix()

