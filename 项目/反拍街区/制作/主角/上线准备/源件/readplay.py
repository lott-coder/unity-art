"""Compare observed renderer against precise animation keys, retaining collision and freeze separately."""
import csv,itertools,sys,shutil
from pathlib import Path
home=Path(__file__).resolve().parent
dest=home.parent/'预览'
folder=Path(sys.argv[1])/'Play'
rows=list(csv.DictReader((folder/'Shots.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
data={k:list(g) for k,g in itertools.groupby(rows,key=lambda r:r['take'])}
scores={}
for line in (home/'timings.tsv').read_text().splitlines():
 who,k,dur,lp,*fs=line.split('\t')
 scores[k]=[(int(t),s) for t,s in [f.split('=') for f in fs]]
def frame(k,t):return next(s for n,s in reversed(scores[k]) if n<=t)
def match(k,row):
 m=row['move']
 if row['super']!='-':return row['super']
 if m in ('ToGun','ToBlade'):return ('Air' if float(row['hz'])>0 else '')+('Free' if row['empty']=='True' else '')+m
 if m=='BatCharge' and k=='MioCharge':return 'BatChargeBeat'
 if m+'Live' in scores:return m+'Live'
 if m+'High' in scores and k in ['RinChain','MioDrop','MioDash','MioAlt','MioAirSpin','MioFirst','MioLast','MioSlideFirst']:return m+'High'
 if m in scores:return m
 return ''
def check():
 mismatched=[];seen=set();count=0;holds=0
 assert len(data)>=22 and all(len(g)==111 for g in data.values())
 shutil.copyfile(folder/'Shots.tsv',dest/'实战取样.tsv')
 with (dest/'实战接触.tsv').open('w',encoding='utf-8-sig',newline='') as stream:
  wr=csv.writer(stream,delimiter='\t',lineterminator='\n')
  wr.writerow(['take','frame','move','age','body','ez','events','additionalStop','clip'])
  for k,v in data.items():
   for idx,r in enumerate(v):
    clip=match(k,r);t=int(r['age']);ev=r['events'];body=r['body']
    if clip:
     count+=1;seen.add(clip)
     if frame(clip,t)!=body:mismatched.append((k,idx,clip,frame(clip,t),body))
    if r['held']=='True' and idx and not ev and v[idx-1]['age']==r['age'] and v[idx-1]['move']==r['move']:
     holds+=1;assert body==v[idx-1]['body'],(k,idx)
    if any(a+'.' in ev for a in ['Hit','Armored','Break','Swing','NinthLock','BeatNextOpen','BeatOpen','BeatSweet']):
     h=0
     for s in v[idx+1:]:
      if s['age']!=r['age'] or s['move']!=r['move'] or s['held']!='True':break
      h+=1
     wr.writerow([k,idx,r['move'],t,body,r['ez'],ev,h,clip])
 print('Takes, frames, matched keys, clips, freeze frames, errors',len(data),len(rows),count,len(seen),holds,len(mismatched))
 print(mismatched[:8])
 for k in ['ApaiShow','MioShow','ApaiBoss','MioBoss','RinShow','RinGunBoss','RinPop','MioAirSpin','MioGroundAlt']:
  print(k,[(r['f'],r['events'],r['ez']) for r in data[k] if 'Swing' in r['events'] or 'Hit.' in r['events']][-5:])
 assert not mismatched
if __name__=='__main__':check()
