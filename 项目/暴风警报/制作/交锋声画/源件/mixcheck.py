"""单件波形、循环接缝、压力同拍、比赛流程。程序只需读取成品。"""
from waves import *
import csv,json
D=OUT.parent
table={p.stem[3:]:p for p in OUT.rglob('*.wav')}
@lru_cache(maxsize=130)
def read(k):
 x,s=sf.read(table[k],dtype='float32')
 assert s==S
 return x
def music(n,offset,d):
 x=read(n);return x[(np.arange(round(d*S))+round(offset*S))%len(x)]
def stereo(x):
 return x if x.ndim==2 else np.stack((x,x),axis=1)
def measure(x):
 return round(float(db(max(np.max(abs(sig.resample_poly(x[i:i+S*3],4,1,axis=0))) for i in range(0,len(x),S*3)))),2)
def check():
 meter=pyln.Meter(S)
 with (V/'母带.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['地址','采样数','声道','秒','峰值dBFS','RMS','LUFS-I','95%能量ms','环回阶跃dBFS','常态差分P99.9 dBFS'])
  for k in sorted(table):
   x=read(k);assert np.isfinite(x).all() and np.max(abs(x))<.99
   row=['SS_'+k,len(x),x.ndim,round(len(x)/S,5),round(db(np.max(abs(x))),2),round(db(rms(x)),2)]
   if x.ndim==2:
    seam=np.max(abs(x[0]-x[-1]));base=np.quantile(abs(np.diff(x,axis=0)),.999)
    row.extend([round(meter.integrated_loudness(x),2),'',round(db(seam),2),round(db(base),2)])
    print(k,row)
   else:
    assert abs(x[0])<.001 and abs(x[-1])<.001
    row.extend(['',round(np.searchsorted(np.cumsum(x*x,dtype=float),np.sum(x*x,dtype=float)*.95)/48,1)])
   w.writerow(row)
def packet(near=1):
 Y=np.zeros((round(2*S),2));panadd(Y,read('Full'),.51,.84,-.23*near)
 return Y
def conflict(level,near=1):
 Z=music('Battle',24.07,2)*level+music('Harbor',.2,2)*.49
 for k,when,p,v in [('Sheathe',.01,-.25,.74),('Prime',.44,.25,.7),('AirRush',.51,.23,.68),('HitDrive',.51,.17,.77),('Full',.51,-.23,0),('Relatch',.82,.17,.81),('AirSecond',.91,.22,.66),('HitSecond',.91,.23,.78)]:
  panadd(Z,read(k),when,v,p*near)
 return Z
def counter(k,t0,dur):
 x=read(k)
 return x[round(t0*S):round((t0+dur)*S)]
def mixed():
 duration=32.0
 Y=music('Harbor',.3,duration)*.49
 def bg(n,start,stop,lvl,pos=0,fi=.2,fo=.3):
  part=music(n,pos,stop-start)
  panadd(Y,part*fade(tm(stop-start),fi,fo)[:,None],start,lvl)
 bg('Select',0,5.1,.73,12);bg('Battle',5.33,15.44,.51,0,.12,.12)
 bg('Pause',15.24,17.96,.75,0,.11,.19);bg('Battle',17.82,25.98,.51,10.03,.18,.12)
 bg('Result',27.87,32,.69)
 data=[
 (.93,'Navigate'),(1.49,'PickRan'),(2.33,'PickYue'),(3.42,'Confirm'),(4.1,'Round'),(5.367,'Fight'),
 (6.03,'RanDash'),(6.34,'AirHilt HitTap'),(6.69,'AirCut Guard'),(7.17,'YueDash'),(7.54,'AirHammer'),(8.46,'Sheathe'),(9.06,'Full'),(9.381,'Feint'),
 (9.99,'Prime'),(10.16,'AirCut Armor'),(10.36,'AirRush HitDrive'),(10.65,'Relatch'),(10.733,'AirSecond HitSecond'),(11.27,'Down'),(11.69,'RanRise'),
 (12.33,'YueJump'),(12.48,'Draw'),(12.63,'AirRiseCut HitCut'),(13.12,'Down'),(13.97,'YueRise'),(14.69,'Grab'),(14.8,'Tech'),
 (15.32,'PauseOn'),(16.55,'Navigate'),(17.85,'Resume'),(18.54,'Sheathe'),(18.86,'AirJab Break'),(19.38,'AirCross Guard'),(19.949,'Prime'),(20.27,'AirRush'),(20.69,'AirTide HitCut'),(21.05,'Down'),(21.97,'YueRise'),
 (22.43,'RanJump'),(22.81,'AirKickM Guard'),(23.108,'RanLand'),(23.74,'AirSweep'),(24.09,'YueStep'),
 (24.82,'Sheathe'),(25.42,'Full'),(25.66,'Draw'),(25.81,'AirRain FinishRan'),(26.397,'Down'),(27.93,'WinRan'),(30.86,'Rematch')]
 for at,items in data:
  for k in items.split():
   v=.78 if k.startswith('Hit') or k.startswith('Finish') else .68 if k.startswith('Air') else .84 if k=='Full' else .77
   p=-.23 if k.startswith('Ran') or k in ['Sheathe','Full','Feint','Draw','AirRain','AirCut','AirRiseCut','AirTide'] else .21 if k.startswith('Yue') or k in ['Prime','Relatch','AirRush','AirSecond'] else 0
   panadd(Y,read(k),at,v,p)
 with (V/'试听时间.tsv').open('w',encoding='utf8') as f:
  for at,s in data:print(at,s,sep='\t',file=f)
 return Y
def pressure():
 events={};samples=[]
 for near in [1,-1]:
  P=packet(near);samples.extend([P,conflict(.51,near),conflict(.51,near)+P])
  for lvl in [1,.51]:
   X=conflict(lvl,near);mix=X+P;entry={}
   for ch in ['stereo','mono']:
    def only(x):
     y=x[int(.51*S):int(.65*S)];return y.mean(axis=1) if ch=='mono' else y
    y,z=only(P),only(X)
    def ratio(y,z):return round(float(db(rms(y)/rms(z))),2)
    b=lambda x:filt(x,[2200,2550],'band',4)
    entry[ch]=dict(wide=ratio(y,z),ring=ratio(b(y),b(z)),peak=measure(mix if ch=='stereo' else mix.mean(axis=1)))
   events[str((near,lvl))]=entry
 a=np.vstack(samples)
 sf.write(V/'鞘锁同拍.wav',a,S)
 b=np.vstack([stereo(read(k)) if False else np.pad(stereo(read(k)),((0,round(.75*S)-len(read(k))),(0,0))) for k in ['AirCut','HitCut','Guard','Armor','Break','Sheathe','Full','Feint','Prime','HitDrive','Relatch','HitSecond']])
 sf.write(V/'机制单听.wav',b,S)
 y=mixed();events['timeline']=dict(minimum=float(np.min(y)),peak=measure(y),lufs=round(float(pyln.Meter(S).integrated_loudness(y)),2))
 assert events['timeline']['peak']<-1
 sf.write(V/'风眼争闸.wav',y,S)
 (V/'同拍.json').write_text(json.dumps(events,indent=2),encoding='utf8')
 print(events)
 if (D/'battle1.wav').exists():
  x=sf.read(D/'battle1.wav')[0];z=read('Battle')[:len(x)]
  meter=pyln.Meter(S);sf.write(V/'主奏前后.wav',np.vstack([x*gain(meter.integrated_loudness(z)-meter.integrated_loudness(x)),np.zeros((24000,2)),z]),S)
if __name__=='__main__':pressure();check()
