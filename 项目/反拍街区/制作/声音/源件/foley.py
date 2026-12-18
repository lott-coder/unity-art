"""Contact, motion and signalling — editable event recipes in seconds."""
from band import *
from zlib import crc32
def note(d,h,fall=.087,c=0,bright=.16,a=.001):
    t=ts(d);p=phase(h*(1+c*np.exp(-t/.036)))
    return (np.sin(p)+bright*np.sin(2.003*p+.53)+.095*np.sin(3.13*p))*dec(t,fall,a)
def swoop(d,h,z,a=.002,r=.04,pow=.75,grain=.15):
    t=ts(d);p=phase(glide(t,h,z,d,pow))
    return (np.sin(p)+.28*np.sin(2.002*p)+grain*noise(t,min(h,z)*.72,max(h,z)*1.46))*env(t,a,r)
def rasp(d,lo,hi,fall,a=.0004):
    t=ts(d);return noise(t,lo,hi)*dec(t,fall,a)
def airy(d,h,z,flutter=0,shape=1):
    t=ts(d);u=t/d
    a=noise(t,h*.51,h*1.42);b=noise(t,z*.63,z*1.69)
    x=a*(1-u)+b*u+.32*noise(t,200,8100)
    return x*(np.sin(pi*u)**shape)*(.79+.21*np.cos(2*pi*t*flutter))
def rubber(d,start,end):
    t=ts(d)
    hz=glide(t,start,end,d,1.1)*(1+.036*noise(t,0,110))
    return np.tanh(2*(ss(hz)+.51*noise(t,780,2700)))*np.sin(t*pi/d)**1.7
def shell(d,h,fall):
    t=ts(d)
    return sum((1-.123*i)*np.sin(t*h*pi*2*r)*dec(t,fall/(1+i*.22),.00042) for i,r in enumerate([1,1.49,2.34,3.11,4.82,6.01]))
def grit(d,num):
    y=np.zeros(n(d))
    for i in range(num):
        pos=int(rand(0,len(y)-n(.025)));f=rand(850,2900)
        a=rasp(.024,f*.5,f*2,.003)+.6*note(.024,f,.003)
        y[pos:pos+len(a)]+=a*rand(.3,1)
    return y*env(ts(d),.00025,d*.51)
def body(d,h,bite=1):
    # Palm, snap, membrane and chest at slightly different offsets
    t=ts(d)
    z=transient(d,h,.042,2.5,.00052)+.48*transient(d,h*1.8,.023,2.05)
    z+=.37*rasp(d,151,790,.024)+.24*rasp(d,615,1530,.016)
    z+=bite*(.53*rasp(d,2050,8130,.0056,.00015)+.28*rasp(d,4300,10600,.011))
    return np.tanh(1.52*z)
class Event:
    def __init__(self,key,d):
        seed(crc32(key.encode()))
        self.key=key;self.x=blank(d)
    def a(self,pos,x,g=1,p=0):put(self.x,pos,x,g,p)
    def out(self,peak=.49,space=.082,hot=1.3):
        x=self.x
        # BattleMix replaces the warning channel at 9/16 ticks. Keep the end quiet
        # even if the audio thread switches one update before the expected edge.
        stop={'FireHammer':9,'FireTrack':9,'FireQuake':9,'FireSecond':9,'Double':16}.get(self.key)
        if stop:
            x=x[:n(stop/60-.012)]
            x=x*env(ts(len(x)/R),.00006,.035)[:,None]
        if space:x=x+room(x,min(.35,len(x)/R),False,.008)*space
        x=flt(x,38,14800)
        x=np.tanh(unit(x)*hot)*env(ts(len(x)/R),.00029,.009)[:,None]
        save(WAV/(self.key+'.wav'),unit(x)*peak)
def contacts():
    for key,h,d,bite,snap in [('Jab',153,.116,1.4,0),('Jab2',166,.123,1.2,0),('Elbow',114,.151,.86,.012),
              ('Elbow2',123,.156,.99,.01),('Shoulder',81,.205,.44,.019),('Duck',133,.128,.67,0),
              ('Sweep',93,.204,.67,.032),('Sweep2',97,.195,.74,.026),('AirLeft',176,.148,1.24,.015),
              ('AirRight',145,.162,1.19,.018),('KickBreak',76,.23,1.1,.024)]:
        q=Event(key,d);q.a(0,body(d,h,bite))
        if snap:q.a(snap,body(d*.65,h*1.39,.88),.39,.17)
        if key.startswith('Sweep') or key=='Duck':
            q.a(.005,airy(d*.85,890,220,56),.188,-.29)
            q.a(.011,rubber(.066,860,545),.183,.31)
        if key.startswith('Air'):
            q.a(.014,airy(.091,5500,1260),.186,.31 if key=='AirLeft' else -.31)
        if key=='KickBreak':q.a(.01,transient(.19,61,.064),.79)
        q.out(.47 if key.startswith('Jab') else .495,.077,1.61)
    q=Event('Lift',.338)
    q.a(0,body(.184,104,1.2));q.a(.012,transient(.187,77,.061),.66)
    q.a(.014,swoop(.202,162,815,.024,.098,1.25),.34)
    q.a(.03,airy(.231,520,4720,0,1.56),.319,-.28)
    q.a(.134,swoop(.143,495,1260,.023,.093,1.15),.174,.34);q.out(.548,.118)
    q=Event('Launch',.318)
    q.a(0,swoop(.202,162,815,.017,.098,1.25),.34)
    q.a(.016,airy(.231,520,4720,0,1.56),.319,-.28)
    q.a(.12,swoop(.143,495,1260,.023,.093,1.15),.174,.34);q.out(.316,.118)
    q=Event('Windmill',.47)
    q.a(0,body(.124,122,.9))
    for i,at in enumerate([.002,.09,.18]):
        q.a(at,airy(.154,2210,310,46),.47,np.linspace(-.67,.67,n(.154))*(-1)**i)
    q.a(.169,body(.2,84,1.22),.87)
    q.a(.178,swoop(.151,225,81,.006,.081),.41);q.out(.503)
    for k in ['Slam','AirSlam']:
        q=Event(k,.254);q.a(0,body(.18,86 if k=='Slam' else 102,.94))
        q.a(.013,airy(.193,2040,111),.37,-.23)
        q.a(.017,swoop(.175,419 if k=='AirSlam' else 194,57,.006,.06),.52)
        q.out(.505)
    q=Event('Bounce',.337);q.a(0,body(.20,68,.88));q.a(.018,transient(.16,49,.047),.92)
    q.a(.053,swoop(.152,145,472,.015,.067,1.71),.52);q.a(.086,rasp(.12,460,7200,.025),.26,.39);q.out(.52)
    q=Event('Block',.188);q.a(0,body(.108,191,.31),.78)
    q.a(.001,shell(.153,435,.036),.49);q.a(.009,rasp(.095,870,4070,.025),.25);q.out(.451,.052)
    q=Event('Armored',.153);q.a(0,body(.133,97,.35))
    q.a(.008,shell(.116,287,.023),.24,-.27);q.a(.017,transient(.113,163,.022),.48);q.out(.439,.046)
    q=Event('Interrupt',.204);q.a(0,body(.107,123,.91))
    q.a(.005,wheel(.072,1.4,.01),.61,.26);q.a(.065,rasp(.043,345,3260,.005),.57);q.out(.477)
    for k in ['Break','DropBreak']:
        boss=k=='DropBreak';q=Event(k,.677 if boss else .438)
        q.a(0,body(.137,108,1.42),1.1);q.a(.001,shell(.081,444,.023),.33)
        q.a(.016,grit(.11,14),.47,-.19)
        q.a(.076,transient(.261,57,.089),1.15);q.a(.079,body(.19,82,1.7),.94)
        q.a(.066,grit(.287,34),.37,.44)
        q.a(.084,rasp(.243,440,5200,.047),.318,-.41)
        if boss:
            q.a(.115,wheel(.389,-1.42,.037),.79,-.16)
            q.a(.212,shell(.243,286,.044),.27,.51)
            q.a(.347,shell(.216,244,.047),.22,.39)
        q.out(.57,.151,1.83)
    q=Event('TakeHit',.37);q.a(0,body(.217,76,1.23))
    q.a(.025,rasp(.219,540,1530,.066),.39)
    q.a(.008,swoop(.206,293,84,.011,.127,.44),.684)
    q.a(.01,swoop(.193,316,74,.003,.15,.54),.37)
    q.out(.554,.089)
    q=Event('KO',.409);q.a(0,body(.187,85,1.09))
    q.a(.021,wheel(.177,1.58,.086),.48,.21);q.a(.118,transient(.225,60,.072),.68)
    q.a(.129,grit(.192,16),.25,-.48);q.out(.491,.157)
def move():
    for k,d,h,z in [('Swing',.081,2420,524),('SwingKick',.138,1674,233),('SwingHeavy',.174,380,2136),('SwingAir',.089,3490,1130)]:
        q=Event(k,d);q.a(0,airy(d,h,z,24,1.46));q.a(.002,airy(d,583,122),.69,-.21)
        q.out(.338,.026)
    for i,(k,h) in enumerate([('Step1',138),('Step2',159),('Land',83)]):
        q=Event(k,.196);q.a(0,transient(.14,h,.029),.95)
        q.a(.007,rasp(.15,302,1290,.023),.41);q.a(.024,grit(.11,13),.25,(-1)**i*.25)
        q.a(.014,rubber(.051,860,1125),.145)
        if i==2:q.a(.037,body(.135,115,.32),.57,.17)
        q.out(.39 if i<2 else .48)
    q=Event('Jump',.236);q.a(0,rasp(.071,340,1730,.014),.49)
    q.a(.008,rubber(.073,698,1280),.35,-.19)
    q.a(.009,airy(.179,284,2100),.4)
    q.a(.009,swoop(.122,127,375,.006,.071),.43);q.out(.385)
    q=Event('Slide',.267);q.a(0,rasp(.097,310,2180,.038),.43)
    q.a(.007,airy(.234,2120,505,70),.52)
    q.a(.016,rubber(.114,1290,679),.36,.29);q.a(.079,grit(.15,21),.23,-.39);q.out(.433)
    q=Event('AirSlide',.208);q.a(0,airy(.189,4760,2350,36))
    q.a(.015,swoop(.148,687,317,.022,.072),.39)
    q.a(.001,rasp(.122,505,4310,.016),.51);q.out(.41)
    q=Event('Dodge',.264);q.a(0,wheel(.099,-1.87,.19))
    q.a(.036,note(.175,1046.5,.046),.5,.23);q.a(.078,note(.16,1568,.041),.41,-.27);q.out(.422,.18)
    q=Event('Swap',.232);q.a(0,wheel(.117,-2.12,.03),.87,np.linspace(.61,-.61,n(.117)))
    q.a(.048,swoop(.109,1050,284,.004,.063),.45,-.28)
    q.a(.075,airy(.136,1520,5860),.233,.32);q.a(.002,transient(.104,155,.031),.72);q.out(.472,.16)
    q=Event('Shadow',.315);q.a(0,body(.127,151,1.16),.68)
    for i,m in enumerate([84,89,84]):
        q.a(.004+.046*i,note(.156,freq(m),.042,.11,.39),.42*.79**i,[-.41,.43,-.13][i])
    q.a(.014,wheel(.149,1.85,-1.23),.47,-.14);q.out(.454,.144)
    q=Event('Pincer',.421)
    for i,p in enumerate([-.52,.52]):
        q.a(.003+i*.047,body(.149,105+51*i,1.21),.7,p)
        q.a(.002+i*.047,swoop(.102,[370,1190][i],698,.01,.043),.42,p)
    q.a(.086,transient(.255,69,.085),.9)
    q.a(.089,note(.266,698.46,.083,-.02,.25),.39,.16)
    q.a(.089,note(.266,1046.5,.082,.02,.17),.28,-.19)
    q.out(.505,.112,1.43)
def danger():
    # Position depends on the actual warning callback. End before release, never predict a hit.
    for k,frames,f,seq in [('Rush',31,746,[(0,1),(.12,1.23)]),
        ('Hammer',49,577,[(0,1),(.227,.79)]),
        ('Wave',57,868,[(0,1),(.15,1),(.303,1.11)]),
        ('Track',57,672,[(0,1),(.111,1.25),(.296,1.5)]),
        ('Quake',46,522,[(0,1),(.157,.83),(.264,.77)]),
        ('Second',26,988,[(0,1),(.071,1.19),(.16,1.414)])]:
        d=frames/60-.028
        q=Event('Warn'+k,d)
        for j,(at,ratio) in enumerate(seq):
            h=f*ratio;length=.096 if k=='Second' else .153
            t=ts(length);p=phase(h*(1+.16*np.exp(-t/.014)))
            y=(.58*np.sin(p)+.51*np.sin(p*2.01)+.28*np.sin(p*3.03)+.22*np.sin(3.154*p))*env(t,.004,.058)
            if k=='Quake':
                # Upper steel rim makes the low descending quake call readable over a shattering guard.
                y=.79*y+.57*np.sin(p*4.102)*env(t,.002,.056)
            q.a(at,y,.79 if j==0 else .708,.085*(-1)**j)
            q.a(at,rasp(.06,1520,4910,.009),.322)
        if k=='Rush':
            q.a(.063,rubber(.263,681,1335),.37,-.29);q.a(.017,grit(.391,28),.27)
        if k=='Hammer':
            for j in range(2):q.a(j*.227,shell(.191,263-j*51,.056),.39,-.23+.46*j)
        if k in ['Wave','Track','Second']:
            q.a(.01,swoop(d-.01,f*.62,f*1.37,.051,.057,1.89),.35,-.17)
        if k in ('Quake','Hammer'):
            q.a(.039,swoop(d-.07,192,96,.081,.07),.49)
        q.a(.062,airy(d-.064,430,3080,13 if k=='Second' else 7),.14,.16)
        # Unresolved rising resonance. Last 25 ms deliberately empty before Fire.
        q.a(d*.51,swoop(.49*d,1.09*f,1.83*f,.068,.042,1.39,.045),.229)
        q.out(.44 if k!='Second' else .464,.066,1.25)
    q=Event('Double',16/60+.02)
    q.a(0,wheel(.136,-1.75,-.17),.56,.27)
    q.a(.006,swoop(.275,293,562,.023,.043,1.5,.066),.42)
    q.a(.001,swoop(.277,416,799,.015,.052,1.5,.058),.285)
    q.a(.031,airy(.237,620,3560,12),.19,-.24)
    q.out(.352,.065)
    q=Event('FireRush',.26);q.a(0,body(.135,105,.62));q.a(.009,airy(.199,1720,254,38),.47);q.a(.051,grit(.194,32),.33,-.32);q.out()
    q=Event('FireHammer',.421);q.a(0,body(.201,57,1.06));q.a(.018,shell(.236,209,.061),.28)
    q.a(.036,grit(.24,31),.357,-.19);q.a(.006,transient(.35,49,.12),.91);q.out(.515,.156)
    q=Event('FireWave',.65);q.a(0,rasp(.117,390,3270,.025),.63)
    for i in range(5):
        q.a(i*.093,swoop(.194,167-i*9,65,.007,.123,.68),.85*.79**i)
        q.a(i*.093,airy(.12,2370,315),.247*.77**i,.39-.13*i)
    q.out(.453,.124)
    for k,d,h in [('Track',.332,217),('Quake',.345,103),('Second',.491,287)]:
        q=Event('Fire'+k,d)
        q.a(0,body(.174,83,1.44),1.02)
        q.a(.006,transient(.272,52,.086),1.15)
        t=ts(d-.033);osc=phase(glide(t,h,42,d,.6))
        q.a(.005,flt(sig.sawtooth(osc,.173),54,1100)*dec(t,.13),.84)
        q.a(.013,rasp(.227,290,3480,.043),.43,-.28)
        if k=='Quake':q.a(.051,grit(.229,45),.364,.253)
        elif k=='Track':q.a(.008,airy(.169,3870,154),.406,.27)
        else:
            q.a(.013,grit(.335,49),.36,.26)
            q.a(.042,transient(.268,73,.08),.68);q.a(.023,wheel(.21,1.69,-.25),.451,-.37)
        q.out(.528,.096)
def menu():
    for i,(grade,m) in enumerate(zip(['C','B','A','S','SS','SSS'],[60,63,65,68,70,72])):
        q=Event('Rank'+grade,.221+i*.038)
        q.a(0,patch('Clav',m,.154),.89,-.13)
        q.a(.043,patch('Bell',m+12,.169),.54,.23)
        q.a(.002,rasp(.072,3000,7900,.005),.271)
        if i>=3:q.a(.096,patch('Chop',m+7,.214),.45,-.21)
        if i>=4:q.a(.137,patch('Bell',m+19,.19),.36,.34)
        if i==5:q.a(.178,wheel(.134,-1.57,1.15),.46,-.26)
        q.out(.342+i*.012,.118)
    q=Event('Switch',.086);q.a(0,rasp(.049,940,6380,.005),.49)
    q.a(.003,note(.058,520,.013,-.12),.47);q.a(.013,wheel(.048,-1.3,.68),.28,.16);q.out(.335,.032)
    q=Event('Confirm',.298);q.a(0,transient(.125,122,.022,3),.91)
    q.a(.001,rasp(.086,1350,8320,.008),.78)
    q.a(.016,dust(.248),.61);q.a(.019,grit(.095,6),.29)
    q.a(.068,patch('Chop',65,.201),.62,.19);q.a(.07,patch('Chop',72,.21),.41,-.29);q.out(.491)
    q=Event('Back',.151);q.a(0,wheel(.121,-1.34,-.094),.78);q.a(.009,note(.116,312,.034,.27),.54);q.out(.392)
    q=Event('Denied',.162)
    for t in [0,.057]:
        q.a(t,shell(.079,155,.012),.37);q.a(t,rasp(.05,920,2570,.011),.36)
    q.out(.344,.026)
    q=Event('Transition',.361);q.a(0,wheel(.201,1.64,.02),.75,.27);q.a(.046,airy(.241,340,4450),.35,-.24);q.a(.192,wheel(.139,-1.87,.63),.67);q.out(.425)
    q=Event('Record',.462);q.a(0,grit(.134,16),.39);q.a(.028,transient(.157,117,.037),.82)
    for i,m in enumerate([60,68,70,77]):q.a(.055+i*.045,patch('Chop',m,.231),.446,-.41+i*.26)
    q.out(.443,.16)
    for k,a,b in [('Pause',1.54,.041),('Resume',.036,1.65),('Retry',-1.82,1.34)]:
        q=Event(k,.255);q.a(0,wheel(.216,a,b),.79,-.1);q.a(.002,transient(.105,144,.023),.56)
        if k=='Retry':q.a(.117,wheel(.121,-1.25,.05),.52,.26)
        q.out(.387,.08)
    for k,ch in {'WaveStart':[53,60],'Clear':[60,68,65],'DropIntro':[41,42,36,29],'Frenzy':[48,49,48,54]}.items():
        boss=k in ('DropIntro','Frenzy');d=.675 if boss else .426
        q=Event(k,d);q.a(0,wheel(.182,1.64,-.59),.52,-.21)
        for i,m in enumerate(ch):
            q.a(i*.089,patch('Bari' if boss else 'Stab',m,.264 if boss else .186),.65,.18*(-1)**i)
            q.a(i*.089,drums('SubKick' if boss else 'Rim')*.42)
        if boss:q.a(.12,airy(.471,165,715),.22)
        q.out(.426,.157)
def streets():
    q=Event('Corner',1.48);q.a(0,airy(1.4,160,830,8),.184,-.13)
    for j in range(2):
        for h in [349,440]:q.a(.139+j*.216,note(.371,h,.106,.028,.46,.028),.19,.38-.16*j)
    q.a(.58,grit(.468,21),.082,-.47);q.out(.318,.273)
    q=Event('Alley',1.129)
    for j in range(4):q.a(j*.081,grit(.083,14),.26,-.26)
    q.a(.314,rasp(.629,2410,12500,.329,.037),.331,.22)
    q.a(.803,rasp(.271,2480,11600,.122,.014),.281,.06);q.out(.287,.31)
    q=Event('Platform',1.872)
    for t,m in [(.002,77),(.18,72)]:q.a(t,patch('Bell',m,.709),.559,-.24)
    q.a(.137,airy(1.649,273,1077,16),.299,np.linspace(-.51,.51,n(1.649)))
    q.a(.292,swoop(1.365,895,675,.337,.482,1.06),.126,.18);q.out(.302,.268)
    q=Event('Roof',1.638);q.a(0,airy(1.55,473,188,6),.367)
    for i in range(3):q.a(.156+i*.256,shell(.484,621-i*52,.069),.097,.512)
    q.a(.158,rasp(1.35,76,168,.42,.22),.349,-.38);q.out(.286,.233)
    q=Event('Booth',1.123);q.a(0,transient(.111,155,.028),.76);q.a(.028,tuner(.459),.37,.23)
    q.a(.12,swoop(.714,82,219,.038,.158,1.74),.341)
    q.a(.585,shell(.291,209,.029),.26,-.26);q.a(.627,rasp(.171,180,3620,.049),.37);q.out(.302,.136)
if __name__=='__main__':
    contacts();move();danger();menu();streets()
    print('Rendered',len(list(WAV.glob('*.wav'))),'masters')
