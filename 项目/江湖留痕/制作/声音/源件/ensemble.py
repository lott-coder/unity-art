"""渡口小乐班。每个声部独立演奏，谱面可输出 MIDI。"""
from river import *
import mido
def pluck(k,d,kind,bend=0):
    # Two sympathetic courses, a weak dispersive string and a short box impulse.
    f=hz(k)
    bright=kind=='pi'; low=kind=='ruan'
    body=kind=='qin'
    decay=min(d*.56+.11, (.214 if bright else .42 if low else .762))*(220/f)**.14
    t=tme(d+.058)
    phase=t*f+.0024*f*.024*(1-exp(-t/.024))
    if bend:phase+=f*np.cumsum((2**(bend*env(t,0,0,d*.24,0,d*.52,1,d*.65,.97,d,.24)/12)-1))/SR
    phase+=f*.000043*sin(2*pi*t*rand(4.2,5.4))*atk(t,.29)
    pt=rand(.083,.143) if bright else rand(.107,.176)
    dispersion=rand(.000026,.000075)
    z=np.zeros(len(t))
    for i in range(1,min(20 if bright else 16,int(10300/f))+1):
        freq=i*f
        w=sin(i*pi*pt)/sin(pi*pt)/i**(1.02 if bright else 1.25)
        w*=.71+.36*exp(-((freq-487)/198)**2)+.28*exp(-((freq-1050)/440)**2)
        psi=phase*(2*pi*i*sqrt(1+i*i*dispersion))
        tail=exp(-t*(1+.24*(i-1)+.004*i*i)/decay)
        z+=sin(psi)*tail*w
        if i<=4 and not low:z+=.21*w*sin(psi*1.0019+.27)*tail
    z*=atk(t,.0022)*end(t,.054)
    attack=air(t,860,5400)*.27+air(t,143,630)*.25
    z+=attack*exp(-t*142)*atk(t,.00084)
    z+=.14*ring(d+.058,choose([203,208,212]) if not low else 148,.037)
    return z*(.72 if bright else .94)
def breath(k,d,bend=0,bow=False):
    t=tme(d+.082); f=hz(k)
    attack=min(d*.31,.053 if bow else .042)
    e=atk(t,attack)*end(t,min(.134,d*.35))*(.92+.073*wander(t,9))*(1-.14*t/d)
    b=bend if bend else rand(-.29,.03)
    v=sin(t*2*pi*rand(4.52,5.63)+rand(0,3))*atk(t,.3)
    pitch=(b*exp(-t/.046)+.033*wander(t,12)+(.165 if bow else .097)*v-.115*(1-end(t,.076)))
    ph=np.cumsum(f*2**(pitch/12))*(2*pi/SR)
    if bow:
        y=t*0
        for j in range(1,min(21,int(8500/f))):
            freq=f*j
            w=(.8+1.06*exp(-((freq-750)/219)**2)+.73*exp(-((freq-1880)/510)**2))/j**1.14
            y+=sin(j*ph+rand(0,5))*w
        y=y*.75+.068*air(t,825,4810)+.056*air(t,246,995)
    else:
        wind=air(t,max(f*.87,340),3900)
        y=sin(ph)+.185*sin(ph*2+.7)+.113*sin(ph*3+.32)+.048*sin(4*ph)+.033*sin(5*ph)
        y+=.085*wind*(.57+.44*sin(ph))+.064*air(t,2380,8200)*exp(-t*12)
        y*=1+.083*v
        y+=.31*wind*exp(-t*39)
    return e*y
def cloud(k,d):
    f=hz(k); t=tme(d+.29); y=t*0
    for j in range(5):
        ph=2*pi/SR*np.cumsum(f*(1+rand(-.006,.006)+.003*wander(t,2.3)))
        y+=(sin(ph)+.26*sin(2*ph+.71)+.142*sin(3*ph)+.096*sin(4*ph+.52))*(1+.18*wander(t,4))
    return y*.329*atk(t,min(.47,d*.38))*end(t,.52)
def drum(f,d):
    t=tme(d)
    z=glide(t,f*1.68,f,.028)*exp(-t*5.4/d)
    z+=.48*glide(t,f*2.05,f*1.52,.032)*exp(-t*10/d)
    z+=.33*ring(d,f*2.17,d*.098)+air(t,170,1410)*exp(-t*44)*.34
    return (z+air(t,1190,5400)*exp(-t*129)*.23)*atk(t,.00091)*end(t,.036)
def gong(k,d):
    f=hz(k);t=tme(d); z=0
    for ratio,gain in [(1,.46),(1.014,.35),(1.47,.25),(2.19,.39),(3.09,.17),(3.55,.14),(4.27,.12),(6.22,.074),(7.95,.047)]:
        z+=glide(t,ratio*f*1.074,ratio*f,.134)*gain*exp(-t/d*(4+ratio*.27))
    return (z+.09*air(t,1900,8600)*exp(-t*14))*atk(t,.0034)*end(t,.136)
def jade(k,d):
    f=hz(k);return ring(d,f,d*.227,(1,1.006,2.002,2.68,3.945,5.347),(1,.24,.44,.29,.123,.078),.0019)
instruments=['qin','pi','ruan','xiao','hu','cloud','jade','drum','gong','ban']
patch=[107,105,24,77,110,48,10,116,14,115]
class Band:
    def __init__(self,key,bpm,beats,loop=False):
        seed(key);self.key=key; self.beat=60/bpm;self.bpm=bpm;self.loop=loop
        self.buf=stereo(self.beat*beats);self.notes=[];self.beats=beats
    def note(self,ins,at,k,d=1,g=.4,p=0,bend=0,human=.009):
        sec=at*self.beat+rand(-human,human); dur=d*self.beat
        if not self.loop:sec=max(0,sec)
        if ins in ['qin','pi','ruan']:x=pluck(k,dur,ins,bend)
        elif ins=='xiao' or ins=='hu': x=breath(k,dur,bend,ins=='hu')
        elif ins=='cloud':x=cloud(k,dur)
        elif ins=='jade':x=jade(k,dur)
        elif ins=='gong':x=gong(k,dur)
        elif ins=='drum':x=drum(hz(k),dur)
        elif ins=='ban':x=wood(hz(k),dur)
        g*=rand(.883,1.056)
        add(self.buf,sec,x,g,p,self.loop)
        self.notes.append((ins,sec/self.beat,k,d,g,p))
    def midi(self):
        folder=ROOT/'分谱';folder.mkdir(exist_ok=True)
        mid=mido.MidiFile(ticks_per_beat=960)
        meta=mido.MidiTrack();mid.tracks.append(meta)
        meta.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(self.bpm)))
        meta.append(mido.MetaMessage('time_signature',numerator=4,denominator=4))
        total=round(960*self.beats)
        meta.append(mido.MetaMessage('end_of_track',time=total))
        for i,ins in enumerate(instruments):
            notes=[q for q in self.notes if q[0]==ins]
            if not notes:continue
            tr=mido.MidiTrack();mid.tracks.append(tr);tr.name=ins
            ch=i if i<9 else i+1
            tr.append(mido.Message('program_change',channel=ch,program=patch[i]))
            ev=[]
            for _,at,k,d,g,p in notes:
                a=max(0,round(960*at));b=min(total,a+round(d*960))
                ev.extend([(a,1,k,round(min(122,43+g*84))),(b,0,k,0)])
            last=0
            for t,on,k,v in sorted(ev):
                tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,time=t-last,note=k,velocity=v))
                last=t
            tr.append(mido.MetaMessage('end_of_track',time=total-last))
        mid.save(folder/(self.key+'.mid'))
    def finish(self,level=-21,peak=-6,tail=1.89,wet=.27,hi=10900,notch=False):
        self.midi()
        x=space(self.buf,tail,wet,.033,self.loop)
        if notch:
            # Broad dip only in the music at the warning's two strongest partials.
            h=sg.butter(2,[1050,1900],btype='bandpass',fs=SR,output='sos')
            pre=n(.62); band=sg.sosfiltfilt(h,np.r_[x[-pre:],x,x[:pre]],axis=0)
            x-=.47*band[pre:-pre]
        return save(self.key,x,level,peak,self.loop,hi=hi,drive=1.44)

