"""Publish only this UI pass after comparing both shipped predecessor manifests."""
from hashlib import sha256
from pathlib import Path
import json,re,shutil,sys
src=Path(__file__).resolve().parent
live,isolated=(Path(p).resolve() for p in sys.argv[1:3])
v=lambda p:sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def scan(p): return {f.relative_to(p).as_posix():v(f) for f in sorted(p.rglob('*')) if f.is_file()}
old=read(src.parent/'城市与切台'/'成品指纹.json')
v3=read(src.parent/'V3'/'成品指纹.json')
want=scan(isolated); have=scan(live)
changed={n for n in old if old[n]!=want.get(n)}
assert changed=={'BackbeatUI.prefab','Motion/TourResultWin.anim','Motion/TourResultLoss.anim'},changed
assert all(want.get(n)==h for n,h in v3.items() if n!='BackbeatUI.prefab'),'V3 original changed'
new=set(want)-set(old)
assert len(new)==104
assert all(re.fullmatch(r'(Art/(AirCityLandmarks|TourPin1[34])\.png|Motion/(?:RadioAir\w+|Air\w+)\.(?:anim|controller))(\.meta)?',n) for n in new),new
assert have==old or have==want,('parallel changes',sorted(n for n in set(have)|set(old) if have.get(n)!=old.get(n)))
if have==old:
 for n in changed:
  path=src/'返工前'/n
  path.parent.mkdir(parents=True,exist_ok=True)
  if not path.exists():shutil.copy2(live/n,path)
  assert v(path)==old[n]
if '--send' in sys.argv:
 for n in sorted(set(want)-{k for k in have if have[k]==want[k]},key=lambda x:x=='BackbeatUI.prefab'):
  path=live/n; assert (v(path) if path.exists() else None)==have.get(n),n
  shutil.copy2(isolated/n,path)
 assert scan(live)==want
 (src/'成品指纹.json').write_text(json.dumps(want,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(want)} files, {len(changed)} predecessor files changed, {len(new)} added, {len(v3)-1} original V3 files unchanged.')
