"""First pass and revised ensemble pass. The second recording replaces regular fights where supporting actors shared a spot."""
from pathlib import Path
from collections import defaultdict
import sys,csv,hashlib
t,o,g=map(Path,sys.argv[1:4]);base=t/'Native'
def rows(file):
    r=defaultdict(list)
    with (base/file).open(encoding='utf-8-sig') as stream:
        for x in csv.DictReader(stream,delimiter='\t'):
            assert len(r[x['test']])==int(x['tick'])
            r[x['test']].append(x)
    return r
one=rows('first.tsv');two=rows('extra.tsv')
assert len(one)==48 and len(two)==36
for name in one.keys()&two.keys():
    assert len(one[name])==len(two[name])
    for a,b in zip(one[name],two[name]):
        assert all(a[k]==b[k] for k in a if k!='shot'),(name,a['tick'])
d=one|two
assert len(d)==60
with (base/'drive.tsv').open('w',encoding='utf8',newline='')as f:
    dest=csv.DictWriter(f,list(next(iter(d.values()))[0]),delimiter='\t')
    dest.writeheader()
    for name,frames in d.items():dest.writerows(frames)
for name,frames in d.items():
    s=frames[0];e=frames[-1]
    if name.endswith(('Wall','Back')):assert sum('Collision' in x['event']for x in frames)==1,name
    if name.endswith(('One','Two','Three','Evade','Double')):assert s['herohp']==e['herohp'],name
    if name.endswith('KO'):assert e['key']=='Out' and e['hp']=='0' and (e['result']=='Cleared')==(s['boss']=='True')
    if name.endswith('Cancel'):assert any(x['key']=='Break' for x in frames) and sum('Fire'in x['event']for x in frames)==1
    if name.endswith('Double'):
        stamps=[int(x['tick'])for x in frames if 'Warn' in x['event'] or 'Fire'in x['event'] or 'Double'in x['event']]
        assert stamps==([0,62,74,94,146] if name.startswith('Lyra')else [0,64,76,96,138]),(name,stamps)
    if name.endswith('Catch'):assert {'Launch','Fall','Down'}<={x['key']for x in frames}
    if name.endswith('Guard'):assert int(e['hp'])==int(s['hp'])-41 and any(x['key'].endswith('Armor')for x in frames)
    if name.endswith(('Back','Live','Early','Late')):
        print(name,len(frames),[(x['tick'],x['key'],x['event']) for x in frames if x['event']])
print('merged',len(d),sum(map(len,d.values())),'originals',sum(map(len,one.values())),sum(map(len,two.values())))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest().upper()
changes=[]
for line in (o/'回放输入SHA256.txt').read_text(encoding='utf8').splitlines():
    h,n=line.split(None,1)
    assert sha(t/'MasterFight/Assets'/n)==h,n
    p=g/'Assets'/n
    if not p.exists() or sha(p)!=h:changes.append(n)
print('changes in game since record',len(changes),changes[:14])
