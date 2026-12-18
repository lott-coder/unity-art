"""Offline integrity check for committed sprite IDs. Repair only the named disposable project."""
from pathlib import Path
import sys,json,re,hashlib
d=json.loads(Path(__file__).with_name('city_manifest.json').read_text(encoding='utf-8-sig'))
project=Path(sys.argv[1])
staging='--staging' in sys.argv
if staging:
    assert (project/'City.marker').read_text().strip()=='TakeCheck-01a27ce3-1217'
root=project/'Assets/Resources/Backbeat/Enemies'
patch={}; ptr={}; missing=0
def remap(m):
    global missing
    name,sid,old=m.group(1,2,3)
    ref=int(old)
    if not ref:
        assert staging and page['name'].startswith('City_')
        ref=int.from_bytes(hashlib.sha256((guid+'|'+name).encode()).digest()[:8], 'little', signed=True)
        missing+=1
    assert name not in ptr and ref and ref not in table.values()
    table[name]=ref
    ptr[name]='{fileID: '+str(ref)+', guid: '+guid+', type: 3}'
    if old!='0':return m.group()
    nsid=f'{ref%(1<<64):016x}'[::-1]+'0800000000000000'
    return m.group().replace('spriteID: '+sid,'spriteID: '+nsid).replace('internalID: 0','internalID: '+str(ref))
def read(f):return f.read_bytes().decode('utf8').replace('\r\n','\n')
for page in d['sheets']:
    f=root/'Art'/(page['name']+'.meta')
    s=read(f);guid=s.split('guid: ')[1].splitlines()[0]
    table={}
    z=re.sub(r'^      name: (\w+)\n(?:[^\n]*\n)*?      spriteID: (\w+)\n      internalID: (-?\d+)',remap,s,flags=re.M)
    assert set(table)=={q['name'] for q in page['sprites']},page['name']
    x,y=z.split('    nameFileIdTable:\n')
    y,end=y.split('  spritePackingTag:')
    original={n:int(k) for n,k in re.findall(r'      (\w+): (-?\d+)',y)}
    if original!=table:
        assert staging and page['name'].startswith('City_')
        y=''.join(f'      {n}: {table[n]}\n' for n in sorted(table))
        z=x+'    nameFileIdTable:\n'+y+'  spritePackingTag:'+end
    if s!=z:patch[f]=z
refpat=r'\{fileID: -?\d+, guid: \w+, type: 3\}'
count=0
for t in d['clips']:
    f=root/'Motion'/(t['name']+'.anim')
    src=read(f)
    expected=[ptr[x['sprite']] for x in t['keys']]
    if t['keys'][-1]['tick']<t['length']-1: expected.append(expected[-1])
    count+=len(expected)
    actual=re.findall(refpat,src)
    assert len(actual)==len(expected)*2,(t['name'],len(actual),len(expected))
    if actual!=expected*2:
        assert staging and t.get('update'),t['name']
        it=iter(expected*2)
        patch[f]=re.sub(refpat,lambda m:next(it),src)
    if t['name'].endswith('_Idle'):
        pf=root/(t['role']+'.prefab')
        assert 'm_Sprite: '+expected[0] in read(pf)
print(f'checked {len(ptr)} sprites / {count} serialized keys, {missing} null IDs, {len(patch)} files to update')
for f,s in patch.items():
    print(f.relative_to(root).as_posix())
    f.write_bytes(s.encode())

