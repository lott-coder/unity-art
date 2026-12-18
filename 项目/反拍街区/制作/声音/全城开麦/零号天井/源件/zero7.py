"""Seventh stop, the broken aerial. All arrangement and instruments original to Backbeat."""
from pathlib import Path
import sys,gc
D7=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D7.parent/'线路终场'/'源件'))
from stage5 import *
from foley5 import finish as oldfinish
import action
W7=D7/'母版';P7=D7/'试听';S7=D7/'总谱'
score.WAV=W7;score.SCORE=S7
sets={'Ascent':(115.2,48),'Crown':(144,72)}
music7=[k+l for k in sets for l in layers]
for key,(bpm,bars) in sets.items():
    for l,vol in zip(layers,[-19.14,-23.38,-24.03] if key=='Ascent' else [-18.61,-23.27,-23.82]):
        arr[key+l]=bpm,bars,vol
score.gm.update(Mast=85,Vault=52,Relay=98,Valve=38,Shards=14)
def patch7(k,m,d,g=1,end=None):
    if k not in ('Mast','Vault','Relay','Valve','Shards'):return patch5(k,m,d,g,end)
    h=freq(m);t=ts(d)
    p=phase(h*(1+.003*np.sin(23*t)+.009*np.exp(-t/.016)))
    if k=='Mast':
        x=.61*np.sin(p+.84*np.sin(1.999*p)*np.exp(-t/.108))+.22*np.sin(3.005*p)+.25*np.sin(1.008*p)+.12*np.sin(4.021*p)
        return flt(x,137,2410)*dec(t,.39,.006,.044)
    if k=='Shards':
        x=.4*np.sin(2.016*p)*np.exp(-t/.07)+.69*np.sin(p)+.32*np.sin(3.87*p)*np.exp(-t/.037)
        return flt(x+.108*noise(t,6300,10900)*np.exp(-t/.007),267,8600)*dec(t,.126,.002,.043)
    if k=='Vault':
        # Artificial ensemble. Individual mouths move from dark /u/ to open /a/.
        v=np.clip(t/.209,0,1)
        p=phase(h*(1-.031*np.exp(-t/.025)+.004*np.sin(29*t)*v))
        y=sum(sig.sawtooth(p*r+rand(0,.65),.071+i*.029) for i,r in enumerate([1,.991,1.007,1.003,.997]))*.26
        y+=.056*noise(t,638,5200)
        z=flt(y,280,643)*(1-v)+flt(y,568,917)*v+.55*flt(y,955,1397)+.24*flt(y,1980,2630)
        return np.tanh(2.73*z)*env(t,min(.044,d/3),min(.106,d*.44))
    if k=='Valve':
        p=phase(h*(1+.28*np.exp(-t/.019)+.003*np.sin(t*24)))
        y=.92*np.sin(p)+.34*np.sin(2*p)+.41*sig.sawtooth(p*2.011,.25)+.26*sig.sawtooth(p*1.986,.28)
        y+=.26*sig.sawtooth(p*3,.18)*np.exp(-t/.137)
        return flt(np.tanh(y*1.75),30,990)*dec(t,1.25,.0025,.033)
    # Sequenced rotary gate, confined to lower mids
    x=sig.sawtooth(p*.989,.24)+.79*sig.sawtooth(p*1.009,.23)+.65*np.sin(p*2.006)
    return flt(np.tanh(x*1.82),89,1268)*env(t,.011,.052)*(.77+.23*np.cos(t*30.15))
score.patch=patch7
ascChanges=['34m 37M 32M 39s 34m 37M 36m 29m','37M 39s 36m 29m 34m 32M 37M 36d','29m 30M 29p 39m 37M 34m 36s 36d']
crownChanges=['29p 30M 29m 36d 29m 32m 30M 36d','34m 29m 39m 30M 37M 34b 36s 36d','30M 29p 30M 29p 32m 30M 36d 36d']
ascHooks=['0 65 3,4 68 2,7 72 4,c 70 3','0 68 3,6 65 1,8 63 4,e 61 2',
 '1 63 2,3 67 2,6 68 3,b 72 3','2 70 3,6 68 2,9 65 2,c 63 3',
 '0 58 4,6 61 2,9 65 4,e 68 1','3 68 3,7 72 2,a 73 4',
 '2 72 3,7 70 2,b 67 3','0 65 6,8 60 3,e 63 2']
# Radio ident played backwards and interrupted by chromatic commands.
orders=['0 53 4,6 58 3,a 56 2,d 60 2','1 61 3,6 58 2,9 54 4',
 '0 65 5,6 60 3,a 56 2,e 53 2','0 55 2,3 61 2,6 60 2,9 52 4',
 '0 53 2,3 56 2,6 58 2,8 60 3,d 65 3','0 63 2,5 59 3,9 56 4',
 '0 58 4,6 54 2,8 61 4,d 58 2','0 60 8,a 61 2,d 60 2']
def ascent(d,l):
    d.swing=.102
    for b in range(48):
        i,j=divmod(b,8);a=b%4
        verse=[0,1,0,2,1,2][i];m,ch,ns=harmony(ascChanges[verse].split()[j])
        gap=(j==7 and i%2==1);lost=i==3 and j<4
        if l==0:
            for s in ([0,10] if lost else positions(['069e','037a','068b','03a'][a])):
                if gap and s>8:continue
                d.drum(b,s,'Kick',.907 if s==0 else .726)
            for s in ([8] if lost else [4,12]):
                if gap and s>8:continue
                d.drum(b,s,'Rim' if lost else 'Snare',.742,-.061)
                d.drum(b,s+.044,'Clap',.28,.24)
            for s in range(0,16,4 if lost else 2):d.drum(b,s,'Open' if a==2 and s==14 else 'Hat',.152 if s%4 else .107,-.33)
            for s,p,dur in [(0,0,5.52),(6,12,1.21),(9,7,2.45),(13,0,2.74)] if b%2==0 else [(0,0,2.44),(3,7,2.34),(7,0,5.38),(14,12,1.91)]:
                if gap and s>8:continue
                d.note(b,s,'Fret',m+p,dur,.33 if not p else .268,0,.023,.018)
            for s in [0,6,11] if a in (0,2) else [2,7,14]:
                if lost and s>4:continue
                d.chord(b,s,'Keys' if verse!=2 else 'Chop',ch,3.83 if s<7 else 1.83,.131,-.17)
            if j>=5 or i in (1,3,5):d.chord(b,0,'Pad',ch,15.95,.089,.12,.38)
            if verse==0 and (j in (0,1,4,6) or i==2):
                for s,p,dur in phrase(ascHooks[j]):d.note(b,s,'Mast',p,dur,.189,.23,.33)
            if verse and j%4!=3:
                for q,s in enumerate(positions(['06ad','369b','27be','037a'][a])):
                    p=ns[[0,2,1,3][q]]+(12 if i in (1,4) and q==1 else 0)
                    d.note(b,s,'Mast' if not lost else 'Shards',p,2.83,.184,.18,.37)
            if j==0:d.add(d.time(b,0),tuner(.248),.107,-.24)
            if b%4==0:d.add(d.time(b,0),dust(2.58),.062,.28)
            if j==7:scratch(d,b,.161)
        elif l==1:
            for s in range(1,16,2):d.drum(b,s,'Shaker',.149 if s%4==3 else .082,.38)
            for s in positions(['237be','36ae','257ae','369cf'][a]):d.drum(b,s,'Conga' if s%2 else 'Rim',.231,-.29)
            for q,s in enumerate(positions(['36ab','269e','247b','269d'][a])):
                d.note(b,s,'Clav',ns[(q+j)%4],1.47,.17,(-1)**q*.27)
            for s in (4,12):d.drum(b,s+.043,'Clap',.326,.13)
            if j==7:d.cut(b,8,2.06,-1.19,.29,.151)
        else:
            for q,s in enumerate(positions(['037a','168c','369d','038b'][a])):
                d.note(b,s,'Relay' if i>=3 else 'Bari',ns[[0,2,1,3][q]]-12,2.13,.186,-.2,.21)
                d.note(b,s+.089,'Shards',ns[[3,1,2,4][q]],1.54,.121,.35,.36)
            if j in (0,4):d.drum(b,0,'Crash',.191,.31)
            for s in [3,7,10,14]:d.drum(b,s,'Rim',.173,.24)
            if j==7:d.cut(b,12,2.62,1.25,-.29,.192)
def crown(d,l):
    d.swing=.044
    for b in range(72):
        i,j=divmod(b,8);a=j%4
        verse=[0,1,0,2,1,2,0,1,0][i]
        m,ch,ns=harmony(crownChanges[verse].split()[j])
        held=(i in (2,5,8) and j==7);silence=(i==4 and j<3)
        down=(i in (0,3,6) and j<4) or silence
        kicks=positions(['0368d','06ab','038be','0369e'][(a+verse)%4])
        if down:kicks=positions(['06b','03a','069','07b'][a])
        if held:kicks=[0,3,6]
        if l==0:
            for q,s in enumerate(kicks):
                d.drum(b,s,'SubKick',.948 if not s else .764)
                end=kicks[q+1] if q+1<len(kicks) else (9 if held else 16)
                oct=7 if q==2 and not down else 12 if q%2 and b%3==1 else 0
                d.note(b,s,'Valve',m+oct,(end-s)*(.92 if down else .785),.339 if not oct else .269,0,.016,.029)
            for s in [8] if down else [4,12]:
                if held and s>8:continue
                d.drum(b,s,'Snare',.817,-.08)
                d.drum(b,s+.061,'Clap',.331,.22)
            for s in range(0,16,4 if silence else 2):
                if held and s>8:continue
                d.drum(b,s,'Open' if s==6 and a==1 else 'Hat',.192 if s%4 else .116,-.32)
            # 3+3+2 mechanical responses displace the snare without an alarm timbre.
            for q,s in enumerate(positions(['0368be','0368ae','0368be','038b'][a])):
                if (held or silence) and s>7:continue
                d.note(b,s,'Skin',m+12+(7 if q%3 else 0),1.86,.212 if q%3 else .29,.173*(-1)**q,.071)
            if not silence:
                for s in positions(['06','3b','08b','39'][a]):
                    if held and s>8:continue
                    d.chord(b,s,'Relay',ch[:3],1.83,.103,-.17,.211)
            if j%2==0 or i>=6 or silence:
                if verse==0:
                    for s,p,dur in phrase(orders[j]):
                        if held and s>=9:continue
                        d.note(b,s,'Vault',p,dur,.236,.23,.34)
                        if i>=6:d.note(b,s,'Gate',p-12,dur,.116,-.19,.15)
                else:
                    for q,s in enumerate(positions('069c' if not silence else '08')):
                        p=ns[[1,3,2,0][q]]-12
                        d.note(b,s,'Vault',p,3.66 if not silence else 7.94,.231,.15,.47)
            if j in (3,7) or silence:d.chord(b,0,'Pad',ch,12.5,.094,.16,.46)
            if j==0:d.drum(b,0,'Crash',.157,.15)
            if j in (3,7):d.cut(b,10,1.82,-1.25,-.23,.204)
            if j==7 and not held:d.cut(b,13,2.28,1.11,.23,.191)
            if held:d.add(d.time(b,12),tuner(.233),.113,.24)
        elif l==1:
            for s in range(1,16,2):
                if held and s>8:continue
                d.drum(b,s,'Shaker',.132 if s%4 else .105,.37)
            for q,s in enumerate(positions(['02578bd','0369ce','257ad','0368ac'][a])):
                if held and s>8:continue
                d.drum(b,s,'Rim' if q%2 else 'Conga',.218,-.3)
                d.note(b,s,'Plectrum',ns[(q+a)%4],1.293,.134,(-1)**q*.38,.164)
            for s in [8] if down else [4,12]:d.drum(b,s+.08,'Clap',.348,.25)
            if j in (1,4,7):
                for s in [0,3,6]:d.note(b,s,'Bari',m+12,1.97,.165,-.17,.14)
            if j==7:
                for q in range(6):d.drum(b,10+q*.84,'Snare',.172+.034*q,.22)
        else:
            # The massed answer completes the interrupted ident; it never predicts a hit.
            for q,s in enumerate(positions(['038b','16ad','069d','037a'][a])):
                if held and s>=9:continue
                p=ns[[2,3,1,0][q]]
                d.note(b,s,'Horn' if j%2 else 'Stab',p,1.87,.171,-.192,.222)
                d.note(b,s+.11,'Vault',p-12,2.56,.174,.277,.31)
                if q==1 or i>=6:d.note(b,s+.16,'Shards',p+12,1.14,.093,.44,.259)
            for s in ([3,6] if held else [3,6,10,14]):
                d.drum(b,s,'Rim',.233,.19)
                d.drum(b,s+.13,'Snare',.165,-.29)
            if j==0:d.drum(b,0,'Crash',.164,-.26)
            if j in (2,6):d.cut(b,11.2,2.71,-1.14,.32,.166)
def render(k):
    seed(crc32(k.encode()));print('rendering',k,flush=True)
    d=Desk(k);nm='Ascent' if k.startswith('Ascent') else 'Crown'
    (ascent if nm=='Ascent' else crown)(d,layers.index(k[len(nm):]))
    d.export()
if __name__=='__main__':
    for k in sys.argv[1:] or music7:render(k);gc.collect()
