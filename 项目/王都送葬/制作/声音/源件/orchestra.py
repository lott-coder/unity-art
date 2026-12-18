"""Articulated orchestral players, independent conducted swells and release timings."""
from studio import *
from instruments import KIT
import json,mido
from collections import defaultdict
bank=defaultdict(list)
for g,m,v,f,*_ in json.loads((KIT/'索引.json').read_text(encoding='utf8')):
    if g=='harp':m-=12
    if g=='timp':m=[41.5,53.6,56.3][int(f.split('Timpani')[1][0])-1]
    bank[g].append((m,v,f))
# program, placement, playing level, upper cutoff, attack, release
desk={
'vc':(42,.24,.84,6600,.08,.31),'vc_tr':(44,.42,.50,5300,.07,.29),'vc_sp':(42,.31,.78,6900,.006,.12),
'cb':(43,.08,.86,2800,.13,.38),'cb_sp':(43,.02,.82,4200,.004,.14),
'va':(41,-.18,.69,6200,.11,.26),'va_sp':(41,-.19,.52,6800,.004,.12),
'vn':(40,-.42,.56,7200,.14,.34),'vn_tr':(44,-.32,.37,6900,.08,.36),
'horn':(60,-.12,.68,4500,.088,.28),'tbn':(57,.24,.66,5100,.05,.26),'tuba':(58,.12,.81,3250,.06,.30),
'oboe':(68,-.09,.39,4300,.07,.25),'harp':(46,-.31,.54,6900,.003,.5),
'drum':(0,.02,1.62,4000,.002,.35),'timp':(47,.19,.94,4500,.002,.24),'cymbal':(0,-.12,.29,8900,.002,.29),
'vox':(52,.1,.54,3400,.22,.4),'organ':(19,0,.56,4700,.14,.23)}
@functools.lru_cache(maxsize=60)
def get(f,short):
    x,s=sf.read(KIT/f,always_2d=True,dtype='float32');x=x.mean(1)
    lim=peak(x[:s*2])*(.013 if short else .050)
    i=max(0,np.argmax(abs(x)>lim)-round(s*(.002 if short else .018)))
    x=x[i:]
    y=x[:round(s*(.21 if short else 1.28))]
    return x.astype('f')/rms(y),s
def vowels(g,f,d,v):
    # A small, wordless open-vowel gallery. Free-running cycles across throats.
    t=T(d); y=t*0
    if g=='organ':
        for h,a in [(1,1),(2,.47),(3,.22),(4,.17),(6,.061),(8,.05)]:
            y+=np.sin(2*np.pi*f*t*h*u(.999,1.001)+u(0,6))*a
    else:
        for i in range(5):
            r=u(.94,1.07);a=t*u(4.6,5.4)+u(0,1)
            ph=2*np.pi*f*u(.994,1.006)*(t+.000165*np.sin(2*np.pi*a)+.00052*np.exp(-t/.156))+u(0,6)
            h0=np.sin(ph)+.16*np.sin(2*ph)
            for h in range(2,min(int(3400/f),27)):
                fr=f*h*r
                amp=.55*np.exp(-.5*((fr-565)/91)**2)+.28*np.exp(-.5*((fr-968)/127)**2)+.085*np.exp(-.5*((fr-2540)/204)**2)
                if amp>.009:h0+=np.sin(h*ph)*amp
            y+=h0*(1+.16*np.sin(2*np.pi*u(.4,1.1)*t+u(0,6)))
        y+=noise(d,740,2850)*.32
    return y/rms(y)
def player(g,m,d,v,roundrobin):
    _,p,G,cut,a,b=desk[g]
    short=g.endswith('_sp') or g in ('timp','drum','harp','cymbal')
    a=min(d*.38,a*(1.3-v*.76));b=min(d*.64,b)
    if g in ('vox','organ'):x=vowels(g,440*2**((m-69)/12),d+b,v)
    else:
        opts=bank[g];best=min(abs(m-k) for k,_,_ in opts)
        candidates=[item for item in opts if abs(m-item[0])==best]
        vs=sorted(set(item[1] for item in candidates))
        vv=vs[int((len(vs)-1)*(v>.65))]
        choices=[item for item in candidates if item[1]==vv]
        if g=='drum':k,_,f=opts[4 if v<.5 else 3 if v>.93 else roundrobin%2 if v>.71 else 2]
        elif g=='cymbal':k,_,f=opts[2 if m==57 else 0 if v>.62 else 1]
        else:k,_,f=choices[roundrobin%len(choices)]
        x0,s=get(f,short)
        r=s/S*2**(((m-k if k else (m-36)*.2 if g=='drum' else 0)+u(-.023,.023))/12)
        n=min(sec(d+b),int((len(x0)-2)/r))
        ix=np.arange(n)*r;z=ix.astype(np.int32);dx=ix-z
        x=x0[z]*(1-dx)+x0[z+1]*dx
        if g=='cymbal' and m==57:x=x/max(rms(x),.01)
    t=np.arange(len(x))/S
    vel=v*G*(1+u(-.034,.034))
    x=lp(x,cut*(.56+.48*v))
    if not short:
        swell=env(t,0,.56+.32*v,d*u(.29,.61),1,d,.75+.18*v,d+b,.60)
        x*=swell
    elif g.endswith('_sp'):x*=np.exp(-t/.39)
    return taper(x,a,b)*vel,p+u(-.04,.04)
class Score:
    def __init__(self,name,bpm,bars,loop,marks):
        self.name,self.bpm,self.bars,self.loop=name,bpm,bars,loop
        self.marks=marks; self.events=defaultdict(list)
        self.q=60/bpm
        self.length=self.q*4*bars
    def note(self,g,b,m,d,v):
        if m and v>0:self.events[g].append((b,m,d,v))
    def line(self,g,start,s,v,shift=0): # note@quarter beats, zero = breath
        t=start*4
        for z in s.split():
            z=z.split('/');m=int(z[0]);d=float(z[1]) if len(z)>1 else 1
            if m:self.note(g,t,m+shift,d*.977,v*(float(z[2]) if len(z)>2 else 1))
            t+=d
        return (t/4-start)
    def midi(self):
        mid=mido.MidiFile(type=1,ticks_per_beat=960)
        track=mido.MidiTrack();mid.tracks.append(track)
        track.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(self.bpm)))
        track.append(mido.MetaMessage('time_signature',numerator=4,denominator=4))
        prev=0
        for t,mark in self.marks:
            track.append(mido.MetaMessage('marker',text=mark,time=t*3840-prev));prev=t*3840
        track.append(mido.MetaMessage('end_of_track',time=self.bars*3840-prev))
        for i,(g,ev) in enumerate(self.events.items()):
            ch=9 if g in ('drum','cymbal') else (i%15)+(i%15>=9)
            tr=mido.MidiTrack();mid.tracks.append(tr);tr.name=g
            tr.append(mido.Message('program_change',channel=ch,program=desk[g][0]))
            seq=[]
            for t,m,d,v in ev:seq.extend([(round(t*960),1,m,v),(round(min(self.bars*4,t+d)*960),0,m,0)])
            prev=0
            for tick,on,m,v in sorted(seq):
                tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=m,velocity=min(127,int(120*v)),time=tick-prev));prev=tick
        path=ROOT/'总谱';path.mkdir(exist_ok=True);mid.save(path/(self.name+'.mid'))
    def render(self,target=-22):
        seed(self.name);self.midi()
        n=sec(self.length)
        mix=np.zeros((n,2),'f')
        for g,ev in self.events.items():
            section=np.zeros_like(mix)
            for j,(at,m,d,v) in enumerate(sorted(ev)):
                x,p=player(g,m,d*self.q,v,j)
                dt=u(-.009,.009) if g.endswith('_sp') or g in ('drum','timp') else u(-.036,.011)
                place(section,at*self.q+dt,x,1,p,self.loop)
            if '--stems' in __import__('sys').argv:
                path=ROOT/'分轨'/self.name;path.mkdir(parents=True,exist_ok=True)
                sf.write(path/(g+'.wav'),section,S,subtype='FLOAT')
            mix+=section
        # include previous cycle's exact reflections in first samples
        pad=S*5
        x=np.concatenate([mix[-pad:],mix]) if self.loop else mix
        x=cavity(hp(x,33),3.85,.26,.035,1.61)
        x=cavity(x,1.65,.19,.011,1.08)
        x=x[pad:] if self.loop else taper(x,.04,1.9)
        # relaxed presence band leaves headroom for chain friction and shield transients
        x=x-.24*lp(hp(x,1350),3850)
        y=write(self.name,x,-3.4,target,1.59,self.loop)
        print(self.name,self.length,sum(len(ev) for ev in self.events.values()),round(loud(y),2),round(dB(peak(y)),1),flush=True)
