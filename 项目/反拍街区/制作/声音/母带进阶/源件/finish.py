"""Read-only game checks. Update only the master's workstation records."""
from receipt import *
change=artroot/'change/反拍街区/声音/2026-12-24-母带进阶.md'
know=artroot/'knowledge/反拍街区/母带同拍与追警.md'
spec=artroot/'spec/反拍街区/声音.md'
pages=[change,know,spec,ROOT/'README.md',ROOT/'接入.md',ROOT.parent/'README.md',ROOT.parent/'接入.md',ROOT.parent/'逐日海岸/README.md',ROOT.parent/'逐日海岸/接入.md',change.parent/'2026-12-24-弥音两拍提前.md']
def links():
    def anchorize(s):return re.sub(r'[^\w\- ]','',s.lower().strip()).replace(' ','-')
    num=0
    for p in pages:
        for v in re.findall(r'\]\(([^)]+)\)',p.read_text('utf-8-sig')):
            if '://' in v:continue
            f,_,a=v.partition('#');target=(p.parent/f).resolve() if f else p
            assert target.exists(),(p,target)
            if a:
                headers=re.findall(r'^#+\s+(.+)$',target.read_text('utf-8-sig'),re.M)
                assert a in [anchorize(h) for h in headers],(target,a)
            num+=1
    print(num,'links checked')
def installed():
    audit();contract()
    c=idx(ROOT/'工程回读.csv');logs=idx(ROOT/'导入凭据.csv')
    assert c.keys()==manifest().keys()==logs.keys()
    files=list(AUDIOS.glob('*.wav'))
    assert len(files)==len(set(p.name.casefold() for p in files))==644
    assert sum(p.stat().st_size for p in files)==1571643936
    assert len({re.search('guid: (.+)',p.with_suffix('.wav.meta').read_text('utf8'))[1] for p in files})==644
    assert sum('compressionFormat: 1' in p.with_suffix('.wav.meta').read_text('utf8') for p in files)==75
    assert len(set(r['artifact'] for r in logs.values()))==len(logs)
    report=read(D/'播放核查.json')
    assert len(report['decode'])==255 and len(report['moves'])==30 and len(report['markers'])==10
    assert len(report['records'])==43 and report['width']==390 and all(cut[1]==0 for cut in report['stops'].values())
    for k,r in c.items():
        p=AUDIOS/(k+'.wav');mt=p.with_suffix('.wav.meta')
        assert digest(p)==digest(W/p.name)==r['SHA256'] and digest(mt)==r['metaSHA256']
        assert mt.read_text('utf8').strip()==importtext(k).strip() and uid(k)==r['guid']
        assert logs[k]['guid']==uid(k)
        info=sf.info(p)
        assert info.samplerate==48000 and info.subtype=='PCM_16' and info.channels==2
        assert info.frames==int(r['frames'])==report['decode'][k]
        if k in beds:assert abs(mido.MidiFile(S/(k+'.mid')).length-info.duration)<.003
    assert len(beds)==len(list(S.glob('*.mid')))==6
    assert len(list(D.glob('*.wav')))==14
    for k in D.glob('*.wav'):
        i=sf.info(k)
        assert i.frames==report['decode'][k.stem] and i.channels==2 and i.samplerate==R
    assert read(ROOT/'公开片段测量.json')==read(ROOT.parent/'全城开麦/线路终场/公开片段测量.json')
    n0=0
    for name,count in [('单危险',2160),('双危险',504),('同拍多盘',144),('替招同拍',342),('整招叠听',480),('新增盘双路径',144)]:
        t=rows(ROOT/(name+'.csv'));assert len(t)==count
        assert max(float(v['peak']) for v in t)<0
        n0+=count
    assert len(rows(ROOT/'树上反馈.csv'))==45 and len(rows(ROOT/'唱片分声.csv'))==43
    print('WAV + meta',len(files),'new',len(c),'interactive',len(report['decode']),'mix tests',n0)
def verify_refs():
    hashes={};lines={}
    for nm in ['导入凭据','程序事件摘记','接入截面']:
        for row in rows(ROOT/(nm+'.csv')):
            p=ROOTGAME/row['path']
            if p not in hashes:
                hashes[p]=digest(p);lines[p]=p.read_text('utf-8-sig',errors='replace').splitlines()
            assert hashes[p]==row['SHA256'],p
            line=lines[p][int(row['line'])-1]
            required=['guid','artifact','key'] if nm=='导入凭据' else ['name','result'] if nm=='程序事件摘记' else ['excerpt']
            assert all(row[k] in line for k in required),row
    return hashes
def versions():
    hashes=verify_refs();v={}
    def register(p):
        if p.is_file() and p.name!='版本.json' and '__pycache__' not in p.parts:
            r=dict(SHA256=digest(p),bytes=p.stat().st_size)
            if p.suffix in ('.py','.cs','.csv','.md','.json','.txt'):
                r['lines']=len(p.read_text('utf-8-sig',errors='replace').splitlines())
            v[str(p)]=r
    for p in [*pages,*hashes.keys(),*previous,ROOT.parent/'全城开麦/源件/city.html',ROOT.parent/'源件/requirements.txt',ROOT.parent/'全城开麦/线路终场/README.md',ROOT.parent/'全城开麦/线路终场/公开片段测量.json',ROOTGAME/'ProjectSettings/ProjectVersion.txt',adv/'Records/Vinyl.cs',battle/'Tests/CoastArenaTests.cs',battle/'Tests/CoastRivalTests.cs',ROOTGAME/'Logs/BackbeatCoastCombatNext/PlayMode-o5zvu2rf/results.xml']:
        register(p)
    for f in ('源件','逐日海岸/源件','全城开麦/源件','二版/源件','全城开麦/线路终场/源件','全城开麦/零号天井/源件'):
        for p in (ROOT.parent/f).glob('*.py'):register(p)
    for nm in ('action','artist','move','tour','venue','hazard','mix','disc','difficulty','studio','guest','lineup','rival','talent','press','extra'):
        register(cfg/('tb'+nm+'.json'))
    for p in (ROOTGAME/'Logs/BackbeatMasterAudio').rglob('*'):register(p)
    for p in ROOT.rglob('*'):register(p)
    data(ROOT/'版本.json',v)
    for key,row in read(ROOT/'版本.json').items():
        assert digest(Path(key))==row['SHA256'],key
    print('version hashes',len(v),'references',len(hashes))
if __name__=='__main__':
    imports();installed();events();table_cues();snapshot();versions();links()
