"""风暴港交锋录音台。单声源固定样值，多层机械、皮革、空气、海面和音程完全合成。"""
from waves import *
from band import voice,drum
def begin(d):
 global x
 x=np.zeros(round(S*d))
def put(when,y,vol=1):panadd(x,y,when,vol)
def finish(n,pk=-9,space=.12,sat=1.4,group='Combat',length=.42):
 y=filt(x,36,'high')
 y=room(y,length,.009,space,6900)
 y=np.tanh(nrm(y)*sat)*fade(tm(len(y)/S),.00039,.025)
 return wav(group,n,y,pk)
def tooth(at,f=710,l=.38,g=.45):
 t=tm(max(.11,l*.55))
 y=metal(t,f,l)+noise(t,2000,10800)*.71*np.exp(-t*311)
 put(at,y*fade(t,.0003,.008),g)
def air(at,d,low,high,g=.4,peak=.27,bend=False):
 t=tm(d);u=t/d
 w=interp(u,0,0,peak*.55,.31,peak,1,peak+(1-peak)*.35,.39,1,0)**1.45
 a=noise(t,low,high);b=noise(t,low*2.3,min(17500,high*2.76))
 if bend:u=1-u
 y=(a*u+b*(1-u))*w
 put(at,y,g)
def slam(at,f,g,d=.052):
 t=tm(d*5.12)
 y=drop(t,f,f*2.8,.017,d)+.43*drop(t,f*1.88,85,.029,d*.56)
 y+=noise(t,f*.62,f*2.13)*np.exp(-t/(d*.78))*.46
 put(at,y*fade(t,.00059,.019),g)
def skin(at,d,g):
 t=tm(d*6)
 z=np.exp(-t/d)*noise(t,450,3880)*.6+np.exp(-t/(d*.41))*noise(t,2500,11100)*.61
 z+=np.exp(-t/(d*1.7))*noise(t,125,740)*.44
 put(at,z*fade(t,.00042,.007),g)
def scuff(at,d,level):
 air(at,d,435,1770,level,.43)
 for j in range(13):
  t=tm(.047);y=noise(t,2200,8400)*np.exp(-t*140)
  put(at+gen.uniform(0,d*.79),y*fade(t,.0005,.009),gen.uniform(.12,.39)*level)
def edge(at,f,g,decay=.3):
 t=tm(decay*2)
 y=modes(t,f,[(1,.94,.58*decay),(1.004,.53,.49*decay),(1.381,.68,.21*decay),(2.498,.31,.19*decay),(3.05,.21,.31*decay),(4.41,.32,.16*decay)])
 y+=np.sin(tau*f*(t+.015*(1-np.exp(-12*t))))*np.exp(-t*13)*.69
 put(at,y*fade(t,.00058,.027),g)
def steam(at,d,g):
 t=tm(d)
 gas=noise(t,1300,7200)*.41+noise(t,660,3020)*.45+noise(t,5000,10400)*.25
 gas*=np.sin(251*t+np.sin(403*t)*.22)*.16+.84
 put(at,gas*fade(t,.007,.032)*np.exp(-t*2/d),g)
def bubbles(at,d,count,g=1):
 for k in range(count):
  f=gen.uniform(465,2950);t=tm(.072)
  y=np.sin(tau*t*f*(1+t*3))*np.exp(-t*106)*fade(t,.002,.009)
  put(at+gen.uniform(0,d),y,gen.uniform(.13,.51)*g)
def whoosh(n,d,f,typ='cloth',powr=1,rev=False):
 begin(d+.128);t=tm(d)
 u=t/d;phase=u if not rev else 1-u
 wind=interp(u,0,0,.09,.32,.25,1,.5,.42,.79,.13,1,0)**1.3
 y=noise(t,f*.42,f*1.64)*.57
 y+=noise(t,f*1.45,f*4.4)*((1-phase)*.58)+noise(t,1930,6680)*.14
 if typ=='blade' or typ=='iai':
  p=phi(f*(2.5-1.37*phase))
  y+=np.sin(p+np.sin(p*2)*.4)*.41+np.sin(2.48*p)*.13
  y+=noise(t,4800,11300)*.24
  if typ=='iai':
   tooth(0,1189,.43,.25);edge(.016,1630,.079,.28)
   air(.031,d*.74,1180,4310,.125,.21)
 elif typ=='motor':
  y+=noise(t,265,987)*.21
  steam(.015,d,.216)
  tooth(.008,316,.23,.23);tooth(.04,454,.18,.138)
 elif typ=='floor':
  scuff(.015,d*.88,.29);bubbles(.024,d*.7,11,.14)
  y+=noise(t,290,1200)*.24
 put(0,y*wind)
 finish(n,-16+powr,.089,1.45)
def contact(n,cls,s):
 # weight from 0 to 3
 blade=cls=='blade'; glove=cls=='glove'
 begin([.216,.304,.466,.68][s]);f=[110,87,69,56][s]
 skin(0,.009+.003*s,.83);slam(.001,f,1,.038+.014*s)
 skin(.009,.013+.003*s,.54);slam(.014,f*1.79,.58,.027+.007*s)
 if blade:
  edge(.001,[1290,1046,893,738][s],.37,.102+.074*s)
  air(.004,.085+.028*s,2170,6930,.28,.07)
  for k in range(3+s):
   tooth(.018+gen.uniform(0,.011*s+.016),gen.uniform(2000,4950),.16,.084)
 elif glove:
  for j in range(2+s):
   tooth(.003+j*(.009+s*.003),426-54*s+j*93,.31+s*.07,.44/(j+1)**.64)
  steam(.038,.078+.036*s,.41)
 else:
  skin(.004,.016+.002*s,.61);scuff(.014,.058+s*.028,.21)
 if s>=2:
  slam(.04,f*.9,.61,.088);air(.025,.194,63,262,.23,.091)
 if n=='HitDrive':
  # The sprung latch is free. This catch is part of the first connect only.
  tt=tm(.139)
  put(.062,metal(tt,1343,.381)*fade(tt,.0012,.035),.36)
  put(.071,metal(tt,1789,.262)*fade(tt,.0012,.035),.26)
 if s==3:
  if blade:
   # paper cut: a carved gap after the attack transient
   x[round(.03*S):round(.086*S)]*=.22
   air(.064,.231,890,6810,.28,.108);edge(.089,1491,.21,.31);skin(.085,.035,.52)
  else:
   tooth(.045,553,.41,.41);steam(.087,.19,.53);skin(.066,.024,.74)
  slam(.077,48,1.03,.114)
 finish(n,[-9,-8,-7.4,-7][s],.105+s*.028,1.88+.19*s)
def mechanics():
 begin(.45);scuff(0,.109,.28);air(.006,.18,1500,5720,.18,.61);tooth(.012,862,.37,.29);tooth(.095,580,.34,.32)
 finish('Sheathe',-14,.11)
 # full: single composite shackle click with clean ringing fifth, no bass pulse
 begin(.393);tooth(0,860,.12,.33);tooth(.006,3120,.18,.234)
 t=tm(.36)
 p=np.sin(tau*2349.32*t)+.29*np.sin(tau*3520*t)+.17*np.sin(tau*4704*t)
 put(.003,p*np.exp(-t*10.9)*fade(t,.002,.056),.53)
 put(.001,metal(t,1174.66,.37)*fade(t,.001,.05),.39)
 finish('Full',-9.2,.121,1.32)
 begin(.206);air(.002,.116,525,2120,.14,.49,True);tooth(.004,786,.21,.22);tooth(.067,498,.19,.32);scuff(.021,.102,.095)
 finish('Feint',-13.4)
 begin(.21);tooth(.002,548,.14,.32);air(0,.097,1000,3870,.124,.51,True)
 finish('Draw',-16)
 begin(.334);tooth(.001,227,.36,.53);tooth(.037,366,.25,.37);steam(.016,.255,.41)
 t=tm(.215);put(0,np.sin(phi(84+257*(t/.215)**1.4))*fade(t,.087,.114),.128);finish('Prime',-13,.089)
 begin(.162);tooth(.001,316,.18,.61);steam(.003,.112,.48);tooth(.033,761,.27,.42);finish('Relatch',-13)
 begin(.284);tooth(.001,510,.28,.36);slam(.004,192,.37,.022);air(.003,.115,1400,5300,.18,.22)
 t=tm(.242);put(0,modes(t,784,[(1,1,.068),(1.252,.62,.044),(2.28,.28,.049),(3.8,.18,.029)])*fade(t),.78);finish('Guard',-10,.174)
 begin(.305);tooth(0,283,.35,.41);slam(.003,138,.88,.031);steam(.023,.154,.38)
 for a,f in [(0,412),(.052,329)]:
  tooth(a,f,.28,.68);skin(a,.008,.42)
 finish('Armor',-8.5,.084,1.83)
 begin(.265);skin(.001,.012,.88);tooth(0,619,.19,.31);slam(.001,102,.82,.043)
 t=tm(.171);p=phi(119+640*np.exp(-t*53));put(.006,np.sin(p+np.sin(2.49*p)*1.23)*np.exp(-t*29)*fade(t,.001,.019),.297)
 skin(.014,.019,.72);tooth(.009,1188,.25,.29);tooth(.027,843,.24,.31);skin(.032,.009,.481)
 finish('Break',-8.4,.081,1.92)
 begin(.164);scuff(.001,.112,.18);skin(.002,.007,.25);tooth(.024,485,.2,.114);finish('Grab',-15)
 begin(.321);air(0,.146,390,2450,.19,.18);skin(.003,.015,.53);edge(.001,1112,.27,.14);edge(.052,1661,.21,.12);finish('Tech',-10)
 begin(.382);slam(.002,78,.88,.066);air(.011,.26,146,1310,.32,.39);skin(.005,.018,.75);scuff(.022,.144,.18);finish('Throw',-8)
 begin(.484);slam(.001,62,.94,.079);skin(.001,.031,.57);tooth(.014,245,.32,.21);air(.035,.265,290,2310,.28,.36);bubbles(.017,.21,45,.21);slam(.126,89,.31,.041);finish('Down',-9,.19)
 for who in ('Ran','Yue'):
  y=who=='Yue'
  for n,d in [('Dash',.35),('Jump',.244),('Step',.184),('Land',.28),('Rise',.292)]:
   begin(d);level={'Rise':.21,'Step':.32,'Jump':.47,'Dash':.6,'Land':.65}[n]
   ft=103 if y else 151
   slam(.002,ft,level,.027);skin(.002,.012,level*.47);scuff(.008,d*.51,.13)
   if n in ('Dash','Jump','Rise'):air(.008,d*.72,145,850,.181,.28,True)
   if n in ('Dash','Land'):bubbles(.021,.091,17,.135)
   tooth(.019,340 if y else 1207,.17,.113)
   if y:tooth(.049,510,.22,.083)
   if n=='Land':slam(.037,ft*1.23,.24,.024)
   finish(who+n,{'Step':-22,'Land':-14,'Jump':-16,'Dash':-14,'Rise':-17}[n],.092)
def finale(who):
 begin(1.62)
 slam(.002,54,.93,.135);skin(.003,.031,1.03)
 if who=='Ran':
  edge(.002,1001,.61,.26);edge(.018,1496,.29,.37);air(.026,.41,1880,6950,.51,.191)
  t=tm(.49);put(.131,np.sin(phi(1320+658*np.exp(-t*15)))*np.exp(-t*9.5)*fade(t,.002,.069),.33)
 else:
  for i in range(3):
   tooth(.001+i*.049,264+i*91,.74,.61);steam(.009+i*.043,.272,.47)
  tooth(.185,173,1.4,.47)
 slam(.143,43,1.48,.195);skin(.145,.048,.86)
 air(.137,.74,72,273,.28,.18);tooth(.149,289,1.67,.28)
 for j in range(9):
  tooth(.198+gen.uniform(.04,.321),gen.uniform(405,2730),.41,gen.uniform(.046,.127))
 put(.19,voice('horn',38,1.14,1),.19);put(.26,voice('horn',45,.91,0),.114)
 finish('Finish'+who,-6,.26,2.29,'Combat',1.42)
def ui():
 for n,keylist,d,pk in [
 ('Navigate',[74],.119,-18),('Back',[69,62],.242,-14),('Confirm',[74,81],.276,-14),
 ('PickRan',[74,81,84],.473,-12),('PickYue',[50,57,62],.473,-12),
 ('PauseOn',[69,65,62],.49,-13),('Resume',[62,65,69],.45,-13),('Rematch',[62,65,69,74],.575,-12)]:
  begin(d)
  for j,k in enumerate(keylist):
   at=j*(.078 if n!='Confirm' else .047);put(at,voice('wire' if n in ('PickYue','Back','PauseOn') else 'bell',k,.14 if n!='Navigate' else .069,1),.37)
   tooth(at,520+j*82,.071,.093)
  if n=='PickYue':steam(0,.21,.12)
  if n=='PickRan':edge(.036,1260,.082,.24)
  finish(n,pk,.142,1.2,'System')
 for n,d,keys in [('Round',1.19,[50,57,60]),('Fight',.61,[50,62]),('RoundWin',1.43,[62,69,77]),('DrawGame',1.29,[65,64,62]),('Timeout',1.14,[69,62]),('WinRan',1.42,[74,81,84,82,81,86]),('WinYue',1.42,[50,57,60,58,57,62])]:
  begin(d)
  for j,k in enumerate(keys):
   a=j*{'Round':.284,'Fight':.013,'RoundWin':.153,'DrawGame':.22,'Timeout':.176,'WinRan':.126,'WinYue':.126}[n]
   put(a,voice('horn' if n in ('Round','Fight','WinYue','Timeout') else 'wire',k,.31 if j<len(keys)-1 else .79,j%3),.34)
   if n!='Fight':put(a,voice('bell',k+12 if k<70 else k,.38,j%3),.16)
   put(a,drum('rail' if n in ('Round','Timeout') else 'tom2' if j%2 else 'tom1',j%3),.19)
  if n=='Round':air(.63,.52,290,2140,.149,.76,True)
  if n=='Fight':
   put(0,drum('crash',1),.25);slam(.001,88,.4,.061);steam(.015,.27,.16)
  if n.startswith('Win'):put(.624,drum('crash',2),.177)
  finish(n,-11 if n=='Fight' else -12,.201,1.36,'System',.66)
def harbor():
 # waves lapping back under the steel grate, buoy bells, distant double siren
 begin(32);Y=np.zeros((len(x),2));t=tm(32)
 for j in range(2):
  w=1+.28*np.sin(t*tau*3/32+j*.6)+.16*np.cos(t*tau*7/32)
  a=noise(t,49,181)*.13*w+noise(t,215,658)*.063*w*w+noise(t,1140,4070)*.022*w
  a+=.018*np.sin(tau*55*t)+.011*np.sin(tau*110*t)*w
  # short equal-power cross dissolve inside synthetic wind only
  a[:9600]=a[:9600]*np.sin(np.arange(9600)*np.pi/19200)+noise(tm(.2),90,490)*np.cos(np.arange(9600)*np.pi/19200)*.11
  Y[:,j]=a
 for j in range(10):
  at=3.09*j+gen.uniform(.03,.73);d=gen.uniform(2.4,3.9);begin(d);air(.001,d,305,1450,.11,.35);air(.36,d-.4,980,3960,.037,.18);bubbles(.41,d*.51,137,.066)
  panadd(Y,x,at,1,gen.uniform(-.84,.81),True)
 for j in range(9):
  begin(2.21);tooth(.001,581 if j%2 else 746,2.9,.061)
  panadd(Y,room(x,1.72,.051,.67,3600),gen.uniform(0,32),.61,.76,True)
 for at,d in [(3.1,1.93),(5.58,.88),(24.48,2.57)]:
  for k,v in [(38,.19),(45,.087),(50,.029)]:panadd(Y,voice('horn',k,d,2),at,v,-.61,True)
 Y=room(Y,2.1,.065,.27,2170,True)
 # wrap the last half second through the start and remove the overlap
 m=24000;u=np.linspace(0,np.pi/2,m)[:,None]
 Y[:m]=Y[:m]*np.sin(u)+Y[-m:]*np.cos(u)
 wav('Music','Harbor',Y[:-m],-9,-28.5)
if __name__=='__main__':
 for k,d,h,typ,w,rev in [
 ('Hilt',.095,350,'cloth',0,False),('Cut',.147,637,'blade',1,False),('Cleave',.217,438,'blade',2,False),
 ('Quick',.138,778,'iai',2,False),('Rain',.231,622,'iai',3,False),('RiseCut',.176,679,'blade',1,True),
 ('Tide',.209,524,'blade',1,False),('Jab',.105,307,'motor',0,False),('Cross',.157,236,'motor',1,False),
 ('Hammer',.213,174,'motor',2,False),('Rush',.19,165,'motor',2,False),('Second',.139,274,'motor',2,True),
 ('Upper',.208,271,'motor',2,True),('Slide',.234,162,'floor',1,False),('KickL',.124,287,'cloth',0,True),
 ('KickM',.15,214,'cloth',1,False),('KickH',.205,176,'cloth',2,True),('Heel',.248,125,'cloth',2,False),
 ('Sweep',.147,214,'floor',1,False),('Reach',.109,375,'cloth',0,True)]:
  whoosh('Air'+k,d,h,typ,w,rev)
 for k,cls,s in [('Tap','skin',0),('Cut','blade',1),('Cleave','blade',2),('Rain','blade',3),
  ('Jab','glove',0),('Cross','glove',1),('Hammer','glove',2),('Drive','glove',2),('Second','glove',3),
  ('KickL','skin',0),('KickM','skin',1),('KickH','skin',2)]:
  contact('Hit'+k,cls,s)
 mechanics();finale('Ran');finale('Yue');ui();harbor()
