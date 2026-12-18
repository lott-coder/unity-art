"""Backbeat R2. Dry, velocity-shaped hits and motion, entirely offline."""
import sys
from pathlib import Path
V2=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(V2.parent/'源件'))
from foley import *
from publish import uid,digest,meta,PREFIX,LOOPS
OUT=V2/'母版'
AUD=V2/'试听'
for p in [OUT,AUD]:p.mkdir(exist_ok=True)
def load(k,old=False):
    p=OUT/(k+'.wav')
    if old or not p.is_file():p=WAV/(k+'.wav')
    return sf.read(p,always_2d=True)[0]
class Cue(Event):
    def print(self,peak=.52,drive=1.72,wet=.067,slot=.12,low=44):
        x=self.x
        if wet:x=x+room(x,min(.43,len(x)/R),False,.007)*wet
        x=flt(x,low,14600)
        x=flt(np.tanh(unit(x)*drive),low*.62,15500)
        # Keep room for the rising alarm partials and control stereo peaks.
        if self.key in ['Hammer','AirHammer']:
            bell=sig.butter(3,[1330,4290],fs=R,btype='bandpass',output='sos')
            x-=.64*sig.sosfiltfilt(bell,x,axis=0)
        else:x-=slot*flt(x,1480,3940)
        x*=env(ts(len(x)/R),.00012,.008)[:,None]
        save(OUT/(self.key+'.wav'),unit(x)*peak)
def drag(d,h,end,flip=False):
    """Glancing fabric and air, without a contact impulse."""
    t=ts(d);u=t/d
    y=airy(d,h,end,0,1.44)+.48*airy(d,h*.47,end*.74,12,2.05)
    y*=np.maximum(.14,(u if not flip else (1-u)))**1.21
    return unit(y)
def smack(d,h,decay=.022,snap=.48):
    t=ts(d)
    p=phase(h*(1+2.95*np.exp(-t/.0038)+.65*np.exp(-t/.018)))
    membrane=np.sin(p)+.49*np.sin(1.64*p+.19)+.29*np.sin(2.37*p+.85)
    skin=.66*rasp(d,407,1400,.010,.00022)+snap*rasp(d,2240,7910,.0047,.000125)
    skin+=.36*rasp(d,4900,10700,.011,.0002)
    return np.tanh(1.8*(skin+membrane*dec(t,decay,.00025)))
def rind(d,h,weight=1):
    t=ts(d);p=phase(h*(1+1.96*np.exp(-t/.0057)+.59*np.exp(-t/.039)))
    y=(.83*np.sin(p)+.37*np.sin(2*p+.24)+.29*np.sin(p*3.06)*np.exp(-t/.047))
    y+=.36*noise(t,104,413)*np.exp(-t/.04)
    return np.tanh(weight*y)*dec(t,.097,.0013,.03)
def winds():
    # Shift the crest toward the active frame without baking in contact.
    for k,d,h,end,g,side in [('Swing',.078,530,1720,.285,-.21),('SwingKick',.143,605,3770,.324,.41),
        ('SwingAir',.086,1220,4670,.309,-.36),('SwingHeavy',.174,457,2590,.34,.32),
        ('SwingRush',.094,510,2290,.329,.47),('SwingScoop',.116,329,2930,.325,-.52)]:
        q=Cue(k,d);q.a(0,drag(d,h,end),1,np.linspace(-side,side,n(d)))
        q.a(0,drag(d,282,638),.64);q.print(g,1.36,.023,.21,123)
    for k,d in [('SwingHammer',14/60),('SwingAirHammer',.15)]:
        q=Cue(k,d);air=k=='SwingAirHammer'
        q.a(0,drag(d*.74,1410,373,True),.52,-.18)
        q.a(d*.31,drag(d*.69,2350 if air else 288,502 if air else 1830),1.,np.linspace(.45,-.49,n(d*.69)))
        q.a(d*.33,drag(d*.67,542,185),.81)
        q.print(.368,1.59,.045,.24,96)
def strikes():
    for k,h,d,fall in [('Jab',146,.094,.018),('Jab2',159,.095,.019),('Elbow',111,.126,.022),('Elbow2',120,.132,.024),
            ('RushPunch',99,.18,.029)]:
        q=Cue(k,d);q.a(0,smack(d,h,fall,.87))
        q.a(.0016,rasp(.033,700,1350,.0043),.62,-.1)
        q.a(.002,transient(.088,h*.68,fall*1.28,2.26),.72)
        # A few milliseconds of compression followed by the release of cloth.
        q.a(.008,rasp(.049,4120,10020,.009),.34,.28)
        if k.startswith('Elbow'):q.a(.011,smack(.067,h*1.36,.011,.56),.46,-.17)
        if k=='RushPunch':
            q.a(.012,rind(.14,87),.57);q.a(.018,drag(.126,1346,267,True),.51,-.31)
        if k!='RushPunch':
            t=ts(d)
            q.x+=.42*flt(q.x,87,384)
            q.x*=interp(t,0,1.3,.017,1.26,.032,.89,.066,.77)[:,None]
        q.print(.601 if k.startswith('Jab') else .613,3.19 if k!='RushPunch' else 2.3,.062,.255)
    for k,h,d,s in [('Sweep',94,.207,-1),('Sweep2',101,.202,1),('AirLeft',152,.155,-1),
            ('AirRight',133,.165,1),('Scoop',116,.216,-1)]:
        q=Cue(k,d);q.a(0,smack(.119,h,.022,.78),.96)
        q.a(.003,transient(.142,h*.81,.041,2.82),.71)
        q.a(.013,drag(d-.024,4320,623 if k!='Scoop' else 1743,True),.76,np.linspace(-.54*s,.54*s,n(d-.024)))
        q.a(.019,rasp(.094,5590,10400,.021),.24,.28*s)
        if k=='Scoop':
            q.a(.006,rubber(.082,598,951),.267,-.29)
            q.a(.031,drag(.157,305,1560),.354,.32)
        elif k.startswith('Sweep'):
            q.a(.009,rubber(.071,1185,592),.256,.25*s)
            q.a(.031,rasp(.117,330,810,.027),.36)
        else:q.a(.018,swoop(.084,723 if s<0 else 599,329,.002,.061,.45),.277,.33*s)
        if k.startswith('Sweep'):
            q.x+=.6*flt(q.x,76,358)
            q.x*=interp(ts(d),0,1.35,.026,1.25,.07,.89,.16,.73)[:,None]
        q.print(.598 if k.startswith('Sweep') else .56,2.67 if k.startswith('Sweep') else 1.97,.089,.295)
    for k,h,d in [('Hammer',58,.389),('AirHammer',67,.334)]:
        q=Cue(k,d);air=k=='AirHammer'
        q.a(0,smack(.156,103 if air else 89,.042,1.19),1)
        q.a(.002,rasp(.094,692,1240,.021),.44,-.17)
        q.a(.004,rasp(.079,4890,10400,.013),.31,.14)
        q.a(.004,rind(d-.008,h,1.54),1.46)
        q.a(.015,smack(.167,152 if air else 117,.033,.58),.58,.11)
        q.a(.03,rasp(.185,132,486,.065),.34)
        q.a(.03,drag(.224,1860 if air else 951,181,True),.405,-.17)
        if air:
            q.a(.013,swoop(.159,375,56,.003,.081,.45),.69)
            q.a(.058,grit(.156,13),.159,.4)
        else:
            q.a(.064,rasp(.184,97,286,.039),.253,.28)
            q.a(.034,grit(.157,14),.148,-.4)
        q.print(.557 if air else .583,2.98,.104,.37,34)
def defence():
    for k in ('Block','HammerBlock','Armored','HammerArmor'):
        guard=k.endswith('Block');heavy=k.startswith('Hammer')
        q=Cue(k,.249 if heavy else .176)
        q.a(0,smack(.119,199 if guard else 97,.024,.42),.75 if guard else .86)
        if guard:
            q.a(.002,shell(.157,463 if not heavy else 383,.044),.53)
            q.a(.017,rasp(.084,660,2010,.017),.38,.22)
            q.a(.022,shell(.106,612,.019),.164,-.34)
        else:
            q.a(.004,transient(.12,78,.029,1.72),.92)
            q.a(.013,shell(.122,197,.021),.234,.14)
            q.a(.008,rasp(.104,219,673,.03),.39)
        if heavy:
            q.a(.008,rind(.182,71,1.15),.883)
            q.a(.021,smack(.131,126,.026,.64),.51,-.24)
        q.print(.554 if heavy else .495,1.95,.065,.27)
    for k in ('Break','DropBreak'):
        boss=k=='DropBreak'
        q=Cue(k,.631 if boss else .39)
        q.a(0,smack(.137,102,.036,1),.96)
        q.a(.001,shell(.082,463,.021),.423)
        q.a(.003,grit(.081,18),.34,.22)
        q.a(.038,rasp(.085,3380,8950,.021),.24,-.16)
        q.a(.052,smack(.194,76,.036,.94),.9)
        q.a(.054,rind(.243,54,1.34),1.28)
        for j,s in enumerate([-1,1]):
            q.a(.067+.007*j,grit(.24,25),.265,.64*s)
        if boss:
            q.a(.092,wheel(.35,-1.47,.054),.61,-.34)
            for t,h in [(.222,337),(.352,295)]:
                q.a(t,shell(.188,h,.038),.253,.46)
                q.a(t,transient(.079,176,.019),.443,.31)
        q.print(.61,2.17,.139,.335,38)
def tags():
    # BattleMix now always emits the main contact first. Let the outcome speak in the release.
    q=Cue('KO',.393)
    q.a(0,rasp(.064,389,980,.014),.117)
    q.a(.035,wheel(.174,1.47,.074),.505,.32)
    q.a(.119,rind(.219,63,.93),.72)
    q.a(.121,grit(.193,13),.22,-.38)
    q.x=flt(q.x,63,1510,3)
    q.print(.359,1.51,.132,.27)
    q=Cue('Interrupt',.183)
    q.a(.004,rasp(.054,5340,9680,.014),.127,.19)
    q.a(.026,wheel(.081,-1.59,-.075),.536,-.17)
    q.a(.076,rasp(.059,570,1209,.013),.29)
    q.a(.08,shell(.071,201,.012),.17)
    q.x=flt(q.x,283,1330,3)+.38*flt(q.x,6010,10600,2)
    q.print(.298,1.32,.072,.29)
def records():
    # The short signature is the same performance in both recordings.
    # Low-pass limits overlap with the metallic danger calls.
    phrases={
      'Echo':[(0,72,.099,-.36),(.054,65,.092,.35),(.106,72,.106,-.1)],
      'Air':[(0,65,.117,-.23),(.049,68,.119,.01),(.095,77,.142,.31)],
      'Break':[(0,60,.091,0),(.064,53,.146,.11)]}
    for group,events in phrases.items():
        proc=Cue('Proc'+group,.251)
        for j,(t,m,d,p) in enumerate(events):
            if group=='Air':
                y=patch('Bell',m,d,.55)+.28*patch('Bell',m+12,d,.46)
            elif group=='Break':
                y=patch('Stab',m,d,.7)+.37*patch('Clav',m+12,d,.4)
            else:y=patch('Clav',m,d,.75)+.51*patch('Chop',m,d,.69)
            proc.a(t,y,.76,p)
        if group=='Echo':
            proc.a(.009,wheel(.121,-1.25,.18),.41,.18)
        elif group=='Air':proc.a(.002,drag(.163,584,1444),.18,-.15)
        else:
            proc.a(.001,shell(.094,254,.019),.24)
            proc.a(.069,rasp(.081,320,1840,.018),.28,.29)
        proc.x=flt(proc.x,156,1520,3)
        proc.print(.393,1.42,.121,.38,121)
        get=Cue('Get'+group,.70)
        get.a(0,load('Proc'+group),1.38)
        get.a(0,transient(.156,109,.046),.35)
        for i,(t,m,d,p) in enumerate(events):
            get.a(.244+.77*t,patch('Chop',m-12,.248),.244,-p)
        for t,m,pan in [(0,{'Echo':72,'Air':77,'Break':65}[group],.22),(.07,{'Echo':65,'Air':80,'Break':60}[group],-.31)]:
            get.a(.302+t,patch('Bell',m,.33),.235,pan)
        get.a(.43,dust(.233),.29)
        get.print(.476,1.49,.166,.11,68)
    q=Cue('Needle',.504)
    q.a(0,rasp(.04,941,4510,.005),.293,-.32)
    q.a(.006,transient(.085,227,.022),.44,-.22)
    q.a(.041,drag(.229,506,2140),.33,np.linspace(-.32,.08,n(.229)))
    q.a(.194,wheel(.104,1.49,.067),.39,.17)
    q.a(.300,transient(.173,109,.035),1)
    q.a(.300,rasp(.069,970,7940,.006),.84)
    q.a(.304,grit(.093,11),.25,-.23)
    q.a(.307,dust(.189),.52)
    q.a(.315,rasp(.104,258,2240,.031),.293,.14)
    q.print(.535,1.51,.106)
    q=Cue('GoRight',.485)
    for i,m in enumerate([60,65,72]):
        at=[0,.083,.191][i]
        q.a(at,patch('Clav',m,.142),.69,[-.34,.18,.59][i])
        q.a(at+.002,rasp(.049,4000,8760,.006),.183,.26)
    q.a(.096,drag(.273,554,1850),.18,np.linspace(-.39,.72,n(.273)))
    q.print(.402,1.3,.092)
    q=Cue('Skip',.11)
    q.a(0,wheel(.074,1.92,.07),.731)
    q.a(.012,transient(.083,212,.014),.658);q.print(.342,1.4,.036)

def paper(d):
    t=ts(d);z=np.sin(t/d*pi)
    return unit((.47*noise(t,400,2910)+.31*noise(t,5490,9800)+.36*noise(t,220,982))*z*(.74+.26*np.cos(t*rand(192,247))))
def fold(q,at,m,side,level=1):
    # A narrow cardboard front, a darker occluded edge, a bright turn into the new room.
    direction=np.linspace(.53*side,-.42*side,n(.164))
    q.a(at-.165,drag(.164,3230,520),.476*level,direction)
    q.a(at-.14,paper(.127),.364*level,.15*side)
    q.a(at-.015,rasp(.081,193,683,.019),.334*level)
    q.a(at,transient(.143,90 if side<0 else 127,.037),.83*level)
    q.a(at,rasp(.062,927,6670,.007),.42*level)
    q.a(at+.016,drag(.17,477,3570,True),.323*level,-.42*side)
    q.a(at+.089,patch('Clav',m,.134),.298*level,-.33*side)
def transit():
    for k,d,m,side in [('RouteIn',.64,70,1),('RouteOut',.64,58,-1),('StageIn',.64,65,1),('PageIn',.60,72,1),('PageOut',.60,60,-1)]:
        q=Cue(k,d);fork=k.startswith('Route')
        q.a(0,rasp(.079,481,2290,.012),.326,.31*side)
        q.a(.001,transient(.105,197 if side==1 else 173,.018),.521)
        q.a(.032,wheel(.167,side*1.42,side*.11),.405,.36*side)
        fold(q,d/2,m,side)
        if fork:
            q.a(.121,drag(.15,690,2370),.28,-.48*side)
            for j,h in enumerate([54,65] if side==1 else [65,54]):
                q.a(.381+j*.089,patch('Chop',h,.147),.38,(-1)**j*side*.56)
        if k=='StageIn':
            q.a(.27,drag(.283,283,2164),.41,.19)
            q.a(.336,rind(.249,68,.81),.71)
        if k.startswith('Page'):
            q.a(.405,paper(.135),.27,-.27*side)
            q.a(.464,transient(.125,246 if side>0 else 156,.024),.32,-.14*side)
        q.print(.461 if k=='StageIn' else .421,1.47,.143,.126)
    q=Cue('OnAir',1.46)
    q.a(0,transient(.137,136,.032),.64)
    q.a(.033,dust(.535),.661)
    q.a(.17,drag(.362,609,3300),.26,np.linspace(-.42,.25,n(.362)))
    for i,m in enumerate([72,68,70,65]):
        at=[.389,.575,.776,1.046][i]
        q.a(at,patch('Chop',m,.285),.484,(-1)**i*.28)
        q.a(at,rasp(.054,380,1700,.009),.206)
    q.a(.925,wheel(.193,1.233,-1.64),.267,-.2)
    q.a(1.046,transient(.278,76,.073),.72)
    q.print(.426,1.37,.156)
    q=Cue('OpenDeck',1.5)
    q.a(.001,transient(.149,195,.021),.51)
    q.a(0,rasp(.094,920,6940,.006),.331)
    q.a(.067,wheel(.359,-1.761,.123),.63,np.linspace(.54,-.43,n(.359)))
    q.a(.186,drag(.431,250,1830),.378,-.33)
    q.a(.373,paper(.272),.322,.38)
    fold(q,.75,65,1,1.24)
    q.a(.75,rind(.331,65),.874)
    q.a(.823,drag(.31,803,4430,True),.327,.31)
    for i,m in enumerate([60,65,68]):
        q.a(.924+.097*i,patch('Chop',m,.305),.352,.41*(i-1))
        q.a(.924+.097*i,paper(.096),.246,.41*(i-1))
    q.a(1.11,dust(.367),.432)
    q.print(.505,1.41,.179,.12,42)
    for k in ('UnfoldWin','UnfoldLoss'):
        win=k=='UnfoldWin';q=Cue(k,1.5)
        q.a(0,drag(.398,520 if win else 3122,2754 if win else 385),.423,np.linspace(-.49,.33,n(.398)))
        q.a(.032,wheel(.261,1.53 if win else -.82,.19),.498,.32)
        q.a(.297,paper(.208),.426,-.18)
        q.a(.373,transient(.21,99 if win else 71,.055),.86)
        q.a(.381,rasp(.103,1360,6960,.013),.47)
        for i,at in enumerate([.569,.718,.866,1.005]):
            q.a(at,paper(.082),.365,.21*(i-1.5))
            q.a(at,transient(.081,192+18*i if win else 191-20*i,.019),.54,.21*(i-1.5))
        if win:
            q.a(1.152,grit(.237,19),.179,.22)
            q.a(1.154,patch('Bell',72,.318),.36,-.31)
            q.a(1.155,patch('Bell',77,.318),.35,.31)
        else:
            q.a(1.038,drag(.226,1490,166),.35)
            q.a(1.265,rasp(.079,1310,3710,.008),.373)
        q.print(.434,1.32,.154)
if __name__=='__main__':
    winds();strikes();defence();tags();records();transit()
    print('Revised and new',len(list(OUT.glob('*.wav'))))
