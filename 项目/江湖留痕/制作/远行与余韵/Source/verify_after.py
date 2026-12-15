from pathlib import Path
from PIL import Image
import re,hashlib,sys
here=Path(__file__).resolve().parents[1]; output=here/'Preview'
res=Path(sys.argv[1]);copy=Path(sys.argv[2]) if len(sys.argv)>2 else None
base=res/'RiverUI';dirs=[res/'RiverAfterUI',res/'RiverMotion']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest().upper()
orig=(output/'BaseHashes.txt').read_text(encoding='utf-8-sig').splitlines()
changed=[f for h,f in (r.split('  ',1) for r in orig) if not (base/f).exists() or sha(base/f)!=h]
known={}
for d in (base,*dirs):
    for m in d.rglob('*.meta'):
        guid=re.search(r'^guid: (.+)',m.read_text(),re.M)[1];assert guid not in known
        known[guid]=m.with_suffix('');assert known[guid].exists()
scripts=set()
for f in (res.parents[1]/'Library/PackageCache/com.unity.ugui@1.0.0').rglob('*.cs.meta'):
    g=re.search(r'^guid: (.+)',f.read_text(),re.M)
    if g:scripts.add(g[1])
pixels=0;used=set(); files=[];rows=[]
for d in dirs:
    for f in sorted(d.rglob('*')):
        if not f.is_file():continue
        path=f.relative_to(res)
        if copy:
            assert sha(f)==sha(copy/path),path
        if f.suffix=='.meta':continue
        assert f in known.values()
        files.append(f);rows.append(sha(f)+'  '+str(path))
        if f.suffix=='.png':
            im=Image.open(f);assert im.getbbox();pixels+=im.width*im.height
        if f.suffix in ('.anim','.prefab'):
            t=f.read_text()
            for g in re.findall(r'guid: ([a-f0-9]{32})',t):
                if g in known:used.add(known[g])
                else: assert g in scripts or g.startswith('00000000000'),(path,g)
checks=(output/'Screens.txt').read_text()
assert not re.search('CLIP|GLYPH',checks)
print('unchanged first package',len(orig)-len(changed),'of',len(orig),'differences',changed)
print('new files',len(files),'disk MiB',round(sum(f.stat().st_size for f in files)/2**20,2),'RGBA32 MiB',round(pixels*4/2**20,2))
print('new sprites not referenced',[f.name for f in files if f.suffix=='.png' and f not in used])
print('static test shots',len(checks.splitlines()),'center ray hits',sum(map(int,re.findall(r'hits=(\d+)',checks))))
print('interruptions',len((output/'Interruptions.txt').read_text().splitlines()),'clip bindings',sum(int(l.split('\t')[3]) for l in (output/'Clips.tsv').read_text().splitlines()[1:]))
print('dependencies',sorted(f.name for f in used if base in f.parents))
(output/'SHA256.txt').write_text('\n'.join(rows)+'\n')

