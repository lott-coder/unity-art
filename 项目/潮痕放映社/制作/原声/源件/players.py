"""The small orchestra, its space and an editable MIDI reduction."""
from deck import *
import deck as d
from functools import lru_cache
import mido
# Instrument: GM patch, mix gain, room send, sustain fade
CHAIRS={
 'felt':(0,.65,.35,.42),'tines':(4,.52,.27,.23),'harbour':(11,.5,.42,.36),
 'nylon':(24,.59,.2,.18),'pluck':(45,.52,.23,.094),'bass':(33,.83,.08,.052),
 'bow':(48,.29,.43,.24),'cello':(42,.45,.32,.16),'horn':(60,.36,.26,.12),
 'reed':(71,.37,.32,.12),'air':(73,.41,.41,.13),
 'kick':(36,1.09,.04,0),'snare':(38,.77,.22,0),'stick':(37,.48,.21,0),
 'hat':(42,.24,.08,0),'open':(46,.25,.18,0),'brush':(70,.25,.13,0),
 'tom':(43,1,.34,0),'ride':(51,.28,.32,0),'crash':(49,.35,.38,0),
 'swell':(55,.27,.55,0),'surge':(44,.61,.26,.113)}
drums=list(CHAIRS)[11:-1]
def U(a,b):return d.rand.uniform(a,b)
def osc(t,f):return si(TAU*f*t)
def hit(inst,t,note,v):
    if inst=='kick':
        a=ph(52+102*exp(t,.028)+157*exp(t,.006))
        return (1.19*si(a)+.36*si(a*2)*exp(t,.07)+.16*noise(t,540,3760)*exp(t,.012))*pulse(t,.00072,.096)
    if inst in ('snare','stick','tom'):
        f=182 if inst=='snare' else hz(note+21) if inst=='tom' else 438
        dec={'snare':.075,'tom':.124,'stick':.024}[inst]
        a=ph(f*(1+.18*exp(t,.021)+.51*exp(t,.003)))
        r=(si(a)+.4*si(1.62*a)+.22*si(2.15*a))*pulse(t,.0005,dec)
        if inst=='stick':return r+.49*noise(t,1150,7900)*pulse(t,.0004,.008)
        top=noise(t,1100,9300)*pulse(t,.001,.063)+.41*noise(t,359,2670)*pulse(t,.002,.086)
        return r+top*(.23 if inst=='tom' else .93)
    if inst=='brush':return noise(t,4600,12600)*pulse(t,.015,.024)*1.12
    assert inst in ['ride','crash','swell','hat','open']
    dec={'ride':.271,'crash':.46,'swell':.27,'hat':.019,'open':.082}[inst]
    metal=sum(osc(t,f) for f in [3723,4137,5644,5841,5903,7397,8142,11361])
    bed=.72*noise(t,6600,15100)+.29*noise(t,2850,8100)
    if inst in ['ride','crash','swell']: bed+=noise(t,770,6800)*.31
    if inst=='swell':return (bed+.025*metal)*np.linspace(0,1,len(t))**1.86
    if inst=='ride':bed+=.38*osc(t,3876)*exp(t,.138)
    return (bed+.079*metal)*pulse(t,.00054,dec)
def keys(inst,f,t,v):
    # Inharmonic partials, two unevenly tuned strings, felt/pick excitation.
    B=.000088+f*.00000022
    v=v/96
    turn=TAU*f*t
    if inst=='surge':
        # Creaking bass bowed in contrary motion, opening up at each accent.
        a=turn+.18*si(t*32)+.92*(1-exp(t,.023))
        grain=noise(t,99,816)
        blade=sig.sawtooth(a*2,.87)+.75*sig.sawtooth(a*1.991,.84)+.42*sig.sawtooth(a*3.005,.86)
        wood=np.tanh(1.46*blade+.61*si(a)+.38*grain*exp(t,.068))
        return (filt(wood,1120)*(.75+.5*exp(t,.088))+.62*si(a))*pulse(t,.0042,.46)
    if inst=='tines':
        bell=1.15*exp(t,.25)*si(3.006*turn+.5)+.28*exp(t,.65)*si(1.002*turn)
        z=si(turn+v*.78*bell)+.23*si(2*turn+.23*bell)+.23*si(turn*1.003)
        z+=.065*noise(t,470,2450)*exp(t,.029)
        return z*(.79+.21*si(28*t+.6))*pulse(t,.0024,1.34)
    if inst=='harbour':
        z=si(turn)+.19*si(3.998*turn)*exp(t,.28)+.115*si(2.013*turn)*exp(t,.42)
        return z*(1+.125*si(33*t))*pulse(t,.0028,.68)
    if inst=='bass':
        a=turn+.38*(1-exp(t,.034))
        z=si(a)+.56*si(2*a+.16)+.31*si(3*a)*exp(t,.19)+.19*si(4*a+.5)*exp(t,.095)
        z+=.29*si(5*a)*exp(t,.031)+.11*noise(t,340,3470)*exp(t,.016)
        return np.tanh(z*1.13)*pulse(t,.0018,.729)*1.37
    if inst=='pluck':
        a=turn+.21*(1-exp(t,.018))
        z=si(a)+.5*si(2.02*a)*exp(t,.11)+.41*si(3.01*a)*exp(t,.05)+.16*noise(t,160,2200)*exp(t,.024)
        return z*pulse(t,.002,.147)
    z=np.zeros_like(t)
    if inst=='felt':
        vel=[.92,.61,.28,.21,.11,.092,.058,.037,.019,.015]
        for i,a in enumerate(vel,1):
            k=turn*i*(1+B*i*i)**.5
            if i*f>12000:break
            beat=.00086*i**.13
            z+=a*(.68*si(k)+.32*si(k*(1+beat)+.21))*(.81+.19*v)**i*exp(t,1.48/((f/295)**.45*i**.76))
        z+=noise(t,290,2140)*.122*exp(t,.021)+.063*osc(t,128)*exp(t,.042)
        return z*(1-exp(t,.0032))*.95
    for i in range(1,min(17,int(13000/f))):
        z+=1.51*np.sin(i*.68)*si(turn*i*(1+.000023*i*i)+.24)*exp(t,.8/i**.78)/i**.91
    return (z+.17*noise(t,230,4920)*exp(t,.016))*pulse(t,.0018,1.36)
def sustain(inst,f,t,v,alt):
    vib=si(TAU*(4.7+alt*.23)*t)*np.minimum(t*3,1)
    a=TAU*f*t+.00034*f*vib+.17*si(5.15*t+alt)
    if inst in ['air','reed']:
        a-=.49*(1-exp(t,.017))
        if inst=='air':z=si(a)+.31*si(2*a+.1)+.14*si(3*a)+.072*noise(t,940,4610)
        else:z=si(a)+.29*si(3*a)+.24*si(2*a+.4)+.11*si(5*a)+.04*noise(t,680,3200)
        return z*(1+.046*vib)*(1-exp(t,.026))*(.88+.12*exp(t,.22))
    if inst=='horn':
        z=si(a)+.67*si(2*a)+.4*si(3*a)+.21*si(4*a)+.095*si(6*a)
        return (.87+.13*si(a*.005))*z*(1-exp(t,.033))
    # Several bowed players, with unrelated phases, bow positions and vibrato.
    z=0.
    for i,det in enumerate([-.005,.002,.0075,-.0023]):
        q=a*(1+det)+U(-3,3)+.165*si(31*t+1.55*i)
        raw=sig.sawtooth(q,.73+.048*i)
        z+=raw
    z=filt(z,min(2760,620+4*f))
    return (.51*z+.48*si(a)+.063*noise(t,590,2700))*(1-exp(t,.122 if inst=='bow' else .036))
@lru_cache(maxsize=400)
def sample(inst,note,dur,vel,alt):
    d.seed(f'{inst}/{note}/{dur}/{vel}/{alt}')
    rel=CHAIRS[inst][3]; t=sec(dur+rel)
    f=hz(note)*[1,1.00047,.99948][alt]
    if inst in drums:return taper(hit(inst,t,note,vel),.0001,.018).astype('f')
    if inst in ('air','reed','bow','cello','horn'):x=sustain(inst,f,t,vel,alt)
    else:x=keys(inst,f,t,vel)
    return taper(x,.00055,rel).astype('f')
class Studio:
    def __init__(self,key,bpm,bars,loop=True):
        self.key,self.bpm,self.bars,self.loop=key,bpm,bars,loop
        self.beat=60/bpm;self.dur=bars*4*self.beat
        self.seq=[];self.rng=np.random.default_rng(zlib.crc32(key.encode()))
    def note(self,part,beat,midi,dur,vel,pan=0,human=.007):
        beat=max(0,beat+self.rng.uniform(-human,human)/self.beat)
        vel=round(np.clip(vel*self.rng.uniform(.955,1.045),1,127))
        self.seq.append((part,beat,midi,dur,vel,pan,int(self.rng.integers(0,3))))
    def kit(self,k,beat,v=76,p=0,drum=None):
        duration={'kick':.44,'snare':.4,'stick':.14,'tom':.656,'brush':.174,'ride':1.2,'crash':2.1,'hat':.112,'open':.353,'swell':1.25}[k]
        self.note(k,beat,drum or CHAIRS[k][0],duration/self.beat,v,p,.0028 if k!='kick' else 0)
    def midi(self):
        M=mido.MidiFile(type=1,ticks_per_beat=960)
        head=M.add_track('Tide / '+self.key)
        head.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(self.bpm)))
        head.append(mido.MetaMessage('time_signature',numerator=4,denominator=4))
        for i in range(0,self.bars,8):
            head.append(mido.MetaMessage('marker',text='Bar '+str(i+1),time=8*3840 if i else 0))
        head.append(mido.MetaMessage('end_of_track',time=3840*(self.bars-i)))
        for part in list(CHAIRS)[:11]+['surge','kit']:
            rows=[a for a in self.seq if ('kit' if a[0] in drums else a[0])==part]
            if not rows:continue
            tr=M.add_track(part);chn=9 if part=='kit' else list(CHAIRS).index(part)
            if part!='kit':
                if part=='surge':chn=12
                elif chn>=9:chn+=1
                tr.append(mido.Message('program_change',channel=chn,program=CHAIRS[part][0]))
            ev=[]
            for _,b,m,dur,v,*unused in rows:
                k=round(960*b)
                ev.extend([(k,m,v),(min(3840*self.bars,round(960*(b+dur))),m,0)])
            now=0
            for tick,m,v in sorted(ev):
                tr.append(mido.Message('note_on' if v else 'note_off',channel=chn,note=m,velocity=v,time=tick-now))
                now=tick
        path=ROOT/'MIDI';path.mkdir(exist_ok=True)
        M.save(str(path/(self.key+'.mid')))
    def bounce(self,space=1.96,target=-21,wind=False):
        self.midi()
        print(self.key,len(self.seq),'events',flush=True)
        dry=blank(self.dur);sends=blank(self.dur)
        for k,b,m,dur,v,pan,alt in self.seq:
            # Cache repeated notes; there are four timbral velocity layers.
            length=round(dur*self.beat,3)
            x=sample(k,m,length,round(v/32)*32,alt if k not in drums else 0)
            _,volume,send,_=CHAIRS[k]
            g=volume*(v/98)**1.39
            x=stereo(x,pan).astype('f')
            mix(dry,b*self.beat,x,g,wrap=self.loop)
            mix(sends,b*self.beat,x,g*send,wrap=self.loop)
        wet=room(sends,space,.84,self.loop,4970,.022)-sends
        dry+=wet
        if wind:
            sea=d.read(OUT/'Ambience/SeaWind.wav')
            at=np.arange(len(dry))
            e=np.interp(at/S,[0,3,self.dur-7,self.dur-2.5,self.dur],[0,.45,1,.96,0])
            dry+=sea[at%len(sea)]*e[:,None]*(rms(dry)/rms(sea))*.53
        if not self.loop:dry=taper(dry,.0002,1.24)
        export('Music/'+self.key,dry,target,-2.6,self.loop,1.54)
        sample.cache_clear()
