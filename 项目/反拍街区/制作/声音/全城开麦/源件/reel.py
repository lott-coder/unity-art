"""Local listening edits. Times denote audio starts, not game logic."""
from probe import *
from deploy import table
from idents import records,places
actions={row['id']:row for row in table('action')}
hostiles={row['id']:row for row in table('hazard')}
def attack(k,t=0,g=.57):return(t+actions[k]['strike']/60,k,g)
def special(mio,hit=True):
    return [(0,'MioSuper' if mio else 'BeatSuper',.42)]+([attack(('BatO' if mio else 'DriveO')+str(i+1),0,v) for i,v in enumerate([.54,.48,.62])] if hit else [])
def up(timing=22,stop=1):
    data=[(0,'BeatPrep',.28),(0,'BatWind',.36),attack('BatJab',0,.55)]
    if timing<16:return data+[(timing/60,'BatWide',.36),attack('BatSweep',timing/60)]
    data.append(((16+stop)/60,'BeatOpen',.28))
    if timing>28:return data+[((29+stop)/60,'BeatClose',.17)]
    t=(timing+stop)/60
    return data+[(t,'BeatSweet',.28),(t,'BatWide',.36),attack('BatBeat',t,.61)]
def charge(frame,hit=True):
    data=[(0,'ChargeStart',.33)]
    if frame>=32:data.append((32/60,'ChargeFull',.33))
    if frame>44:data.append((45/60,'ChargeLate',.17))
    t=frame/60
    if 32<=frame<=44:data.append((t,'BeatSweet',.28))
    data.append((t,'ChargeRelease',.33))
    if hit:data.append((t+7/60,'BatPerfect' if frame<=44 else 'BatCharge',.63))
    return data
def warn(k):
    return [(0,'Warn'+k,.78),((hostiles[k]['windup'] if k in hostiles else hostiles['ZeroRush']['windup'])/60,'Fire'+k,.49)]
def offset(at,seq):return [(at+t,k,g) for t,k,g in seq]
def combos():
    return {
    '正拍挑月':up(),'提早横扫':up(12),'错过窗口':up(30),'卡肉延后':up(22,6),
    '正拍全垒打':charge(37),'过窗强击':charge(52),'满蓄挥空':charge(36,False),
    '返场捞起':[(0,'BatWind',.36),attack('BatJab'),(.25,'MioTurn',.39),attack('BatReturn',.25),(.39,'ProcReturnTicket',.27)],
    '追身撞墙':[(0,'ChargeStart',.33),(32/60,'ChargeFull',.33),(.64,'ChargeRelease',.33),attack('DriveCharge',.64,.62),(.78,'ProcOverload',.27),(1.09,'FlyWall',.5),(1.09,'ProcSoundboard',.27)],
    '全频反拍':special(False),'满贯终场':special(True),'O 挥空':special(True,False),
    '回冲预告':warn('ZeroRush')+[(66/60,'ZeroGap',.42)]+offset(100/60,warn('ZeroReturn')),
    '双线交叠':warn('Hook')+offset(.164,warn('Cut'))+[(.154,'BatJab',.55),(.334,'BatBack',.55),(.56,'BatPerfect',.63),(.56,'ProcSustain',.27)],
    '装入与触发':[(0,'Needle',.42),(.14,'RareInstall',.4),(.94,'ChargeStart',.33),(1.48,'ChargeFull',.33),(1.59,'ChargeRelease',.33),attack('DriveCharge',1.59,.62),(1.71,'ProcOverload',.27)]}
def issue():
    data=combos()
    line=blank(15.55)
    for i,k in enumerate(data):
        if i<12:mix(line,offset(i*1.29,data[k]))
    roll('正拍与双终场',line)
    line=blank(14.32)
    for i,k in enumerate(calls):
        mix(line,offset(1.39*i,warn(k)))
    roll('十路危险',line)
    line=blank(10.2)
    for i,k in enumerate(records):
        mix(line,[(i*.84,'Proc'+k,.54)])
    roll('十二张盘',line)
    # Same cue, same gain and timeline. Only the hook's whistle damping changes.
    a=blank(1.48)
    same=bed('Tide',1.48,3.7)
    mix(same,[(.326,'Hammer',.67),(.326,'RankS',.42),(.326,'ProcSustain',.155),(.326,'ProcBarricade',.155),(.326,'ProcAmplifier',.155),(1.18,'FireHook',.49)])
    blocks=[];metrics=[]
    for tight in (False,True):
        snd=warning('Hook',tight=tight)
        if tight:assert abs(snd-sfx('WarnHook')).max()<.000031
        a=mix(blank(1.48),[(.313,snd,.78)])
        y=(a+same)*env(ts(1.48),.006,.084)[:,None]
        metrics.append(dict(tight=tight,peak=tp(y),**signalmargin(a,same,.313)))
        blocks.append(y)
    roll('拖钩预告前后',np.concatenate(blocks))
    jsonout('拖钩修订',metrics);print(metrics)
    # Match short-hit energy only on this listening edit for comparison.
    line=blank(6.3)
    for i,k in enumerate(('Jab','BatJab','Sweep','BatSweep','Hammer','BatSwing','BatCharge','BatPerfect')):
        x=sfx(k);gain=db(-19)/rms(x[:n(.085)].mean(1));put(line,i*.78,x,gain)
    roll('拳脚与击木',line)
    # Radio sequence is a condensed edit, showing both mutually exclusive branches.
    line=blank(90.2)
    def block(at,keys,d,start=0,vol=.54):
        x=sum(clip(k,d,start) for k in keys);put(line,at,x*env(ts(d),.014,.385)[:,None],vol)
    block(0,['MapFM'],6.34,0,.63)
    mix(line,[(.12,'ChooseBeat',.4),(1.31,'ChooseMio',.4),(2.43,'MapScan',.4),(2.79,'MapScan',.4),(3.37,'MapLock',.4),(4.19,'Needle',.45),(4.34,'RareInstall',.4)])
    block(6,['Drop','DropHeat','DropDouble'],3.49,6.4)
    mix(line,[(9.36,'DropExit',.64),(11.47,'MapScan',.4),(12.58,'MapLock',.4)])
    block(10.73,['MapFM'],3.04,17.25,.59)
    for i,k in enumerate(['Tide','Anchor','Sky','Twin','Merge','Zero']):
        t=[13.5,21.5,28,36,42.5,50.5][i]
        l=[8.31,6.79,8.32,6.84,8.37,10.96][i]
        base=clip(k,l)
        envt=ts(l)
        for j,s in enumerate(('Heat','Peak')):
            shape=np.clip((envt-1.1-j*2.08)/1.35,0,1)
            if k=='Merge':shape*=1-np.clip((envt-5.92)/1.35,0,1)
            base+=clip(k+s,l)*shape[:,None]
        put(line,t,base*env(envt,.014,.349)[:,None],.54)
        mix(line,[(t,['Harbor','AnchorIntro','Overpass','TwinIntro','Plaza','ZeroIntro'][i],.38)])
    for t,k in [(14.93,'正拍挑月'),(17.8,'返场捞起'),(24.46,'正拍全垒打'),(30.45,'追身撞墙'),(33.05,'全频反拍'),(45.3,'满贯终场'),(54.67,'回冲预告')]:
        mix(line,offset(t,data[k]))
    for t,k in [(15.55,'Hook'),(23.4,'AnchorHook'),(25.57,'AnchorSlam'),(29.1,'Cut'),(37.25,'TwinWave'),(38.41,'TwinCut'),(51.76,'ZeroRing'),(53.03,'ZeroCut')]:
        mix(line,offset(t,warn(k)))
    mix(line,[(26.7,'AnchorDown',.49),(39.62,'TwinBreak',.55),(41.41,'TwinDown',.49),(54.1,'ZeroPhase',.46),
              (57.45,'ZeroBreak',.55),(58.17,'SuperReady',.38),(60.32,'ZeroDown',.49),(61.34,'CityLive',.72)])
    mix(line,offset(59.23,special(True)))
    roll('全城开麦',line)
    jsonout('试听事件',data)
if __name__=='__main__':issue()



