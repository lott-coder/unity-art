"""Run with Game/Art/ForgeFeedback, Assets and optional output path."""
import json,sys,re,hashlib,wave
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1]);assets=Path(sys.argv[2]);base=p.parent
allfiles=sorted([q for q in p.rglob('*') if q.is_file()]+[p.with_suffix('.meta')])
data={q.relative_to(base).as_posix():hashlib.sha256(q.read_bytes()).hexdigest() for q in allfiles}
seen={}
k=Counter(q.suffix for q in allfiles)
assert k==Counter({'.png':11,'.mat':11,'.prefab':11,'.wav':16,'.meta':53}),k
for q in allfiles:
 if q.suffix=='.meta':
  assert q.with_suffix('').exists()
  g=re.search(r'(?m)^guid: ([a-f0-9]{32})',q.read_text()).group(1)
  assert g not in seen
  seen[g]=q
 else:assert Path(str(q)+'.meta').exists()
for q in assets.rglob('*.meta'):
 if p in q.parents or q==p.with_suffix('.meta'):continue
 match=re.search(rb'(?m)^guid: ([a-f0-9]{32})',q.read_bytes()[:300])
 if match:assert match.group(1).decode() not in seen,q
used=set()
for q in allfiles:
 if q.suffix not in ['.prefab','.mat']:continue
 s=q.read_text()
 assert 'MonoBehaviour:' not in s and 'm_Script:' not in s
 for ref in re.findall(r'guid: ([a-f0-9]{32})',s):
  assert ref in seen or ref=='0000000000000000f000000000000000',ref
  used.add(ref)
 if q.suffix=='.prefab' and q.stem not in ['FxBladeFire','FxSwing']:
  guid=re.search(r'm_audioClip: \{fileID: 8300000, guid: ([a-f0-9]{32}),',s).group(1)
  assert seen[guid].name=='Sfx'+q.stem[2:]+'.wav.meta'
  assert s.count('AudioSource:')==1 and 'm_PlayOnAwake: 1' in s
for guid,q in seen.items():
 if q.name.endswith(('.png.meta','.mat.meta')):assert guid in used,q
 if q.name.endswith('.wav.meta'):
  with wave.open(str(q.with_suffix(''))) as w:assert w.getframerate()==48000 and w.getnchannels()==1 and w.getsampwidth()==2
if len(sys.argv)>3: Path(sys.argv[3]).write_text('\n'.join(f'{v}  {k}' for k,v in data.items())+'\n',encoding='utf-8')
print(k,len(seen),'unique GUIDs, all external refs resolved, native clips match')

