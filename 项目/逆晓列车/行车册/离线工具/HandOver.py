from pathlib import Path
from shutil import copy2
from hashlib import sha256
import re
src=Path(r'D:\tmp\DawnRail_UI_01a26f6e')/'Assets/DawnRail/Art/UI'
dst=Path(r'D:\Learning\Unity\逆晓列车\Assets\DawnRail\Art\UI')
def guid(p):return re.search(r'guid: (\w+)',p.read_text('utf8')).group(1)
def sync(s,t):
    if not t.exists() or s.read_bytes()!=t.read_bytes(): copy2(s,t)
for s in sorted(src.rglob('*'),key=lambda p:(0 if p.is_dir() else (3 if p.stem=='RailUI' else 2 if p.suffix=='.prefab' else 1),len(p.parts),str(p))):
    if s.suffix=='.meta':continue
    m=Path(str(s)+'.meta')
    t=dst/s.relative_to(src)
    mt=Path(str(t)+'.meta')
    if s.is_dir():
        if not mt.exists():copy2(m,mt)
        t.mkdir(exist_ok=True)
        continue
    assert s.suffix in ['.fontsettings','.png','.prefab']
    if mt.exists() and t.exists():assert guid(m)==guid(mt), (m,mt)
    sync(m,mt)
    sync(s,t)
files=[p for p in src.rglob('*') if p.is_file() and not(p.suffix=='.meta' and p.with_suffix('').is_dir())]
for i in files:assert i.read_bytes()==(dst/i.relative_to(src)).read_bytes(),i
print('verified',len(files),'files, RailUI',sha256((dst/'Resources/DawnRail/UI/RailUI.prefab').read_bytes()).hexdigest())
