import sys,os,math,json,hashlib,zipfile,copy
from pathlib import Path
here=Path(__file__).resolve().parent
home=here.parent
mt=home.parent/'母带进阶'/'源件'
sys.path.insert(0,str(mt))
import master as m
from master import A,M,Rin,ap,e,v,g,game,mod,Image,raster
cfg=game/'Assets/Resources/Backbeat/Config'
data={r['id']:r for f in ('tbmove','tbaction') for r in json.loads((cfg/(f+'.json')).read_text(encoding='utf-8-sig'))}
orig={(A,k):(n,lp,dict(d)) for k,(n,lp,d) in ap.book.items()}
for w,book in [(M,e.mio),(A,e.apai)]:
 for k,(n,lp,d) in book.items():orig[w,k]=(n,lp,dict(d))
orig.update(v.book);orig.update(m.rec)
dest=Path(os.environ['BAKE'])
def pose(w,k,t):
 n,l,d=orig[w,k];return d[max(i for i in d if i<=t)]
def bare(q):
 if isinstance(q,tuple):
  if q[0]=='custom':return q[2],q[1]
  _,w,k,t=q;origin=dict((e.mio if w==M else e.apai)[k][2])[t]
  z,body=e.arcpose(w,k,t,origin);return body,z
 return q,0
def measure(k):
 k=k.removesuffix('High').removesuffix('Live')
 if k in ('MArcFullBeat','BatChargeBeat'):k=k[:-4]
 if k.startswith('GunRin'):k=k[3:]
 if k.startswith('AirTo'):k=k[3:]
 return data.get(k,{})
def printpose(w,k,t):
 s,z=bare(pose(w,k,t))
 print(k,t,z,' '.join(str(k)+'='+str(x) for k,x in s.items() if x is not None and k not in ['smile','ns','fs','cue','blink']))
if __name__=='__main__':
 for w in [A,M,Rin]:
  print(w,[(k,n) for (who,k),(n,l,seq) in orig.items() if w==who and (measure(k) or 'Hurt' in k)])
 for w,k in [(A,'Jab'),(A,'Elbow'),(A,'HammerLive'),(A,'DriveChargeLive'),(M,'BatJabLive'),(M,'BatBeatLive'),(M,'BatChargeBeat'),(Rin,'BladeJ'),(Rin,'BladeU'),(Rin,'RGunFull')]:
  t=measure(k)['strike'];printpose(w,k,t)
