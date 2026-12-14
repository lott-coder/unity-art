"""Tap, branch, porcelain, frost. Seconds relative to the corresponding gameplay event."""
from loom import *
class Fx(Tape):
    def tone(self,at,k,n,v=.4,d=.45,p=0):self.put(voice(k,n,d),at,v,p)
    def hit(self,at,f,v,d=.075,p=0,m=0):
        t=time(min(.98,d*6))
        self.put(wood(t,f,d,m),at,v,p)
    def beat(self,at,f,v,d=.1,p=0,h=1):self.put(drum(time(min(1.45,d*6)),f,d,h),at,v,p)
    def air(self,at,lo,hi,v,d,a=.003,p=0):
        t=time(d)
        self.put(texture(t,lo,hi,d*.36,a)*(1+.21*drift(t,92)),at,v,p)
    def bend(self,at,f,g,v,d,a=.003,p=0,bright=.12):
        t=time(d);ph=phi(f*(g/f)**(t/t[-1]))
        self.put((np.sin(ph)+bright*np.sin(ph*2)+.092*np.sin(ph*3))*env(t,a,d*.44),at,v,p)
    def crack(self,at,count,span,lo,hi,v,width=.49):
        for _ in range(count):
            dt=u(0,span)
            self.hit(at+dt,u(lo,hi),u(.28,1)*v*(1-.64*dt/span),u(.004,.024),u(-width,width),u(.17,.97))
    def brush(self,at,d,lo,hi,v,q=0,wide=.45,center=.42):
        t=time(d)
        w=t/d
        pulse=(np.sin(np.pi*w)**1.27)*np.exp(-((w-center)*2)**2)
        for a in [-1,1]:
            color=lo if a<0 else hi
            air=noise(t,color*.47,color*1.8)*(1+.15*drift(t,56))
            self.put(air*pulse*((1-w) if a<0 else w),at,v,q+wide*a)
    def bead(self,at,f,v,p):
        t=time(.089)
        self.put(np.sin(phi(f*(1+.53*ramp(t,0,.055))))*np.exp(-t/.017)*env(t,.002,.022),at,v,p)
    def liquid(self,at,d,v,n,p=0):
        self.brush(at,d,740,2500,v*.27,p,.19)
        for i in range(n):
            self.bead(at+u(0,d),u(380,1580),v*u(.16,1),p+u(-.21,.21))
def C(key,d):return Fx('CombatAudio/'+key,d)
def J(key,d):return Fx('JourneyAudio/'+key,d)
def combat():
    for key,r in [('Step',.64),('Walk1',.2),('Walk2',.29),('Walk3',.13),('Run1',.83),('Run2',1),('Run3',.91)]:
        f=C(key,.151 if r>.6 else .21)
        f.beat(.002,u(103,138),.48,.037,h=.52)
        f.air(0,180,760,.33,.087)
        f.air(.009,1250,4300,.159,.074)
        f.air(.039,440,1650,.19,.073 if r>.6 else .133,.011)
        f.crack(.003,19,.072,490,3900,.072,.19)
        f.hit(.013,u(262,336),.09,.019)
        f.print(-10.2-3*(1-r),wet=.032)
    for i,d in enumerate((.22,.245,.352)):
        f=C('Slash'+str(i+1),d)
        h=[.104,.104,.161][i]
        f.brush(.003,h*1.77,[370,1920,300][i],[1820,430,2230][i],.43,0,[.51,-.57,.66][i],.55)
        f.brush(.013,h*1.67,2500,4200,.112,0,.63)
        f.bend(h*.24,[370,610,272][i],[570,360,782][i],.221,h*1.36,h*.63)
        f.crack(h*.59,14+i*5,h,1060,4200,.112)
        if i==2:f.beat(h-.026,141,.244,.052,h=.28)
        f.print(-11+i*1.2,wet=.066)
    f=C('Dash',.269)
    f.brush(0,.18,3500,183,.55,0,-.62,.29)
    f.bend(.005,382,74,.53,.18,.019)
    f.air(.057,275,795,.269,.205)
    f.crack(.11,9,.104,740,3650,.136)
    f.print(-8.7)
    f=C('Drink',.703)
    f.hit(.003,1040,.19,.092,m=.94)
    f.liquid(.052,.247,.355,24)
    for a in (.135,.29):
        f.bend(a,307,145,.355,.123,.025)
    f.tone(.302,'harp',71,.43)
    f.tone(.367,'glass',78,.152)
    f.print(-10,wet=.095)
    f=C('Plant',.862)
    f.beat(.003,117,.68,.133,h=.4)
    f.hit(.008,340,.27,.062)
    f.crack(.014,29,.29,600,3000,.134)
    for i,n in enumerate([50,57,66,69,74]):
        f.tone(.049+i*.046,'harp',n,.41-i*.041,.49,-.38+i*.19)
    f.tone(.069,'choir',62,.253,.479)
    f.brush(.02,.57,322,3210,.107)
    f.print(-8.7)
    f=C('Ready',.283)
    f.tone(0,'bamboo',74,.52)
    f.tone(.061,'harp',81,.222)
    f.print(-17)
    f=C('Recall',.392)
    f.bend(.002,147,880,.401,.192,.058)
    f.brush(0,.18,380,3100,.37,0,.69,.58)
    for j,n in enumerate([57,66,71,78]):
        f.tone(.018+j*.03,'silk',n,.221,.14,-.56+j*.34)
    f.hit(.139,590,.26,.048,.09,.3)
    f.crack(.142,12,.101,1200,4700,.134)
    f.print(-10.4,wet=.082)
    f=C('Hurt',.216)
    f.beat(0,108,.92,.055,h=1.5)
    f.bend(.004,413,126,.49,.155,.006,0,.45)
    f.air(.021,260,1950,.28,.16)
    f.beat(.066,73,.4,.035)
    f.print(-7.3,wet=.07)
    f=C('Windup',.217)
    f.air(0,1600,3600,.11,.083)
    f.bend(0,425,792,.41,.171,.006,.01,.33)
    f.bend(.024,639,1189,.167,.157,.025,-.08)
    f.hit(.001,830,.32,.045)
    f.brush(0,.206,811,2310,.142,0,.29,.38)
    f.print(-6.4,wet=.027)
    f=C('Lock',.186)
    for i,h in enumerate([1140,1520]):
        f.hit(.064*i,h,.25,.022,0,.45)
        f.bend(.064*i,h,h*.97,.495,.085,.0018,0,.32)
    f.print(-5.9,wet=.022)
    for name in ['Rush','Ice','Shock','Freeze','WarnIce','WarnShock','WarnFreeze']:
        impact=not name.startswith('Warn')
        k=name.removeprefix('Warn')
        f=C(name,dict(Rush=.176,Ice=.132,Shock=.43,Freeze=.606)[k] if impact else .247)
        if k=='Rush':
            f.beat(0,125,.6,.049)
            f.brush(0,.17,1343,180,.48,0,-.3,.23)
            f.bend(0,283,69,.38,.151)
        if k=='Ice':
            f.bend(.001,2660,709,.157,.102,.004)
            f.crack(.005,26,.084,1430,5100,.218)
            if impact:
                f.air(.019,980,7100,.24,.084)
                f.beat(.025,226,.51,.026)
            else:f.bend(.099,2100,730,.147,.096)
        if k=='Shock': # expanding with two rising impacts
            if impact:f.beat(.001,71,.95,.17,h=1.42)
            for z in (-1,1):
                f.bend(.002,169,565,.102,.209,.003,.61*z)
                f.hit(.071,442,.226,.041,z*.57)
                f.brush(.005,.19,330,2400,.147,0,z*.77)
            if impact:f.beat(.146,103,.489,.087)
        if k=='Freeze': # ice contracts to centre
            for i in range(3):
                t=i*.063 if not impact else i*.107
                f.hit(t,1770-446*i,.45,.034,(-1)**i*.45,.78)
                f.crack(t,13,.076,1400,6200,.137,.83-.35*i)
            for p in [-1,1]:f.bend(.002,1220+37*p,245,.103,.223,.004,p*.69)
            if impact:
                f.crack(.015,72,.435,790,5100,.261,.92)
                f.brush(.008,.48,4870,430,.28)
                f.tone(.132,'glass',71,.205)
        f.print(-8.2 if impact else -6.6,wet=.062)
    f=C('Contact',.082)
    f.beat(0,218,.51,.022)
    f.air(0,340,1270,.234,.056)
    f.hit(.003,479,.16,.014)
    f.print(-13.2,wet=.018)
    f=C('Peel',.104)
    f.beat(.002,282,.51,.021)
    f.hit(.005,2145,.292,.013,.11,.63)
    f.air(.002,2710,6750,.18,.042)
    f.crack(.012,12,.058,1530,4260,.295)
    f.print(-10.6,wet=.032)
    f=C('Break',.742)
    f.beat(0,71,.93,.158,h=1.45)
    f.hit(.002,453,.55,.057,.05,.94)
    f.air(.019,1410,6380,.264,.221)
    f.crack(0,83,.374,960,5640,.316,.88)
    f.bend(.037,762,103,.28,.217)
    for i,n in enumerate((50,57,62)):
        f.tone(.051+i*.04,'qin',n,.336,.43,i*.29-.29)
    f.print(-4.5,wet=.13)
    f=C('Recoat',.443)
    f.brush(0,.309,4060,790,.25,0,-.61,.72)
    f.crack(.002,29,.22,1200,3200,.092)
    f.hit(.228,670,.314,.043,0,.75)
    f.beat(.238,157,.41,.05)
    f.print(-10.9)
    f=C('Defeat',.983)
    f.air(0,250,1030,.21,.246)
    f.crack(.005,27,.368,1640,3410,.09)
    for i,n in enumerate([62,69,74,78]):
        f.tone(.028+.071*i,'harp',n,.4-.038*i,.63,-.38+.24*i)
    f.tone(.083,'choir',66,.2,.49)
    f.print(-9.8,wet=.24)
    f=C('Phase',.928)
    f.beat(0,65,.8,.236)
    f.beat(.138,92,.454,.115)
    f.bend(0,172,86,.27,.513)
    f.crack(0,44,.35,741,3611,.215)
    for i,n in enumerate([47,54,59]):
        f.tone(.085+.034*i,'alto',n,.26,.414,i*.46-.44)
    f.print(-7.7)
def journal():
    for name,d,notes,peak in [
        ('Move',.073,[74],-11),('Page',.191,[66,69],-14.4),('Confirm',.234,[69,74],-12.8),('Back',.155,[66,62],-14.2),
        ('Equip',.291,[66,71,74],-12.9),('Buy',.589,[74,81,86],-10.9),('Retry',.506,[57,62,66,69],-11.1),
        ('Token',1.415,[71,74,81,78],-9.7),('Deliver',1.93,[66,69,71,74,81],-9.6),
        ('Depart',2.06,[57,69,71,74,78,76],-8.7),('Tea',1.83,[57,62,66,71],-10.6),('Win',1.21,[62,66,69,74],-10.1),
        ('Lose',2.46,[62,59,54,47],-9.2),('Bell',1.27,[62,69],-13.9),('Clear',3.396,[69,71,74,78,76,81],-8.8)]:
        f=J(name,d)
        if name in ('Page','Equip','Back','Move'):
            f.brush(0,d*.76,1320,3480,.112 if name!='Page' else .247,0,.16)
        if name in ('Buy','Equip','Confirm','Retry'):f.hit(.004,535,.27,.036)
        if name=='Equip':
            f.hit(.11,777,.31,.023)
            f.crack(.011,15,.14,2260,5540,.069)
        if name=='Tea':
            f.hit(0,1280,.33,.114,m=.96)
            f.liquid(.055,.412,.178,47)
            f.air(.179,1510,5150,.083,.91,.221)
        if name in ('Lose','Clear','Depart','Deliver','Retry'):
            f.beat(.005,74,.4,.21,h=.35)
            f.brush(.013,d*.57,220,2370,.088)
        for j,n in enumerate(notes):
            t=j*min(d*.59/len(notes),.38)
            if name=='Clear':t=[.25,.452,.652,1.25,1.452,2.05][j]
            if name=='Depart':t=[0,.071,.241,.411,.921,1.091][j]
            if name=='Tea':t+=.16
            k='bamboo' if d<.32 else ('felt' if name=='Lose' else ('bell' if name in ('Bell','Buy') else 'silk'))
            f.tone(t,k,n,.412 if not j else .352,min(d*.43,1.1),.19*(j%2*2-1))
            if d>1.3 and j%2==0:
                f.tone(t,'bow' if name=='Lose' else 'choir',n-12,.188,.688,-.22)
            if name in ('Token','Deliver','Clear') and j>1:f.tone(t+.013,'glass',n+12,.122,.7,.36)
        if name=='Clear':
            for n in (38,57,66,74):f.tone(1.449,'bow',n,.12,1.209)
        f.print(peak,wet=.21 if d>1 else .066,rt=1.76)
    f=J('Bloom',2.92)
    f.beat(.005,87,.62,.182)
    f.brush(.015,2.21,271,3164,.183)
    for i,n in enumerate([38,50,57,62,66,69,71,74,76,81]):
        at=(i/10)**.83*1.72
        p=-.6+i*.128
        f.hit(at,u(240,521),.232,.058,p)
        f.crack(at,9,.26,580,2160,.144)
        f.tone(at+.035,'harp',n,.47,.846,p)
    f.tone(1.21,'choir',62,.29,1.21)
    f.tone(1.38,'choir',69,.18,.75)
    f.print(-8.4,wet=.21)
if __name__=='__main__':combat();journal()

