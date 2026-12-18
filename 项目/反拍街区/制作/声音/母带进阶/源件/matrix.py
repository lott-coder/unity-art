"""Original sessions for TideHall and StormDeck. The only imports are our own source instruments."""
from pathlib import Path
import os,sys,json,csv,re,gc,shutil
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'逐日海岸/源件'))
from stunt import *
from refday import stats
from desk import encode
from listen import tp,signalmargin
import mido
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/'母版';S=ROOT/'总谱';D=ROOT/'试听';F=ROOT/'源件'
score.WAV=W;score.SCORE=S
groups={'Lyra':('潮鸣水剧场','TideHall',112,'ABACBDCA'),'Volt':('引雷云台','StormDeck',150,'ABCADCBAE')}
beds=[g+l for g in groups for l in layers]
for g,(_,_,bpm,section) in groups.items():
    for l,v in zip(layers,(-18.73,-23.36,-23.87)):arr[g+l]=bpm,len(section)*8,v
score.gm.update(Harp=46,Baleen=53,Breaker=29,Dynamo=39,ArcWing=62)
def harp(d,f,finger=.42):
    t=ts(d)
    p=phase(f*(1+.0047*np.exp(-t/.011)+.00134*np.sin(32*t)))
    x=sum(np.sin(p*i*(1+i*i*.000036)+.08*i)*np.sin(i*pi*finger)*np.exp(-t*(1.8+i**1.32*.7))/(i**.86) for i in range(1,12))
    x+=.28*np.sin(1.004*p)*np.exp(-t*2.89)+.082*rasp(d,1812,6729,.008)
    return flt(np.tanh(x*1.66),82,6820)*env(t,.00068,.046)
def hum(d,f,tilt=1):
    t=ts(d);v=np.minimum(1,t/.13)
    p=phase(f*(1-tilt*.091*np.exp(-t/.07)+.013*np.sin(t*22)*v))
    x=np.sin(p+.76*np.sin(p)*v)+.463*np.sin(1.006*p)+.311*np.sin(2.99*p)*v+.099*noise(t,294,1842)
    return flt(x,115,1374)*env(t,.023,.098)
def circuit(d,f,pulse=.27):
    t=ts(d)
    p=phase(f*(1+.028*np.exp(-t/.016)+.0037*np.sin(33*t)))
    w=.66*sig.sawtooth(p,.137)+.51*sig.sawtooth(p*1.011,.29)+.21*np.sin(3*p)
    return flt(np.tanh(w*2.31),100,1865)*dec(t,.194,.0019,.046)*(.6+.4*np.cos(t*(pi*2/pulse)))
def live(k,m,d,g=1,end=None):
    if k not in ('Harp','Baleen','Breaker','Dynamo','ArcWing'):return voice(k,m,d,g,end)
    f=freq(m);t=ts(d)
    if k=='Harp':return harp(d,f,.247 if m%2 else .396)
    if k=='Baleen':return hum(d,f)
    if k=='ArcWing':return circuit(d,f)
    p=phase(f*(1+.067*np.exp(-t/.009)))
    if k=='Breaker':
        a=np.sin(p+.8*np.sin(p*2.012)*np.exp(-t/.047))+.41*sig.sawtooth(.993*p,.19)
        return flt(np.tanh(a*2.93),124,2611)*dec(t,.148,.00075,.031)
    y=.68*np.sin(p)+.21*sig.sawtooth(1.993*p,.17)+.31*np.sin(2.018*p+.95*np.sin(p))
    return (flt(np.tanh(y*2.41),29,849)*.82+.43*np.sin(p))*env(t,.0026,.028)
score.patch=live
sea=['38m 34M 41M 36s 38m 31m 346 33d','34M 36s 33m 38m 31m 34M 36s 36d','38p 38m 39M 36s 38p 38m 34M 33d','31m 36s 41M 34M 31m 33m 34M 33d']
cloud=['30m 30p 37m 32M 30m 30p 33M 37d','38M 40s 37m 30m 38M 33M 32s 37d','30m 31M 30m 37d 30m 31M 33M 37d','35m 33M 30p 30m 35m 33M 32s 37d','30m 37m 33M 32M 30p 30m 31M 37d']
# slots are sixteenth notes. Individual pitch, duration and attack are composed independently.
chant=[
[(0,69,5),(5,72,2),(7,74,4),(13,65,2)],[(0,69,3),(3,65,4),(9,62,6)],
[(2,60,3),(5,65,2),(7,69,2),(10,72,4)],[(1,67,5),(8,64,3),(12,60,3)],
[(0,69,3),(3,74,4),(9,77,2),(12,76,3)],[(0,74,5),(6,70,4),(12,67,2)],
[(2,65,3),(6,67,2),(8,69,3),(13,65,2)],[(0,64,4),(6,61,3),(9,57,3),(14,61,1.5)]]
def liquid(d,l):
    d.swing=.128
    for b in range(d.bars):
        i,j=divmod(b,8);ch=groups['Lyra'][3][i];v=ord(ch)-65
        m,notes,tone=harmony(sea[v].split()[j])
        bridge=i==5 and j<4;tail=j==7 and i%2;flip=(i+j)%2
        def step(s):return [u for u in positions(s) if not tail or u<11]
        if l==0:
            for u in step('08' if bridge else ('069d','037b','068e','03a')[(j+v)%4]):d.drum(b,u,'Kick',.94 if not u else .75)
            for u in ([8] if bridge else step('4c')):
                d.drum(b,u,'Snare',.77,-.06);d.drum(b,u+.091,'Clap',.24,.25)
            for u in step('048c' if bridge else '02468ace'):d.drum(b,u,'Open' if u==14 and flip else 'Hat',.146,-.31)
            pos=step(('069c','037a','038be','029e')[(j+2*v)%4])
            for r,u in enumerate(pos):
                a=(pos+[16])[r+1]-u
                d.note(b,u,'Fret' if i in (1,4) else 'Bass',m+(0 if r==0 else [0,12,7,0][(r+j)%4]),a*.79,.347,0,.06)
            d.chord(b,0,'StringsEP',notes,12.7 if bridge else 6.8,.109,-.155,.34)
            if j%2:d.chord(b,10,'Chop',notes[:3],1.84,.124,.19,.27)
            if ch=='A':
                for u,p,dur in chant[j]:d.note(b,u,'Harp',p,dur+.78,.26,.19,.326)
            elif bridge or j in (1,2,5):
                for u in step('08'):d.note(b,u,'Baleen',tone[(j+u//4)%5],6.72,.193,-.19,.45)
            else:
                for h,u in enumerate(step(('037a','259c','169c','059b')[(i+j)%4])):
                    d.note(b,u,'Harp',tone[(h+2*j+v)%5],3.62,.236,.24*(-1)**h,.351)
            if j==3 or tail:d.cut(b,11.65,2.611,-1.25,.12,.146)
            if j==0 and i:d.drum(b,0,'Crash',.131,.27)
            if b%8==0:d.add(d.time(b,0),dust(d.beat*4),.06,.26)
        elif l==1:
            for u in step('1369be' if not bridge else '26ae'):d.drum(b,u,'Shaker',.144,.37)
            for u in step('36ad' if flip else '27be'):d.drum(b,u,'Conga',.296,-.25)
            for h,u in enumerate(step('0369c' if flip else '258be')):
                p=tone[[0,2,4,2,1][h]]+(12 if i==4 and j%2 else 0)
                d.note(b,u+.093,'Harp',p,3.14,.179,.54*(-1)**h,.30)
            if j in (3,7):
                for h in range(8):
                    d.note(b,12+h*.43,'Harp',tone[h%5]+12*(h//5),2.44,.125,-.63+.179*h,.41)
        else:
            if j in (0,3,4,6):
                for u in step('09'):d.note(b,u,'Baleen',tone[(i+j+u)%5]-12,6.86,.213,-.21,.38)
            for r,u in enumerate(step('038b' if flip else '16ac')):
                d.note(b,u,'Horn' if j%4<2 else 'Pan',tone[(j+r*2)%5]-(12 if j%4<2 else 0),2.08,.172,.17,.234)
                d.drum(b,u,'Rim',.231,.23)
            if not j%4:d.drum(b,0,'Crash',.186,.32)
            if j%4==3:d.cut(b,11.975,2.83,1.71,-.17,.162)
            for u in step('4c'):d.drum(b,u,'Clap',.314,-.145)
def voltage(d,l):
    d.swing=.038
    for b in range(d.bars):
        i,j=divmod(b,8);ch=groups['Volt'][3][i];v=ord(ch)-65
        m,notes,tone=harmony(cloud[v].split()[j])
        bridge=ch=='D' and j<5;half=(ch in 'AC' and j<4) or bridge;tail=j==7 and i%2==0
        def step(s):return [u for u in positions(s) if not tail or u<10]
        if l==0:
            for u in step('0b' if bridge else ('037a','068d','026be','059c')[(v+j)%4]):
                d.drum(b,u,'SubKick',.973 if not u else .749)
            for u in ([8] if half else step('4c')):
                d.drum(b,u,'Snare',.831,-.04);d.drum(b,u+.087,'Clap',.263,.21)
            for u in step('048c' if half else '02468ace'):d.drum(b,u,'Open' if u==10 and j%2 else 'Hat',.14,-.31)
            pos=step('08' if bridge else ['036b','06ae','0379c','039d'][(v+j)%4])
            for r,u in enumerate(pos):
                low=m+(0 if r==0 else (12,0,0,7,12)[(r+i)%5])
                d.note(b,u,'Dynamo',low,((pos+[16])[r+1]-u)*.76,.334,.01,.044)
            if bridge or ch=='B':d.chord(b,0,'Pad',notes,14.89,.108,-.042,.39)
            if ch in 'AE' and j in (0,2,4,6):
                for r,(u,p) in enumerate([(0,66),(2,73),(5,69),(8,66),(11,73),(14,64)]):
                    d.note(b,u,'Breaker',p+(12 if i==8 and j==6 else 0),1.741,.207,.25*(-1)**r,.29)
            else:
                for r,u in enumerate(step('038b' if half else '036ad')):
                    d.note(b,u,'Relay' if bridge else 'ArcWing',tone[(r+j+v)%5]-12,2.73,.181,.21*(-1)**r,.23)
            if j in (3,7):
                for z in range(6):d.drum(b,12+z*.59,'Snare',.114+.051*z,.34-z*.12)
                d.cut(b,11.93,2.39,-1.34,.12,.135)
            if not j:d.drum(b,0,'Crash',.157,.29)
        elif l==1:
            for r,u in enumerate(step(['0368be','0269d','0358ac','037abe'][(j+v)%4])):
                d.note(b,u,'Skin',m+(12,17,24,12)[r%4],1.96,.315,.51*(-1)**r,.137)
                if r%2:d.drum(b,u,'Rim',.206,-.31)
            for u in step('13579bdf' if not bridge else '159d'):d.drum(b,u,'Shaker',.113,.325)
            for r,u in enumerate(step('25ac' if j%2 else '16ad')):
                d.note(b,u,'Breaker',tone[(r+v)%5]-(12 if j%2 else 0),1.49,.129,-.22,.202)
            if j%4==3:d.cut(b,13.12,2.61,1.64,.39,.188)
        else:
            for r,u in enumerate(step(['039c','168e','037b','28d'][(i+j)%4])):
                d.note(b,u,'ArcWing',tone[(r*2+j)%5]-12,2.85,.197,-.235,.2)
                d.note(b,u+.14,'Chime' if j%2 else 'Neon',tone[(r+j)%5],1.479,.138,.34,.25)
            if j%2:d.chord(b,6,'Eclipse',notes[:3],2.83,.085,.08,.21)
            for u in step('36be'):d.drum(b,u,'Snare',.239,.32)
            if j%4==0:d.drum(b,0,'Crash',.164,-.31)
            if j%4==3:d.cut(b,10.19,3.14,-1.44,-.31,.227)
def render():
    for k in sys.argv[1:] or beds:
        assert k in beds
        if (W/(k+'.wav')).exists() and not os.getenv('REMAKE'):continue
        seed(crc32(k.encode()));d=Desk(k);g=next(g for g in groups if k.startswith(g))
        print('mix',k,d.bars,d.bpm,flush=True)
        (liquid if g=='Lyra' else voltage)(d,layers.index(k[len(g):]));d.export();del d;gc.collect()
if __name__=='__main__':render()
