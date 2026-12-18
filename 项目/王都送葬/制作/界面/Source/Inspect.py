from pathlib import Path
import re,struct,json,hashlib,sys
from fontTools.ttLib import TTFont
root=Path(sys.argv[1])
game=root/'Assets/Procession/Resources/Procession/UI'
src=Path(__file__).resolve().parent
proof=src.parent/'Proof'
paths=[p for p in game.rglob('*') if p.is_file()]
assets=[p for p in paths if p.suffix!='.meta']
assert len(assets)==91
digest=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert all(Path(str(x)+'.meta').is_file() for x in assets)
guids=[re.search('guid: (\\w+)',p.read_text('utf8'))[1] for p in paths if p.suffix=='.meta']
assert len(guids)==len(set(guids))
u=root/'Library/PackageCache/com.unity.ugui@1.0.0/Runtime'
valid=set(guids)
for f in u.rglob('*.cs.meta'):
 m=re.search('guid: (\\w+)',f.read_text('utf8'))
 if m:valid.add(m[1])
refs=set()
for file in assets:
 if file.suffix not in ('.prefab','.controller','.anim'):continue
 refs.update(re.findall('guid: (\\w+)',file.read_text('utf8')))
assert not refs-valid, refs-valid
n=0
for f in game.rglob('*.png'):
 w,h=struct.unpack('>II',f.read_bytes()[16:24]);n+=w*h
font=TTFont(game/'Type/ProcessionSerif.ttf')
cmap=font.getBestCmap()
texts=[]
def scan(s):
 if isinstance(s,str):texts.append(s)
 elif isinstance(s,dict):list(map(scan,s.values()))
 elif isinstance(s,list):list(map(scan,s))
for f in (root/'Tables/Pall/Generated/Json').glob('*.json'):scan(json.loads(f.read_text('utf-8-sig')))
for f in (root/'Assets/Procession/Runtime').glob('*.cs'):
 texts+=re.findall('"([^"\\n]+)"',f.read_text('utf-8-sig'))
chars={c for t in texts for c in t if ord(c)>127 and not c.isspace()}
msg=["Asset files "+str(len(assets)), "Including imported metadata "+str(len(paths)), "Size "+str(sum(p.stat().st_size for p in paths))+" bytes", "Nonzero asset and uGUI references "+str(len(refs))+" all resolved by GUID", "RGBA32 no-mip estimate %.2f MiB"%(n/262144), "Font map "+str(len(cmap)), "Unique non-ASCII characters scanned in table values and runtime literals "+str(len(chars)), "Missing characters "+''.join(sorted(ch for ch in chars if ord(ch) not in cmap))]
print(*msg,sep='\n')
(proof/'Inspection.txt').write_text('\n'.join(msg)+'\n','utf8')
manifest=[]
for base,files in {(game):paths,src:[p for p in src.iterdir() if p.is_file()],proof:[p for p in proof.rglob("*") if p.is_file() and p.name!='SHA256.txt']}.items():
 for f in sorted(files):manifest.append(digest(f)+'  '+base.name+'/'+f.relative_to(base).as_posix())
(proof/'SHA256.txt').write_text('\n'.join(manifest)+'\n','utf8')


