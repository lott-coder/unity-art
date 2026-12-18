from pathlib import Path
import re,struct,json,hashlib,sys
from fontTools.ttLib import TTFont
root=Path(sys.argv[1])
game=root/'Assets/Procession/Resources/Procession/UI'
src=Path(__file__).resolve().parent
proof=src.parent/'Proof'
paths=[p for p in game.rglob('*') if p.is_file()]
assets=[p for p in paths if p.suffix!='.meta']
assert len(assets)==116
digest=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
before=src/'ParishBefore.prefab.txt'
after=game/'ProcessionUI.prefab'
assert digest(before)=='7e83428060540d1515151872d819f42814ba6502f7d2165a732200ba9c7b86af'
prior={}
for line in (src.parent.parent/'Proof/SHA256.txt').read_text('utf8').splitlines():
 d,k=line.split('  ',1)
 if k.startswith('UI/'):prior[k[3:]]=d
assert all(digest(game/k)==d for k,d in prior.items() if k!=after.name)
new=[p for p in assets if p.relative_to(game).as_posix() not in prior]
assert len(new)==25
def ids(f):
 fields={k:(t,body) for t,k,body in re.findall(r'^--- !u!(\d+) &(\d+)\n(.*?)(?=^--- !u!|\Z)',f.read_text("utf8"),re.M|re.S)}
 tree={}
 for key,(typ,body) in fields.items():
  if typ!='224':continue
  go=re.search(r'm_GameObject: \{fileID: (\d+)',body)[1]
  name=re.search(r'  m_Name: (.*)',fields[go][1])[1]
  parent=re.search(r'm_Father: \{fileID: (\d+)',body)[1]
  tree[key]=(parent,name)
 def path(k):
  p,n=tree[k]
  return (path(p)+'/'+n) if p!='0' else n
 h={k:path(k) for k in tree}
 dup={q for q in h.values() if list(h.values()).count(q)>1}
 assert dup=={'ProcessionUI/Pause/Filigree'}
 for x in re.findall(r'\{fileID: (-?\d+)\}',f.read_text("utf8")):
  assert x=='0' or x in fields,x
 return fields,h
old,orig=ids(before)
live,nodes=ids(after)
assert orig.items()<=nodes.items()
assert all(nodes[i] not in orig.values() for i in set(nodes)-set(orig))
for i,(typ,txt) in old.items():
 assert live[i][0]==typ
 assert re.findall(r'guid: (\w+)',txt)==re.findall(r'guid: (\w+)',live[i][1])
 if typ not in ['114','224']:assert txt==live[i][1]
 if typ=='114':assert re.sub('  m_Text: .*','',txt)==re.sub('  m_Text: .*','',live[i][1])
assert len([q for q in nodes.values() if q.count('/')==1])==24
assert "ProcessionUI/Pause/ToTitle" in nodes.values() and "ProcessionUI/HUD/Enemy" in nodes.values()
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
for asset in new:
 assert re.search(r'guid: (\w+)',Path(str(asset)+'.meta').read_text('utf8'))[1] in refs
assert re.search(r'guid: (\w+)',Path(str(after)+'.meta').read_text())[1]=='3a9935f9354d32949af77f421621be62'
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
for t in re.findall('  m_Text: (.*)',after.read_text('utf8')):
 texts.append(re.sub(r'\\(?:u([a-fA-F0-9]{4})|x([0-9a-fA-F]{2}))',lambda v:chr(int(v[1] or v[2],16)),t))
for f in (root/'Assets/Procession/Runtime').glob('*.cs'):
 texts+=re.findall('"([^"\\n]+)"',f.read_text('utf-8-sig'))
chars={c for t in texts for c in t if ord(c)>127 and not c.isspace()}
msg=["Asset files "+str(len(assets)), "Including imported metadata "+str(len(paths)), "Size "+str(sum(p.stat().st_size for p in paths))+" bytes", "Nonzero asset and uGUI references "+str(len(refs))+" all resolved by GUID", "RGBA32 no-mip estimate %.2f MiB"%(n/262144), "Font map "+str(len(cmap)), "Unique non-ASCII characters in tables, prefab text and runtime literals "+str(len(chars)), "Missing characters "+''.join(sorted(ch for ch in chars if ord(ch) not in cmap))]
msg.extend(['First-chapter fileIDs retained %d of %d'%(len(set(old)&set(live)),len(old)),
 'All %d old hierarchy nodes retain paths and component GUIDs'%len(orig),
 'Only pre-existing duplicate decorative name Pause/Filigree, no button ambiguity',
 '%d pre-existing files unchanged, including prefab meta'%(len(prior)-1),
 '24 top-level pages, %d hierarchy paths, %d objects'%(len(nodes),len(live)),
 'All %d new dependencies referenced'%len(new),'Prefab SHA256 '+digest(after)])
print(*msg,sep='\n')
(proof/'Inspection.txt').write_text('\n'.join(msg)+'\n','utf8')
manifest=[]
for base,files in {(game):paths,src:[p for p in src.iterdir() if p.is_file()],proof:[p for p in proof.rglob("*") if p.is_file() and p.name!='SHA256.txt']}.items():
 for f in sorted(files):manifest.append(digest(f)+'  '+base.name+'/'+f.relative_to(base).as_posix())
(proof/'SHA256.txt').write_text('\n'.join(manifest)+'\n','utf8')


