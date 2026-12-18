"""Read-only audit of action cues and authority tables. No gameplay code."""
from show import *
from pathlib import Path
def verify_contract():
    defs=registry()
    installed=index(DAY/'工程回读.csv')
    def frames(k):return int(installed[k]['frames'])/800
    def exact(k):assert k in installed,k
    assert rules['BeatOpen']==14 and rules['BeatClose']==30 and rules['BeatNextOpen']==13 and rules['BeatNextClose']==28
    assert rules['BatOOpen']==34 and rules['BatOClose']==51 and rules['SwapCost']==50
    assert rules['ChargeFull']==32 and rules['ChargePerfectEnd']==44
    assert rules['AnchorGuard']==rules['TwinGuard']==0
    assert rules['WheelOut']==24 and rules['HelioFollow']==18
    assert rules['ScarDelay']==14
    assert len(config('difficulty'))==5 and len(config('studio'))==6
    assert set(maps('artist'))=={0,1,2}
    assert all(k in maps('studio') for k in ('DriveAlt','BatAlt','RinAlt'))
    assert {12,13}<={r['enemy'] for r in config('guest') if r['minRank']>=2}
    assert len([r for r in config('lineup') if r['enemy']==14])==1
    hints=[];records=[];sites=[];actions0=[]
    checks={'Hammer':(14,'HammerFull','SwingHammer'),'DriveCharge':(7,'DriveFull','ChargeRelease'),'BatCharge':(7,'BatFull','ChargeRelease')}
    for j,(hero,beats,total) in enumerate([('Drive',[8,15,22,29,46],62),('Bat',[10,58],80),('Rin',[6,12,18,35],54)]):
        pre,stem,ln=supers[hero]
        assert ln==len(beats) and frames(pre)==total
        assert len(ultimate(hero,empty=True))==(3 if hero=='Bat' else 1)
        for i,fr in enumerate(beats,1):
            a=hero+'O'+str(i)
            checks[a]=(fr,stem+str(i),pre if i==1 else '')
            assert act[a]['length']==total
            assert act[a]['name'].startswith(maps('artist')[j]['ultimate'])
    for a,fr,wind in [('BatDrop',7,'BatDown'),('BatSpin',6,'BatWide'),('DriveAlt',7,'SwingKick'),('BatAlt',8,'BatWide'),('RinAlt',8,'BladeWide'),('ToGun',4,'ToGun'),('ToBlade',6,'ToBlade')]:
        checks[a]=(fr,a[2:]+'Return' if a.startswith('To') else a,wind)
    for a,fr in zip('K KJ Break Scoop Slam Bounce'.split(),(6,6,9,6,6,7)):
        checks['Rin'+a]=(fr,'RinLow' if a=='K' else 'Rin'+a,'SwingAir' if a in ('Slam','Bounce') else 'SwingKick')
    for w in ('Gun','Blade'):
        for m,f in zip('J JJ Lift U Dash AirJ AirJJ AirU LU'.split(),(5,5,7,12,6,5,5,9,8)):
            wind=('GunVolley' if m.endswith('U') else 'GunShot') if w=='Gun' else ('BladeDown' if m=='AirU' else 'BladeWide' if m in ('Lift','U','LU') else 'BladeWind')
            checks[w+m]=(f,w+m,wind)
    for a,(fr,k,pre) in checks.items():
        row=(act|maps('move'))[a];assert row['strike']==fr,a
        assert not pre or (AUDIOS/(pre+'.wav')).exists(),pre
        exact(k)
        if a=='Hammer':assert row['stop']==5
        if a=='BatCharge':assert row['stop']==7
        sweet={'BatCharge':'BatFullSweet','BatO2':'NinthSweet'}.get(a,'')
        if sweet:exact(sweet)
        muzzle=pre if a.startswith('Gun') else 'GunVolley' if a=='ToGun' else ''
        if muzzle:exact(muzzle)
        actions0.append(dict(move=a,name=row['name'],wind='' if a.startswith('Gun') else pre,discharge=muzzle,strike=fr,stop=row['stop'],end=row['length'],contact=k,sweet=sweet))
    csvout('动作与配表',actions0)
    for k,(name,w,d,_) in moves.items():
        hazard='SkipWheel' if k=='SkipReturn' else k;table=threat[hazard]
        if hazard=='SkipWheel':
            assert d==rules['WheelOut']
            assert w==(table['windup'] if k==hazard else table['active']-2*d)
        else:assert (table['windup'],table['active'])==(w,d)
        warn=frames('Warn'+k);fire=frames('Fire'+k)
        impact={12:'SkipHit',13:'FlagHit',14:'HelioHit'}[table['enemy']]
        exact(impact)
        assert warn<=w and fire<=d,(k,w,d,warn,fire)
        hints.append(dict(hazard=hazard,name=name,key=k,windup=w,warningFrames=warn,release=d,fireFrames=fire,hit=impact))
    assert frames('HelioGap')<=18 and frames('CastGo')==40.2
    assert [round(t*60) for t,k,g in chain(True)]==[0,46,70,82]
    assert [round(t*60) for t,k,g in chain(False)]==[0,68,78,96,142]
    assert all(k!='FireHelioFlare' for _,k,g in actions()['追加中破势'])
    csvout('预警边界',hints)
    for i,k in enumerate(list(tunes)[:9]):
        r=maps('tour')[15+i];assert (r['name'],r['scene'])==(names[i],stages[i])
        loc=[p for p in config('venue') if p['stage']==r['id']]
        assert [p['centerX'] for p in loc]==([0] if i==8 else [0,32,64])
        assert len(set(frames(k+l) for l in layers))==1
        sites.append(dict(id=r['id'],scene=r['scene'],name=r['name'],chapter=r['chapter'],segments='/'.join(str(q['id']) for q in loc),music=k,bpm=tunes[k][0],bars=len(tunes[k][1])*8,seconds=frames(k)/60))
    csvout('白昼分轨',sites)
    vinyl=(ROOTGAME/'Assets/Backbeat/Adventure/Records/Vinyl.cs').read_text('utf-8-sig')
    for i,k in enumerate(discs,21):
        line=next(j for j,s in enumerate(vinyl.splitlines(),1) if re.search(r'\b'+k+r'\s*=\s*1 << '+str(i)+r'\b',s))
        row=maps('disc')[1<<i]
        assert defs['Proc'+k][1]==row['name']
        records.append(dict(id=row['id'],name=row['name'],vinyl=k,key='Proc'+k,enumLine=line))
    csvout('唱片与枚举',records)
    print('moves',len(checks),'threats',len(hints),'stages',len(sites),'records',len(records))
if __name__=='__main__':verify_contract()
