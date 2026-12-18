"""Offline integrity check for committed sprite IDs. Read-only for the 7-stage release."""
from pathlib import Path
import sys,json,re,hashlib
d=json.loads(Path(__file__).with_name('crown_manifest.json').read_text(encoding='utf-8-sig'))
project=Path(sys.argv[1])
staging=False
root=project/'Assets/Resources/Backbeat/Enemies'
patch={}; ptr={}; missing=0
def remap(m):
    global missing
    name,sid,old=m.group(1,2,3)
    ref=int(old)
    assert ref, name
    assert name not in ptr and ref and ref not in table.values()
    table[name]=ref
    ptr[name]='{fileID: '+str(ref)+', guid: '+guid+', type: 3}'
    return m.group()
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
    assert original==table, page['name']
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
    assert actual==expected*2,t['name']
    if t['name'].endswith('_Idle'):
        pf=root/(t['role']+'.prefab')
        assert 'm_Sprite: '+expected[0] in read(pf)
print(f'checked {len(ptr)} sprites / {count} serialized keys, {missing} null IDs, {len(patch)} files to update')
