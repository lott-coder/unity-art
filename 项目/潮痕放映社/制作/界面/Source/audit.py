import hashlib,json,os,re
from pathlib import Path
from collections import Counter
p=Path('D:/Learning/Unity/潮痕放映社')
lab=Path(os.environ['LOCALAPPDATA'])/'TidePrint_01a27045'
dirs=[Path('Assets/Tide/Art/UI')/x for x in ['Sprites','Motion','Type']]+[Path('Assets/Resources/TideUI')]
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
data=json.loads(Path('Source/Layout.json').read_text('utf-8'))
ct=Counter()
guids={}
records={}
for d in dirs:
 for a in sorted((p/d).iterdir()):
  rel=a.relative_to(p)
  assert a.is_file() and a.suffix in ['.anim','.ttf','.meta','.png','.prefab'],str(a)
  h=digest(a)
  if h!=digest(lab/rel):print('different',rel)
  if a.suffix=='.meta':
   gid=re.search(r'^guid: (.+)$',a.read_text('utf-8'),re.M)[1].strip()
   assert gid not in guids
   guids[gid]=str(rel)
  ct[a.suffix]+=1
  records[rel.as_posix()]=h
builtins=set()
lines=[]
for page in data['pages']:
 a=p/dirs[-1]/(page['name']+'.prefab')
 y=a.read_text('utf-8')
 assert len(re.findall('^GameObject:$',y,re.M))==len(page['items'])+1
 for x in re.finditer(r'^(.*)guid: ([a-f0-9]{32}), type:',y,re.M):
  if x[2] not in guids:
   assert 'm_Script:' in x[1] or x[2].startswith('0000000'),(a,x[0])
   builtins.add(x[2])
 types=Counter()
 for i in page['items']:
  k='Text' if i['f'] else i['kind'] or ('Image' if i['s'] else 'RectTransform')
  types[k]+=1
  lines.append(f"{page['name']}/{i['q']}\t{k}\t{('on' if i['on'] else 'off')}\t"+i['t'].replace('\n',' / '))
 ct.update(types)
for dd in ['Enemies','Environment','Characters']:
 print(dd, 'changed after proof',sum(1 for a in (lab/'Assets/Tide/Art'/dd).rglob('*') if a.is_file() and (p/a.relative_to(lab)).exists() and digest(a)!=digest(p/a.relative_to(lab))))
print(ct,'UGUI classes',len(builtins))
Path('Proof/Unity/Delivered.sha256').write_text(''.join(v+'  '+k+'\n'for k,v in records.items()),'utf-8')
Path('Source/Hierarchy.tsv').write_text('Path\tType\tLocal\tSample\n'+'\n'.join(lines),'utf-8-sig')

