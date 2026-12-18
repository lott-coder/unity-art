"""Sweet spot / MIO. Offline physical layers, controller must trigger each cue separately."""
from city import HOME,OUT,AUD
import sys
sys.path.insert(0,str(HOME.parent/'二版'/'源件'))
from second import Cue as OldCue,smack,drag,rind
from foley import *
def load(k):
    for here in (OUT,HOME.parent/'二版'/'母版',WAV):
        p=here/(k+'.wav')
        if p.is_file():return sf.read(p,always_2d=True)[0]
    raise KeyError(k)
class Cue(OldCue):
    def print(self,peak=.515,drive=1.78,wet=.067,slot=.22,low=44,raw=False):
        x=self.x
        if wet:x=x+room(x,min(.42,len(x)/R),False,.008)*wet
        x=flt(np.tanh(unit(flt(x,low,14600))*drive),low*.67,15400)
        if slot:x-=slot*sig.sosfiltfilt(sig.butter(3,[1440,4300],fs=R,btype='bandpass',output='sos'),x,axis=0)
        x*=env(ts(len(x)/R),.0001,.008)[:,None]
        x=unit(x)*peak
        if not raw:save(OUT/(self.key+'.wav'),x)
        return x
    def tones(self,pairs,d=.17,g=.58,k='Bell',side=.25):
        for i,(at,m) in enumerate(pairs):
            self.a(at,patch(k,m,d,.63),g,(-1)**i*side)
def pole(d,r=1,hard=0):
    # Damped flex of the wooden shaft, low mode suppressed at the sweet spot.
    t=ts(d)
    y=sum(np.sin(t*2*pi*h*r)*dec(t,tail*(1-.31*hard),.00015)*g
          for h,tail,g in [(173,.031,.81*(1-hard*.94)),(554,.022,.71*(1-hard*.44)),(1117,.011,.59),
                           (1752,.007,.33),(2326,.003,.21),(3651,.003,.145)])
    x=(1-2*(t/.00018)**2)*np.exp(-(t/.00018)**2)
    y+=x*2+rasp(d,3870,10200,.003,.00005)*(.41+hard*.53)+rasp(d,615,1600,.006,.00008)*.5
    y+=.23*rasp(d,4600,12700,.012)
    return np.tanh(y*1.47)
# wood ratio, hit body fundamental, shaft articulation, extra weight
contacts={
'BatJab':(1.13,154,'tip',0),'BatBack':(.966,129,'pull',0),'BatLift':(1.015,95,'up',1),
'BatLow':(.865,102,'skate',0),'BatPress':(.889,115,'press',0),'BatBreak':(.942,74,'drive',1),
'BatSweep':(1.046,100,'wide',0),'BatDash':(1.172,133,'dash',0),'BatScoop':(.94,115,'up',0),
'BatAirJ':(1.092,143,'left',0),'BatAirJJ':(1.195,130,'right',0),
'BatSlam':(.883,96,'down',1),'BatBounce':(.975,79,'down',1),'BatDive':(.826,72,'drop',2),
'BatSwing':(.968,83,'wide',1),'BatCharge':(.937,69,'drive',2),'BatPerfect':(1.044,60,'sweet',3),
'BatBeat':(1.17,89,'up',2),'BatSlide':(.911,84,'skate',2),'BatReturn':(1.129,105,'return',1),
'BatO1':(.947,86,'up',1),'BatO2':(1.166,101,'pull',1),'BatO3':(1.086,58,'sweet',3)}
def bat(k,slot=None):
    r,f,act,w=contacts[k]
    dur={0:.165,1:.235,2:.327,3:.418}[w]
    if act in ('up','return'):dur=.279 if k!='BatO1' else .232
    if k=='BatO3':dur=.263
    if act=='tip':dur=.1
    if act=='pull' and not w:dur=.143
    q=Cue(k,dur)
    sweet=act=='sweet' or k=='BatBeat'
    q.a(0,pole(.094,r,1 if sweet else (.53 if w==2 else .09)),1.36)
    q.a(.00065,smack(.105,f,.013+w*.006,.52),.48 if not w else .64)
    q.a(.0017,rasp(.073,4540,11460,.006+.002*w,.0001),.46 if sweet else .27,.21)
    if w:
        q.a(.004,rind(dur-.005,f*.86,1.33),.67+.17*w)
        q.a(.010,rasp(.092,243,733,.027,.0013),.18)
    if act in ('pull','wide','drive','return','left','right','dash','press','sweet'):
        side=-1 if act in ('return','right','pull','drive') else 1
        l=dur*.76
        q.a(.011,drag(l,3750,285 if w else 776,True),.51,np.linspace(-.61,.61,n(l))*side)
        if act=='pull':q.a(.015,pole(.076,r*.977,.16),.31,-.3)
        if act=='dash':q.a(.007,rubber(.084,410,970),.32,-.27)
        if act=='return':q.a(.026,swoop(.144,210,725,.009,.054),.29,-.27)
    if act in ('up','return'):
        q.a(.013,swoop(dur*.81,153 if not sweet else 226,644 if not sweet else 1153,.019,.076,1.38),.38)
        q.a(.012,drag(dur*.77,308,4230),.414,np.linspace(-.38,.41,n(dur*.77)))
    if act in ('down','drop','skate'):
        q.a(.009,swoop(dur*.72,528 if act=='drop' else 306,61,.006,.053,.62),.41)
        q.a(.023,grit(dur*.8,17),.21,-.34)
        if act=='skate':
            q.a(.013,rubber(.124,1110,520),.208,.21)
            if w:q.a(.073,swoop(.157,245,888,.025,.069),.3)
    if sweet:
        q.a(.002,rasp(.069,5800,10600,.009,.00025),.43)
        q.a(.012,transient(.161,84,.052,2.28),.44)
        q.a(.025,note(.179,1319,.043,.012,.08),.18,.36)
        if act=='sweet':
            q.a(.039,airy(dur*.76,887,5846,0,1.76),.152,-.29)
            q.a(.057,pole(.09,r*.94,1),.177,-.47)
    return q.print(.591 if not w else .606 if w<3 else .619,2.45+.17*w,.056 if not w else .099,
                   (.29 if not w else .48) if slot==None else slot,36,slot!=None)
def swings():
    for k,d,h,z,side in [('BatWind',.078,560,1630,.39),('BatWide',.165,412,3478,.59),('BatDown',.142,2873,385,-.24),
             ('ChargeRelease',.178,569,2950,.48),('MioTurn',.204,2922,639,-.71)]:
        q=Cue(k,d)
        q.a(0,drag(d,h,z),.82,np.linspace(-side,side,n(d)))
        q.a(0,airy(d,h*.62,z*.51,17,2.23),.36)
        if k=='MioTurn':q.a(.014,wheel(.135,-1.28,.76),.45,np.linspace(.61,-.58,n(.135)))
        q.print(.341,1.39,.035,.4,124)
def weight():
    for k,f,tail in [('DriveCharge',53,.42),('DriveRush',73,.269),('DriveO1',94,.232),('DriveO2',115,.277),
                     ('DriveO3',51,.263),('FlyBody',93,.161),('FlyWall',73,.302)]:
        q=Cue(k,tail)
        q.a(0,smack(.119,f*1.25,.024,.86))
        q.a(.004,rind(tail-.004,f,1.59),1.34)
        q.a(.006,rasp(.073,132,525,.017),.27)
        if k in ('DriveCharge','DriveO3'):
            q.a(.008,smack(.127,119,.035,.59),.59,.09)
            q.a(.031,transient(.226,58,.082,1.74),.91)
            q.a(.04,rasp(.163,360,1052,.053),.261)
            q.a(.028,drag(tail-.036,1879,178,True),.54,-.32)
            if k=='DriveO3':q.a(.018,grit(.16,22),.21,.35)
        elif k=='DriveRush':
            q.a(.006,rubber(.094,780,350),.31,.26)
            q.a(.024,drag(.152,551,1338),.63,np.linspace(-.63,.65,n(.152)))
        elif k=='DriveO1':
            q.a(.013,swoop(.193,189,1189,.004,.072,1.2),.35)
            q.a(.02,drag(.16,410,3651),.52,-.34)
        elif k=='DriveO2':
            for j,at in enumerate((.002,.069,.116)):
                side=.54*(-1)**j
                q.a(at,smack(.095,166-j*24,.015,.37),.74,side)
                q.a(at,swoop(.113,410+j*76,1011-j*141,.009,.051),.29,-side)
        elif k=='FlyWall':
            q.a(.005,shell(.173,203,.036),.45)
            q.a(.033,grit(.207,29),.329,-.32)
            q.a(.069,smack(.133,149),.46,.27)
        else:q.a(.026,smack(.104,139),.64,.36)
        q.print(.604 if k.startswith('Drive') else .524,2.76,.082,.57,33)
def prompts():
    for k,tones,d,p in [
        ('BeatPrep',[(0,68)],.078,.276),('BeatOpen',[(0,75),(.026,80)],.15,.352),
        ('BeatClose',[(0,65)],.061,.184),('BeatSweet',[(0,80),(.026,87),(.065,92)],.186,.394),
        ('ChargeFull',[(0,63),(.032,75),(.066,80)],.184,.437),('ChargeLate',[(0,68),(.024,63)],.074,.194),
        ('SuperReady',[(0,65),(.064,72),(.116,77),(.188,84)],.48,.453)]:
        q=Cue(k,d)
        q.tones(tones,.156,.73,'Bell',.12)
        q.a(0,rasp(.036,3760,9053,.004),.204)
        if k in ('BeatOpen','ChargeFull','BeatSweet'):q.a(.01,note(.117,1244,.035,.13),.25)
        if k=='SuperReady':q.a(.105,wheel(.148,.56,1.51),.287,.32)
        q.print(p,1.31,.073,.16,132)
    q=Cue('ChargeStart',.323)
    q.a(0,drag(.31,188,1110),.61,-.28)
    q.a(0,swoop(.292,92,328,.044,.14,1.56),.64)
    q.a(.017,rubber(.121,563,366),.27,.19)
    q.print(.362,1.57,.058,.34)
    # One-second motion only. No contact is embedded in the two beds.
    for k,side in [('BeatSuper',1),('MioSuper',-1)]:
        q=Cue(k,1)
        q.a(.001,wheel(.124,side*1.34,-.39),.75,-.3)
        q.a(0,swoop(.119,136,670,.014,.038,1.2),.49)
        q.a(.167,drag(.225,278,3210),.739,np.linspace(.75,-.75,n(.225))*side)
        q.a(.431,drag(.266,2819 if side>0 else 531,216 if side>0 else 2880),.681,np.linspace(-.61,.61,n(.266))*side)
        q.a(.753,airy(.232,1300,386),.14)
        if side>0:
            q.a(.233,swoop(.134,540,975,.039,.061),.34,.48)
            q.a(.268,swoop(.145,975,480,.033,.064),.31,-.48)
        else:
            q.a(.218,rubber(.112,470,709),.25,-.29)
            q.a(.441,wheel(.232,-.34,1.26),.42,.34)
        q.print(.405,1.46,.076,.43)
if __name__=='__main__':
    for k in contacts:bat(k)
    swings();weight();prompts()
