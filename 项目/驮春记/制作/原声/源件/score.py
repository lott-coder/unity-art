"""印制 6/8 配乐。每格为八分音符，音高 MIDI/格数，x 表休止，| 为小节。
同名分谱置于 MIDI 目录。只读环境声参与既有双轨播放器用的轻铺底。"""
from loom import *
import beds,shutil
import mido,sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
# bass, lower and upper inversions
voicings={
 'D':(38,50,57,62,66,69,76),'B':(35,47,54,62,66,69,74),
 'G':(31,50,55,59,62,69,74),'A':(33,52,57,61,64,69,71),
 'S':(33,52,57,62,64,69,74),'E':(40,52,55,59,64,66,71),
 'F':(42,49,54,57,61,64,69),'C':(36,48,55,59,64,67,74),
 'J':(42,50,57,62,66,69,74),'K':(35,47,54,59,64,66,71),
 'H':(31,50,55,59,64,67,71),'L':(33,52,57,62,66,69,74)}
# Eight-bar phrases. The bird-call leaves E hanging above D.
phrases={
'call': ('DGJS BGES','69 71 74/3 78|76/4 x/2|x/2 69 66/2 64|62/3 x/3|66/2 69 71/2 74|71/4 69 66|64/3 66/2 62|64/4 x/2'),
'snow': ('BGDL EGBS','x/3 66 69 71|74/3 71/2 69|66/5 x|x/6|64/2 66 67 71/2|69/3 67/2 64|66/2 62 59/3|x/3 64/3'),
'coal': ('GEBD GJEK','x/6|59/2 64 66/3|x/3 62 66 69|74/5 x|71/3 69/2 67|66/2 62 57/3|59 62 66/3 64|64/4 x/2'),
'ice': ('KCGE BJES','x/2 71/2 78 76|74/4 x/2|x/3 67 69 71|76/4 x/2|x 74 71/2 69 66|69/4 x/2|64/3 59/2 62|64/3 x/3'),
'well': ('DGEA JGBS','74/2 76 78/2 81|79 78 76 74/2 71|67/2 71 76/2 74|73/3 69/2 x|x 66 69 74/2 78|76/2 74 71/3|66 69 71 74/2 71|69/4 x/2'),
'wake': ('GBJA HEAS','71 74 79/2 78 76|78/3 x 74 71|69/2 66 62/2 66|64/5 x|67 71 76 79/2 78|76/2 74 71 69 67|69/2 73 76/2 78|76/4 x/2'),
'ferry':('EGDJ BGSA','x 64 67 71/2 74|71/3 69 67 64|66 69 74 78/2 76|74/3 x/3|x/2 66 71 74 78|79/2 78 76/2 74|76/3 69/2 64|69/4 x/2'),
'wind': ('GDBA EGJS','x 71 74 79/2 78|76 74 69 74/3|x 66 69 71/2 74|73/2 69 64/3|67 71 76 78/2 76|79/3 78 76 74|78/4 74 69|76/3 x/3'),
'high': ('BGEA DJGA','78/3 81/2 78|79/4 74 71|76/3 74/2 71|69/5 x|74 76 78 81/2 86|85/2 81 78/2 76|79/3 78 76 74|73/3 69/2 x'),
'kite': ('DJGB EGAS','x 69 74 78 81 78|76/2 74 69/2 66|67/2 71 74 79 78|78/2 74 71/3|x 67 71 76/2 78|79/2 76 74 71 69|73/3 69 71 73|76/3 x/3'),
'star': ('KCGD EGBS','71/5 x|x/2 79 76/2 74|71/2 69 67/2 71|69/3 x/3|x/3 64 67 71|76/3 74/2 71|66/5 x|x/6'),
'halo': ('HEBJ CGES','x/3 76 79 83|78/2 76 71/3|74/4 71 69|66/4 x/2|67/2 71 76/3|x 74 71 69/2 67|64/3 59 62 66|64/5 x'),
'hunt': ('BGBS BGEF','71/2 74 78/2 74|79/3 78 76 74|71/2 66 69 71 74|76/3 x 69 76|78/2 74 71/2 69|67 71 74 79/3|76/2 74 71 69 67|66/4 x/2'),
'cross':('BAGF EGAS','x 66 71 74/2 71|73/3 76/2 73|74/2 71 69 67 64|66/3 61/2 x|64 66 67 71/2 74|79/2 78 76/2 74|73 69 64 69/2 73|76/4 x/2'),
'deer': ('KBGE BKCF','59/2 66 64/2 59|62/3 x 66 69|71/2 74 79/2 78|76/4 74 71|66/2 71 74/3|76/2 78 83/2 81|79 76 74 71/2 67|66/3 x/3'),
'storm':('BCGB EJGF','78 74 71 78 74 71|79/2 76 74/2 71|74 71 67 69 71 74|78/3 74/2 x|76 71 67 76 78 79|81/2 78 74/2 69|67 71 74 76/2 74|73/3 69/2 66'),
'home': ('DGJA BHEA','74/2 69 66/2 62|67/3 69 71 74|78/2 76 74/2 71|73/3 69/2 x|71 74 78 81/2 78|79/2 76 74 71 67|64/2 67 71/2 74|73/4 x/2'),
# Only heard in the town after the ending.
'answer':('DGDS DGES','69 71 74/3 78|76/3 71/2 69|74/5 x|x/3 64 66 69|74 76 78 81/2 78|79/2 76 74/2 71|69/2 67 66/2 62|64/4 x/2')}
# seconds per quaver, phrase / soloist / octaves
songs={
 'Winter':(.375,'call.felt snow.flute coal.qin call.flute ice.harp'),
 'Stage1':(.30,'well.qin call.flute ferry.bamboo snow.alto wake.flute'),
 'Stage2':(.25,'wind.flute kite.silk high.reed call.qin kite.flute wake.silk'),
 'Stage3':(.4,'ice.glass star.flute call.harp halo.alto'),
 'Battle':(.2,'hunt.silk cross.alto kite.qin hunt.reed call.silk cross.flute'),
 'Boss':(.20,'deer.alto hunt.qin storm.alto cross.reed deer.harp call.flute hunt.alto storm.qin'),
 'BossHalf':(.20,'deer.reed hunt.alto storm.silk cross.flute deer.qin call.alto hunt.reed storm.alto'),
 'Return':(.3125,'home.qin snow.flute call.silk wake.alto well.flute'),
 'Spring':(.3125,'answer.flute home.silk well.reed wind.qin wake.flute coal.harp')}
programs=dict(felt=0,harp=46,qin=107,silk=24,bass=32,bow=48,alto=41,flute=77,reed=71,
              bamboo=12,bell=14,glass=10,dulc=15,choir=52,deep=116,stick=115,skin=116,rim=116,husk=119)
perc=dict(stick=76,skin=47,deep=36,rim=50,husk=70)
class Band(Tape):
    def __init__(self,name):
        self.unit,parts=songs[name]
        self.parts=parts.split()
        self.name=name
        self.notes=defaultdict(list)
        self.cache={}
        super().__init__('JourneyAudio/'+name,len(self.parts)*48*self.unit,True)
    def play(self,k,z,n,length,v,pan,loose=.009):
        s=self.unit*length
        p=z*self.unit+u(-loose,loose)
        v=v*u(.91,1.07)
        ident=(k,n,length, int(u()*2) if k in ('flute','reed','alto') else 0)
        if ident not in self.cache:self.cache[ident]=voice(k,n,s,u(.83,1.11))
        self.put(self.cache[ident],p,v,pan+u(-.04,.04))
        self.notes[k].append((max(0,round(480*p/self.unit)),round(length*480),n,min(124,int(20+v*155))))
    def midi(self):
        mid=mido.MidiFile(ticks_per_beat=960)
        meta=mido.MidiTrack()
        meta.extend([mido.MetaMessage('time_signature',numerator=6,denominator=8),
                     mido.MetaMessage('set_tempo',tempo=round(2e6*self.unit))])
        mid.tracks.append(meta)
        for j,x in enumerate(self.parts):meta.append(mido.MetaMessage('marker',text=x,time=23040 if j else 0))
        end=23040*len(self.parts)
        meta.append(mido.MetaMessage('end_of_track',time=23040))
        c=0
        for k,ev in self.notes.items():
            tr=mido.MidiTrack()
            tr.name=k
            chan=9 if k in perc else c
            if chan!=9:
                tr.append(mido.Message('program_change',program=programs[k],channel=chan))
                c+=1
                if c==9:c+=1
            last=0
            ordered=[]
            for a,b,n,v in ev:
                ordered.extend([(a,1,perc.get(k,n),v),(min(end,a+b),0,perc.get(k,n),0)])
            for a,on,n,v in sorted(ordered):
                tr.append(mido.Message('note_on' if on else 'note_off',time=a-last,channel=chan,note=n,velocity=v))
                last=a
            tr.append(mido.MetaMessage('end_of_track',time=end-last))
            mid.tracks.append(tr)
        dest=P/'MIDI'/(self.name+'.mid')
        dest.parent.mkdir(exist_ok=True)
        mid.save(dest)
    def arrange(self):
        p=self.play
        name=self.name
        fast=name in ('Battle','Boss','BossHalf')
        summit=name=='Stage3'
        cold=summit or name=='Winter'
        boss=name.startswith('Boss')
        phase=name=='BossHalf'
        for j,part in enumerate(self.parts):
            theme,solo=part.split('.')
            ch,mel=phrases[theme]
            ch=ch.replace(' ','')
            quiet=theme in ('coal','star','snow') or (boss and j==4)
            air=solo in ['flute','reed','alto']
            for bar,pattern in enumerate(mel.split('|')):
                b=j*48+6*bar
                chord=voicings[ch[bar]]
                root,L,Q,U,V,W,X=chord
                f=0
                for token in pattern.split():
                    pitch,_,count=token.partition('/')
                    n=int(count or 1)
                    if pitch!='x':
                        note=int(pitch)
                        octave=-12 if (solo=='alto' or (solo=='reed' and theme=='high')) else 0
                        peak=.30 if air else (.358 if fast else .421)
                        amp=peak*(.89 if solo=='glass' else 1)*(.85 if n==1 else 1)*(1.14 if f==0 else 1)
                        p(solo,b+f,note+octave,n*(.91 if air else 1.04),amp,-.06 if j%2 else .06)
                        if (fast and (bar>4 or phase) or name=='Spring' and j in (0,4)) and (f==0 or n>=2):
                            p('dulc' if air else 'alto',b+f,note-(0 if air else 12),n*.96,.135,.29)
                        if n>=3 and (j+bar)%3==1 and solo!='glass':
                            p('glass' if cold else 'harp',b+f+.018,note+12,n,.07,-.53)
                        if (n>=3 and bar in (0,2,4,6) and air and not fast and note>65):
                            p(solo,b+f-.18,note-2,.18,.105,-.03)
                    f+=n
                assert f==6,(theme,bar,f)
                # Breath and bowed voices, with rests at phrase ends
                power=.78 if quiet else 1
                if (not quiet or bar%2==0) and (j!=0 or not cold or bar>=2):
                    p('choir' if summit else 'bow',b,L,5.86,.125*power,-.31)
                    if (bar+j)%4!=3:p('bow',b+.09,U,5.81,(.103 if not fast else .14)*power,.4)
                    if (j%2 or phase) and bar!=7:p('bow',b+.1,V,5.73,.083,-.57)
                p('bass' if not cold else 'felt',b,root,4.98,.31 if fast else .223,.02)
                if fast and not quiet:
                    p('alto',b,root+12,1.36,.22,-.17)
                    p('bass',b+3,root+(12 if bar in (1,3,7) else 0),2.3,.21,0)
                    if j%2 or phase:
                        for off in (2,3.5,5):
                            p('alto',b+off,root+12 if off!=3.5 else Q,.74,.125,.19)
                # Ostinati vary by place and by part
                if cold:
                    picking=[[1,0,3,0,4,0],[2,0,0,5,4,0],[1,2,0,3,0,5],[1,0,0,0,0,0]][(bar+j)%4]
                    inst='harp' if j%2==0 else 'felt'
                elif fast:
                    picking=[[1,2,3,2,4,2],[1,3,0,2,4,5],[1,0,3,2,0,4],[2,1,2,4,3,2]][(bar//2+j)%4]
                    inst='qin' if boss else 'silk'
                elif name=='Stage2':
                    picking=[[0,3,4,0,3,5],[1,0,2,3,4,3],[1,0,4,3,0,2],[0,3,2,4,5,0]][(j+bar)%4]
                    inst='silk' if j%2==0 else 'harp'
                else:
                    picking=[[1,2,4,3,5,2],[1,0,3,4,0,3],[2,3,4,5,4,3],[1,0,2,3,0,5]][(j+bar)%4]
                    inst='harp' if j%2==0 else 'qin'
                for i,m in enumerate(picking):
                    if not m or (quiet and i%2 and bar%2) or (i>=3 and bar==7 and j%2):continue
                    p(inst,b+i,chord[m],2,.14*(1.2 if i%3==0 else .8)*power,-.41)
                    if m>=3 and i==3 and not cold:
                        p('silk',b+3.05,Q,1.44,.103,.48)
                        p('silk',b+3.14,U,1.35,.092,.48)
                if summit and bar in (1,4,7):
                    p('glass',b+3.75,X+12,2,.098,.53)
                if name=='Stage1':
                    for d,h in [(1.52,U),(4.47,V)]:
                        if (j+bar)%3:p('bamboo',b+d,h+12,.58,.089,.39)
                if bar in (1,3,7) and (not quiet or bar==7):
                    for off,h in zip([3,4.0,5.0],([U,Q,L] if bar==3 else [Q,U,V])):
                        p('qin' if cold else ('bamboo' if fast else 'felt'),b+off,h,.95,.136,.47)
                if not cold and (not quiet or phase):
                    if fast:
                        for off in ([0,2,3.5,5] if phase else ([0,3,5] if bar%2 else [0,3])):
                            p('deep',b+off,36 if off==0 else 41,1,.60 if off==0 else (.345 if phase else .29),0)
                        for off in ([1,2.5,4,4.5,5.5] if phase or bar==7 else [1.5,4]):
                            p('skin',b+off,50 if off<=3 else 46,.7,.235 if phase else .186,.32)
                        if boss and bar%2==0:p('rim',b+2,55,1,.264,-.29)
                    elif bar!=7:
                        p('skin',b,42,1,.164,.08)
                        p('stick',b+3,77,1,.086,.31)
                    for i in range(6):
                        if not fast and (i%3!=2 or j%3==1):continue
                        p('husk',b+i+.01,60,.6,.039 if i%3 else .059,-.34)
                        if (phase or name=='Stage2') and i in (2,4):p('stick',b+i+.5,71,.35,.069,.4)
        self.midi()
        self.cache.clear()
        self.print(peak=-4.2,lu=-21.7 if fast else -21.1,wet=.172 if fast else (.347 if cold else .229),rt=3.22 if cold else (1.46 if fast else 2.15))
        if name in beds.layers:
            beds.D.mkdir(exist_ok=True)
            shutil.copyfile(OUT/(self.key+'.wav'),beds.D/(name+'.wav'))
def render(name):
    Band(name).arrange()
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:list(pool.map(render,sys.argv[1:] or list(songs)))

