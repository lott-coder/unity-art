"""Publish the three Zero-final UI files against the seven-chapter predecessor."""
from pathlib import Path
from hashlib import sha256
import sys, json, shutil
s=Path(__file__).resolve().parent
live, proof=(Path(x).resolve() for x in sys.argv[1:3])
base=json.loads((s.parent/'原演出与公测衔接'/'成品指纹.json').read_text(encoding='utf-8-sig'))
hashof=lambda p: sha256(p.read_bytes()).hexdigest()
def scan(p): return {f.relative_to(p).as_posix():hashof(f) for f in p.rglob('*') if f.is_file()}
a=scan(live); b=scan(proof)
changed={n for n,h in base.items() if b.get(n)!=h}
added=set(b)-set(base)
assert changed=={'BackbeatUI.prefab'},changed
assert added=={'Motion/ZeroHudShift.anim','Motion/ZeroHudShift.anim.meta'},added
assert a==base or a==b, ('Parallel UI changes', sorted(n for n in set(a)|set(base) if a.get(n)!=base.get(n)))
if '--send' in sys.argv:
 backup=s/'返工前'/'BackbeatUI.prefab'
 backup.parent.mkdir(exist_ok=True)
 if not backup.exists():
  assert a==base
  shutil.copy2(live/'BackbeatUI.prefab',backup)
 assert hashof(backup)==base['BackbeatUI.prefab']
 for n in [*sorted(added),'BackbeatUI.prefab']:
  target=live/n
  assert (hashof(target) if target.exists() else None)==a.get(n),('Changed since check',n)
  if a.get(n)!=b[n]:shutil.copy2(proof/n,target)
 assert scan(live)==b
 (s/'成品指纹.json').write_text(json.dumps(dict(sorted(b.items())),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(f'Target matches all {len(b)} files; {len(base)-len(changed)} predecessor files unchanged.')
else: print(f'Prepared {len(changed)} updated prefab and {len(added)} added clip/meta files.')
