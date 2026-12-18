"""Revision of Mio's two audition clocks only. Read-only checks against Unity and launch build."""
from show import *
import xml.etree.ElementTree as ET
T=DAY/'两拍提前';old=T/'调整前'
def read(p):return json.loads(p.read_text('utf-8-sig'))
def dump(nm,v):(T/nm).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
def table(nm,v):
    with (T/nm).open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(v[0]));w.writeheader();w.writerows(v)
def timeline():
    assert [rules[k] for k in ('BeatOpen','BeatClose','BeatNextOpen','BeatNextClose','ChargeFull','ChargePerfectEnd','BatOOpen','BatOClose')]==[14,30,13,28,32,44,34,51]
    before=read(old/'动作试听.json');after=read(DAY/'动作试听.json')
    moved={'挑月接落星','横扫接回旋','挑月接线驱'}
    assert {k for k in before if before[k]!=after[k]}==moved
    for k in moved:
        assert sorted((v,g) for t,v,g in before[k])==sorted((v,g) for t,v,g in after[k])
    for f in (DAY/'试听').glob('*.wav'):
        if f.stem in ('弥音两拍','逐日海岸'):continue
        assert digest(f)==read(old/'版本.json')[str(f)]['SHA256'],f
    prev=sf.read(old/'试听/弥音两拍.wav',dtype='int16')[0];now=sf.read(P/'弥音两拍.wav',dtype='int16')[0]
    assert np.array_equal(now[n(3*1.89):],prev[n(3*1.89):])
    oldevents=read(old/'混剪时点.json');new=read(DAY/'混剪时点.json')
    assert oldevents['places']==new['places'] and oldevents['stop']==new['stop']
    def outside(seq):
        return [row for row in seq if not any(t<=row[0]<t+1.6 for t in [14.63,36.82,47.38])]
    assert outside(oldevents['events'])==outside(new['events'])
    y=blank(3.78);put(y,0,prev[n(1.89):n(3.78)].astype(float)/32768);put(y,1.89,now[n(1.89):n(3.78)].astype(float)/32768)
    sf.write(T/'同一挑月先旧后新.wav',y,R,subtype='PCM_16')
    seqs=['滑入接挑月','横扫接回旋','挑月接落星','两拍均压末帧','首拍自然收窗','续拍自然收窗']
    check=[[0,16,20,20,36,40],[0,15,30,34],[0,16,20,20,36,40],[0,16,32,32,48,63],[0,16,33],[0,16,20,20,36,52]]
    data=[];focus=blank(len(seqs)*1.75);dry=blank(len(seqs)*1.75)
    for j,k in enumerate(seqs):
        sig=[(time,key,g) for time,key,g in after[k] if key.startswith('Beat')]
        offsets=[round(t*60) for t,q,g in sig];assert offsets==check[j],(k,offsets)
        for t,q,g in sig:
            assert abs(t*R-round(t*60)*800)<.01
            data.append(dict(take=k,at=j*1.75+t,previewFrame=round(t*60),cue=q,gain=g,ms=round(t*1000,2)))
        mix(focus,shift(j*1.75,after[k]));mix(dry,shift(j*1.75,sig))
    for k,x in [('六段跟拍',focus),('只听提示',dry)]:
        assert tp(x)<-.1;sf.write(T/(k+'.wav'),x,R,subtype='PCM_16')
    table('听稿时点.csv',data)
    print('changed takes',sorted(moved),'new',len(after)-len(before),'peaks',tp(y),tp(focus),tp(dry))
def sources():
    import re
    data=[];checks=[]
    for k in ('BeatPrep','BeatOpen','BeatClose','BeatSweet','Beat2Prep','Beat2Open','Beat2Close','Beat2Sweet'):
        p=AUDIOS/(k+'.wav');info=sf.info(p)
        row=next(index(src)[k] for src in [*baseline,DAY/'工程回读.csv'] if k in index(src))
        assert info.samplerate==48000 and info.channels==2 and info.subtype=='PCM_16'
        assert row['SHA256']==digest(p) and row['metaSHA256']==digest(p.with_suffix('.wav.meta'))
        x=sf.read(p)[0];peak=abs(x).max();head=np.where(abs(x).max(axis=1)>.02*peak)[0][0]
        assert head<800
        data.append(dict(key=k,frames=info.frames,durationAt60=round(info.frames/800,3),onsetAt2PctMs=round(head/48,3),SHA256=row['SHA256'],metaSHA256=row['metaSHA256']))
    table('八声复读.csv',data)
    b=ROOTGAME/'Assets/Backbeat/Battle'
    pat=r'BeatOpen|BeatClose|BeatNext|BeatSweet|Beat2|BeatPrep|BeatEarly|BeatAt\(|SecondBeat|NextBeat\(|beatStart =|!Hero\.Held|actionFrame;|buffer\.Enqueue|Replace\("Next"|SecondBeat \?|ChargePerfectEnd|ChargeFull|BatOClose|BatOOpen|\.BeatAge'
    for p in [cfg/'tbmix.json',*[b/(f+'.cs') for f in ['BattleRound','BattleMix','PublicFighter','PublicCombatRules','FighterControl','Steps']]]:
        lines=p.read_text('utf-8-sig').splitlines();h=digest(p)
        for j,s in enumerate(lines):
            if not re.search(pat,s):continue
            for u in ([j,j+2] if p.suffix=='.json' else [j]):
                checks.append(dict(path=str(p.relative_to(ROOTGAME)),line=u+1,text=lines[u].strip(),SHA256=h))
    table('正式触发.csv',checks)
    folder=ROOTGAME/'Logs/BackbeatReleaseStudio/BeatWindows/PlayMode-3dap_0cf'
    p=folder/'results.xml';doc0=ET.parse(p).getroot();h=digest(p)
    assert doc0.attrib['passed']=='24' and doc0.attrib['failed']=='0'
    xml=p.read_text('utf-8-sig').splitlines();test=[]
    for t in doc0.iter('test-case'):
        name=t.attrib['name']
        if name.startswith('EquippedVariants'):continue
        j=next(i for i,s in enumerate(xml,1) if 'name="'+name+'"' in s)
        test.append(dict(test=name,result=t.attrib['result'],line=j,path=str(p.relative_to(ROOTGAME)),SHA256=h))
    assert len(test)==22
    table('程序拍窗回读.csv',test)
    ep=folder/'Editor.log';line,project=next((i,s) for i,s in enumerate(ep.read_text('utf-8-sig',errors='replace').splitlines(),1) if 'Successfully changed project path to:' in s)
    dump('副本.json',dict(path=str(ep.relative_to(ROOTGAME)),line=line,project=project,SHA256=digest(ep),testCount=24,passed=24))
    print('unchanged keys',len(data),'test excerpts',len(test),project)
if __name__=='__main__':timeline();sources()
def verify_revision():
    desk=read(P/'播放核查.json');assert len(desk['decode'])==189 and len(desk['moves'])==30 and desk['width']==390
    for row in rows(T/'八声复读.csv'):assert desk['decode'][row['key']]==int(row['frames'])
    versions={}
    def incl(p):
        if p.is_file() and p.name!='两拍版本.json':versions[str(p)]=dict(SHA256=digest(p),bytes=p.stat().st_size)
    for name in ('正式触发.csv','程序拍窗回读.csv'):
        files={}
        for row in rows(T/name):
            p=ROOTGAME/row['path']
            if p not in files:
                files[p]=p.read_text('utf-8-sig').splitlines()
                incl(p)
            assert versions[str(p)]['SHA256']==row['SHA256'],p
            assert row.get('text',row.get('test')) in files[p][int(row['line'])-1]
    editor=read(T/'副本.json');ep=ROOTGAME/editor['path']
    assert digest(ep)==editor['SHA256'] and editor['project'] in ep.read_text('utf-8-sig',errors='replace').splitlines()[editor['line']-1]
    incl(ep)
    root=DAY.parents[4]
    docs=[DAY/'README.md',DAY/'接入.md',T/'README.md',root/'spec/反拍街区/声音.md',root/'change/反拍街区/声音/2026-12-24-弥音两拍提前.md']
    for p in [*docs,*T.rglob('*'),*P.glob('*.wav'),*P.glob('*.png'),P/'播放核查.json',DAY/'逐日海岸试听台.html',DAY/'动作试听.json',DAY/'混剪时点.json',*list((DAY/'源件').glob('*.py')),cfg/'tbaction.json']:incl(p)
    dump('两拍版本.json',versions)
    for p in docs:
        for path in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if '://' in path:continue
            name,_,a=path.partition('#');dst=(p.parent/name).resolve()
            assert dst.exists(),dst
            if a:assert a in dst.read_text('utf8')
    print('two clocks checked',len(versions),'items',len(desk['decode']),'sounds',len(desk['moves']),'sequences')
if __name__=='__main__':verify_revision()
