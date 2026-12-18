"""Collect only imports from the observed background clone, and distinguish receipts from event tests."""
from verify import *
import datetime
artroot=DAY.parents[4]
battle=ROOTGAME/'Assets/Backbeat/Battle'
adv=battle.parent/'Adventure'
receipts=ROOTGAME/'Logs/BackbeatLaunchCombat/PlayMode-xnfhcbz_/Editor.log'
def import_receipts():
    items=index(DAY/'工程回读.csv');matched={}
    text=receipts.read_text('utf-8-sig',errors='replace');sha=digest(receipts)
    path=re.search(r'Successfully changed project path to: (.+)',text)[1].strip()
    assert path==str(ROOTGAME)+'_clone_0'
    assert '2021.3.53f1' in text
    for i,s in enumerate(text.splitlines(),1):
        m=re.search(r"Start importing "+PREFIX.as_posix()+r"/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",s)
        if m:
            k,guid,artifact=m.groups()
            if k not in items:continue
            assert k not in matched and len(artifact)==32 and guid==uid(k)==items[k]['guid']
            assert (AUDIOS/(k+'.wav')).stat().st_mtime<=receipts.stat().st_mtime
            matched[k]=dict(key=k,guid=guid,artifact=artifact,projectPath=path,path=str(receipts.relative_to(ROOTGAME)),line=i,SHA256=sha)
    assert len(matched)==154
    csvout('导入凭据',[matched[k] for k in sorted(matched)])
    print('imports',len(matched),len(set(v['artifact'] for v in matched.values())),sha)
def events():
    cases={}
    for p in sorted((ROOTGAME/'Logs').rglob('results.xml'),key=lambda x:x.stat().st_mtime):
        if p.stat().st_mtime<receipts.stat().st_mtime-180:continue
        lines=p.read_text('utf-8-sig',errors='replace').splitlines()
        if not lines or not any('</test-run>' in s for s in lines):continue
        for i,s in enumerate(lines,1):
            if '<test-case ' not in s:continue
            name=re.search(' name="([^"]+)"',s)[1]
            if not re.search(r'SuperFires|OnlyParticipantsHold|RetuneAndSustain|NewHeadliners|LiveEnemyImpactExpandsDuringLocalHoldAndExpires|ReleasedImpactUsesWorldFramesAndExpiresWithoutRestart|Rin|Bats?|Mio|Ninth|Duet|DriveO|BeatNext|BeatWindow|Helio|Eclipse|Wheel|FlagPress|LaunchMap|LaunchFormation|LaunchTables|LaunchOffers|Tickets|Growth|MoveLearn|Difficulty|OpenDeck|CastGo|CrossCity|SunLive|DayFM|[Aa]udio|[Ss]ound|[Mm]usic|[Mm]ix[ei]|[Ww]eapon|[Cc]oast|[Ss]uper[AH]|[Ww]arning|[Pp]rompt|[Ss]wap|[Ww]indow|[Pp]erfect|[Uu]ltimate',name):continue
            cases[name]=dict(name=name,result=re.search(' result="([^"]+)"',s)[1],file=str(p.relative_to(ROOTGAME)),line=i,SHA256=digest(p))
    if cases:csvout('程序事件摘记',list(cases.values()))
    print('latest relevant cases',len(cases),[c['name'] for c in cases.values() if c['result']!='Passed'])
def snapshot():
    traces=[];words={}
    for p in sorted([*battle.rglob('*.cs'),*adv.glob('*.cs'),adv/'Records/Vinyl.cs',adv.parent/'Config/TourCatalog.cs']):
        if 'Tests' in p.parts:continue
        lines=p.read_text('utf-8-sig').splitlines()
        sha=digest(p)
        for i,s in enumerate(lines,1):
            if re.search(r'Cue\.Clear|Cue\.Win|public bool Final =>|Stage\.Corona|Cue\.Discharge|Cue\.Mark|Cue\.Detonate|NinthLocked|NinthClose|Cue\.Swing|Cue\.Ultimate|Trigger\(Vinyl\.|NinthOpen|HelioFollow|Threat\.Helio|BeatSweet|CastGo|DayFM|SunLive|RinLow|Beat2|CastLead|CrossCity|ChooseRin|NinthLock|BeatNext|CrownDown|HelioGap|HelioBreak|HelioPhase|BladeReturn|GunReturn|BladeWind|Duet[14]|Circle[15]|Ninth[12]|NinthSweet|MioNinth|RinDuet|BeatCircle|SkipReturn|WheelTurn|WheelReturn|ReleaseEnd|WeaponChange|DifficultyUnlock|GrowthBuy|GrowthOpen|MoveEquip|ProcBackbeat|HammerFull|BatFull|OpenDeck|CityLive|string group = place|Role\.Anchor \?|"MapFM"|"Proc"|"BeatSuper"|\.ToString\(\);$|StartTracks\(|Resources.Load<AudioClip>|doubleBeat \?|\.54f : 0|BalanceWarnings|timelineHandoff =|public int FinalStage|id == 12 &&|new TourStop|Sunpier|DawnHeat|\.67f',s):
                traces.append(dict(path=str(p.relative_to(ROOTGAME)),line=i,excerpt=s.strip(),SHA256=sha))
        for token in re.findall(r'"(\w+)"',' '.join(lines)):
            if token in registry_keys:words.setdefault(token,[]).append(p.name)
    csvout('接入截面',traces);doc('程序字符串',words)
    print('literal keys only',len(words),'critical',sorted(set(words)&set('CastGo DayFM SunLive RinLow BladeReturn GunReturn Beat2Open NinthLock Circle5 HammerFull CrossCity Dawn'.split())))
registry_keys=set(registry())
if __name__=='__main__':import_receipts();events();snapshot()
