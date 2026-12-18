"""96 FM / BACKBEAT. Bar numbers start at 0. Steps are swung sixteenths."""
from band import *
from collections import defaultdict
import mido,sys,pyloudnorm
arr={'Street':(96,32,-18.3),'Heat':(96,32,-22.4),'Hype':(96,32,-22.9),
'Drop':(112.5,24,-18.5),'DropHeat':(112.5,24,-22.5),'DropDouble':(112.5,24,-22.9),
'Title':(96,16,-17.9),'Select':(96,8,-19.8),'Win':(96,4,-16.4),'Lose':(96,1,-17.9)}
dr={'Kick':36,'SubKick':35,'Snare':38,'Clap':39,'Rim':37,'Open':46,'Hat':42,'Shaker':70,'Conga':63,'Crash':49}
gm={'Keys':4,'Pad':89,'Bari':67,'Horn':56,'Stab':61,'Clav':7,'Lead':80,'Bell':10,'Chop':5,'Bass':33,'Reese':38,'Fret':36,'Wire':81}
class Desk:
    def __init__(self,key):
        self.key=key;self.bpm,self.bars,self.lufs=arr[key]
        self.beat=60/self.bpm
        self.loop=key not in ('Win','Lose')
        self.boss=key.startswith('Drop')
        self.buf=blank(self.bars*4*self.beat)
        self.midi=defaultdict(list);self.kicks=[];self.wet=np.zeros_like(self.buf)
        self.swing=.075 if self.boss else .144
    def time(self,b,s):return (b*4+(s+self.swing*(s%2==1))/4)*self.beat
    def add(self,time,x,g,p=0,r=0):
        put(self.buf,time,x,g,p,self.loop)
        if r:put(self.wet,time,x,g*r,p,self.loop)
    def log(self,k,t,d,m,v):
        t=t%(self.beat*4*self.bars) if self.loop else max(0,t)
        a=round(t*480/self.beat);b=max(a+1,round((t+d)*480/self.beat))
        self.midi[k]+=[(a,1,m,max(1,min(127,int(102*v)))),(b,0,m,0)]
    def drum(self,b,s,k,g,p=0,j=.003):
        x=drums(k);t=self.time(b,s)+rand(-j,j)
        if k in ['Kick','SubKick']:
            t=self.time(b,s);self.kicks.append(t);r=.012
        elif k in ['Snare','Clap']:t+=.008;r=.14
        else:r=.073
        if b==0 and s==0 and self.key=='DropDouble':t=abs(t)
        self.add(t,x,g*rand(.93,1.03),p,r)
        self.log('Kit',t,.076,dr[k],g)
    def note(self,b,s,k,m,l,g,p=0,r=.2,off=0,end=None):
        d=l*self.beat/4;t=self.time(b,s)+off
        self.add(t,patch(k,m,d,min(1,g*5),end),g,p,r)
        self.log(k,t,d,m,.35+g*1.2)
    def chord(self,b,s,k,notes,l,g,pan=0,r=.24):
        for i,m in enumerate(notes):
            p=pan+.42*((i*3%len(notes))/(len(notes)-1)-.5)*2 if len(notes)%3 else pan+.36*(i-1)
            self.note(b,s,k,m,l,g*rand(.84,1),np.clip(p,-.78,.78),r,rand(0,.016)+i*.002)
    def cut(self,b,s,length,speed=1,pan=0,g=.23):
        d=length*self.beat/4;self.add(self.time(b,s),wheel(d,1.24*speed,-.78*speed),g,pan,.13)
    def export(self):
        f=mido.MidiFile(ticks_per_beat=480);meta=f.add_track('BACKBEAT | '+self.key)
        meta.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(self.bpm)))
        endtick=round(len(self.buf)/R/self.beat*480)
        meta.append(mido.MetaMessage('end_of_track',time=endtick))
        for i,(k,events) in enumerate(self.midi.items()):
            tr=f.add_track(k);ch=9 if k=='Kit' else i+(i>=9)
            if k in gm:tr.append(mido.Message('program_change',channel=ch,program=gm[k]))
            prev=0
            for pos,on,m,v in sorted(events):
                pos=min(endtick,pos)
                tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=m,velocity=v,time=pos-prev));prev=pos
        f.save(SCORE/(self.key+'.mid'))
        x=self.buf
        # Stereo room and filtered tape delay, circular on all loops
        w=self.wet
        x+=room(w,.63,self.loop,.015)
        for i in [1,2]:
            e=flt(w[:,::-1],400,3860)
            self.add(.75*i*self.beat,e,.66/i,.24*(-1)**i)
        if self.key in ('Title','Win','Lose'):
            # Narrow receiver opens to full stereo. Title returns to the dial before the loop.
            t=ts(len(x)/R);q=self.key
            if q=='Title':a=interp(t,0,0,1.4,.04,2.27,.9,2.5,1,18.65,1,19.02,.13,19.82,.16,20,1,38.6,1,39.58,0)
            elif q=='Win':a=interp(t,0,0,.43,.07,.625,1)
            else:a=interp(t,0,1,.26,.71,.65,0)
            x=x*a[:,None]+flt(x.mean(1),330,3490,3)[:,None]*(1-a[:,None])*1.19
        if self.key in ('Street','Drop','Title','Select'):
            self.buf=x
            for s in range(round(len(x)/R/2)):
                self.add(2*s,dust(2),.058,rand(-.3,.3))
        def loopfilter(x,lo,hi):
            if not self.loop:return flt(x,lo,hi)
            return flt(np.concatenate((x[-12000:],x)),lo,hi)[12000:]
        x=loopfilter(x,27,15700)
        x-=.27*loopfilter(x,1650,3520)
        # controlled transient saturation, retain low-frequency punch
        x=np.tanh(x*(.205/rms(x)))
        if not self.loop:x*=env(ts(len(x)/R),.001,.19)[:,None]
        meter=pyloudnorm.Meter(R)
        x*=db(self.lufs-meter.integrated_loudness(x))
        if abs(x).max()>.717:x=np.tanh(x/.92)*.92
        if abs(x).max()>.777:x=unit(x)*.777
        save(WAV/(self.key+'.wav'),x)
        print(self.key,round(len(x)/R,2),round(meter.integrated_loudness(x),2),round(dB(abs(x).max()),2),flush=True)

# F minor: Fm9 / Dbmaj9 / Eb13 / Cm9 and a B section lifting to Ab.
CH={29:[51,56,60,67],37:[53,56,60,63],39:[55,61,65,72],36:[51,58,62,67],
34:[49,56,60,65],32:[51,55,60,70],41:[56,60,63,67],30:[53,58,61,68]}
ROOTS=[29,29,37,39,29,34,37,36,29,29,37,39,29,34,37,36,
       32,39,34,29,32,39,37,36,29,29,37,39,29,34,37,36]
LOW=[29,29,30,29,29,37,30,36,29,30,29,30,29,32,30,36,29,29,30,29,29,37,30,36]
# Positions, note and length of the on-air ident. In the bridge the reply is inverted.
HOOK=[
[(0,72,2.6),(3,68,1.15),(6,70,2.8),(10,65,4.5)],
[(1,63,1.7),(4,65,1.6),(7,68,1.18),(10,65,1.6),(14,60,1.24)],
[(0,65,2.4),(3,68,1.5),(6,72,3.1),(11,75,3.7)],
[(2,73,1.5),(5,72,1.23),(8,70,2.3),(12,67,1.6),(14,63,1.68)],
[(0,72,2.1),(3,68,1.21),(6,70,2.3),(10,65,2.6),(14,60,1.5)],
[(2,61,2.9),(6,65,1.3),(9,68,2),(12,72,2)],
[(0,73,2.7),(4,72,2),(7,68,1.45),(10,65,2.15),(13,63,1.45)],
[(0,62,2.8),(6,63,2.7),(10,60,1.6),(14,64,1.38)]]
BRIDGE=[[(0,63,4),(6,67,1.9),(9,68,3.2)],[(2,70,2.2),(6,67,3.7),(13,63,1.68)],
[(0,61,2.6),(3,60,1.38),(6,58,3.7)],[(0,60,5.4),(8,65,3.3),(14,67,1.18)],
[(1,68,3.3),(6,72,2.9),(11,75,2.5)],[(0,77,3.3),(5,75,2.2),(9,70,3.3)],
[(2,68,3.2),(7,65,1.8),(10,63,3.7)],[(0,62,6),(8,60,1.6),(11,67,1.63),(14,64,1.13)]]
def breakbeat(d,b,soft=1):
    turn=b%8;drop=d.boss
    kicks=[[0,6,9,14],[0,3,7,10],[0,6,10,11],[0,3,8,14],[0,6,8,11],[0,3,7,10,14],[0,6,9,11],[0,3,6,10]][turn]
    if drop:kicks=[[0,3,6,10,14],[0,2,6,8,11],[0,6,9,11,15],[0,3,8,10,14]][turn%4]
    if turn==7 and b%16==15:kicks=[0,6,8]
    for s in kicks:d.drum(b,s,'SubKick' if drop else 'Kick',(1 if s==0 else .84 if s%2==0 else .66)*soft)
    for s in ([8] if drop and b in range(8,12) else [4,12]):
        if b%16==15 and s==12:continue
        d.drum(b,s,'Snare',.82*soft,-.05)
        d.drum(b,s+.051,'Clap',.29*soft,.19)
    for s in range(0,16,2):
        if b%16==15 and s>=10:continue
        op=s==14 and turn%2==0 or s==6 and turn in [1,5]
        d.drum(b,s,'Open' if op else 'Hat',(.219 if op else .193 if s%4 else .11)*soft,-.31,.006)
    if turn in (1,2,5,7):
        for s in [3,10 if turn==7 else 15]:d.drum(b,s,'Rim',.168*soft,.26,.009)
    if turn in (0,4) and b>0:d.drum(b,0,'Crash',.162*soft,.29)
    if turn in [3,7] and b%16!=15:
        for s in [11,14,15.45]:d.drum(b,s,'Snare',(.32 if s>14 else .216)*soft,.23,.004)
def scratch(d,b,g=.26):
    for s,l,v,p in ([(10,1.92,1.2,.31),(12,1.6,-1.45,-.1),(14,1.94,.95,-.32)] if b%16==15 else [(13,1.14,1.31,-.27),(14.32,1.47,-1.26,.18)]):
        d.cut(b,s,l,v,p,g)
def bass(d,b,m):
    patterns=[[(0,0,4.9),(6,12,1.18),(8,0,2.35),(11,7,1.29),(14,0,1.8)],
    [(0,0,2.18),(3,0,2.78),(7,7,1.25),(10,12,2.7),(14,7,1.56)],
    [(0,0,5.8),(6,0,1.45),(9,7,1.55),(11,0,3.75)],
    [(0,0,2.77),(3,7,1.4),(6,0,1.8),(8,0,2.9),(12,12,1.82),(14,7,1.42)]]
    for s,v,l in patterns[b%4]:
        if b%16==15 and s>=10:continue
        d.note(b,s,'Bass',m+v,l,.355 if v==0 else .278,0,.023,.021,ROOTS[(b+1)%32] if s>=14 else None)
def street(d):
    for b in range(d.bars):
        m=ROOTS[b];notes=CH[m];turn=b%8
        bridge=16<=b<24
        phrase=(BRIDGE if bridge else HOOK)[turn]
        if d.key=='Street':
            breakbeat(d,b,.87 if bridge else 1)
            bass(d,b,m)
            for s,l,g in [[(0,5.6,.162),(7,2.8,.126),(11,2.2,.139)],[(2,3.48,.15),(6,4.7,.123),(14,1.66,.14)],
                          [(0,5.3,.152),(6,1.8,.122),(10,4.2,.153)],[(0,3.54,.148),(5,2.45,.118),(8,4,.127)]][b%4]:
                d.chord(b,s,'Keys' if bridge or b<8 else 'Chop',notes,l,g,-.12)
            if bridge or b in [6,7,14,22,28,29,30]:
                d.chord(b,0,'Pad',notes,16.8,.074,.17,.41)
            if turn in (0,2,5,6) or bridge or b>=24:
                for s,k,l in phrase:d.note(b,s,'Bell' if bridge else 'Lead',k-12 if not bridge else k,l,.137 if not bridge else .128,.23,.42,.015)
            if turn==7:scratch(d,b)
            if b%8==0:d.add(d.time(b,0),tuner(.186),.132,-.18)
        elif d.key=='Heat':
            # Shaker hand, tumbas and clavinet answering the kick
            for s in range(1,16,2):d.drum(b,s,'Shaker',.155 if s%4==3 else .094,.39,.008)
            for s in [[2,5,11,15],[3,7,10,14],[2,7,9,14],[1,6,11,13,15]][b%4]:
                d.drum(b,s,'Conga' if s in (2,7,11,15) else 'Rim',.24 if s%2 else .28,-.32)
            for s in [4,12]:d.drum(b,s+.033,'Clap',.32,.32)
            for s in [1,3,6,9,11,14] if b%2==0 else [2,5,7,10,13]:
                d.note(b,s,'Clav',notes[(s+b)%4],1.43,.29 if s%2 else .34,.28,.16)
            for s in ([6,10] if b%2 else [3,14]):
                d.note(b,s,'Fret',m+12,1.5,.182,-.12,.06)
            if turn in (1,4):d.cut(b,11,1.79,-.86,.34,.21)
        else:
            # Two takes of the horn line at octave and unison; the second answers on the right
            for j,(s,k,l) in enumerate(phrase):
                if b in [5,13,21] and j%2:continue
                d.note(b,s,'Horn',k,l*.93,.221,-.215,.25,.007)
                d.note(b,s,'Bari',k-12,l*.89,.177,.265,.21,.019)
                if (j+turn)%3==0:d.note(b,s,'Stab',notes[-2],min(1.58,l),.114,.41,.18,.026)
            if turn in (1,3,5):d.cut(b,12,1.65,1.6,.16,.258)
            if turn in (0,4):d.drum(b,0,'Crash',.29,-.53)
            for s in ([6,10,14] if turn==7 else [2,14]):
                d.drum(b,s,'Open',.181,.33)
def drop(d):
    for b,m in enumerate(LOW):
        turn=b%4;half=8<=b<12
        # F / Gb / C friction, descending fifths and a stolen version of the station ID
        cluster=[m+12,m+19,m+25 if m in [29,36] else m+26,m+31]
        motif=[[(0,65,3),(3,66,2.7),(6,60,4),(12,59,3.4)],[(0,53,5),(7,60,2),(10,66,2.6),(14,65,1.61)],
               [(0,66,6),(8,61,3),(11,60,2),(14,58,1.5)],[(0,65,2.6),(4,60,1.8),(7,56,2.1),(10,54,2),(14,53,1.7)]][turn]
        if d.key=='Drop':
            breakbeat(d,b)
            for s,l,v in [[(0,5.3,0),(6,1.85,0),(9,3.71,12),(14,1.87,0)],[(0,2,0),(2,4,0),(8,2.36,0),(11,4.94,7)],
                          [(0,7.4,0),(8,2,12),(11,3.1,7),(15,1,12)],[(0,2.5,0),(3,2.5,7),(8,4.74,0),(14,1.8,0)]][turn]:
                d.note(b,s,'Reese',m+v,l,.4 if not v else .276,0,.047,.014,LOW[(b+1)%24] if s>=14 else None)
            if half or turn==2:d.chord(b,0,'Pad',cluster,15.6,.13,.09,.39)
            for s in ([0,6,11] if turn%2==0 else [3,8]):
                d.chord(b,s,'Stab',cluster,2.43 if b<16 else 1.61,.134,-.01,.24)
            if b<8 or b>=12:
                for s,k,l in motif[:2] if turn==0 else motif:
                    d.note(b,s,'Bari',k-12,l,.20,.14,.26,.021)
            else:
                for s,k,l in HOOK[turn]:d.note(b,s,'Wire',132-k,l,.15,-.32,.35)
            if b%8==7:scratch(d,b)
        elif d.key=='DropHeat':
            for s in [1,3,7,9,11,13,15]:d.drum(b,s,'Hat',.14 if s%4==1 else .193,.38,.002)
            for s in [3,6,9,14] if turn%2 else [2,5,7,11,15]:
                d.drum(b,s,'Rim' if s%2 else 'Clap',.35 if s%2==0 else .251,-.32)
            for j,(s,k,l) in enumerate(motif):
                d.note(b,s,'Wire',k,l*.89,.255,-.25,.31)
                d.note(b,s+.06,'Clav',k+7,l,.16,.39,.29)
            if turn==1:d.cut(b,12,2.8,-1.21,-.32,.273)
        else:
            # Independent sixteenth-note section, never includes the gameplay second warning.
            for s in ([0,2,6,8,10,14] if turn%2 else [0,2,4,6,10,12,14]):
                d.drum(b,s,'Conga' if s%4==0 else 'Open',.25 if s%4==0 else .17,-.36)
                d.note(b,s,'Clav',cluster[(s//2)%4]+12,1.54,.217,.31,.26)
            for s in [3,7,11,15]:
                d.drum(b,s,'Snare',.27,.27)
                d.drum(b,s+.5,'Hat',.22,-.41)
            for s in [0,6,10] if turn!=3 else [2,5,8,11]:
                d.chord(b,s,'Horn',[m+24,m+31,m+36],2.18,.15,-.18,.22)
            if b%4==3:
                d.cut(b,13,1.3,.93,-.18,.3);d.cut(b,14.4,1.49,-1.6,.34,.26)
            if b%8==0:d.drum(b,0,'Crash',.328,.46)
def channel(d):
    title=d.key=='Title'
    for b in range(d.bars):
        m=ROOTS[b];notes=CH[m]
        if title:
            if b in (0,7,15):
                at=d.time(b,0 if not b else 10)
                d.add(at,tuner(1.46 if b==0 else .871),.269,-.14)
                d.add(at+.37,dust(.398),.294,.25)
            if b in (0,1,15):
                for s in ([4,12] if b!=15 else [4]):
                    d.drum(b,s,'Rim',.36,-.18)
                d.drum(b,0,'Kick',.61)
                if b==1:scratch(d,b)
            else:breakbeat(d,b,.8)
            if b>0:bass(d,b,m)
            if b%4==3 and b<15:scratch(d,b)
        else:
            for s in [0,6,10]:d.drum(b,s,'Kick',.5)
            for s in [4,12]:d.drum(b,s,'Rim',.45,.11)
            for s in (2,6,7,10,14):d.drum(b,s,'Shaker',.18,-.37)
            d.note(b,0,'Bass',m,6,.25,0,.018)
            d.note(b,8,'Bass',m+7,5,.18,0,.036)
        d.chord(b,0,'Keys',notes,8,.172,-.23,.31)
        d.chord(b,10,'Keys',notes,5.65,.139,.29,.24)
        d.chord(b,0,'Pad',notes,16,.068,.04,.37)
        if title:
            for s,k,l in HOOK[b%8]:
                if b in [1,7,15] and s>=10:continue
                d.note(b,s,'Lead' if b<8 else 'Horn',k,l,.173,.12,.34,.013)
                if b>=8:d.note(b,s,'Bari',k-12,l*.9,.119,-.33,.28,.023)
            if b in [2,5,9,13]:d.cut(b,12,1.81,-1.1,-.25,.21)
        else:
            for s,k,l in BRIDGE[b]:d.note(b,s,'Bell',k,l,.167,.12,.4)
            for s in [3,7,11,15]:d.note(b,s,'Clav',notes[(s//4+b)%4],1.5,.12,-.43,.17)
def end(d):
    d.add(0,dust(.56),.61)
    if d.key=='Win':
        d.add(0,tuner(.539),.44,.28)
        d.add(.481,wheel(.141,1.36,.11),.35,-.37)
        for b,(m,notes) in enumerate([(29,CH[29]),(37,CH[37]),(39,CH[39]),(29,[53,57,60,64,67])]):
            s=4 if b==0 else 0
            d.drum(b,s,'Kick',.9);d.drum(b,s,'Crash',.32,.32)
            d.chord(b,s,'Keys',notes,15-s,.17,-.1,.35)
            d.note(b,s,'Bass',m,13-s,.38,0,.068)
            if b<3:
                for k in [6,10,14]:d.drum(b,k,'Hat',.21,-.32)
                for k in [8,12]:d.drum(b,k,'Snare',.67)
            line=[[(4,72,2.34),(7,68,1.3),(10,70,2.25),(13,65,2.65)],HOOK[2],HOOK[3],[(0,65,3),(3,69,2),(5,72,2),(7,77,6)]][b]
            for a,k,l in line:
                d.note(b,a,'Horn',k,l,.24,.14,.27)
                d.note(b,a,'Bari',k-12,l,.17,-.34,.28,.019)
                d.note(b,a,'Bell',k+12,l,.099,.46,.45,.022)
        # Long-tail sweep, transmit restored
        d.add(7.46,wheel(.305,-.83,1.9),.248,.23)
    else:
        d.drum(0,0,'SubKick',.77);d.add(.02,wheel(.59,1.13,.033),.4,-.28)
        for i,m in enumerate([72,68,62,53]):d.note(0,i*1.58,'Chop',m,3,.24,.16,.119)
        d.note(0,0,'Reese',29,6.8,.32,0,.11,0,18)
        d.add(.81,tuner(.51),.43)
        d.add(1.27,transient(.12,240,.018),.42)
        d.add(1.32,dust(.075),.69)
        d.buf=d.buf[:n(1.47)]
        d.wet=d.wet[:n(1.47)]
if __name__=='__main__':
    for i,k in enumerate(arr):
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        seed(1440+i)
        desk=Desk(k)
        (street if k in ['Street','Heat','Hype'] else drop if desk.boss else channel if k in ['Title','Select'] else end)(desk)
        desk.export()
