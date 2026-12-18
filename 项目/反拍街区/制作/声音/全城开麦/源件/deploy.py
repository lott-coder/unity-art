"""Publish only the new BACKBEAT bank. No runtime or shared scene generation."""
from city import *
from publish import PREFIX,meta,uid,digest,LOOPS
import json,shutil,csv,re
from idents import records,places
from threat import calls
from probe import write
project=Path('D:/やりたい放題/2D肉鸽')
base=project/PREFIX
config=project/'Assets/Resources/Backbeat/Config'
def table(k):return json.loads((config/('tb'+k+'.json')).read_text('utf-8-sig'))
def readcsv(path):return {row['key']:row for row in csv.DictReader(path.open(encoding='utf-8-sig'))}
old=readcsv(HOME.parent/'二版/总库校验.csv')
new={p.stem for p in OUT.glob('*.wav')}
compressed=set(loopkeys+['CityLive'])
def settings(k):
    s=meta(k)
    if k in compressed:s=s.replace('loadType: 0','loadType: 1').replace('compressionFormat: 0','compressionFormat: 1').replace('quality: 1','quality: 0.92')
    return s
def check():
    assert '2021.3.53f1' in (project/'ProjectSettings/ProjectVersion.txt').read_text()
    assert base.resolve()==base and base.is_dir()
    assert len(old)==113 and len(new)==126 and not (old.keys() & new)
    assert new.issuperset(music+places+['Proc'+k for k in records])
    assert len(set(k.casefold() for k in list(old)+list(new)))==len(old)+len(new)
    assert len(set(digest(p) for p in OUT.glob('*.wav')))==len(new)
    spec=(HOME/'接入.md').read_text('utf8')
    for k in new:
        assert re.search('(?<![A-Za-z])'+k+'(?![A-Za-z])',spec),k
        info=sf.info(OUT/(k+'.wav'));assert info.channels==2 and info.samplerate==48000 and info.subtype=='PCM_16'
    for g in groups:assert len(set(sf.info(OUT/(g+l+'.wav')).frames for l in layers))==1
    for k,item in old.items():
        p=base/(k+'.wav');m=p.with_suffix('.wav.meta')
        assert digest(p)==item['SHA256'] and digest(m)==item['metaSHA256'],k
    for row in table('action'):
        k=row['id'];assert k in new,k
        if k.startswith(('DriveO','BatO')):
            assert row['strike']==[8,24,44][int(k[-1])-1] and row['length']==60
            assert sf.info(OUT/(k+'.wav')).frames<=800*(row['length']-row['strike'])
    for row in table('hazard'):
        k=row['id'];assert k in calls
        assert sf.info(OUT/('Warn'+k+'.wav')).frames<row['windup']*800
        assert sf.info(OUT/('Fire'+k+'.wav')).frames<row['active']*800
    mix={i['id']:i['value'] for i in table('mix')}
    assert [mix[k] for k in ['BeatOpen','BeatClose','ChargeFull','ChargePerfectEnd','SuperCap']]==[16,28,32,44,100]
    assert max(calls[k][0] for k in calls if k.startswith(('Anchor','Twin')))<mix['FollowDelay']/60
    assert calls['ZeroReturn'][0]<mix['ReverseDelay']/60
    print('original bank intact, candidate checked',len(new),flush=True)
def publish():
    check()
    receipts=HOME/'发布回读.csv'
    previous=readcsv(receipts) if receipts.exists() else {}
    todo=[]
    for k in sorted(new):
        p=OUT/(k+'.wav');dest=base/p.name;m=dest.with_suffix('.wav.meta')
        if m.exists():assert 'guid: '+uid(k) in m.read_text('utf8') and settings(k).strip()==m.read_text('utf8').strip(),k
        else:assert not dest.exists(),k
        if dest.exists():assert digest(dest) in {previous.get(k,{}).get('SHA256'),digest(p)},k
        todo.append((k,p,dest,m))
    rows=[]
    for k,p,dest,m in todo:
        if not m.exists():
            with m.open('x',encoding='utf8') as f:f.write(settings(k))
        if not dest.exists() or digest(dest)!=digest(p):
            shutil.copyfile(p,dest)
        assert digest(dest)==digest(p)
        rows.append(dict(key=k,guid=uid(k),SHA256=digest(dest),metaSHA256=digest(m),frames=sf.info(dest).frames))
    write('发布回读',rows)
    print('published',len(rows),'total',len(list(base.glob('*.wav'))))
if __name__=='__main__':publish()

