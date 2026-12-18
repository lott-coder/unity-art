"""Read-only check of the released resources and original clip rollback copies."""
from pathlib import Path
import zipfile,hashlib,sys,re
root=Path(__file__).resolve().parent.parent
project=Path(sys.argv[1])
def ledger(p):
 return {q.replace('\\','/'):h.upper() for h,q in [line.split('  ',1) for line in p.read_text(encoding='utf-8-sig').splitlines() if line]}
def sha(b):return hashlib.sha256(b).hexdigest().upper()
old=ledger(root.parent/'预览'/'原件.sha256')
now=ledger(root/'预览'/'主角成品.sha256')
assert all(sha((project/q).read_bytes())==v for q,v in now.items())
changed={q for q in old.keys() & now.keys() if old[q]!=now[q]}
assert all(q.endswith('.anim') for q in changed) and len(changed)==6,changed
archives=list((root/'源件').glob('首版*回退.zip'))
prior={}
for archive in archives:
 with zipfile.ZipFile(archive) as z:
  for name in z.namelist():
   q='Assets/Resources/Backbeat/Hero/Motion/'+name
   assert q in changed and sha(z.read(name))==old[q],q
   prior[q]=z.read(name)
assert set(prior)==changed
print('SHA256 checked',len(now),'prior IDs and sources kept',len(now)-len(changed)-len(now.keys()-old.keys()),'changed',sorted(changed))
print('New files',len(now.keys()-old.keys()))
print('Rollback verified',len(prior))
with zipfile.ZipFile(root/'源件'/'阿拍第二版分层稿.zip') as z:assert z.testzip()==None and len(z.namelist())==342
print('Layered SVG',342)
steps=(project/'Assets/Backbeat/Battle/Steps.cs').read_text(encoding='utf-8-sig')
tracks={items[0]:(int(items[1]),[int(f.split('=')[0]) for f in items[3:]]) for items in [s.split('\t') for s in (root/'源件'/'timings.tsv').read_text().splitlines()]}
attacks=re.findall(r'case Move\.(\w+):\s*return new Step\((\d+), (\d+), (\d+),',steps)
assert len(attacks)==16
for n,f,l,d in attacks:
 assert n in tracks and tracks[n][0]==int(d) and int(f) in tracks[n][1],n
print('Strike and length verified',len(attacks))
print('Current program references differing from the capture')
for name,h in ledger(root/'预览'/'战斗取样关联.sha256').items():
 if name.endswith('.cs') and sha((project/name).read_bytes())!=h:print(name)
