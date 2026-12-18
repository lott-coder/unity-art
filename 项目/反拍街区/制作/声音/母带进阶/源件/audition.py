"""Frame-based offline performances. All impacts and alarms are triggered from separate clips."""
from qc import *
sys.path.insert(0,str(F))
from stress import singles,trial
import pyloudnorm as pyln
def add(sec,events):return [(sec+at,k,g) for at,k,g in events]
def beats(events):return sorted((f/60,k,g) for f,k,g in events)
def receipt(i,top=True,scale=1):
    return [(0,normal(i),.27*scale)]+([(0,master(i),.24*scale)] if top else [])
def final(k,sweet=True,weapon='Blade',empty=False,disc=False):
    name,points,total=acts[k];wp=weapon if k[0]=='R' else ''
    ev=[(0,k+'Start'+wp,.42)]
    if k in windows:
        a,b=windows[k];ev.append((a,k+'Open',.29))
        ev.append(((a+b)//2,k+'Lock',.33) if sweet else (b+1,k+'Close',.16))
    if not empty:
        for i,f in enumerate(points,1):
            hit=k+str(i);hit+=('Sweet' if sweet and hit+'Sweet' in desc else '')
            ev.append((f,hit,.65 if i==len(points) else .51))
    ev.append((points[-1]+3,k+'End'+wp,.31))
    return beats(ev)+(add(points[-1]/60,receipt(42)) if disc and not empty else [])
def form(k,sweet=False):
    pre={'AFracture':'SwingKick','ABorer':'SwingRush','AQuake':'SwingHammer','AMeteor':'SwingAirHammer',
        'MReel':'BatWide','MSteal':'BatWind','MArc':'BatWide','MArcFull':'BatWide','MComet':'BatDown',
        'RChaseBlade':'BladeWind','RSiegeBlade':'BladeWide','RBridgeBlade':'BladeDown'}
    f=moves[k][1];hit='MArcSweet' if sweet else k
    s=[(f,hit,.65 if k in ('AQuake','AMeteor','MArc','MArcFull','MComet','RSiegeBlade','RSiegeGun','RBladeFull','RGunFull') else .58)]
    if k in pre:s+=[(0,pre[k],.38)]
    if 'Gun' in k or k=='RBuoy':s+=[(f,'GunVolley' if k!='RBuoy' else 'GunShot',.26)]
    return beats(s)
def charge_demo(blade=True,early=False):
    wp='Blade' if blade else 'Gun';start=21 if early else 36
    e=[(0,wp+'ChargeStart',.33),(start,wp+'ChargeRelease',.33)]
    if not early:e.append((32,wp+'ChargeFull',.33))
    return beats(e)+add(start/60,form('RSiege'+wp if early else 'R'+wp+'Full'))+([] if early else add((start+8)/60,receipt(32)))
def mio():
    # MSteal hits at 6, holds 3. BatBeat hits at 6, holds 3. The clocks count action age only.
    return beats([(0,'BeatPrep',.29),(0,'BatWind',.38),(6,'MSteal',.58),(17,'BeatOpen',.29),(21,'BeatSweet',.33),
       (21,'Beat2Prep',.29),(21,'BatWide',.38),(27,'BatBeat',.58),(37,'Beat2Open',.29),
       (41,'Beat2Sweet',.33),(41,'BatWide',.38),(48,'MReel',.58)])+add(6/60,receipt(39))+add(48/60,receipt(38))
def threat(k,hurt=False):
    title,role,w,a,_=haz[k]
    e=[(0,'Warn'+k,.70),(w,'Fire'+k,.48)]
    if hurt:e.append((w+int(a*.33) if a>15 else w,role+'Hit',.5))
    return beats(e)
def pair(g,cut=False):
    k,nxt=('LyraWell','LyraBreach') if g=='Lyra' else ('VoltWings','VoltDive')
    when=sum(haz[k][2:4]);t=when+20
    base=threat(k)+beats([(when,g+'Gap',.48)])
    return base+(beats([(t,'Warn'+nxt,.7),(t+13,g+'Break',.58)]) if cut else add(t/60,threat(nxt)))
def scene(g):
    return [(0,groups[g][1],.35),(.164,g+'Intro',.45)]
desc=manifest()
def actions():
    return {
    '双面压片':final('ACrush'),'万象分轨':final('AMatrix',disc=True),'万象 · 挥空':final('AMatrix',empty=True),'三垒 · 正拍':final('MTriple'),'三垒 · 常规':final('MTriple',False),
    '星港 · 正拍':final('MStars'),'星港 · 常规':final('MStars',False),'瞬狱 · 刀起':final('RFlash'),'瞬狱 · 枪起':final('RFlash',weapon='Gun'),'天幕 · 枪起':final('RGrid',weapon='Gun',disc=True),
    '天幕 · 刀起':final('RGrid'),'纳刀蓄满':charge_demo(),'双枪蓄满':charge_demo(False),'早松接破军':charge_demo(False,True),'抢垒接反打':mio(),
    '长虹 · 正拍':beats([(0,'ChargeStart',.33),(32,'ChargeFull',.33),(37,'ChargeRelease',.33),(37,'BeatSweet',.33)])+add(37/60,form('MArcFull',True)),
    '轮舞 · 三级':[(0,'BladeWide',.36),(8/60,'BladeLU',.58)]+add(8/60,receipt(26)),
    '扫街 · 三级':[(8/60,'GunVolley',.26),(8/60,'GunLU',.58)]+add(8/60,receipt(27)),
    '树上换招':[(0,'TreeMio',.44),(.481,'TreeCombo',.36),(.73,'TreeNode',.27),(.893,'TreeUnlock',.44),(1.368,'TreeEquip',.39),(1.86,'TreeRestore',.39)],
    '升级至满级':[(0,'DiscPreview',.31),(.334,'DiscLevel',.45),(1,'DiscMax',.45)],
    '喷漆 · 受创':threat('InkJet',True),'滚轴 · 跳过':threat('AxleSlide'),'贝斯盾 · 受创':threat('BafflePulse',True),'风筝 · 走开':threat('KiteDrop'),'鲸弦 · 拨潮':threat('LyraString',True),
    '涡心接鲸跃':pair('Lyra'),'鲸跃中破势':pair('Lyra',True),'霆翼 · 接地':threat('VoltRod',True),'翼幕接掠空':pair('Volt'),'掠空中破势':pair('Volt',True)}
def render(title,seconds=3):
    x=blank(seconds);a=actions()[title]
    for i,(t,k,g) in enumerate(a):
        v=snd(k)
        if '中破势' in title and i==3:
            v=v[:n(a[-1][0]-t)]
            v=v*env(ts(len(v)/R),.0001,.004)[:,None]
        put(x,t,v,g)
    return x
def AB():
    tracks=[]
    for k,j,z,delta,alt in [('LyraBreach',4,1,.044,''),('BafflePulse',2,2,0,'Cut')]:
        for oldfile in [True,False]:
            sample=sf.read((D/'调整前' if oldfile else W)/('Warn'+k+'.wav'))[0]
            g='Lyra' if not alt else 'Carnival'
            pos=[.46,19.827,54.116][z]+j*.746-.117
            x=full(g,1.25,pos);m,v,i,extra=singles[j]
            seq=[(.201,m,v),(.201,'RankS',.42),(.201,extra,.33),(.201+delta,sample,.4 if alt else .70)]
            if alt:seq.append((.201,'WarnCut',.4))
            mix(x,seq+add(.201,receipt(i)))
            tracks.append(x*env(ts(1.25),.017,.096)[:,None])
    demo('鲸跃与箱震对照',np.vstack(tracks))
def cuts():
    a=actions();data(ROOT/'动作试听.json',a)
    for nm,indices,step in [('六种终场',[0,1,3,5,7,9],1.66),('大招的锁定与落空',[4,3,6,5,2],1.61),('凌的蓄锋与收势',[11,12,13,7,8,10,9],1.49),
       ('弥音两拍与新终场',[14,15,3,5],1.65),('两场追拍与打断',[25,26,28,29],2.94),('四位巡查',[20,21,22,23],1.614)]:
        demo(nm,np.vstack([render(list(a)[i],step) for i in indices]))
    u=blank(.811*len(moves))
    for j,k in enumerate(moves):mix(u,add(j*.811,form(k)))
    demo('十八种接触',u)
    z=blank(43*.96)
    for i in range(1,44):
        mix(z,add((i-1)*.96,receipt(i,False))+add((i-1)*.96+.433,receipt(i)))
    demo('四十三张对照',z)
    e=blank(8.25);mix(e,a['树上换招']+add(5.76,a['升级至满级'])+[(2.36,'TreeRin',.44),(2.86,'TreePower',.36),(3.13,'TreeLevel',.45),(3.54,'TreeMax',.45),(4.12,'TreeApai',.44),(4.73,'TreeFinal',.35),(5.05,'TreeUltimate',.45)])
    mix(e,add(7.46,receipt(43)));demo('工坊与升盘',e)
    y=[]
    for g in groups:
        x=full(g,12);x*=db(-20-pyln.Meter(R).integrated_loudness(x))
        y.append(x*env(ts(12),.013,.167)[:,None])
    demo('双台等响',np.vstack(y));AB()
cues=[[0,'工坊'],[6,'四巡查'],[14,'潮鸣'],[22,'鲸跃'],[32,'三垒'],[40,'引雷'],[48,'掠空'],[57,'蓄锋'],[64,'天幕'],[68,'大道']]
def radio():
    y=blank(76);history=[]
    def point(at,seq):
        if type(seq)==str:
            item=render(seq);put(y,at,item);events=actions()[seq]
            if '中破势' in seq:history.append([at+events[-1][0],'STOP '+events[3][1],0])
        else:events=seq;mix(y,add(at,seq))
        history.extend(add(at,events))
    def band(g,start,d,offset=0,peaks=(2.9,8.73)):
        base=W if g in groups else AUDIOS
        t=ts(d);z=blank(d)
        for i,l in enumerate(layers):
            x=sf.read(base/(g+l+'.wav'),start=n(offset),frames=len(t))[0]
            if i:x*=np.clip((t-peaks[i-1])/1.35,0,1)[:,None]
            z+=x*.54
        put(y,start,z*env(t,.021,.21)[:,None]);history.append((start,g+' ×3',.54))
    put(y,0,sf.read(AUDIOS/'DayFM.wav',frames=n(5.9))[0]*env(ts(5.9),.023,.319)[:,None],.56)
    point(.06,'树上换招');point(2.44,[(0,'TreeUltimate',.432)]);point(3.32,'升级至满级')
    band('Bazaar',5.93,7.99,2.66,(.6,4.1))
    for t,h in [(6.08,'喷漆 · 受创'),(7.67,'滚轴 · 跳过'),(9.59,'贝斯盾 · 受创'),(11.71,'风筝 · 走开')]:point(t,h)
    point(8.41,form('ABorer')+add(.1,receipt(35)));point(12.744,form('AMeteor')+add(.15,receipt(36)))
    for g,t,d in [('Lyra',14,25.17),('Volt',40,27.26)]:
        point(t,scene(g));band(g,t+.14,d-.14)
        point(t+7.11,[(0,g+'Phase',.46)]);point(t+d-.13,[(0,g+'Down',.49)]);point(t+d+.39,[(0,'Clear',.34)])
    for t,h in [(15.4,'鲸弦 · 拨潮'),(17.72,'双面压片'),(19.41,'抢垒接反打'),(22.11,'涡心接鲸跃'),(25.28,'鲸跃中破势'),(27.49,'万象分轨'),
        (30.39,'长虹 · 正拍'),(32.21,'三垒 · 正拍'),(34.39,'涡心接鲸跃'),(37.32,'星港 · 正拍'),
        (41.76,'霆翼 · 接地'),(43.88,'瞬狱 · 刀起'),(45.61,'轮舞 · 三级'),(48.16,'翼幕接掠空'),(51.18,'扫街 · 三级'),(53.04,'掠空中破势'),
        (55.76,'瞬狱 · 枪起'),(57.37,'纳刀蓄满'),(59.11,'双枪蓄满'),(60.84,'翼幕接掠空'),(64.08,'天幕 · 枪起')]:point(t,h)
    point(66.71,form('RSiegeGun'));point(68,[(0,'Parade',.35)]);band('Carnival',68.14,7.86,0,(1.34,4.34))
    point(70.48,receipt(43))
    data(ROOT/'混剪时点.json',dict(cues=cues,events=sorted(history,key=lambda row:row[0])))
    assert not any(k in ('CityLive','SunLive','UnfoldWin') for _,k,g in history)
    demo('母带进阶',y)
if __name__=='__main__':cuts();radio()
