"""Fifth stop. Original material for BACKBEAT, no material inherited into old outputs."""
from pathlib import Path
import sys,gc
from zlib import crc32
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE.parent/'源件'))
import city,score
from city import *
from action import Cue,smack,drag,rind,pole
from foley import rasp,note,airy,grit,swoop,shell,body
W5=HERE/'母版'; P5=HERE/'试听'; S5=HERE/'总谱'
score.WAV=W5;score.SCORE=S5
scores={'Surge':(105,56),'Prism':(128,56)}
beds=[k+post for k in scores for post in layers]
for k,(bpm,bars) in scores.items():
    for post,target in zip(layers,[-18.76,-23.24,-23.88]):
        arr[k+post]=bpm,bars,target
score.gm.update(Skin=116,Refract=107,Gate=62,Plectrum=15)
def skin(d,h,amp=1):
    t=ts(d);p=phase(h*(1+.84*np.exp(-t/.006)+.12*np.exp(-t/.077)))
    modes=[(1,.92,.196),(1.51,.39,.111),(1.99,.31,.084),(2.18,.19,.047),(2.72,.13,.024)]
    x=sum(np.sin(p*f+.28*j)*a*dec(t,l,.0009,.024) for j,(f,a,l) in enumerate(modes))
    x+=amp*(.53*rasp(d,138,470,.023)+.26*rasp(d,750,1353,.012)+.119*rasp(d,4700,9134,.009))
    return np.tanh(x*1.67)*env(t,.00049,.022)
def ribs(d,close=False):
    x=np.zeros(n(d))
    for j in range(9):
        u=(j/9)**(1.37 if close else .81)
        t=n(u*(d-.027));q=ts(.025)
        f=1510-j*89 if close else 798+j*101
        part=note(.025,f,.004,.062,.38)*.89+rasp(.025,4270,11090,.004)*.43
        x[t:t+len(q)]+=part*(.41+u*.46)
    return unit(x+airy(d,4120 if close else 340,488 if close else 4150,0,1.21)*.19)
def patch5(k,m,d,g=1,end=None):
    if k not in ('Skin','Refract','Gate','Plectrum'):return newvoice(k,m,d,g,end)
    t=ts(d);h=freq(m)
    if k=='Skin':return skin(d,h)
    p=phase(h*(1+.008*np.exp(-t/.011)+.0028*np.sin(t*27)))
    if k=='Refract':
        v=np.sin(p+.72*np.sin(p*3.012)*np.exp(-t/.18))+.37*np.sin(p*2.007)+.29*np.sin(.996*p)+.21*np.sin(5.011*p)*np.exp(-t/.067)
        return flt(v,101,5270)*dec(t,.242,.004,.026)
    if k=='Plectrum':
        v=np.sin(p+.9*np.sin(2.008*p)*np.exp(-t/.037))+.61*sig.sawtooth(p,.79)+.31*np.sin(2.994*p)
        v+=.22*noise(t,3600,8600)*np.exp(-t/.009)
        return flt(np.tanh(1.45*v),155,6041)*dec(t,.147,.00061,.016)
    # tuned pump horn, alternating gaps in the bass answer the two heads
    ph=phase(h*(1-.068*np.exp(-t/.037)+.006*np.sin(13*t)))
    v=sig.sawtooth(ph,.24)+.47*sig.sawtooth(ph*.988,.34)+.44*np.sin(2*ph)
    return flt(np.tanh(1.81*v),67,1282)*env(t,.025,.044)*(.56+.44*np.exp(-t/.17))
score.patch=patch5
changes={
 'Surge':[
 '38m 38p 34M 36s 38m 38m 39M 33d',
 '31m 34M 38m 36s 31m 34M 39M 33d',
 '34M 36s 38m 41M 39M 38p 31m 33d'],
 'Prism':[
 '37m 32m 33M 35s 37m 40M 30m 32d',
 '30m 35s 40M 37m 33M 30m 32s 32d',
 '33M 35s 32m 37m 30m 28M 33M 32d']}
# Composed phrases: attack sixteenth (hex), MIDI pitch, duration in sixteenths.
motifs={
 'Surge':[
 '0 62 4,6 65 2,9 69 3,d 62 2','3 60 2,6 62 6,d 57 2',
 '0 65 2,3 62 2,7 60 3,b 58 4','0 60 5,7 62 2,a 67 3,e 64 2',
 '0 69 2,3 65 2,6 62 4,d 60 2','2 62 3,6 65 2,a 69 4,e 72 2',
 '0 70 4,5 67 2,8 63 4,e 62 2','0 61 2,3 64 3,7 67 1,9 61 2,e 57 2'],
 'Prism':[
 '0 73 2,3 76 1,5 80 3,a 71 2,d 68 2','2 71 2,6 75 2,9 68 4',
 '0 69 3,4 73 2,7 76 2,a 73 1,d 80 2','2 78 3,6 76 2,a 71 4,e 66 1',
 '0 68 2,3 71 2,7 73 3,b 76 3','1 80 2,5 76 2,8 75 3,c 71 3',
 '0 73 3,4 69 2,7 66 2,a 73 3,d 76 2','2 75 2,6 72 2,9 68 2,b 72 3,e 75 1']}
def phrase(s):
    for item in s.split(','):
        a,b,c=item.split();yield int(a,16),int(b),int(c)-.13
def compose(d,name,layer):
    surge=name=='Surge';d.swing=.105 if surge else .044
    for bar in range(d.bars):
        i,j=divmod(bar,8);a=j%4
        sec=('ABACBCA' if surge else 'ACBABC A'.replace(' ',''))[i];ix='ABC'.index(sec)
        root,ch,line=harmony(changes[name][ix].split()[j])
        middle=i==3 and j<4;lift=i>=5;turn=j==7;hold=turn and i in (1,3,6)
        sequence=['069d','037a','06b','038e'] if surge else ['038a','069d','027b','049e']
        ks=positions(sequence[(j+ix)%4]) if not middle else [0,10]
        if hold:ks=[0,3,6]
        if layer==0:
            # Full-range beat. Distinct gesture on frame zero.
            for s in ks:d.drum(bar,s,'SubKick' if surge else 'Kick',.95 if s==0 else .777)
            for s in ([8] if middle or surge and i in (0,4) else [4,12]):
                if hold and s>8:continue
                d.drum(bar,s,'Snare',.755 if surge else .85,-.12)
                d.drum(bar,s+.067,'Clap',.251,.19)
            for s in range(0,16,4 if middle else 2):
                if hold and s>8:continue
                d.drum(bar,s,'Open' if s==14 and a==2 else 'Hat',.157 if s%4 else .09,-.35)
            if a in (1,3):
                for s in ([3,7] if hold else [3,10,15]):d.drum(bar,s,'Rim',.127,.28)
            for q,s in enumerate(ks):
                e=ks[q+1] if q+1<len(ks) else (10 if hold else 16)
                m=root+(0 if q==0 or q%2==0 else 7 if j%2 else 12)
                d.note(bar,s,'Reese' if surge else 'Fret',m,(e-s)*(.843 if surge else .64),.329 if m==root else .249,0,.025,.018,root if m!=root else None)
            if surge:
                for q,s in enumerate(positions(['03a','68e','038b','06b'][a])):
                    if hold and s>8:continue
                    d.note(bar,s,'Skin',root+(7 if q%2 else 0),2.85,.34 if q!=1 else .251,(-1)**q*.22,.104,.016)
                if a in (0,2):
                    d.note(bar,0,'Gate',root+12,5.73,.158,-.2,.21)
            else:
                if a in (0,3):d.add(d.time(bar,0 if a==0 else 9),ribs(.184,a==3),.138,-.36 if a else .32,.14)
                for q,s in enumerate(positions(['25ad','379e','36ad','269d'][a])):
                    if hold and s>8:continue
                    d.note(bar,s,'Plectrum',line[(q+a)%4],1.68,.128,(-1)**q*.43,.214)
            if middle or sec=='C' or lift:d.chord(bar,0,'Pad',ch,15.84,.085,-.07,.46)
            if not middle:
                for s in positions((['06b','27d','069','3b'] if surge else ['16a','37b','269','07c'])[a]):
                    if hold and s>8:continue
                    d.chord(bar,s,'Keys' if surge else 'Chop',ch,2.05 if surge else 1.48,.109,-.16,.25)
            if sec=='A' and (j in (0,2,3,6) or lift):
                for s,m,l in phrase(motifs[name][j]):
                    if hold and s>=9:continue
                    d.note(bar,s,'Gate' if surge else 'Refract',m,l,.173,.19,.38,.002)
            if sec!='A' and (a in (0,2) or middle or lift):
                for q,s in enumerate([0,5,8,13] if surge else [0,3,7,10,13]):
                    if hold and s>=9:continue
                    m=line[([2,3,1,0,2] if sec=='B' else [4,1,2,3,0])[q]]
                    d.note(bar,s,'Bari' if surge and not middle else 'Glass' if middle else 'Plectrum',m+(12 if not surge and a==2 else 0),2.6 if q%2==0 else 1.4,.171,.23,.34)
            if turn:scratch(d,bar,.176)
            if j==0:d.drum(bar,0,'Crash',.151,.28)
            if a==0:d.add(d.time(bar,0),dust(2),.066,.08)
        if layer==1:
            for s in range(1,16,2 if not middle else 4):
                if hold and s>10:continue
                d.drum(bar,s,'Shaker',.129 if s%4==1 else .17,.39,.005)
            for s in (4,12):d.drum(bar,s+.039,'Clap',.301,.13)
            if surge:
                for q,s in enumerate(positions(['258be','369bdf','27ade','257ae'][a])):
                    if hold and s>10:continue
                    d.note(bar,s,'Skin',root+12+[0,7,0,5,0,7][q],1.74,.248,.34*(-1)**q,.105)
                    if s%2:d.drum(bar,s+.06,'Conga',.173,-.27)
                if turn:
                    for q in range(6):d.note(bar,12+q*.59,'Skin',root+12+q%2*7,.86,.11+.019*q,(-1)**q*.26,.13)
            else:
                for q,s in enumerate(positions(['02568adf','13679bde','03479acd','03568bde'][a])):
                    if hold and s>10:continue
                    p=line[[0,2,1,3,4,3,1,2][q]]
                    d.note(bar,s,'Plectrum',p,1.379,.141,(-1)**q*.42,.235)
                    if q in (1,4,6):d.drum(bar,s+.05,'Rim',.247,-.29)
            if j in (1,6):
                for s in (6,11):d.chord(bar,s,'Clav',ch,1.67,.081,.14,.22)
            if turn:d.cut(bar,10.21,2.06,-1.26,-.29,.158)
        if layer==2:
            # Independent counterpoint at phase change; no warning pitches or fixed attack clock.
            for q,s in enumerate(positions((['03a','269c','038b','16ae'] if surge else ['369d','037a','279d','16be'])[a])):
                if hold and s>9:continue
                m=line[([0,2,1,3] if i%2 else [2,1,3,0])[q]]
                d.note(bar,s,'Horn' if surge else 'Vox',m,1.81 if q%2 else 2.16,.184,-.16,.263)
                if q%2 or lift:d.note(bar,s,'Bari' if surge else 'Refract',m+(-12 if surge else 12),1.53,.125,.28,.273,.018)
            if surge:
                for s in [3,6,11,14] if not hold else [3,6]:
                    d.drum(bar,s,'Rim',.261,.17)
                    d.drum(bar,s+.162,'Snare',.176,-.26)
            else:
                for s in ([2,6,10,14] if not hold else [2,6]):d.drum(bar,s,'Open',.168,-.35)
                if j in (2,6):d.add(d.time(bar,8),ribs(.23,True),.186,.44,.24)
            if turn or a==2:
                d.cut(bar,10.5,1.62,.91,.38,.161)
                d.cut(bar,12.3,1.22,-1.17,-.32,.208)
            if j==0:d.drum(bar,0,'Crash',.169,.22)
def render(key):
    seed(crc32(key.encode()));print('mix',key,flush=True)
    d=Desk(key);nm=next(nm for nm in scores if key.startswith(nm))
    compose(d,nm,layers.index(key[len(nm):]));d.export()
if __name__=='__main__':
    for k in sys.argv[1:] or beds:render(k);gc.collect()
