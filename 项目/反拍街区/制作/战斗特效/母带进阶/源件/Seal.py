from pathlib import Path
import sys,re,json,hashlib,csv,collections,math
from Publish import sha,inventory,read,write
src=Path(__file__).resolve().parent
root=src.parent;out=root/'预览';pr=Path(sys.argv[1]);fx=pr/'Assets/Backbeat/Resources/Backbeat/VFX'
legacy=read(root.parent/'上线准备/预览/VFX.sha256');now=read(out/'VFX.sha256');added=read(out/'Delivered.sha256')
def rows(k):
    with (out/(k+'.tsv')).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def get(k):return json.loads((src/(k+'.json')).read_text(encoding='utf-8-sig'))['items']
records={r['key']:r for r in get('Cels')}
assert len(legacy)==1730 and len(added)==990 and not (legacy.keys()&added.keys()) and legacy|added==now==inventory(fx)
assert len(records)==165 and len(list(fx.glob('*.prefab')))==452
assert not list(fx.rglob('*.cs'))
guid=set()
for name in now:
    if name.endswith('.meta'):
        key=re.search(r'(?m)^guid: (\w+)',(fx/name).read_text())[1]
        assert key not in guid
        guid.add(key)
ids={r['Slice']:r for r in rows('freshIDs')}; assert len(ids)==2283
for key,rec in records.items():
    meta=(fx/'Art'/(key+'.png.meta')).read_text()
    assert (src/'图版'/(key+'.svg')).is_file()
    for j in range(len(rec['steps'])):
        n=f'{key}_{j:02}';entry=ids[n];value=entry['LocalId']
        assert int(value)!=0 and n+': '+value+'\n' in meta and 'guid: '+entry['Guid']+'\n' in meta
assert not any(int(r['WrongRoot'])+int(r['WrongUV'])+int(r['IDZero']) or r['Missing'] for r in rows('fresh'))
assert all(r['Actual']==r['Expected'] for r in rows('Clock'))
seen=collections.Counter();units=0
for mode in ('hero','coast','bonus','trace'):
    seen.update(r['Key'] for r in rows(mode+'-Cels') if r['Key'] in records)
    units+=len(rows(mode+'-OnCamera'))
assert set(seen)==set(records),records.keys()-seen.keys()
assert units==sum(int(r['Frames']) for r in rows('Films'))==7146,units
assert len(rows('Sim'))==len(rows('trace-OnCamera'))==1169
events=rows('hero-Events')
assert not any(e['Take'].startswith('Miss') and e['Key'].startswith('Live') for e in events)
for text in (src/'moves.tsv').read_text().splitlines():
    k,_,*ticks=text.split('\t')
    if not k.endswith('Final'):continue
    for prefix in ('','Night'):
        hits=[int(e['Age']) for e in events if e['Take']==prefix+k and e['Key'].startswith('Live')]
        assert sorted(set(hits))==list(map(int,ticks)),(k,hits)
        assert len(hits)==len(ticks)*(3 if k in ('MStarsFinal','RGridFinal','AMatrixFinal') else 1)
print('visible keys',len(seen),'captures',units)
report=['Set\tKeys\tCels\tRGBA32MiB\tMinPPU\tMaxPPU']
for tag in ('coast','moves','stage','bonus','Cels'):
    a=get(tag);pp=[i['ppu'] for i in a]
    size=sum((i['w']+6)*i['cols']*(i['h']+6)*math.ceil(len(i['steps'])/i['cols'])*4 for i in a)
    report.append('\t'.join(map(str,[tag,len(a),sum(len(i['steps']) for i in a),round(size/1048576,2),min(pp),max(pp)])))
(out/'Totals.tsv').write_text('\n'.join(report)+'\n',encoding='utf8')
print(*report,sep='\n')
table=json.loads((pr/'Assets/Resources/Backbeat/Config/tbpress.json').read_text(encoding='utf-8-sig'));disk=(src/'vinyl.tsv').read_text().splitlines()
layers=['| ID | 唱片 | 基础片 | 三级附层 | 满级表现 |','| --- | --- | --- | --- | --- |']
for e,k in zip(table,disk):
    n=e['id'];assert (fx/(k+'.prefab')).is_file()
    assert {i['Key'] for i in rows('bonus-Events') if i['Take']==f'Disc{n:02}'}=={k,f'Max{n:02}'}
    layers.append(f"| {n:02} | {e['name']} | {k} | Max{n:02} | {e['finisher']} |")
(out/'Discs.md').write_text('# 触发层对照\n\n'+'\n'.join(layers)+'\n',encoding='utf8')
write(out/'Receipt.sha256',{f.relative_to(root).as_posix():sha(f) for f in root.rglob('*') if f.is_file() and f.name!='Receipt.sha256'})

