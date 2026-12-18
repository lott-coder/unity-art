"""Fixed-event offline station. All times from the keyed tables; no collision baked into gesture WAVs."""
from probe import *
import pyloudnorm as pyln
act=maps('action');rules={k:x['value'] for k,x in maps('mix').items()}
threat=maps('hazard')
def stamp(items):return [(f/60,k,g) for f,k,g in items]
def danger(k,hit=False):
    name,w,l,tones=moves[k]
    a=[(0,'Warn'+k,.7),(w,'Fire'+k,.48)]
    if hit:a.append((w+int(.41*l) if k.startswith('Skip') or k=='HelioRoll' else w,('Skip' if k.startswith('Skip') else 'Flag' if k.startswith('Flag') else 'Helio')+'Hit',.50))
    return stamp(a)
def chain(wheel,hit=False):
    k='SkipWheel' if wheel else 'HelioEclipse'
    start=sum(moves[k][1:3])
    if wheel:return danger(k,hit)+shift(start/60,danger('SkipReturn',hit))
    return danger(k)+[(start/60,'HelioGap',.48)]+shift((start+rules['HelioFollow'])/60,danger('HelioFlare',hit))
supers={'Drive':('BeatCircle','Circle',5),'Bat':('MioNinth','Ninth',2),'Rin':('RinDuet','Duet',4)}
def ultimate(her,lock=True,empty=False):
    pre,prefix,length=supers[her]
    seq=[(0,pre,.42)]
    if her=='Bat':
        seq+=[(rules['BatOOpen'],'NinthOpen',.29),(42,'NinthLock',.33) if lock else (rules['BatOClose']+1,'NinthClose',.16)]
    if not empty:
        for i in range(1,length+1):
            when=act[her+'O'+str(i)]['strike']
            k='NinthSweet' if lock and her=='Bat' and i==2 else prefix+str(i)
            seq.append((when,k,.65 if i==length else .51))
    return stamp(sorted(seq))
def start(k):return act[k]['strike']
def double(follow='BatDrop',early=False,starter='BatJab',late=False,miss=0):
    # Wall time is only for audition. Both cues use local age, frozen across each impact hold.
    o1,c1=rules['BeatOpen'],rules['BeatClose']
    o2,c2=rules['BeatNextOpen'],rules['BeatNextClose']
    a=act[starter]['stop']
    seq=[(0,'BeatPrep',.29),(0,'BatWind',.36),(start(starter),starter,.58)]
    if not early:seq.append((o1+a,'BeatOpen',.29))
    if miss==1:return stamp(sorted(seq+[(c1+a+1,'BeatClose',.17)]))
    k='BatSweep' if early else 'BatBeat'
    s=(o1-1 if early else c1 if late else o1+4)+a
    if not early:seq.append((s,'BeatSweet',.33))
    b=act[k]['stop']
    seq+=[(s,'Beat2Prep',.29),(s,'BatWide',.36),(s+start(k),k,.58),(s+o2+b,'Beat2Open',.29)]
    if miss==2:return stamp(sorted(seq+[(s+c2+b+1,'Beat2Close',.16)]))
    t=s+(c2 if late else o2+4)+b
    seq+=[(t,'Beat2Sweet',.33),(t,'BatDown' if follow=='BatDrop' else 'BatWide',.36),(t+start(follow),follow,.58)]
    if not early:seq.append((t+start(follow),'ProcChainScore',.3))
    return stamp(sorted(seq))
def switch():
    seq=[]
    for at,k in [(0,'BladeJ'),(13,'BladeJJ'),(22,'ToGun'),(36,'GunJ'),(49,'GunJJ'),(57,'ToBlade'),(73,'BladeU')]:
        onset=k if k.startswith('To') else 'BladeWide' if k=='BladeU' else 'BladeWind'
        hit='GunReturn' if k=='ToGun' else 'BladeReturn' if k=='ToBlade' else k
        # Gun muzzle follows Discharge at the strike frame. WeaponChange is heard even on an empty swap.
        if k.startswith('Gun') or k=='ToGun':
            seq.append((at+start(k),'GunVolley' if k=='ToGun' else 'GunShot',.26))
        if not k.startswith('Gun'):seq.append((at,onset,.44 if k.startswith('To') else .36))
        seq.append((at+start(k),hit,.65 if k=='BladeU' else .58))
    seq+=[(26,'ProcQuickClip',.3),(26,'ProcTracer',.30),(63+rules['ScarDelay'],'ProcScar',.3)]
    return stamp(sorted(seq))
def actions():
    return {
     '街区合围':ultimate('Drive'),'九局 · 正拍':ultimate('Bat'),'九局 · 常规':ultimate('Bat',False),'刀枪协奏':ultimate('Rin'),'合围 · 挥空':ultimate('Drive',empty=True),
     '挑月接落星':double(),'横扫接回旋':double('BatSpin',True),'挑月接线驱':double('BatAlt'),'蓄棒 · 正拍':stamp([(0,'ChargeStart',.33),(32,'ChargeFull',.33),(38,'ChargeRelease',.33),(45,'BatFullSweet',.65)]),
     '落槌与余波':stamp([(0,'SwingHammer',.42),(14,'HammerFull',.65),(14,'ProcKickDrum',.3)]),
     '刀枪往返连段':switch(),'空切两向':[(0,'ToGun',.44),(.487,'ToBlade',.44)],
     '倒钩 · 上挑':stamp([(0,'SwingKick',.38),(7,'DriveAlt',.58),(7,'Launch',.45)]),
     '穿云 · 回斩':stamp([(0,'BladeWide',.36),(8,'RinAlt',.58),(21,'Bounce',.48)]),
     '轮舞与扫街':stamp([(0,'BladeSlide',.38),(5,'BladeWide',.36),(13,'BladeLU',.58),(13,'ProcRoundDance',.30),(42,'ToGun',.44),(65,'GunSlide',.38),(78,'GunVolley',.26),(78,'GunLU',.58),(78,'ProcStreetSweep',.30)]),
     '飞轮 · 跳过':chain(True),'飞轮 · 两趟打实':chain(True,True),'落旗 · 出手':danger('FlagPress'),'逐日 · 实打':danger('HelioRoll',True),'合蚀接日珥':chain(False),
     '合蚀 · 实打':danger('HelioEclipse',True),'日珥 · 起跳':danger('HelioFlare')+[(.603,'Jump',.44)],
     '追加中破势':chain(False)[:4]+[(1.92,'HelioBreak',.58)],'旗手与回轮':danger('FlagPress')+shift(.213,danger('SkipReturn')),
     '选人至首盘':[(.23,'CastGo',.58)],
     '滑入接挑月':double(starter='BatDash'),'挑月接回旋':double('BatSpin'),
     '两拍均压末帧':double(late=True),'首拍自然收窗':double(miss=1),'续拍自然收窗':double(miss=2)}
def balance(seq):
    voices=sorted([t for t,k,g in seq if k.startswith(('Warn','Fire'))])
    if not len(voices):return seq
    return [(t,k,(.4 if k.startswith('Warn') else .48) if t==0 or k=='WarnSkipReturn' else g) for t,k,g in seq]
def track(k,d,t=0,full=False,heat=.92,top=3.04):
    u=ts(d);x=blank(d)
    for j,l in enumerate(layers):
        y=sf.read(A/(k+l+'.wav'),frames=n(d),start=n(t))[0]
        if not full and j:y*=np.clip((u-(heat if j==1 else top))/1.35,0,1)[:,None]
        x+=y*.54
    return x*env(u,.008,.204)[:,None]
def stopped(s,d=2.78):
    x=blank(d)
    for at,k,g in s:
        y=snd(k)
        if k=='WarnHelioFlare':
            count=n(1.92-at);y=y[:count]*env(ts(count/R),.0001,.004)[:,None]
        put(x,at,y,g)
    return x
def tour():
    # A deliberately condensed listening reel covering both forks. Hero changes are for preview only.
    y=blank(111);events=[];a=actions()
    def place(t,seq):
        events.extend(shift(t,seq));mix(y,shift(t,seq))
    put(y,0,sum(sf.read(AUDIOS/('Crown'+l+'.wav'),start=n(21),frames=n(2.15))[0] for l in layers)*.54*env(ts(2.15),.018,.016)[:,None])
    place(1.76,[(0,'CrownDown',.49),(.39,'CrossCity',.62)])
    pts=[4,11,18,25,32,39,46,53,61,76.8]
    for i,k in enumerate(list(tunes)[:9]):
        t=pts[i];d=pts[i+1]-t
        put(y,t+.14,track(k,d-.18,top=6.15 if i==8 else 3.61))
        place(t,[(0,stages[i],.35)]+ ([(0,'WaveStart',.48)] if i<8 else [(0,'HelioIntro',.45)]))
    for t,key in [(5.34,'飞轮 · 跳过'),(7.54,'刀枪往返连段'),(12.51,'落旗 · 出手'),(14.63,'挑月接落星'),(19.72,'轮舞与扫街'),(22.67,'穿云 · 回斩'),
                  (26.33,'街区合围'),(29.12,'落槌与余波'),(33.59,'蓄棒 · 正拍'),(36.82,'横扫接回旋'),(40.31,'刀枪协奏'),(43.06,'飞轮 · 两趟打实'),
                  (47.38,'挑月接线驱'),(50.54,'九局 · 正拍'),(54.71,'街区合围'),(57.96,'刀枪协奏'),(62.78,'逐日 · 实打'),(64.85,'合蚀 · 实打'),
                  (67.85,'合蚀接日珥'),(74.11,'九局 · 正拍')]:place(t,a[key])
    place(0,[(66.88,'HelioPhase',.46),(76.31,'HammerFull',.65),(76.31,'HelioDown',.49),(76.8,'SunLive',.72),(79.82,'UnfoldWin',.37)])
    put(y,70.82,stopped(a['追加中破势']));events+=shift(70.82,a['追加中破势'])
    assert all(k!='CityLive' for _,k,_ in events)
    doc('混剪时点',dict(places=dict(zip(stages+['SunLive'],pts)),events=sorted(events),stop=[[72.74,'WarnHelioFlare']]))
    sample('逐日海岸',y)
    if 'beats' in sys.argv:return
    sample('穿云跨城',y[:n(10)]*env(ts(10),.002,.195)[:,None])
    sample('日轮终场',y[n(61):])
def shorts():
    data=actions();data['旗手与回轮']=balance(data['旗手与回轮'])
    doc('动作试听',data)
    for nm,groups,step in [('三人终场',['街区合围','九局 · 常规','九局 · 正拍','刀枪协奏','合围 · 挥空'],1.79),('凌刀枪换向',['空切两向','刀枪往返连段','轮舞与扫街','穿云 · 回斩'],2.13),('弥音两拍',['横扫接回旋','挑月接落星','挑月接线驱','蓄棒 · 正拍'],1.89),('预告与追加',['飞轮 · 跳过','飞轮 · 两趟打实','落旗 · 出手','逐日 · 实打','合蚀接日珥','追加中破势'],2.94)]:
        if 'beats' in sys.argv and nm!='弥音两拍':continue
        x=blank(step*len(groups))
        for i,title in enumerate(groups):
            if title=='追加中破势':put(x,i*step,stopped(data[title]))
            else:mix(x,shift(i*step,data[title]))
        sample(nm,x)
    if 'beats' in sys.argv:return
    seq=[(0,'GrowthOpen',.45),(.61,'GrowthTicket',.4),(.972,'GrowthBuy',.44),(1.52,'MoveLearn',.44),(2.17,'MoveEquip',.39),(2.56,'MoveRestore',.39),(3.05,'DifficultyStep',.37),(3.37,'DifficultyUnlock',.45),(4.36,'ChooseRin',.42),(5.09,'CastGo',.58),(6.264,'Needle',.43),(6.647,'RareInstall',.42)]
    sample('成长和出场',mix(blank(7.73),seq))
    sample('十张专属盘',mix(blank(5.5),[(i*.55,'Proc'+k,.43) for i,k in enumerate(discs)]))
    y=blank(4)
    mix(y,[(.04,'ChooseRin',.42),(.495,'CastGo',.58),(1.626,'ChooseRin',.42)])
    ch=snd('CastGo')[:n(.21)];put(y,2.08,ch*env(ts(.21),.0001,.004)[:,None],.58)
    mix(y,[(2.29,'Back',.34),(2.914,'Skip',.41)])
    sample('开场与打断',y)
    for nm,items in [('重击等响',['Hammer','HammerFull','BatCharge','BatFull','BatPerfect','BatFullSweet'])]:
        seq=[];meters=[]
        for k in items:
            x=mix(blank(.84),[(.06,k,1)])
            meter=pyln.Meter(R);raw=meter.integrated_loudness(x);x*=db(-19-raw)
            meters.append(dict(key=k,original=raw,matched=meter.integrated_loudness(x),peak=tp(x),low=dB(rms(flt(x,39,142))/rms(x))))
            seq.append(x)
        doc(nm,meters);sample(nm,np.concatenate(seq))
    parts=[]
    for k,p,j in [('HelioRoll',0,3),('FlagPress',1,10)]:
        for file in (P/'修订前',A):
            w=sf.read(file/('Warn'+k+'.wav'))[0]
            bg=along('Helio' if k=='HelioRoll' else 'Bazaar',1.2,[0,20.62][p]+j*.87-.15)
            h,v,e=matrix[j]
            seq=[(.199,h,v),(.199,'RankS',.42)]+[(.199,u,.45 if u=='Launch' else .30) for u in e]
            seq+=[(.199,w,.70 if k=='HelioRoll' else .4)]
            if k=='FlagPress':seq+=[(.199,'WarnCut',.4)]
            parts.append(mix(bg,seq)*env(ts(1.2),.021,.117)[:,None])
    sample('逐日与旗手修订',np.concatenate(parts))
    sample('九城等响',np.concatenate([unity(k) for k in list(tunes)[:9]]))
def unity(k):
    x=track(k,7,full=True);m=pyln.Meter(R)
    return x*db(-20-m.integrated_loudness(x))
if __name__=='__main__':shorts();tour()
