"""Read completed imports and event evidence from the programmers' background logs. No Editor control."""
from qc import *
import datetime
artroot=ROOT.parents[4]
battle=ROOTGAME/'Assets/Backbeat/Battle'
adv=battle.parent/'Adventure'
cfg=ROOTGAME/'Assets/Resources/Backbeat/Config'
receipts=ROOTGAME/'Logs/BackbeatCoastCombatNext/PlayMode-fablnrzq/Editor.log'
def imports():
    c=idx(ROOT/'工程回读.csv');match={}
    sources=[receipts,ROOTGAME/'Logs/BackbeatCoastCombatNext/PlayMode-vw507wa2/Editor.log']
    for p in sorted((ROOTGAME/'Logs').rglob('*.log'),key=lambda p:p.stat().st_mtime):
        if p in sources or p.stat().st_mtime<sources[1].stat().st_mtime:continue
        if b'Audio/ProcEchoWall.wav using' in p.read_bytes():sources.append(p)
    for log in sources:
        text=log.read_text('utf-8-sig',errors='replace');sha=digest(log)
        m0=re.search(r'Successfully changed project path to: (.+)',text)
        if not m0:continue
        path=m0[1].strip()
        in_creation=log.name=='create-clone-1gppgcrd.log' and path==str(ROOTGAME) and '-forgetProjectPath' in text and 'ParrelSync.ClonesManager.CreateCloneFromCurrent' in text
        if (not path.startswith(str(ROOTGAME)+'_clone_') and not in_creation) or '2021.3.53f1' not in text:continue
        for i,s in enumerate(text.splitlines(),1):
            m=re.search(r"Start importing Assets/Backbeat/Resources/Backbeat/Audio/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",s)
            if m:
                k,guid,artifact=m.groups()
                if k not in c or k in match:continue
                assert len(artifact)==32 and guid==uid(k)==c[k]['guid']
                if (AUDIOS/(k+'.wav')).stat().st_mtime>log.stat().st_mtime:continue
                if k=='ProcEchoWall' and artifact=='841d66f26fc8f13c82c638046513c558':continue
                match[k]=dict(key=k,guid=guid,artifact=artifact,projectPath=path,path=str(log.relative_to(ROOTGAME)),line=i,SHA256=sha)
    assert len(match)==200,set(c)-set(match)
    tab(ROOT/'导入凭据.csv',[match[k] for k in sorted(match)])
    print('imports',len(match),'pending',sorted(set(c)-set(match)))
def events():
    cases={}
    for p in sorted((ROOTGAME/'Logs').rglob('results.xml'),key=lambda x:x.stat().st_mtime):
        if p.stat().st_mtime<receipts.stat().st_mtime-6:continue
        lines=p.read_text('utf-8-sig',errors='replace').splitlines();sha=digest(p)
        if not lines or not any('</test-run>' in s for s in lines):continue
        for i,s in enumerate(lines,1):
            if '<test-case ' not in s:continue
            full=re.search(' fullname="([^"]+)"',s)[1]
            if 'BackbeatMasterAudio' not in p.parts and not re.search(r'CoastArena|CoastRival|ConfirmedLoadout|CrossingPreserves|LocalProfileSurvives|MioSounds|RecordSounds|SameFrameWheelCut|DiscLevels|Master|TideHall|StormDeck|Lyra|Volt|MArc|ACrush|AMatrix|MTriple|MStars|RFlash|RGrid|RBladeFull|RGunFull|Talent|BeatNext|[Aa]udio|[Ss]ound|[Mm]usic|[Ww]arning|[Uu]ltimate',full):continue
            cases[full]=dict(name=full,result=re.search(' result="([^"]+)"',s)[1],path=str(p.relative_to(ROOTGAME)),line=i,SHA256=sha)
    assert cases
    tab(ROOT/'程序事件摘记.csv',list(cases.values()))
    print('latest related events',len(cases),[c['name'] for c in cases.values() if c['result']!='Passed'])
def snapshot():
    traces=[];words={};keys=set(manifest())
    for p in sorted(battle.parent.rglob('*.cs')):
        if 'Tests' in p.parts or 'Generated' in p.parts:continue
        lines=p.read_text('utf-8-sig').splitlines();sha=digest(p)
        for i,s in enumerate(lines,1):
            if re.search(r'Lyra|Volt|InkJet|AxleSlide|BafflePulse|KiteDrop|IsArenaBoss|CoastFollow|BeatNext|BeatSweet|TripleOpen|StarsOpen|Master"|DiscLevel|DiscMax|DiscPreview|Tree(Combo|Unlock|Apai|Mio|Rin|Final|Equip|Max|Ultimate)|ChargeStart|MTriple|ACrush|AMatrix|MStars|RFlash|RGrid|RBladeFull|RGunFull|Cue\.Master|Cue\.Record|RecordInfo\.Number|BeatOpen|Cue\.Ultimate|Step\.IsUltimate|Stage\.Corona|BalanceWarnings|Cue\.ReleaseCancel|StartTracks\(|Resources.Load<AudioClip>|\.54f : 0|Cue\.Boss|Cue\.TakeHit|"Proc"|"Gap"|DayTracks|Cue\.Warn|Cue\.Fire|Cue\.Double|Gesture|\.Role \+ "(Hit|Break|Down)"',s):
                if len(s)<440:traces.append(dict(path=str(p.relative_to(ROOTGAME)),line=i,excerpt=s.strip(),SHA256=sha))
            for token in re.findall(r'"(\w+)"',s):
                if token in keys:words.setdefault(token,[]).append(p.name)
    tab(ROOT/'接入截面.csv',traces);data(ROOT/'程序字符串.json',words)
    print('literal keys, not proof of event playback',sorted(words))
def table_cues():
    library=manifest()
    items=[]
    for t in book('talent'):
        skill=t['kind'] in ('Legacy','Move')
        calls=dict(tree=['TreeApai','TreeMio','TreeRin'][t['hero']],branch=['TreeCombo','TreePower','TreeFinal'][t['lane']-1],focus='TreeNode',
           bought='TreeUltimate' if t['id'] in ('AMatrix','MStars','RGrid') else 'TreeUnlock',
           level2='' if skill else 'TreeLevel',level3='' if skill else 'TreeMax',
           equip='TreeEquip' if skill else '',restore='TreeRestore' if skill else '')
        assert all(v in library for v in calls.values() if v)
        items.append(dict(node=t['id'],name=t['name'],slot=t['slot'],tier=t['tier'],**calls))
    assert len(items)==45 and sum(bool(t['equip']) for t in items)==21
    tab(ROOT/'树上反馈.csv',items)
    symbols={int(bit)+1:symbol for symbol,bit in re.findall(r'(\w+) = 1L? << (\d+)',(adv/'Records/Vinyl.cs').read_text('utf-8-sig'))}
    assert set(symbols)==set(range(1,44))
    for i in range(10,32):assert normal(i)=='Proc'+symbols[i]
    extra=[]
    for t in book('extra'):
        i=t['id']
        assert t['name']==press[i]['name']
        assert 'Proc'+symbols[i] in library
        extra.append(dict(number=i,symbol=symbols[i],name=t['name'],input=t['input'],effect=t['effect'],proc=t['proc'],compact='Proc'+symbols[i],ordinary=normal(i),added=master(i),gesture=heads[i-1]))
    assert len(extra)==12;tab(ROOT/'新盘触发.csv',extra)
if __name__=='__main__':imports();events();snapshot();table_cues()
