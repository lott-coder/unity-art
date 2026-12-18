"""Reconcile project, prefab GUID graph and the ParrelSync export without extracting other assets."""
from pathlib import Path
from hashlib import sha256
import sys,tarfile,csv,re
p=Path(sys.argv[1]);pack=Path(sys.argv[2]);ev=Path(__file__).resolve().parents[1]/'Review'
r=p/'Assets/Procession/Resources'
ids={};ref=set()
report=[]
def h(body):return sha256(body).hexdigest().upper()
expected={row['File'].replace('\\','/'):row['SHA256'] for row in csv.DictReader(open(ev/'Delivery.csv',encoding='utf-8-sig'))}
for name,hashcode in expected.items():
    a=r/name
    data=a.read_bytes()
    assert h(data)==hashcode,name
    if name.endswith('.meta'):
        guid=re.search(r'^guid: (\w+)$',data.decode().replace('\r',''),re.M)[1]
        assert guid not in ids,guid
        ids[guid]=name[:-5]
    elif a.suffix in ('.mat','.prefab'):
        assert b'MonoBehaviour:' not in data
        ref.update(re.findall(r'guid: ([0-9a-f]+)',data.decode()))
builtin='0000000000000000f000000000000000'
assert ref-set(ids)=={builtin},ref-set(ids)
assert all(n.endswith('.prefab') or '.' not in n or g in ref for g,n in ids.items())
found={}
with tarfile.open(pack) as t:
    names=set(t.getnames())
    for member in sorted(names):
        if not member.endswith('/pathname'):continue
        guid=member.split('/')[0]
        full=t.extractfile(member).read().decode()
        assert full=='Assets/Procession/Resources/'+ids[guid]
        for key,ext in [('asset',''),('asset.meta','.meta')]:
            if guid+'/'+key not in names:continue
            body=t.extractfile(guid+'/'+key).read()
            name=ids[guid]+ext
            assert expected[name]==h(body),name
            found[name]=h(body)
assert set(found)==set(expected),sorted(set(expected)-set(found))
log=pack.with_suffix('.log')
report=[f'ParrelSync log SHA256 {h(log.read_bytes())}',f'Export SHA256 {h(pack.read_bytes())}',f'Compared {len(found)} files. Project, original delivery and exported payload match. {len(ref)-1} unique local material/texture links. Built-in shader GUID {builtin}.']
for i,line in enumerate(log.read_text('utf-8-sig',errors='replace').splitlines(),1):
    if 'Start importing Assets/Procession/Resources/VFX/' in line or 'Successfully changed project path' in line or 'Exiting batchmode successfully' in line:
        report.append(f'{i:04d}  '+line.split(' Importer(')[0])
(ev/'ParrelSync.txt').write_text('\n'.join(report),encoding='utf-8')
print(*report[:4],sep='\n')
