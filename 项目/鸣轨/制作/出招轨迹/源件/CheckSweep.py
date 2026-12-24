"""python CheckSweep.py RailSweep proof RailImpact impactManifest"""
from pathlib import Path
from PIL import Image
import re,sys,json,hashlib,numpy as np
a,v,imp,old=map(Path,sys.argv[1:])
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted([f for f in a.rglob('*') if f.is_file()]+[a.with_suffix('.meta')])
def uid(p):return re.search(r'^guid: (.+)$',p.read_text(),re.M)[1]
own={uid(p) for p in files if p.suffix=='.meta'}
assert len(own)==117 and len(files)==231
for p in files:
    if p.suffix in ('.prefab','.anim','.controller'):
        assert not set(re.findall('guid: ([a-f0-9]{32})',p.read_text()))-own-{'fe87c0e1cc204ed48ad3b37840f39efc','0000000000000000f000000000000000'},p
for p in a.parent.rglob('*.meta'):
    if p not in files:assert uid(p) not in own,p
for rel,h in json.loads(old.read_text()).items():assert sha(imp.parent/rel)==h,rel
names=[p.stem.lower() for p in a.parent.rglob('*') if p.is_file() and p.suffix!='.meta']
for f in files:
    if f.suffix!='.meta':assert names.count(f.stem.lower())==1,f
out={}
memory=0
for key in json.loads((v/'时序.json').read_text()):
    data=[]
    for f in range(8):
        pair=[Image.open(a/'Frames'/('Ink'+key['key']+layer+'_'+str(f)+'.png')) for layer in ('Wake','Edge')]
        for im in pair:
            arr=np.array(im)[:,:,3]
            assert max(arr[:,[0,-1]].max(),arr[[0,-1],:].max())<=10
            memory+=arr.size*4
        z=np.array(Image.alpha_composite(*pair))
        data.append(round(z[:,:,3].sum()/255/2.25))
    assert data[-1]/max(data)<.12
    out[key['key']]={'area':data,'lastPercent':round(100*data[-1]/max(data),2),'clearTick':key['ticks'][-1]}
out.update(textureBytes=memory,sweepFiles=len(files),unchangedImpactFiles=len(json.loads(old.read_text())))
print(out)
(v/'核对.json').write_text(json.dumps(out,indent=1))
(v/'工程SHA256.json').write_text(json.dumps({str(f.relative_to(a.parent)):sha(f) for f in files},indent=1))
