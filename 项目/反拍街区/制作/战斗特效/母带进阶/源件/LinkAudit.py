from pathlib import Path
import re,sys,csv,json,collections,hashlib,shutil
tmp=Path(sys.argv[1]);root=Path(sys.argv[2]);fx=root/'Assets/Backbeat/Resources/Backbeat/VFX'
out=Path(__file__).resolve().parents[1]/'预览'
def read(name):
    f=tmp/'Review'/(name+'.tsv');shutil.copyfile(f,out/f.name)
    with f.open(encoding='utf-8-sig') as s:return list(csv.DictReader(s,delimiter='\t'))
a,b=read('cold'),read('reload')
aa={i['Slice']:i for i in read('coldIDs')};bb={i['Slice']:i for i in read('reloadIDs')}
assert len(aa)==len(bb)==663
assert all(i['Missing']=='' and i['WrongUV']==i['WrongRoot']=='0' and i['RootID']!='0' and i['Planned']==i['Loaded']==i['UniqueNames'] for i in a+b)
changed=[k for k,v in aa.items() if v['LocalId']!=bb[k]['LocalId']]
print('ID changes',len(changed),'Root changes',[r['Root'] for r in a if r['Root'] in changed])
lookup={v['Guid']:v['Key'] for v in aa.values()};roots={v['Key']:v['RootID'] for v in a}
refs=[];files=0
reg=re.compile(rb'fileID:\s*(-?\d+),\s*guid:\s*([0-9a-f]{32})')
for f in (root/'Assets').rglob('*'):
    if f.suffix not in {'.asset','.prefab','.unity','.anim','.controller','.playable','.mat','.spriteatlas','.overrideController','.renderTexture','.mask','.meta','.lighting','.animator','.guiskin','.vfx','.mixer'}:continue
    raw=f.read_bytes();files+=1
    for match in reg.finditer(raw):
        uid=match[2].decode()
        if uid not in lookup:continue
        k=lookup[uid]
        refs.append([f.relative_to(root).as_posix(),k,match[1].decode(),roots[k],int(match[1].decode()==roots[k])])
print('scanned',files,'links',len(refs),'keys',len(set(a[1] for a in refs)),'other',[row for row in refs if not row[-1]][:3])
assert set(roots)=={a[1] for a in refs}
with (out/'DirectRefs.tsv').open('w',encoding='utf8',newline='') as f:
    writer=csv.writer(f,delimiter='\t');writer.writerow(['Asset','Key','ReferenceId','RootId','IsStableRoot']);writer.writerows(sorted(refs))
log=['File\tSprite\tInitialID\tReloadID\tRootID\tUV']
for key in changed:
    info=aa[key];before=info['LocalId'];after=bb[key]['LocalId']
    assert info['Region']==bb[key]['Region']
    log.append('\t'.join([info['Key'],key,before,after,roots[info['Key']],info['Region']]))
(out/'Reimport.tsv').write_text('\n'.join(log)+'\n',encoding='utf8')
print('pages',len(set(aa[k]['Key'] for k in changed)),'ticks',sum(int(r['ClockSamples']) for r in a))

