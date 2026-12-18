"""Join physical clip frames to the supplied 60 Hz encounter tables."""
from pathlib import Path
import json,csv,sys,hashlib
home=Path(__file__).resolve().parent
dest=home.parent/'预览'
cfg=Path(sys.argv[1])/'Assets/Resources/Backbeat/Config'
tables=['tbaction','tbmove','tbartist','tbmix','tbmotion','tbcontact']
out=[]
for n in tables:
 p=cfg/(n+'.json')
 out.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  Assets/Resources/Backbeat/Config/'+p.name)
(dest/'取片配置.sha256').write_text('\n'.join(out)+'\n')
actions={a['id']:a for n in tables[:2] for a in json.loads((cfg/(n+'.json')).read_text(encoding='utf-8-sig'))}
lookup={}
for l in (home/'timings.tsv').read_text().splitlines():
 who,key,n,loop,*poses=l.split('\t')
 lookup[key]=int(n),dict((int(k),v) for k,v in [t.split('=') for t in poses])
with (dest/'时点核对.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['hero','clip','action','strike','link','length','stop','sprite'])
 keys=set();count=0
 for row in csv.DictReader((home/'contacts.tsv').open(),delimiter='\t'):
  k=row['clip'];frame=int(row['frame'])
  act=k.removesuffix('High').removesuffix('Live').replace('GunRin','Rin').replace('AirTo','To').replace('BatChargeBeat','BatCharge')
  if k.startswith('Drive') and k not in ['DriveAlt','DriveChargeLive']:act='DriveO'+str([8,15,22,29,46].index(frame)+1)
  if k.startswith('BatFinal'):act='BatO'+str([10,58].index(frame)+1)
  if k.startswith('RinFinal'):act='RinO'+str([6,12,18,35].index(frame)+1)
  a=actions[act];n,poses=lookup[k]
  assert a['strike']==frame and n==a['length'] and poses[frame]==row['name'],(act,k,a,n)
  w.writerow([row['artist'],k,act,frame,a['link'],n,a['stop'],poses[frame]])
  keys.add(act);count+=1
 assert actions['Hammer']['stop']==5 and actions['BatCharge']['stop']==7
 print(count,'contacts',len(keys),'action IDs, synced.')

