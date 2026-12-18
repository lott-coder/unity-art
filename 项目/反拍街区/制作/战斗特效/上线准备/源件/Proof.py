"""Prepare a private, GUID-isolated comparison set and pass the official table clocks into the proof stage."""
from pathlib import Path
import json,hashlib,zipfile,re,sys
base=Path(__file__).resolve().parent;tmp=Path(sys.argv[1]); project=Path(sys.argv[2])
assert (tmp/'owner-BBFX-S9-01a27ce3').read_text(encoding='utf-8-sig').strip()==str(tmp/'Studio')
before=tmp/'Studio/Assets/Resources/Before';cfg=project/'Assets/Resources/Backbeat/Config'
with zipfile.ZipFile(base/'原件备份.zip') as z:
    m={};data={p:z.read(p) for p in z.namelist()}
    for p,b in data.items():
        if p.endswith('.meta'):
            guid=re.search(rb'^guid: (\w+)',b,re.M)[1]
            m[guid]=hashlib.md5(b'PrivateComparison'+guid).hexdigest().encode()
    for p,b in data.items():
        if not p.endswith('.png'):
            for a,s in m.items():b=b.replace(a,s)
        dst=before/p;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
out=[]
for name in ['tbthreat','tbhazard']:
    for r in json.loads((cfg/(name+'.json')).read_text(encoding='utf-8-sig')):
        out.append('\t'.join(str(r[k]) for k in ('id','enemy','windup','active','width')))
(tmp/'takes.tsv').write_text('\n'.join(out),encoding='utf8')
print(len(m),len(out))
