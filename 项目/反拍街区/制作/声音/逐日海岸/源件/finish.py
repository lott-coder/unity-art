"""Final readback. Assets, editor, project settings and log directories are read only."""
from contract import verify_contract
from receipt import *
from collections import Counter
from importlib.metadata import version
change=artroot/'change/反拍街区/声音/2026-12-24-逐日海岸.md'
know=artroot/'knowledge/反拍街区/逐日海岸预警与换向.md'
spec=artroot/'spec/反拍街区/声音.md'
pages=[change,know,spec,DAY/'README.md',DAY/'接入.md',DAY.parent/'README.md',DAY.parent/'接入.md',DAY.parent/'全城开麦/README.md',DAY.parent/'全城开麦/接入.md']
def links():
    num=0
    for p in pages:
        for v in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if '://' in v:continue
            f,_,anchor=v.partition('#')
            target=(p.parent/f).resolve()
            assert target.exists(),(p,target)
            if anchor:assert anchor in target.read_text('utf8'),anchor
            num+=1
    print('links',num)
def installed():
    keys=audit()
    c=index(DAY/'工程回读.csv');log=index(DAY/'导入凭据.csv')
    assert keys.keys()==c.keys()==log.keys()
    allwav=list(AUDIOS.glob('*.wav'))
    assert len(allwav)==len(set(p.name.casefold() for p in allwav))==444
    assert sum(p.stat().st_size for p in allwav)==1414769652
    assert len({re.search('guid: (.+)',p.with_suffix('.wav.meta').read_text('utf8'))[1] for p in allwav})==444
    assert sum('compressionFormat: 1' in p.with_suffix('.wav.meta').read_text('utf8') for p in allwav)==69
    assert len({v['artifact'] for v in log.values()})==len(keys)
    report=json.loads((P/'播放核查.json').read_text('utf8'))
    assert len(report['decode'])==189 and len(report['moves'])==30 and len(report['markers'])==11
    assert report['width']==390 and report['stopped']==0
    for k,r in c.items():
        dst=AUDIOS/(k+'.wav')
        assert digest(dst)==digest(A/dst.name)==r['SHA256']
        assert digest(dst.with_suffix('.wav.meta'))==r['metaSHA256']
        assert dst.with_suffix('.wav.meta').read_text('utf8').strip()==settings(k).strip()
        assert uid(k)==log[k]['guid']==r['guid']
        info=sf.info(dst)
        assert info.samplerate==48000 and info.subtype=='PCM_16' and info.channels==2
        assert info.frames==int(r['frames'])==report['decode'][k]
        if k in music:assert abs(mido.MidiFile(M/(k+'.mid')).length-info.duration)<.003
    assert len(music)==len(list(M.glob('*.mid')))==29
    assert len(list(P.glob('*.wav')))==16 and len(list(rows(DAY/'接缝.csv')))==28
    for name,count,pk in [('同场压力',864,'peak'),('双危险实测',270,'peak'),('夜城新敌',315,'tp4x'),('满轨整曲',9,'tp4x'),('枪口同帧',540,'peak')]:
        t=rows(DAY/(name+'.csv'));assert len(t)==count
        assert max(float(v[pk]) for v in t)<0
    print('WAV + meta',len(allwav),'new',len(keys),'interactive',len(report['decode']),'shootouts',864+270+315+540)
def validate_records():
    hashes={};lines={}
    for nm in ['导入凭据','程序事件摘记','接入截面']:
        for row in rows(DAY/(nm+'.csv')):
            p=ROOTGAME/row.get('path',row.get('file'))
            if p not in hashes:
                hashes[p]=digest(p);lines[p]=p.read_text('utf-8-sig',errors='replace').splitlines()
            assert hashes[p]==row['SHA256'],p
            line=lines[p][int(row['line'])-1]
            required=['guid','artifact','key'] if nm=='导入凭据' else ['name','result'] if nm=='程序事件摘记' else ['excerpt']
            assert all(row[k] in line for k in required),row
    return hashes
def versions():
    hashes=validate_records()
    v={}
    def register(p):
        if p.is_file() and p.name!='版本.json':
            data=dict(SHA256=digest(p),bytes=p.stat().st_size)
            if p.suffix in ('.py','.cs','.csv','.md','.json','.txt'):
                data['lines']=len(p.read_text('utf8',errors='replace').splitlines())
            v[str(p)]=data
    for p in [*pages,*hashes.keys(),*baseline,DAY.parent/'全城开麦/源件/city.html',DAY.parent/'源件/requirements.txt',
              DAY.parents[1]/'界面/RC1首城接入.md',ROOTGAME/'ProjectSettings/ProjectVersion.txt',adv/'Records/Vinyl.cs']:
        register(p)
    for f in ('源件','全城开麦/源件','二版/源件','全城开麦/线路终场/源件','全城开麦/零号天井/源件'):
        for p in (DAY.parent/f).glob('*.py'):register(p)
    for nm in ('action','artist','move','tour','venue','hazard','mix','disc','difficulty','studio','guest','lineup','rival'):
        register(cfg/('tb'+nm+'.json'))
    for p in DAY.rglob('*'):
        if p.parent!=A:register(p)
    doc('版本',v)
    for key,data in json.loads((DAY/'版本.json').read_text('utf8')).items():
        assert digest(Path(key))==data['SHA256'],key
    print('version hashes',len(v),'references',len(hashes))
if __name__=='__main__':
    verify_contract();import_receipts();events();snapshot();installed();versions();links()
