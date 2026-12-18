"""Offline controls. Do not execute the game or alter source. Same warning and hit, vary only the bed cut."""
from show7 import *
def compare():
    rows=[];stems=[]
    for offset in (8.75,35,57.16,87.48):
        repeat=[]
        for cutAt in (1.30,.00):
            # identical 800 ms pre-roll and 1.90 s of the new form, including the intro and first independent warning
            x=blank(4);y=bed('Zero',2.10,offset)
            cut=n(.8+cutAt)
            put(x,0,y[:cut]*env(ts(cut/R),.024,.006)[:,None])
            mix(x,[(.8,'BatPerfect',.67),(.8,'ZeroMorph',.57)]+shift(2.10,actions()['二形态起手']))
            scorepart(x,'Crown',2.10,4,2.1,2.1)
            x*=env(ts(4),.01,.063)[:,None];mid=x[n(1.30):n(1.55)]
            rows.append(dict(offset=offset,cutAfter=cutAt,rms=dB(rms(mid)),bass=dB(rms(flt(mid,35,120))),peak=tp(x)))
            repeat.append(x)
        assert not (repeat[0][n(2.1):]!=repeat[1][n(2.1):]).any()
        if offset==35:stems+=repeat
    store('变身退底对照',np.concatenate(stems));write('退底对照',rows)
    print(rows)
    rows=[]
    for k in ev:
        for useGeneric in (False,True):
            for delay in (0,1,3,6,9):
                for pos in (4.10,32,65.69,92.85):
                    hit=delay/60
                    x=bed('Crown',.523,pos)
                    seq=[(0,'Fire'+k,.48),(hit,k+'Hit',.47 if useGeneric else .50)]
                    if useGeneric:seq.append((hit,'TakeHit',.31))
                    mix(x,seq)
                    rows.append(dict(key=k,generic=useGeneric,offset=pos,hitFrame=delay,peak=tp(x),rms=dB(rms(x[n(hit):n(hit)+n(.12)]))))
    write('实际受伤组合',rows)
    print('max',max(y['peak'] for y in rows))
    x=blank(3.76)
    for i,k in enumerate(ev):
        for j,extra in enumerate([True,False]):
            t=.94*(i*2+j)
            y=bed('Crown',.94,4.10)
            mix(y,[(.16,'Fire'+k,.48),(.16,k+'Hit',.47 if extra else .50)]+([(.16,'TakeHit',.31)] if extra else []))
            put(x,t,y*env(ts(.94),.03,.08)[:,None])
    store('受击叠声对照',x)
def status():
    flags=['track.Stop()', 'channel.Stop()', 'doubleBeat = false', 'trackGroup != group', 'second && threat', 'Beat.Form', 'Cue.BossIntro', 'ZeroForm', 'Cue.BossPhase', 'ZeroReturn', 'ZeroGap', 'Clear(callers', 'channel.PlayScheduled', 'tracks[2].volume', 'doubleBeat', 'CityLive', 'Frenzy', 'ZeroShift', 'IsSilence', 'Cue.TakeHit', 'StartTracks','Stage.Summit','Cue.Engage','Cue.Zero','Crown','ZeroCourt','ZeroMorph','ZeroCrash','ZeroForm','Cue.Win','CityLive','ZeroGap','BalanceWarnings','caller.Telegraph','ZeroLive','ZeroRift','ZeroIntro','ZeroShift','ZeroArena','ZeroEvade','IsCrownHazard','beat.Hazard +','Role + "Break"','Role + "Down"','UnfoldWin']
    lines=[]
    for name in ('BattleMix','ZeroFinale','Actors','StreetBattle','HitResolver','BattleRound','Patrol','PublicPatrol','BackbeatStage','StageView','PublicStageView'):
        path=root/'Assets/Backbeat/Battle'/(name+'.cs')
        sha=digest(path)
        for i,line in enumerate(path.read_text('utf-8-sig').splitlines(),1):
            if any(k in line for k in flags):
                lines.append(dict(path=str(path.relative_to(root)),line=i,excerpt=line.strip(),SHA256=sha))
    write('接入截面',lines)
    source=root/'Assets/Backbeat/Battle'
    def cs(k):return (source/(k+'.cs')).read_text('utf-8-sig')
    b=cs('BattleMix')
    shift=b.split('case Cue.ZeroShift:')[1].split('case Cue.ZeroCrown:')[0]
    assert all(k in shift for k in ['track.Stop()', 'channel.Stop()', 'doubleBeat = false', 'ZeroMorph'])
    assert not any(k in shift for k in ['CityLive','Win','Clear"','ZeroDown'])
    assert 'Stage.Summit ? (tour ? "Ascent" : "Zero")' in b and 'trackGroup != group' in b and 'StartTracks("Crown")' in b
    assert all('"'+k+'"' in b for k in keys-set(music7)-{p+k for k in ev for p in ('Warn','Fire')}-{k+'Hit' for k in ev})
    assert 'beat.Hazard + "Hit"' in b and 'StageView.HazardKey' in b and 'threat.ToString()' in cs('PublicStageView')
    assert 'if (!InZeroCourt) Emit(Cue.Engage, Hero)' in cs('StreetBattle')
    assert 'Emit(Cue.ZeroCrown' in cs('ZeroFinale') and 'Cue.ZeroEvade' in cs('Patrol')
    assert 'Cue.ZeroArena' in cs('BattleRound') and 'Clear' in cs('BattleRound')
    assert 'CityLive' in b and 'UnfoldWin' in cs('BackbeatStage')
if __name__=='__main__':compare();status()
