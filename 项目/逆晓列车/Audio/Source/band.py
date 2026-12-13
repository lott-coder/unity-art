"""Dawn Rail / 原创乐器与混音台. All oscillators and percussion built at bounce time."""
from functools import lru_cache
from studio import *
import mido
import sys

def table(weights):
    spec=np.zeros(2049,dtype=complex)
    for i,w in enumerate(weights):spec[i+1]=w*np.exp(1j*(.31*i**1.46-.5*np.pi))
    return unity(np.fft.irfft(spec))
def osc(w,p):return w[(p*4096).astype(np.int32)&4095]
reed=table([1,.74,.39,.41,.2,.24,.19,.17,.09,.072,.066,.032])
saw=table([1/k for k in range(1,20)])
bow=table([1,.57,.45,.41,.24,.125,.21,.14,.08,.11,.07,.04,.065,.04,.03,.05])
mute=table([1,.28,.35,.21,.08,.17,.09,.03,.07,.03,.019])
tri=table([1,.029,.157,.027,.061,.009,.023])
low=table([1,.74,.59,.45,.39,.3,.29,.16,.17,.13,.1,.1,.09,.07,.03,.02])
def tick(t,f):
    return sin(TAU*f*t+.41*sin(TAU*f*2*t))
def pick(t,lo=1200,hi=6660):
    return noise(t,lo,hi)*exp(-t/.011)
def keys(t,f):
    # Stretched unisons, hammer, body and sympathetic tines.
    p=TAU*f*t
    y=0
    for k,a,dec in [(1,1,1.61),(2,.47,1.26),(3,.24,.88),(4,.21,.5),(5,.17,.29),(6,.071,.24),(8,.075,.116),(10,.036,.076)]:
        q=p*k*(1+.000095*k*k)
        y+=a*exp(-t/dec*(.62+f*.001))*(sin(q+.31*k)+.42*sin(q*1.00136)+.23*sin(q*.9985))
    return y+.182*pick(t,600,4750)+.24*sin(p*.5)*exp(-t/.043)
def trumpet(t,f,seed):
    v=sin(TAU*t*5.31+seed*.13)
    p=f*(t-.00075*(1-exp(-t/.015))+.000112*v*(1-exp(-t/.27)))
    x=osc(reed,p)+.33*osc(tri,p*(1+.0023))+.31*osc(saw,p*.9984+.2)
    return tone(np.tanh(x*1.59),3600)*(.63+.43*exp(-t/.13))+.035*pick(t)
def guitar(t,f,s):
    # Low strings + fifth through two distinct overdriven pickup/cabinet paths.
    main=0
    for ratio,detune,offset,amp in [(1,.0018,0,1),(1.4983,-.0011,.006,.76),(2,.0022,.011,.41)]:
        a=np.maximum(0,t-offset)
        p=(a+.013*.026*(1-exp(-a/.026)))*f*ratio*(1+detune*s)
        main+=amp*(osc(mute,p)+.28*osc(saw,p*1.0011))*np.minimum(1,a/.0011)*exp(-a*.67)
    main+=.23*pick(t,650,4850)
    out=band(np.tanh(3.1*main),110,4100,3)
    out+=.72*band(out,1120+70*s,2370+60*s)
    return out
def soaring(t,f,s,voice):
    # A short scoop, irregular vibrato with delayed onset and pick attack.
    vib=sin(TAU*(5.31*t+.027*sin(14*t))+.33*s)
    p=f*(t-.00121*(1-exp(-t/.022))+.000193*vib*np.clip((t-.066)/.161,0,1))
    if voice=='Flute':
        air=noise(t,1500,6500)*(.054+.043*exp(-t/.046))
        return sin(TAU*p)+.26*osc(tri,2.001*p)+.18*osc(bow,.999*p)+air
    if voice=='Solo':
        y=.66*osc(bow,p)+.42*osc(saw,p*1.003)+.51*osc(reed,p*.9971+.19)
        y+=.37*osc(tri,p)+.27*osc(mute,p*.5)
        return tone(np.tanh(y*2.05+.1*pick(t,850,5620)),4420)*(.9+.16*exp(-t/.055))
    y=osc(bow,p)+.48*osc(saw,p*1.0022)+.46*osc(reed,p*.997+.36)
    return tone(y,3710)*(.87+.11*exp(-t/.113))+.069*pick(t)
def ensemble(t,f,s,voice):
    y=0
    for k,detune in enumerate([-.0042,-.0024,.0012,.0037,.0059]):
        p=f*(t*(1+detune+s*.00069)+.00012*sin(TAU*(4.05+k*.44)*t+k*.63+s))
        y+=osc(bow if k%2 else saw,p+.712*k+.255*s)
    y+=.54*osc(tri,f*t)
    if voice=='Glass': return tone(y,1190)*(.61+.14*sin(5*t+.2*s)+.23*sin(2.21*t))
    if voice=='Spicc': return tone(y,4180)*(.37+.81*exp(-t/.089))+.13*pick(t)
    return tone(y,3160)*(.79+.12*sin(5.71*t+.6*s))
def bass(t,f):
    p=f*(t+.00071*(1-exp(-t/.02)))
    core=osc(low,p)+.29*osc(mute,p)+.32*sin(TAU*p)
    return (.82*tone(np.tanh(1.71*core),730)+.22*osc(saw,p)*exp(-t/.16)+.135*pick(t,500,3140))*(.67+.46*exp(-t/.14))
def synth(t,f):
    return (sin(TAU*f*t+1.84*exp(-t/.068)*sin(2*TAU*f*t))+.24*osc(mute,f*1.004*t)+.11*pick(t))*exp(-t/.158)
def kit(drum,s=0):
    # A new kit is synthesized for each bounce. Surface modes are inharmonic.
    if drum==36:
        t=clock(.4)
        p=TAU*(52*t+2.71*(1-exp(-t/.018))+1.5*(1-exp(-t/.097)))
        y=np.tanh(1.43*sin(p)+.48*sin(2*p)+.068*sin(5*p))*exp(-t/.103)
        y+=.27*noise(t,1450,4920)*exp(-t/.006)+.22*sin(t*TAU*1140)*exp(-t/.002)
    elif drum==38:
        t=clock(.375)
        f=187+3*s
        p=TAU*(f*t+1.24*(1-exp(-t/.018)))
        y=(sin(p)+.39*sin(1.76*p)+.21*sin(2.14*p))*exp(-t/.069)
        y+=noise(t,1080,9130)*(.53*exp(-t/.022)+.37*exp(-t/.095))
        y+=.24*noise(t,239,1070)*exp(-t/.075)
        y=np.tanh(y*1.31)
    elif drum in (42,46,49,51):
        d,life={42:(.098,.021),46:(.338,.083),49:(1.85,.449),51:(.504,.153)}[drum]
        t=clock(d)
        y=noise(t,4880,14300,3)
        z=noise(t,3400 if drum==49 else 6750,15300)
        y=.64*y+.32*z
        for i in range(13):
            f=R.uniform(5000,13600)
            y+=.137*sin(TAU*t*f+.21*sin(TAU*271*t))
        y*=exp(-t/life)*(.63+.6*exp(-t/.016))
        if drum==51:y+=clang(d,1456,STEEL,.098)*.21
        if drum==49:y+=.145*noise(t,1750,5530)*exp(-t/.333)
    elif drum in (41,45,48):
        f={41:87,45:118,48:159}[drum]
        t=clock(.56)
        p=TAU*(t*f+1.22*(1-exp(-t/.036)))
        y=(sin(p)+.46*sin(1.56*p)+.19*sin(2.12*p))*exp(-t/.121)+.33*pick(t)
    elif drum in (75,76):
        return clack((403 if drum==75 else 580)+7*s)
    elif drum==55:
        t=clock(1.524)
        y=noise(t,1400,11400)*np.exp(5.21*(t/1.5-1))
    else:raise KeyError(drum)
    return y*fade(t,.00041,.027 if drum!=55 else .095)
# attack, key-up time, instrument patch, nominal gain, reverb, stereo echo
instr={
  'Keys': (.002,.29,0,.69,.26,.12), 'Arp':(.002,.125,10,.42,.32,.24),
  'Glass':(.189,.39,89,.30,.43,0), 'Strings':(.058,.154,48,.36,.31,0),
  'Spicc':(.009,.056,45,.44,.21,0), 'Horn':(.031,.116,61,.48,.29,.056),
  'Solo':(.006,.083,29,.94,.27,.265),'Violin':(.024,.143,40,.84,.37,.187),
  'Flute':(.025,.126,73,.77,.34,.22), 'Bass':(.003,.044,34,1.12,.036,0),
  'Drive':(.002,.058,30,.49,.134,0),'Bell':(.001,.47,14,.81,.44,.256),
  'Kit':(.001,.1,0,1,0,0)
}
@lru_cache(maxsize=812)
def sample(voice,m,beats,s):
    a,rel,_,_,_,_=instr[voice]
    f=hz(m)
    dur=beats*BEAT
    t=clock(dur+rel)
    if voice=='Kit':y=kit(m,s)
    elif voice=='Bell':y=chime(m,.362,dur+rel)
    else:
        if voice=='Keys': y=keys(t,f)
        elif voice=='Arp':y=synth(t,f)
        elif voice in ('Glass','Strings','Spicc'):y=ensemble(t,f,s,voice)
        elif voice in ('Solo','Violin','Flute'):y=soaring(t,f,s,voice)
        elif voice=='Bass':y=bass(t,f)
        elif voice=='Horn':y=trumpet(t,f,s)
        elif voice=='Drive':y=guitar(t,f,s)
        else:raise KeyError(voice)
        y*=fade(t,min(a,dur/2),rel)
    # Match the attack energy, not silence in a long decay.
    vr=rms(y[:frames(.08 if voice!='Glass' else .37)])
    if voice=='Kit' and m==55:vr=rms(y[-frames(.16):])
    return (y/(vr+.000001)).astype(np.float32)


class Session:
    def __init__(self,title,bars,loop=True):
        self.title=title
        self.bars=bars
        self.loop=loop
        self.events=[]
        self.markers=[]
        self.sequencer=np.random.default_rng(670+bars)
    def note(self,voice,b,m,length=1,g=1,pan=0):
        if g<=.001:return
        assert 0<=m<=127 and b>=0 and length>0 and abs(pan)<=1, (voice,b,m,length,g,pan)
        variation=int(self.sequencer.integers(-1,2)) if voice in ('Solo','Flute','Kit','Violin','Horn') else 0
        if voice in ('Drive','Glass','Strings','Spicc'): variation=1 if pan>=0 else -1
        self.events.append((voice,b,int(m),round(length,3),g,pan,variation))
    def midi(self):
        path=ROOT/'MIDI'
        path.mkdir(exist_ok=True)
        midi=mido.MidiFile(type=1,ticks_per_beat=960)
        track=midi.add_track(self.title)
        track.append(mido.MetaMessage('set_tempo',tempo=round(BEAT*1e6)))
        track.append(mido.MetaMessage('time_signature',numerator=4,denominator=4))
        prev=0
        for bar,text in self.markers+[(self.bars,'Loop' if self.loop else 'End')]:
            tick=round(bar*4*960)
            track.append(mido.MetaMessage('marker',text=text,time=tick-prev))
            prev=tick
        for ch,name in enumerate(instr):
            events=[e for e in self.events if e[0]==name]
            if not events:continue
            channel=9 if name=='Kit' else ch+(ch>=9)
            tr=midi.add_track(name)
            if name!='Kit':tr.append(mido.Message('program_change',program=instr[name][2],channel=channel))
            msg=[]
            for v,b,m,d,g,p,s in events:
                start=round(b*960)
                end=min(round((b+(d if name!='Kit' else .09))*960),self.bars*3840)
                vel=max(1,min(127,round(102*g)))
                msg.append((start,vel,m))
                msg.append((end,0,m))
            prev=0
            for pos,vel,m in sorted(msg):
                assert pos>=prev
                tr.append(mido.Message('note_on' if vel else 'note_off',channel=channel,note=m,velocity=vel,time=pos-prev))
                prev=pos
        midi.save(path/(self.title+'.mid'))
    def bounce(self):
        self.midi()
        n=frames(self.bars*BAR)
        size=(n+frames(4),2)
        mix=np.zeros(size,np.float32)
        send=np.zeros_like(mix)
        drum=np.zeros_like(mix)
        echo=np.zeros_like(mix)
        pump=np.ones(size[0])
        for v,b,m,d,g,p,s in self.events:
            t=b*BEAT
            y=sample(v,m,d,s)
            a,r,patch,vol,rv,dl=instr[v]
            if v=='Kit':
                rv={36:.055,38:.244,75:.177,76:.173}.get(m,.13)
                if m==36:
                    j=frames(t)
                    ptime=clock(.212)
                    pump[j:j+len(ptime)]=np.minimum(pump[j:j+len(ptime)],1-.213*exp(-ptime/.071)*fade(ptime,.002,.025))
            gain=g*vol
            overlay(drum if v=='Kit' else mix,y,t,gain,p)
            if rv:overlay(send,y,t,rv*gain,p)
            if dl:overlay(echo,y,t,dl*gain,p)
        for c in (0,1):
            send[:,c]=space(send[:,c],1,1.98,.027+.003*c,300+c)-send[:,c]
        echo=band(echo,410,5670)
        for i,(delay,amount) in enumerate([(.75,.79),(1.50,.49),(2.25,.31),(3,.134)]):
            z=echo[:,::-1] if i%2 else echo
            j=frames(delay*BEAT)
            mix[j:,i%2]+=z[:-j,i%2]*amount
            mix[j:,1-i%2]+=z[:-j,1-i%2]*amount*.31
        mix+=send
        mix*=pump[:,None]
        mix+=drum
        mix=band(mix,33,16600)
        if self.loop: mix=fold(mix,n)
        else:
            mix=mix[:n].copy()
            mix*=fade(clock(n/SR),.002,1.09)[:,None]
        # linked, slow bus contraction and smooth soft-knee transient control
        win=frames(.012)
        lane=np.mean(mix.reshape(-1,2)**2,axis=1)
        env=sg.lfilter([1/win],[1,-(1-1/win)],np.r_[lane[-3*win:],lane])[3*win:]
        ratio=(1+env/(1.47*lane.mean()))**-.138
        mix*=ratio[:,None]
        mix/=rms(mix)
        target={'Cab':-18.7,'Sunrise':-17.6,'Boss':-15.8}.get(self.title,-16.25)
        scale=10**((target-lufs(mix))/20)
        mix=press(mix*scale/.809,.692)*.809
        print('Meter',round(lufs(mix),2),'LUFS',len(self.events),'notes',self.title,flush=True)
        save('Music/'+self.title,mix)

