"""BACKBEAT 96 / 全城开麦. New original arrangements, local offline synth orchestra."""
import sys,gc
from pathlib import Path
from zlib import crc32
HOME=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HOME.parent/'源件'))
import score
from score import *
OUT=score.WAV=HOME/'母版'
SCORES=score.SCORE=HOME/'总谱'
AUD=HOME/'试听'
# descending modes / chord inversions use the actual low note, not a transposed audio loop.
# step tokens: root in MIDI, optional major/seventh/sus, voicings keep higher 9ths open.
from functools import lru_cache
@lru_cache(None)
def harmony(ch):
    m=int(ch[:2]);v=ch[2:]
    offsets={'m':[0,3,7,10,14],'M':[0,4,7,11,14],'s':[0,5,7,10,14],
             'd':[0,4,7,10,13],'b':[0,3,6,10,13],'6':[0,4,7,9,14],'p':[0,5,7,12,17]}[v]
    line=[m+i+24 for i in offsets]
    chord=[p if p<=69 else p-12 for p in line[1:]]
    return m,sorted(chord),line
# Each route has three progressions, a separate drum and bass language, and its own hook.
# name : bpm / #bars / swing / 3 eight-bar changes / section order / lead, chords, extra, brass / kicks / counter grooves
tunes={
'Tide':(96,56,.176,[
'29m 34s 37M 39s 29m 32M 34m 36d','37M 39s 36m 29m 34m 32M 37M 36d','34m 36m 37M 39s 41m 39s 37M 36d'],
'ABACBCA','Pan Keys Fret Horn','069e 037a 06b 039e','0259be 37aef'),
'Sky':(108,56,.066,[
'30m 37M 32s 39m 30m 37M 39m 41d','37M 32s 30m 34m 35M 37M 32s 41d','39m 32s 37M 30m 35M 34m 32s 41d'],
'ACABABC','Glass Chop Bass Wire','038b 069ae 02a 037be','36ad 27ace'),
'Anchor':(100,48,.098,[
'31m 31p 32M 31m 31m 34m 32M 38d','36m 31m 39M 38d 36m 34M 32M 38d','39M 41s 31m 31p 32M 36m 38d 38d'],
'AABCBA','Reed Stab Reese Bari','06a 03b 027a 068e','258bd 267ae'),
'Twin':(120,48,.03,[
'36m 32M 39M 34s 36m 34m 31m 31d','29m 36m 37M 32M 29m 36m 34s 31d','32M 34s 36m 39M 29m 32M 31s 31d'],
'ABACBC','Glass Pulse Reese Stab','048c 049e 048ac 0368ce','26ae 169bd'),
'Merge':(112.5,56,.115,[
'32M 39s 29m 37M 34m 39s 32M 36d','29m 37M 32M 39s 34m 36m 37M 39s','37M 36m 34m 39s 32M 34m 36s 36d'],
'ABCBACA','Vox Chop Fret Horn','036b 069e 039b 026ae','36adf 27be'),
'Zero':(125,64,.04,[
'29p 29m 30M 29m 29p 32m 30M 36d','37M 39s 29m 29p 34m 32m 30M 36d','30M 36d 29m 32M 34b 36d 37M 36d'],
'AABCABCA','Reed Pulse Reese Vox','038a 068b 028e 037ab','26ae 2379b'),
'MapFM':(90,24,.16,[
'29m 32M 34m 39s 29m 37M 36m 36d','37M 39s 36m 29m 34m 32M 37M 36d'],
'ABA','Pan Keys Bass Bell','069 037a 069b 03a','26be 36ad')}
groups=list(tunes)[:6]
layers=['','Heat','Peak']
loopkeys=[g+l for g in groups for l in layers]+['MapFM']
music=loopkeys+['CityLive','DropExit']
for g,(bpm,bars,*_) in tunes.items():
    for l,target in zip(layers,[-18.6,-22.95,-23.55]): arr[g+l]=(bpm,bars,-20 if g=='MapFM' else target)
arr.update(CityLive=(100,12,-16.7),DropExit=(112.5,.675,-18.4))
gm.update(Pan=114,Glass=11,Reed=68,Pulse=84,Vox=54)
original=score.patch
def newvoice(k,m,d,g=1,end=None):
    if k not in ('Pan','Glass','Reed','Pulse','Vox'):return original(k,m,d,g,end)
    t=ts(d);f=freq(m)
    if k=='Pan':
        x=sum(np.sin(phase(f*r*(1+.022*np.exp(-t/.006))))*a*dec(t,tail,.00072,.04)
              for r,a,tail in [(1,.91,.24),(2.012,.39,.18),(3.007,.17,.1),(4.26,.135,.057),(6.88,.082,.042)])
        return np.tanh(x+noise(t,420,6800)*dec(t,.009)*.22)
    if k=='Glass':
        p=phase(f*(1+.006*np.sin(21*t)*np.minimum(t*6,1)))
        a=.68*np.sin(p+.57*np.sin(2.007*p)*np.exp(-t/.051))+.37*np.sin(.997*p)+.31*np.sin(3.01*p)*np.exp(-t/.23)
        return a*dec(t,.41,.005,.056)
    if k=='Reed':
        p=phase(f*(1-.18*np.exp(-t/.027)+.012*np.sin(34*t)*np.minimum(1,t*4)))
        z=.63*sig.sawtooth(p,.29)+.69*sig.sawtooth(.995*p,.19)+.42*sig.sawtooth(2.002*p,.34)
        return flt(np.tanh(2.1*z+.38*np.sin(p)+.12*noise(t,320,1470)),86,1350)*env(t,.012,.041)*(.7+.3*np.exp(-t/.22))
    if k=='Pulse':
        p=phase(f*(1+.004*np.sin(24*t)))
        z=sig.sawtooth(p,.68)+.73*sig.sawtooth(.99*p,.52)+.58*np.sin(2.005*p)
        return flt(np.tanh(1.9*z),111,1940)*dec(t,.25,.006,.04)*(.8+.2*np.cos(40*t))
    # synthetic vocal chop with moving formants, no sampled voices
    p=phase(f*(1-.055*np.exp(-t/.036)+.011*np.sin(33*t)*np.minimum(t*5,1)))
    x=sig.sawtooth(p,.08)+.34*sig.sawtooth(p*.993,.14)+noise(t,1100,5500)*.058
    w=np.clip(t/.16,0,1)
    y=(1-w)*flt(x,530,1020)+w*flt(x,360,709)+.67*flt(x,1050,1360)+.27*flt(x,2080,2770)
    return np.tanh(2.34*y)*env(t,.024,.065)*(.68+.32*np.exp(-t/.23))
score.patch=newvoice
# A changing contour above each progression. Notes are indexes of the local chord with octave spill.
hooks={
'Tide':['025 312 621 942 c03','214 643 a21 b12 e01','033 312 625 a43','323 611 801 b23 e12'],
'Sky':['003 341 621 832 a25','132 343 723 923 d11','026 632 813 b41 e21','112 323 535 943 e31'],
'Anchor':['008 a13 e01','020 313 604 b01 e13','013 342 603 923 d12','016 731 923 c02'],
'Twin':['023 341 633 922 b43','141 323 541 713 a32 e11','034 421 611 843 b12 e01','112 322 612 831 a23 e41'],
'Merge':['024 612 824 b31 e21','033 341 522 814 c23','002 312 623 832 a45','124 631 822 b12 d02'],
'Zero':['006 721 903 d11','014 302 616 b22 d01','028 941 b22 e11','013 325 612 802 c11 e01'],
'MapFM':['024 643 a23 d11','112 441 725 e12','032 526 921 c11','014 721 a11 d02']}
def positions(seq):return [int(v,16) for v in seq]
def play(d,name,layer):
    bpm,bars,sw,chgs,sections,inst,kick,counter=tunes[name]
    lead,keys,low,high=inst.split()
    d.swing=sw
    slow=name in ('Anchor','Zero')
    glass=name in ('Twin','Sky')
    for b in range(bars):
        i=b//8;j=b%8;part=sections[i];tail=j==7;cad=tail and i%2==1
        m,ch,line=harmony(chgs[ord(part)-65].split()[j])
        # middle eight: pull the break back, then let the bass lead out
        strip=i==len(sections)//2 and j<4
        final=i==len(sections)-1
        flip=(b//4+i)%2
        slots=positions(kick.split()[(j+(2 if part=='B' else 1 if part=='C' else 0))%4])
        if strip:slots=([0,10] if slow else [0,7,11])
        if tail:slots=([0,3,6] if cad else [0,6,10])
        if layer==0:
            for s in slots:d.drum(b,s,'SubKick' if slow or name=='Twin' else 'Kick',.97 if not s else .72 if s%2 else .81)
            snaps=[8] if strip or (slow and ((b//4)%3==0 or part=='C')) else [4,12]
            for s in snaps:
                if cad and s>8:continue
                d.drum(b,s,'Rim' if name=='MapFM' or strip and not slow else 'Snare',.8,-.075)
                d.drum(b,s+.041,'Clap',.295,.22)
            for s in range(0,16,4 if strip else 2):
                if cad and s>=10:continue
                d.drum(b,s,'Open' if s==[6,14][flip] and j%2 else 'Hat',.165 if s%4 else .109,-.32)
            if not strip and j in (1,3,6):
                for s in [3,7 if j==1 else 15]:d.drum(b,s,'Rim' if name!='Twin' else 'Hat',.141,.34)
            if tail and not cad:
                for s in [11,13,14.53,15]:d.drum(b,s,'Snare',.23+.052*(s-11),.21)
            if j==0 and i:d.drum(b,0,'Crash',.139,.36)
            for q,s in enumerate(slots):
                stop=slots[q+1] if q+1<len(slots) else (10 if cad else 16)
                pitch=0 if q==0 or (q+j)%3==0 else (12 if (q+i+b)%2 else 7)
                d.note(b,s,low,m+pitch,(stop-s)*(.89 if slow or strip else .716),.375 if not pitch else .289,0,.024,.021,m if pitch==12 and s>=10 else None)
            if part=='C' or strip or tail or (final and not slow):d.chord(b,0,'Pad',ch,15.9,.091,.12,.38)
            if not strip:
                for s in positions((['16b','28e','059','27a'] if name=='Tide' else ['06a','37b','069e','27c'] if glass else ['06','3a','02b','6c'] if slow else ['06b','27e','059','36b'])[j%4]):
                    if cad and s>=9:continue
                    d.chord(b,s,keys,ch,1.34 if slow else (4 if s<6 else 2.21),.102 if slow else .127,-.19,.26)
            if j in (0,1,4,6) or part=='B' or final or strip:
                for item in hooks[name][(j+i+int(part=='B'))%4].split():
                    s,h,dur=positions(item)
                    if (cad and s>=9) or (strip and s>8):continue
                    p=line[h]+(12 if part=='B' and j in (2,5) else -12 if name=='Anchor' or (slow and i%2==0) else 0)
                    d.note(b,s,lead if not strip else 'Keys',p,min(16-s,dur+.17),.181 if slow else .199,.22,.4,.012)
            if tail:scratch(d,b,.19 if name!='MapFM' else .116)
            if b%2==0:d.add(d.time(b,0),dust(d.beat*8),.049,rand(-.26,.26))
            if i in (0,3,5) and j==0:d.add(d.time(b,0),tuner(.186 if name!='Zero' else .32),.115,-.27)
        elif layer==1:
            for s in positions(counter.split()[flip]):
                if cad and s>=10:continue
                d.drum(b,s,'Conga' if name in ('Tide','Merge','Anchor') else 'Rim',.33 if s%2 else .24,-.31)
            for s in range(1,16,2 if not strip else 4):d.drum(b,s,'Shaker' if not glass else 'Hat',.17 if s%4==3 else .102,.45,.007)
            for s in ([8] if strip else [4,12]):d.drum(b,s+.029,'Clap',.342,.29)
            seq=positions(['369be','259ac','17ae','367bd'][(j+i)%4] if not glass else ['02468ace','1368bde'][flip])
            for q,s in enumerate(seq):
                if cad and s>=11:continue
                p=line[[0,2,4,1,3,2,0,1][(q+flip)%8]]-(12 if not glass else 0)
                d.note(b,s,('Clav' if not glass else 'Glass') if not strip else 'Pan',p,1.45,.17 if not glass else .108,(-1)**q*.4,.25)
            if name in ('Anchor','Zero','Twin'):
                for s in ([0,6,10] if flip else [0,3,8]):
                    d.note(b,s,'Bari' if not glass else 'Pulse',m+12,1.87,.15,.19,.16)
            if tail:d.cut(b,11.5,2.47,-1.24,.3,.172)
        else:
            # melodic counterline. Avoid doubling the base hook; last chorus restores the FM signature in Merge.
            if name=='Merge' and final and j in (2,3,4):
                for s,p,l in HOOK[0 if j==2 else j]:d.note(b,s,'Horn',p,l,.211,-.12,.28)
            else:
                for q,s in enumerate(positions(['39b','06ae','25b','068d'][(j+flip)%4])):
                    if cad and s>=9:continue
                    p=line[[2,1,0,3,1,2][q+flip]]+(12 if not slow and final and q==0 else -12 if name=='Anchor' else 0)
                    d.note(b,s,high,p,1.22 if q%2 else 2.56,.225,-.14,.36)
                    if q==1 or j in (1,5):d.note(b,s,'Stab' if not glass else 'Bell',line[q%3],1.16,.129,.27,.25,.022)
            if name=='Zero':
                for s in [0,3,6,9,12,14] if not cad else [0,3,6]:d.drum(b,s,'Rim' if s%2 else 'Snare',.239,.26)
            elif name=='Twin':
                for s in (2,6,10,14):d.drum(b,s,'Open',.135,.34)
            else:
                for s in (0,6,11):d.drum(b,s,'Conga' if name=='Tide' else 'Rim',.26,.36)
            if j in (3,7):
                d.cut(b,12,1.73,1.41,-.39,.21);d.cut(b,14,1.74,-.87,.28,.196)
            if j==0:d.drum(b,0,'Crash',.17,-.31)
def render(k):
    seed(crc32(k.encode()))
    print('writing',k,flush=True)
    d=Desk(k)
    if k in ('DropExit','CityLive'):
        from finale import close
        d.loop=False;close(d)
    else:
        g=next(s for s in tunes if k.startswith(s))
        play(d,g,layers.index(k[len(g):]))
    d.export()
if __name__=='__main__':
    for k in sys.argv[1:] or music:
        render(k);gc.collect()

