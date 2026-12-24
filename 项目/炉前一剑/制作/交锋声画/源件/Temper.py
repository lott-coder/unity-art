"""离线分层拟音，确定性种子，48 kHz。仅声音成品进 Unity。"""
import numpy as np, soundfile as sf, scipy.signal as dsp
import sys, json, hashlib
from pathlib import Path
R=48000
out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
lab=Path(__file__).resolve().parents[1]/'验证';lab.mkdir(exist_ok=True)
rng=np.random.default_rng(223408)
def norm(s):return s/max(1e-9,np.max(abs(s)))
def sat(s):return np.tanh(s)
def bp(x,lo,hi,n=2):return dsp.sosfilt(dsp.butter(n,[lo,hi],fs=R,btype='band',output='sos'),x)
def start(sec):
 global t,x
 t=np.arange(round(R*sec))/R;x=np.zeros(t.size)
def tap(y,pos=0):
 k=round(pos*R)
 if k<len(x): x[k:]+=y[:len(x)-k]
def env(a,d):return -np.expm1(-t/a)*np.exp(-t/d)
def noise(lo,hi):return bp(rng.normal(0,1,t.size),lo,hi)
def grit(pos,amp,lo,hi,dec,attack=.0002,rough=0):
 a=noise(lo,hi)
 if rough:a*=.7+np.tanh(noise(38,217)*9)*rough
 tap(amp*norm(a*env(attack,dec)),pos)
def drop(pos,amp,f0,f1,dec,bend=.012,attack=.00055):
 phi=2*np.pi*(f1*t+(f0-f1)*bend*(1-np.exp(-t/bend)))
 tap(amp*norm(np.sin(phi)*env(attack,dec)),pos)
def modes(pos,amp,partials,dec,unc=.003):
 y=0
 for f,g,s in partials:
  phase=rng.uniform(-.4,.4); ff=f*(1+rng.normal()*unc)
  y+=g*env(.00028+(.00011*1500/f),dec*s)*np.sin(2*np.pi*ff*t+phase)
 tap(amp*norm(y),pos)
def slots(pos,duration,count,amp,lo,hi):
 for i in range(count):
  off=rng.uniform()**1.6
  grit(pos+off*duration,amp*(1-.65*off)*rng.uniform(.2,1),lo*rng.uniform(.5,1.5),hi,rng.uniform(.0006,.006))
def metal(pos,vol,pit,dec,bell):
 partials=[(1,.47,.74),(1.53,.22,.56),(2.69,.58,1),(2.715,.27,.92),(3.93,.23,.68),(4.72,.18,.45),(6.21,.29,.42),(8.04,.13,.38),(10.56,.13,.26)]
 modes(pos,vol,[(a*pit,b,c) for a,b,c in partials if a*pit<15000],dec)
 if bell:
  modes(pos+.003,vol*.57,[(pit*1.849,1,1.09),(pit*1.861,.37,.87),(pit*5.742,.24,.56),(pit*4.246,.39,.41)],dec)
def forged(pos,gain,heavy=1):
 grit(pos,gain,570,8900,.007/ heavy)
 grit(pos+.0015,gain*.61,3800,15000,.012)
 grit(pos+.003,gain*.75,200,1100,.016)
 drop(pos,gain*.6,500,135,.021)
 slots(pos+.005,.028,8,gain*.24,1550,9800)
def room(x,wet):
 h=np.zeros(round(.215*R));h[0]=1
 for tm,g in [(.0117,.13),(.018,-.16),(.0295,.17),(.043,.1),(.069,-.09),(.099,.052)]:
  h[round(tm*R)]=g*wet
 z=np.arange(len(h))/R
 h+=bp(rng.normal(0,.004,len(h)),460,7600)*np.exp(-z/.049)*np.clip((z-.013)*130,0,1)*wet
 return dsp.fftconvolve(x,h)[:len(x)]
bank={}; stats={}
def save(name,peak,wet=.54,drive=1.6):
 y=room(sat(norm(bp(x,45,19200))*drive),wet)
 y*=np.clip((t[-1]-t)/.028,0,1)**2*np.clip(t/.00010,0,1)
 y=norm(y)*10**(peak/20)
 path=out/('Sfx'+name+'.wav');sf.write(path,y,R,subtype='PCM_16')
 y=sf.read(path)[0];bank[name]=y
 stats[name]=dict(duration_ms=round(len(y)*1000/R),peak_dB=round(20*np.log10(abs(y).max()),2),energy95_ms=round(np.searchsorted(np.cumsum(y**2),.95*(y**2).sum())*1000/R,2),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
def air(a,b,dyn,body,foil):
 # Sweep resonant air down as the edge crosses the listener.
 q=t/dyn
 y=0
 for j,f in enumerate(np.geomspace(a,b,15)):
  pos=.73-.64*j/14
  v=noise(f*.65,f*1.27)
  y+=np.exp(-((q-pos)/.225)**2)*v/np.std(v)*(.86+.14*np.sin(6*j))
 arc=np.sin(np.pi*np.clip(q,0,1))**1.42
 tap(.92*norm(y*arc*(1+.24*np.cos(39*t))))
 tap(body*norm(noise(74,291)*arc))
 tap(foil*norm(noise(3520,12680)*arc**2.5))
 tap(foil*.24*norm(np.sin(2*np.pi*(2570*t-2670*t*t))*arc))
for n,a,b,dyn,heavy,sh,lev in [
 ('Slash',410,5600,.153,.32,.48,-13.2),('Return',300,4640,.176,.52,.4,-12.8),
 ('PairOne',230,3610,.19,.69,.26,-12.2),('PairTwo',290,4460,.182,.56,.37,-12.0),
 ('Crush',122,2950,.238,1.07,.14,-10.6),('Pursuit',212,4380,.202,.83,.28,-11.7)]:
 start(dyn+.106);air(a,b,dyn,heavy,sh)
 if n=='Crush':
  drop(.046,.48,248,61,.064,.054);grit(.026,.35,310,625,.047,.012,.35)
 if n=='Pursuit':
  grit(.01,.39,1235,4915,.042,.013,.39)
 save(n,lev-1.25,.33,1.32)
start(.29)
metal(0,.36,335,.078,False);metal(.064,.28,455,.054,False)
grit(.005,.29,520,3400,.09,.046,.69);slots(.002,.108,20,.14,1800,9320)
drop(.002,.25,137,221,.052,.057)
save('Lift',-16)
start(.29)
drop(.008,.79,211,69,.042);grit(0,.7,95,580,.034,.001);grit(.014,.5,915,4120,.028,.002,.58)
metal(.029,.24,402,.036,False);slots(.003,.065,16,.25,926,8500)
save('Step',-13.7)
start(.30)
grit(0,.92,312,1980,.016);drop(.002,.9,376,74,.031);drop(.012,.53,134,56,.043)
grit(.013,.71,892,7106,.024,.002,.61);grit(.005,.26,3670,11000,.016)
slots(.005,.073,23,.28,605,5100);metal(.021,.19,311,.025,False)
save('Cut',-8.4,.47,2.12)
start(.264)
forged(0,.83);metal(.001,.91,446,.054,False);metal(.012,.52,537,.041,False)
grit(.019,.48,730,4680,.028,.0035,.84);drop(.002,.62,395,148,.018)
save('Block',-9.2,.62,1.88)
start(.368)
forged(0,1.13);metal(.0004,1.06,899,.081,True);metal(.0025,.58,697,.04,False)
grit(.006,.51,2200,15300,.021);drop(.002,.47,407,111,.025)
# Pair of inharmonic resonances. Tail comparison keeps the strike sample identical.
raw=x.copy();save('ParryLong',-6.8,.47,1.95)
x=raw; x*=np.interp(t,[0,.058,.12,.191,.217],[1,1,.35,.035,0])
x=x[:int(.228*R)];t=t[:len(x)];save('Parry',-6.8,.47,1.95)
(out/'SfxParryLong.wav').unlink();stats.pop('ParryLong')
start(.61)
drop(.004,1,191,49,.104,.046);drop(.014,.51,288,94,.05,.021)
grit(.004,.75,52,749,.065,.003,.44);forged(.017,.71,.52)
metal(.016,.53,271,.098,False);metal(.054,.35,198,.087,False)
for at,base,g in [(.058,840,.48),(.102,499,.48),(.174,310,.35),(.254,293,.21)]:
 grit(at,g*.82,456,6100,.015);metal(at,g,base,.058,False)
slots(.01,.205,29,.23,410,7620)
drop(.046,.63,340,60,.092,.081);grit(.059,.53,421,1800,.066,.014,.89)
save('Break',-10.9,.92,1.94)
start(.446)
grit(.0003,.92,70,1180,.115,.039,.38);grit(.003,.79,1060,8750,.118,.043,.89)
drop(0,.21,87,215,.076,.072,.021);slots(.004,.37,72,.79,1420,13600)
metal(.001,.14,699,.072,True);metal(.042,.11,899,.053,True);grit(.061,.48,97,506,.109,.05,.71)
save('Ignite',-11.8,.58,1.71)
start(.235)
grit(.002,.57,148,836,.034,.005,.56);grit(.004,.75,2750,11800,.04,.001,.83)
slots(.009,.112,22,.53,1640,14500);drop(.007,.34,210,80,.037)
save('FireHit',-16.7,.44)
start(.54)
drop(.002,1,245,48,.083,.022);grit(.003,.83,66,451,.071,.001,.48)
forged(.001,.62);metal(.013,.34,328,.052,False)
slots(.017,.195,31,.27,432,6780);grit(.023,.28,373,1870,.068,.002,.7)
save('CrushGround',-9.8,.66,1.92)
start(1.114)
forged(.001,.88);drop(.002,1.08,237,45,.133,.033);grit(.004,.86,130,1288,.061,.001,.49)
grit(.018,.48,1200,12680,.074,.005,.75);slots(.006,.127,28,.31,1380,9200)
metal(.006,.82,451,.204,True);metal(.009,.53,903,.137,False)
grit(.111,.11,640,2900,.162,.038,.5)
save('Finish',-5.7,1.12,1.81)
def mix(seq,total,level=1):
 z=np.zeros(round(R*total))
 for sec,n in seq:
  j=round(R*sec);s=bank[n];z[j:j+len(s)]+=s[:len(z)-j]*level
 return z
seq=[(.085,'PairOne'),(.1775,'Parry'),(.68,'PairTwo'),(.775,'Parry'),(1.00,'Ignite'),(1.34,'Slash'),(1.41,'Block'),(1.41,'FireHit'),(1.89,'Return'),(1.97,'Cut'),(1.97,'FireHit'),(1.97,'Break'),(2.96,'Slash'),(3.03,'Finish')]
alt=[(.12,'Lift'),(1.20,'Crush'),(1.336,'CrushGround'),(2.11,'Step'),(2.68,'Pursuit'),(2.78,'Block'),(3.32,'Slash'),(3.86,'Return'),(3.93,'Cut')]
for name,events,sec in [('引火反攻',seq,4.36),('下劈追斩',alt,4.48),('弹刀长短尾',[(.1,'ParryLong'),(.33,'Ignite'),(1.12,'Parry'),(1.35,'Ignite')],1.96)]:
 w=mix(events,sec)
 stats[name]={'peak_dB':round(20*np.log10(np.max(abs(w))),3),'events':events}
 sf.write(lab/(name+'.wav'),w,R)
eq=np.concatenate([np.r_[bank[n]*.085/np.sqrt(np.mean(bank[n][:int(.15*R)]**2)),np.zeros(int(.23*R))] for n in ['Slash','Cut','Block','Parry','Break','Finish']])
sf.write(lab/'等响对照.wav',eq,R)
# All allowed layers, mixed at the same point and a sweep across contact offsets in 2 ms steps.
results=[]
for move in ['Slash','Return','PairOne','PairTwo','Crush','Pursuit']:
 for k in (['Block','Cut','Finish'] if move in ['Slash','Return'] else ['Parry','Block','Cut']):
  for q in np.arange(.0,.21,.002):
   ev=[(0,move),(q,k)]
   if k!='Finish':ev.append((q,'Break'))
   if move in ['Slash','Return']:ev.append((q,'FireHit'))
   results.append((max(abs(mix(ev,.38))),move,k,float(q)))
stats['max_stack']=max(results)
stats['tail130_185ms_dBr']={n:round(20*np.log10(np.std(bank[n][6240:8880])/np.std(bank[n][:2640])),2) for n in ['ParryLong','Parry']}
(lab/'音效.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
print(stats['max_stack'],stats['tail130_185ms_dBr'])


