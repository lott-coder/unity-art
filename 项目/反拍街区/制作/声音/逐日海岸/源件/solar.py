"""BACKBEAT / Chasing sunlight. Original music for the second city. No sampled material."""
from pathlib import Path
import sys,gc,os
DAY=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(DAY.parent/'全城开麦/零号天井/源件'))
from zero7 import *
from functools import lru_cache
A=DAY/'母版';P=DAY/'试听';M=DAY/'总谱'
score.WAV=A;score.SCORE=M
stages='Sunpier Market Ridge Sail Surf Depot Bloom Parade Corona'.split()
names='朝阳栈桥 盐风市集 风机山道 彩帆船坞 浪池乐园 云轨车库 日镜花田 追日大道 日冕剧场'.split()
# Each theme has two or three 8-bar heads, an independent set of kick and bass grooves, melodic cells in local harmony,
# and separate instrumentation. Use slashes for call + response, sixteen positions per bar in hexadecimal.
tunes={
'Dawn':(100,'ABACBA',.128,'StringsEP Breeze Bass Chime Horn','029b 06ae 037b 068d','069c 037ad','036b 27d',
'296 296 34M 36s 38m 33m 31m 36d/34M 33m 38m 29M 34M 31m 32M 36s/38m 36M 34M 29p 31m 33m 34M 36s',
'023 312 644 a33 e21/132 524 923 c14/012 343 632 823 b02/623 a11 b24'),
'Bazaar':(108,'AABCAB',.178,'Chop MarketReed Fret Clav Bari','037a 069c 038b 026ae','037ac 0269e','369c 26ad',
'346 39s 34M 36m 37M 39s 34m 41d/39m 32s 37M 41s 39m 37M 36b 41d/34m 34m 37M 39s 29m 30M 36d 41d',
'012 332 623 942 b12/231 322 602 831 c23/032 321 533 943 c11/341 623 901 b33 e21'),
'Turbine':(120,'ABCACBA',.056,'StringsEP Rotor Fret Bell Reed','049e 026ac 046b 038e','0469e 037ac','26ae 27be',
'32M 39s 41m 37M 32M 35M 34m 39s/37M 39M 36m 41m 37M 36m 34m 39s/41m 39s 37M 39s 32M 34m 36m 39d',
'002 224 643 833 a24/113 421 633 943 c23/022 233 553 832 a24/033 612 923 c04'),
'Regatta':(112,'ABACBCA',.114,'Palm Pan Bass StringsEP Horn','0369 06bd 038a 029c','0369d 06be','269e 36ad',
'31m 36s 296 38d 31m 36s 34M 29M/34M 36s 38m 29M 34M 33m 31m 36s/38m 34M 33m 38m 39M 34M 31m 36d',
'024 631 843 a21 c14/312 633 944 b21 e11/142 322 541 623 802 c33/623 b11 c04'),
'Splash':(128,'ABCBACBA',.078,'Chop Drip Bass Pan Stab','048c 048ac 047bc 0468c','0368be 049be','26ae 269e',
'36M 41M 33m 31s 36M 41M 38m 31s/33m 38m 31s 36M 41M 38m 40m 33d/41M 40m 38m 36M 34M 33m 38m 31d',
'031 212 441 633 812 a43/222 542 712 933 d21/021 131 242 643 a32 e11/242 632 923 b11 d02'),
'Skyrail':(140,'ABCABACA',.042,'Relay Neon Reese Plectrum Gate','036b 038ad 069b 0238e','036ab 038ae','036b 29ad',
'30m 30m 37M 36d 30m 30m 32s 29d/37M 32s 30m 29d 30m 34m 36b 29d/34m 37M 32M 30m 39m 37M 36d 29d',
'042 012 223 612 831 b24/023 333 713 a22 d31/002 331 543 721 b32/103 621 742 933 c02'),
'Solstice':(115.2,'ABACBA',.101,'StringsEP Chime Fret Palm Vox','069d 048b 036a 027b','06ae 038bc','06b 37c',
'37M 36m 34m 32M 37M 39M 36m 41m/34m 39s 32M 41m 34m 39s 32M 32s/41m 36m 37M 39M 41m 34m 36m 36s',
'024 344 823 c13/123 544 933 d22/033 623 813 b04/312 644 b23 e12'),
'Carnival':(120,'ABCBACA',.134,'Palm Horn Fret Vox Bari','0368c 048ab 037ad 068b','0368be 048ad','36be 037a',
'296 34M 296 36s 38m 31m 34M 36d/34M 36M 33m 38m 34M 36s 296 29s/39M 34M 296 38m 31m 33m 34M 36d',
'021 321 632 843 c22/332 623 a02 b14/001 331 623 942 c21 e11/043 632 a24'),
'Helio':(144,'ABACBCABA',.028,'Relay Eclipse Valve Chime Horn','0368b 037ad 069be 048ab','0368bd 038ad','03a 26be',
'29p 29p 30M 36d 29m 37M 30M 36d/34m 39s 32M 37M 30m 34b 36s 36d/41m 30M 41m 30M 37M 36d 29m 36d',
'024 631 731 943 c02/003 342 612 833 b24/024 331 622 a32 d21/013 622 832 b03'),
'DayFM':(96,'ABA',.15,'StringsEP Palm Bass Clav Horn','069b 037a 06ad 029b','069c 037a','06b 27b',
'29M 38m 34M 36s 33m 38m 31m 36s/34M 33m 31m 296 34M 36s 29M 29M',
'024 643 a34/323 844 a24/012 331 643 b14/623 a11 c03')
}
stems=[k+l for k in list(tunes)[:9] for l in layers]
music=stems+['DayFM','SunLive']
for k,(tempo,parts,*_) in tunes.items():
    for end,target in zip(layers,(-18.97,-23.35,-23.94) if k!='Helio' else (-18.58,-23.22,-23.68)):
        arr[k+end]=(tempo,len(parts)*8,-19.94 if k=='DayFM' else target)
arr['SunLive']=(112.5,16,-16.9)
score.gm.update(StringsEP=4,Palm=26,Drip=11,MarketReed=71,Chime=14,Rotor=80,Eclipse=61,Breeze=73,Neon=81)
def voice(k,m,d,g=1,end=None):
    if k not in ('StringsEP','Palm','Drip','MarketReed','Chime','Rotor','Eclipse','Breeze','Neon'):return patch7(k,m,d,g,end)
    t=ts(d);f=freq(m)
    p=phase(f*(1+.023*np.exp(-t/.015)+.005*np.sin(31*t)*np.clip((t-.053)*7,0,1)))
    if k=='StringsEP':
        x=.64*np.sin(p+.83*g*np.sin(p*3.002)*np.exp(-t/.24))+.41*np.sin(1.004*p)+.23*np.sin(2.002*p)+.18*np.sin(4.02*p)*np.exp(-t/.098)
        return np.tanh(x)*dec(t,.793,.003,.062)
    if k=='Palm':
        v=sum(np.sin(p*i*(1+i*i*.000043)+.3*i)*np.sin(i*pi*.276)/(i**.91)*np.exp(-t*(2.74+i*1.73)) for i in range(1,10))
        return flt(v+.113*noise(t,893,5342)*np.exp(-t/.009),137,3900)*env(t,.001,.048)
    if k=='Drip':
        x=np.sin(p+.61*np.sin(2.006*p)*np.exp(-t/.056))+.25*np.sin(1.997*p)
        return (x+.29*np.sin(phase(f*(1.01+.72*np.exp(-t/.024)))))*dec(t,.129,.002,.052)
    if k=='Chime':
        x=sum(np.sin(p*r)*a*np.exp(-t*k) for a,r,k in [(1,1,3),(.32,2.006,6),(.17,3.024,9),(.119,5.89,19)])
        return x*env(t,.003,.065)
    if k=='Breeze':
        y=np.sin(p+.16*np.sin(p*1.006))+.184*np.sin(p*2.019)+.12*noise(t,592,3100)
        return y*env(t,.026,.066)*(.71+.29*np.cos(22*t))
    if k=='MarketReed':
        y=.56*sig.sawtooth(p,.28)+.515*np.sin(p+.62*np.sin(p*2.003))+.3*np.sin(p*.994)
        return flt(y+.073*noise(t,1112,4819),110,2082)*dec(t,.34,.014,.047)
    if k=='Rotor':
        x=.56*np.sin(p)+.31*sig.sawtooth(p*1.008,.66)+.32*np.sin(2.007*p)
        return x*env(t,.009,.05)*(.81+.19*np.cos(t*34))*np.exp(-t/.49)
    if k=='Neon':
        x=.47*sig.sawtooth(p*1.01,.07)+.51*sig.sawtooth(p*.992,.17)+.47*np.sin(2*p)
        return flt(np.tanh(1.94*x),140,2391)*dec(t,.135,.002,.031)
    # A brass section fanning open around a low unison, leaving 1.5-4 kHz to alarms.
    x=sum(sig.sawtooth(p*q,.125+.035*j) for j,q in enumerate([.995,1,1.003,2.008,1.508]))*.371
    return flt(np.tanh(x*2.1),95,1259)*env(t,.019,.046)*(.77+.23*np.cos(t*22))
score.patch=voice
@lru_cache(400)
def fixed(k,m,d):return voice(k,m,d)

def play(d,k,l):
    bpm,parts,sw,inst,kicks,lows,chops,changes,lyrics=tunes[k]
    keys,lead,low,counter,brass=inst.split();d.swing=sw
    menu=k=='DayFM';boss=k=='Helio';train=k=='Skyrail';street=k in ('Bazaar','Carnival')
    for b in range(d.bars):
        i,j=divmod(b,8);a=j%4;v=ord(parts[i])-65
        m,ch,ns=harmony(changes.split('/')[v].split()[j])
        middle=i==len(parts)//2 and j<4;last=i==len(parts)-1
        stop=j==7 and (i%2==1 or last)
        halftime=(train and i%2==0) or (boss and j<4 and i in (0,3,6)) or middle
        def run(q):return [s for s in positions(q) if not stop or s<10]
        if l==0:
            for s in run(('08' if train else '0b') if middle else kicks.split()[(a+v)%4]):
                d.drum(b,s,'SubKick' if boss or train or k=='Splash' else 'Kick',.90 if not s else .725)
            for s in ([8] if halftime else [4,12]):
                if stop and s>=10:continue
                d.drum(b,s,'Rim' if menu or middle else 'Snare',.76,-.063)
                d.drum(b,s+.045,'Clap',.292,.21)
            for s in run('048c' if middle else '02468ace'):
                d.drum(b,s,'Open' if s==14 and j%2==1 else 'Hat',.161 if s%4 else .109,-.327)
            if j in (3,7):
                if not stop:
                    for s in (10,13.56,14.32,15):d.drum(b,s,'Snare',.174+.069*(s-10),.16)
                d.cut(b,12.16,2.7,1.11 if a%2 else -.96,.29,.10 if menu else .158)
            slots=run('08' if middle else lows.split()[(v+b)%2])
            for h,s in enumerate(slots):
                nextS=slots[h+1] if h+1<len(slots) else 11 if stop else 16
                interval=0 if h==0 else [12,0,7,0,12,0][(h+j+v)%6]
                d.note(b,s,low,m+interval,(nextS-s)*(.68 if street or k=='Splash' else .83),.372 if interval==0 else .293,0,.021,.018)
            if middle or v==2 or stop or (j%4==1 and not train):
                d.chord(b,0,'Pad',ch,15,.092,.12,.431)
            for s in ([] if middle else run(chops.split()[j%2])):
                d.chord(b,s,keys,ch[:3] if train or boss else ch,3.89 if s<6 and not street else 1.97,.135 if not boss else .112,-.13,.274)
            if j in (0,1,4,6) or last or v==1 or middle:
                for q in lyrics.split('/')[(j+v+i//3)%4].split():
                    s,h,dur=positions(q)
                    if stop and s>=9:continue
                    p=ns[h%5]+(h//5)*12+(-12 if boss and i%2==0 else 12 if v==1 and j==3 and h<3 else 0)
                    d.note(b,s,lead if not middle else 'StringsEP',p,min(16-s,dur+.21),.206,.215,.353,.009)
            if k=='Dawn' and i==0 and j in (2,3):
                for s,h in [(0,72),(3,69),(8,70),(12,65)]:d.note(b,s,'Chime',h,2.73,.128,-.29,.47)
            if k=='Carnival' and j in (2,5):
                for s in (0,3,6,10,12):d.note(b,s,'Vox',ns[s%4]-12,1.9,.174,.26,.37)
            if boss and j in (2,3,5,7):
                for s in run('037b' if i%2==1 else '068e'):d.note(b,s,'Skin',m+12,1.83,.257,.218)
            if j==0 and i:d.drum(b,0,'Crash',.139,.31)
            if b%4==0:d.add(d.time(b,0),dust(d.beat*5),.063,.25)
            if j==0 and i in (0,4):d.add(d.time(b,0),tuner(.234),.132,-.14)
        elif l==1:
            for s in run('13579bdf' if not middle else '159d'):d.drum(b,s,'Shaker',.148 if s%4==3 else .093,.41)
            pattern={'Dawn':'236ae','Bazaar':'03579be','Turbine':'1468be','Regatta':'0369be','Splash':'268ae','Skyrail':'0368ae','Solstice':'237be','Carnival':'03689bde','Helio':'02478ad'}[k]
            for h,s in enumerate(run(pattern)):
                d.drum(b,s,'Conga' if street or k in ('Dawn','Regatta') else 'Rim',.217 if h%2 else .291,-.27)
                if not middle or h%2==1:
                    p=ns[(h*3+v+a)%5]-(12 if street or boss else 0)
                    d.note(b,s+.089,counter,p,1.47,.154 if street else .134,.30*(-1)**h,.26)
            for s in ([8] if halftime else [4,12]):d.drum(b,s+.07,'Clap',.34,.17)
            if a==3:d.cut(b,11.56,2.38,-1.26,.33,.173)
            if boss or train:
                for s in run('036b'):d.note(b,s,'Gate',m+12,1.61,.142,-.21,.18)
        else:
            for h,s in enumerate(run(['03a','269e','38bd','06ae'][(a+i)%4])):
                p=ns[(2+3*h+v)%5]
                d.note(b,s,brass,p-12 if boss or k=='Carnival' else p,1.74 if h%2 else 2.73,.196,-.24,.281)
                if h%2==1 or last:d.note(b,s+.076,'Vox' if boss or street else 'Pan',ns[(h+2)%5],1.73,.159,.287,.28)
            for s in run('36be' if not train else '0379ce'):
                d.drum(b,s,'Snare' if boss or train or k=='Carnival' else 'Rim',.246,.28)
            if j in (0,4):d.drum(b,0,'Crash',.176,.25)
            if j in (3,7):
                d.cut(b,11.96,1.79,1.42,-.32,.182);d.cut(b,14.02,1.43,-.91,.25,.196)
            if boss:
                for s in run('08' if i%2==0 else '03b'):d.chord(b,s,'Eclipse',ch[:3],2.52,.082,.09,.27)
def closing(d):
    d.loop=False;d.swing=.123
    for b,v in enumerate('29p 34M 296 36s 38m 31m 34M 36d 296 34M 33m 38m 31m 36s 34M 29M'.split()):
        m,ch,ns=harmony(v);j=b%4
        if b<15:
            for s in positions(['036b','068a','029d','037a'][j]):
                if b<2 and s>6:continue
                d.drum(b,s,'Kick',.89 if s==0 else .68)
                d.note(b,s,'Fret',m+(12 if s in (6,13) else 0),2.91,.33,0,.01,.021)
            for s in (4,12):d.drum(b,s,'Snare',.67,-.093);d.drum(b,s+.08,'Clap',.394,.24)
            for s in range(0,16,2):d.drum(b,s,'Shaker',.183,.33)
            for s in (0,6,11):d.chord(b,s,'Palm',ch,3.28,.158,-.14,.34)
            if j==3:d.cut(b,12,2.91,1.12,-.19,.181)
        d.chord(b,0,'StringsEP',ch,15.94,.159,-.172,.424)
        if j==0:d.drum(b,0,'Crash',.172,.17)
        if b in (0,4,8,14):
            for s,midi in [(0,72),(3,69),(6,70),(10,65)]:
                d.note(b,s,'Horn' if b>=8 else 'Chime',midi,3.53,.222,.238,.348)
        elif b<15:
            for h,s in enumerate(positions(['035a','168b','26ad','03a'][j])):
                d.note(b,s,'Horn' if b%2 else 'Vox',ns[(h+2)%5],2.83,.225,.23,.37)
        else:
            d.drum(b,0,'SubKick',.82);d.drum(b,0,'Crash',.271,.13)
            d.note(b,0,'Fret',29,12.8,.427)
            d.chord(b,0,'Horn',[53,57,60],7.44,.121,.05,.48)
            for s,midi in [(0,65),(1,69),(2,72),(3,76),(5,77)]:d.note(b,s,'Chime',midi,14.95-s,.16,.12,.46)
def render(k):
    seed(crc32(k.encode()));print('render',k,flush=True)
    d=Desk(k)
    if k=='SunLive':closing(d)
    else:
        group=next(g for g in tunes if k.startswith(g))
        play(d,group,layers.index(k[len(group):]))
    d.export()
if __name__=='__main__':
    for k in sys.argv[1:] or music:
        if not (A/(k+'.wav')).exists() or os.getenv('REMAKE'):render(k);gc.collect()
