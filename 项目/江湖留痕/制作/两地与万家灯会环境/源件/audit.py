"""Offline delivery audit. Run while the marked review copy is still available."""
from pathlib import Path
import hashlib,struct,os,re,json,collections
import numpy as np
from PIL import Image
s=Path.cwd().parent
t=Path(os.environ['JD_TEMP'])
p=Path(os.environ['JD_TARGET'])
a=p/'Assets/Resources/RiverBeyond'
old=p/'Assets/Resources/RiverEnvironment'
source=t/'FarReview/Assets/Resources/RiverBeyond'
assert (t/'FarReview/.art-owner').read_text().strip().endswith('-Far')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def listing(root):
 return {path.relative_to(root).as_posix():sha(path) for path in sorted(root.rglob('*')) if path.is_file()}
hashes=listing(a)
assert hashes==listing(source)
assert sha(a.with_suffix('.meta'))==sha(source.with_suffix('.meta'))
assert sha(s/'接入.md')==sha(p/'ArtHandoff/RiverBeyond.md')
prev=json.loads((s.parent/'首案环境/复核.json').read_text(encoding='utf8'))['envSHA256']
changed=[n for n,h in prev.items() if not (old/n).is_file() or sha(old/n)!=h]
guids=collections.defaultdict(list)
for path in (p/'Assets').rglob('*.meta'):
 k=re.search(rb'^guid: ([a-f0-9]{32})',path.read_bytes(),re.M)
 if k:guids[k[1].decode()].append(path)
refs={k for n in hashes if Path(n).suffix in ['.asset','.prefab','.mat','.anim'] for k in re.findall('guid: ([a-f0-9]{32})',(a/n).read_text(encoding='utf8')) if not k.startswith('000000')}
ourguids={k for k,files in guids.items() if any(a in fn.parents or fn==a.with_suffix('.meta') for fn in files)}
assert len(ourguids)==49 and all(len(guids[k])==1 for k in refs|ourguids)
external=[guids[g][0].relative_to(p).as_posix()[:-5] for g in sorted(refs-ourguids)]
assert len(external)==3
for dep in external:
 assert sha(p/dep)==sha(t/'FarReview'/dep)
assert all(sha(f)==sha(a/'Paint'/f.name) for f in (s/'源件/Paint').glob('*.png'))
meshes={};tris={};walk={}
for f in sorted((t/'Mesh').glob('*/*.meshdata')):
 with f.open('rb') as g:
  nv,ni,x,y,z=struct.unpack('<ii3f',g.read(20))
  v=np.fromfile(g,'<f4',count=nv*11).reshape(-1,11)
  ind=np.fromfile(g,'<i4')
 assert np.isfinite(v).all() and len(ind)==ni and ni%3==0 and ind.min()>=0 and ind.max()<nv
 area=f.parent.name
 assert (a/'Meshes'/(area+'_'+f.stem+'.asset')).exists()
 meshes.setdefault(area,{})[f.stem]=[nv,ni//3]
 tris[f.stem]=(v[:,:3]+[x,y,z])[ind.reshape(-1,3)]
 assert str(nv) in (a/'Meshes'/(area+'_'+f.stem+'.asset')).read_text()
def sample(name,parts,points):
 T=np.vstack([tris[q] for q in parts.split()])
 A=T[:,0];u=T[:,1]-A;v=T[:,2]-A
 d=u[:,0]*v[:,2]-u[:,2]*v[:,0]
 ok=abs(d)>1e-7
 d=d[ok];u=u[ok];v=v[ok];A=A[ok]
 worst=0;count=0
 for pt,q in zip(points,points[1:]):
  for x,y,z in np.linspace(pt,q,1+max(1,int(np.ceil(np.linalg.norm(np.subtract(q,pt))*10)))):
   b=((x-A[:,0])*v[:,2]-(z-A[:,2])*v[:,0])/d
   c=((z-A[:,2])*u[:,0]-(x-A[:,0])*u[:,2])/d
   sel=(b>=-1e-5)&(c>=-1e-5)&(b+c<=1.00001)
   err=float(abs((A[:,1]+b*u[:,1]+c*v[:,1])[sel]-y).min(initial=1000))
   assert err<.0011,(name,x,y,z,err)
   worst=max(worst,err);count+=1
 walk[name]=dict(points=count,maxHeightError=round(worst,7))
sample('road','OldTrail UpperBridge',[(-11,.8,-9),(-9,.8,-6),(-6.5,2,-2),(-6.5,2,1),(-6.5,3.2,5),(-6.5,3.2,6.5),(.65,3.2,6.5),(.65,3.2,8),(6.9,4.2,12),(15,4.2,15.88)])
sample('creek','Creek',[(0,0,-10),(0,0,1)])
sample('stairs','StreamStairs UpperBridge',[(0,.08,1),(0,3.2,5),(0,3.2,7.9)])
sample('east','OldTrail',[(5.3,2,-1),(7.87,2,1),(8,3.2,5),(8.5,3.2,8),(11,4.2,12),(15,4.2,15.88)])
for i,(x,y) in enumerate([(-9.4,3.5),(-13.5,4.9),(-17.7,6.3)]):
 sample('bell'+str(i+1),'BellTiers',[(x-1.4,y,2.5),(x+1.4,y,2.5)])
for j in [-1,1]:sample('gap'+str(j),'BrokenBridge',[(j*2.6,2,-.5),(j*5,2,-.5)])
sample('westPier','Arrival TwinRafts',[(-12,1,-9),(-10.5,1,0),(-3,1,0)])
sample('eastPier','TwinRafts OperaBarge',[(3,1,0),(11.5,1,0),(11.5,1,5),(11.5,2.6,8),(11,2.6,11)])
# Each transverse plank is cut individually with a narrow gap in the art.
T=tris['TwinRafts']
deck=T[(abs(T[:,:,1]-1)<.00001).all(1)&(abs(T[:,:,0])<3).all(1)&(abs(T[:,:,2])<1.62).all(1)]
span=sorted(set((float(min(q[:,0])),float(max(q[:,0]))) for q in deck))
assert len(span)==16
seams=[b[0]-a[1] for a,b in zip(span,span[1:])]
assert all(abs(z-.011)<1e-6 for z in seams)
for i,(x,X) in enumerate(span):
 sample('board'+str(i+1),'TwinRafts',[(x,1,0),(X,1,0)])
 sample('width'+str(i+1),'TwinRafts',[((x+X)/2,1,-1.59),((x+X)/2,1,1.59)])
sample('mast1','MastLoft',[(-11,2.3,5),(-11,2.3,8)])
sample('mast2','MastLoft',[(-11,3.6,8),(-11,3.6,10),(-3,3.6,10)])
sample('barge','OperaBarge',[(3,2.6,10),(11,2.6,10)])
sample('shallows','Tide',[(-4.8,0,-8.3),(17,0,-8.3)])
log=(t/'reload.log').read_text(encoding='utf8',errors='ignore').splitlines()
observed={i+1:l for i,l in enumerate(log) if l.startswith('ART ')}
totals={n:sum(ms[1] for ms in parts.values()) for n,parts in meshes.items()}
for n,q in totals.items():assert any(n in l and str(q)+' triangles' in l for l in observed.values())
assert 'ART CAPTURE DONE' in observed.values()
pics=listing(t/'Shots')
assert all(sha(s/'预览'/n)==h for n,h in pics.items())
def im(f):return np.float32(Image.open(s/'预览'/f))
measure=lambda f:np.round(im(f)[555:680,550:730].mean(axis=(0,1)),1).tolist()
delta=np.abs(im('RushFloor.png')-im('RushFront.png')).max(2)>10
ys,xs=np.where(delta)
entry=[p/'Assets/River'/f for f in ['Harbour.cs','Stage.cs','RiverEffects.cs']]+[p/'ArtHandoff'/f for f in ['AfterActors.md','RiverBeyond.md']]+[Path('D:/DevelopTools/Unity资深策划/spec/江湖留痕/灯船旧案.md')]
record=dict(editor='2021.3.53f1 D3D11',reloadSHA256=sha(t/'reload.log'),log=observed,assets=len(hashes)-48,uniqueGuids=len(ourguids),resolvedRefs=len(refs),missingRefs=[],shared=external,firstChecked=len(prev),firstChanges=changed,meshVertexTriangle=meshes,totalTriangles=totals,sampledSurfaces=walk,bridgePlankCount=len(span),bridgeSeamWidth=round(max(seams),5),samples=sum(q['points'] for q in walk.values()),waterPixelMeanRGB=[measure('初验/Crossing.png'),measure('Crossing.png')],rushChangedPixels=int(delta.sum()),rushBounds=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],observedFilesSHA256={str(e):sha(e) for e in entry},sourceSHA256=listing(s/'源件'),rootMetaSHA256=sha(a.with_suffix('.meta')),gameSHA256=hashes,captureSHA256=pics)
(s/'复核.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
print({k:v for k,v in record.items() if not isinstance(v,dict)})
print(totals,observed)
