"""逆晓列车 | action Foley, signs, UI and two circular ambiences."""
from studio import *

# Layers are (onset in seconds, linear amplitude, waveform).
def puff(d,lo,hi,life=.043):
    t=clock(d)
    return noise(t,lo,hi)*exp(-t/life)*fade(t,.0006,min(d*.25,.024))
def sweep(d,a,b,p=.43,spread=.028,body=.2):
    """Pitch-gliding air and a turbulent resonant edge."""
    t=clock(d)
    u=t/d
    f=a*(b/a)**(.15*u+.85*(1+np.tanh((u-p)*4))*.5)
    c=phase(f)
    ed=sin(c)*noise(t,30,130)+.55*sin(1.86*c)*noise(t,24,260)
    w=exp(-((u-p)**2)/spread)
    return (w*(.38*ed+body*sin(c)+.21*noise(t,800,9700)+.27*noise(t,180,1150))+
            (.38+.36*w)*noise(t,100,560)*np.sin(np.pi*u)**2)*fade(t,.002,.019)
def drop(d,base=60,bend=145,life=.087):
    t=clock(d)
    p=TAU*(base*t+.017*bend*(1-exp(-t/.017))+.11*.13*base*(1-exp(-t/.11)))
    return np.tanh(1.34*sin(p)+.48*sin(p*2)+.22*sin(p*3.02))*exp(-t/life)*fade(t,.0009,.024)
def arc(d,a,b,life=.27,attack=.008,v=.004):
    t=clock(d)
    f=np.interp(t,[0,d*.07,d*.43,d],[a,a,b,b])*(1+v*sin(TAU*6*t))
    p=phase(f)
    return (sin(p)+.26*sin(p*2.004)+.13*sin(p*3.01))*exp(-t/life)*fade(t,attack,d*.29)
def metal(f,life=.079,d=.43): return clang(d,f,STEEL,life,.00038,.014)
def chip(f):
    return clang(.16,f,[(1,1,1),(2.57,.36,.55),(5.78,.41,.38)],.031,.00032,.057)
def layers(d,*items):
    y=np.zeros(frames(d))
    for at,g,x in items: overlay(y,x,at,g)
    return y
def emit(key,d,*items,dbfs=-4,wet=.14,drive=1.45,gap=0):
    y=layers(d,*items)
    if wet: y=space(y,wet,min(.62,d*.88),.012)
    y=band(y,36,16500)
    y*=fade(clock(d),.00038,min(.042,.2*d))
    y=unity(np.tanh(unity(y)*drive))*10**(dbfs/20)
    if gap: y=np.pad(y,(0,frames(gap)))
    save(key,y)
def crash(f=175):
    return layers(.55,(0,1,drop(.46,f*.36,f*1.32,.121)),(0,.37,metal(f,.067)),
        (.002,.42,puff(.22,290,3400,.034)),(.014,.21,puff(.34,650,8300,.052)),
        (.037,.32,drop(.34,f*.61,f,.05)))
def sparkle(n=10,d=.26,low=900):
    y=np.zeros(frames(d+.16))
    for i in range(n):
        a=R.uniform(.001,d)
        overlay(y,chip(low*R.uniform(.8,2.7)),a,R.uniform(.1,.8)*exp(-a/d*1.4))
    return y
def whistle():
    # One breath, reed and tube in a rising train call, including two detuned pipes.
    t=clock(.695)
    f=np.interp(t,[0,.029,.164,.202,.415,.6,.695],[285,330,481,493,497,489,470])
    f*=1+.0029*sin(31*t)+.00048*noise(t,12,90)
    p=phase(f)
    x=np.zeros_like(t)
    for ratio,g in [(1,1),(1.007,.33),(1.5,.49),(.75,.32)]:
        q=p*ratio
        x+=g*(sin(q)+.52*sin(2*q)+.25*sin(3*q)+.11*sin(4*q)+.055*sin(6*q))
    return ((.93+.08*noise(t,16,102))*x+.18*noise(t,600,4700))*fade(t,.037,.329)
def tear(f,heavy=False):
    t=clock(.205 if heavy else .162)
    grit=sg.sawtooth(phase(193*f+75*noise(t,45,210)))*noise(t,950,10644)
    env=exp(-t/(.053 if heavy else .032))*(.59+.25*noise(t,70,235))
    x=grit*env*fade(t,.0002,.028)
    for i in range(16 if heavy else 10):
        a=.002+R.random()**2*.103
        overlay(x,puff(.041,1040,9120,.006),a,.36*exp(-a/.079))
    return x
def actions():
    for i,(f,p) in enumerate([(1.,.32),(1.14,.42),(.89,.39)],1):
        emit(f'Combat/ArcSwing0{i}',.37,(0,.94,sweep(.302,2460*f,335*f,p,.036)),
             (.022,.32,sweep(.21,713*f,1890*f,p-.07)),(.09,.165,metal(1250*f,.044,.25)),
             (.076,.25,drop(.22,164,130,.048)),dbfs=-6)
        emit(f'Combat/WheelSwing0{i}',.601,(0,.64,sweep(.42,812*f,114*f,.32,.046)),
             (0,.15,metal(240*f,.137)),(.117,.86,drop(.48,52*f,121,.154)),
             (.143,.52,crash(172*f)),(.176,.29,sweep(.36,317,70,.27)),dbfs=-5,drive=1.91)
        emit(f'Combat/LightHit0{i}',.254,(0,.88,drop(.18,122*f,294,.035)),(.001,1.19,tear(f)),
             (.001,.46,puff(.095,445,7900,.019)),(.001,.34,metal(793*f,.047,.245)),
             (.021,.22,chip(1990*f)),(.011,.18,puff(.161,760,3550,.027)),drive=1.86)
        emit(f'Combat/HeavyHit0{i}',.52,(0,.91,crash(164*f)),(.0007,1.12,tear(f,True)),(.004,.18,metal(491*f,.059)),
             (0,.63,puff(.145,230,6300,.017)),(.012,.94,drop(.43,48*f,171,.133)),
             (.027,.24,sparkle(7,.179,580)),drive=2.14,dbfs=-3)
    emit('Combat/Blocked',.336,(0,.39,metal(267,.083)),(.002,.52,chip(580)),
         (.019,.245,metal(361,.046)),(0,.26,puff(.106,860,4600,.012)),(0,.41,drop(.16,142,157,.032)),dbfs=-5)
    emit('Combat/Hurt',.42,(0,.76,drop(.34,88,318,.09)),(.015,.72,puff(.23,106,1873,.062)),
         (0,.39,puff(.105,580,7506,.017)),(.02,.31,arc(.36,287,103,.09)),(.06,.35,drop(.27,82)),drive=1.9)
    emit('Combat/Dodge',.335,(0,1,sweep(.301,1077,196,.31,.062)),(.013,.3,sweep(.26,3100,920,.5)),
         (.043,.38,drop(.21,93,59,.063)),dbfs=-6)
    emit('Combat/GuardBreak',.83,(0,.57,metal(343,.108)),(.004,.9,puff(.202,900,9650,.042)),
         (.032,.6,crash(221)),(.046,.57,sparkle(26,.443,1320)),(.083,.54,drop(.55,63,146,.14)),
         (.131,.31,metal(746,.123)),(.221,.19,metal(911,.074)),wet=.23,drive=2.05)
    emit('Combat/Finisher',1.07,(0,.97,crash(142)),(.001,.5,metal(668,.079)),(.011,.5,puff(.27,600,9300,.032)),
         (.058,.6,drop(.79,47,165,.232)),(.031,.54,sweep(.57,2300,113,.22,.078)),
         (.086,.23,sparkle(14,.331,1410)),(.129,.31,chime(76,.24)),wet=.29,drive=1.96,dbfs=-3)
    # Cut after 100 ms, then exactly 9,000 zero frames before the chase cue.
    emit('Combat/Parry',.1,(0,.45,puff(.075,2380,13100,.008)),(0,.39,metal(1441,.154,.101)),
         (.001,.72,clang(.106,1790,[(1,1,1),(1.98,.77,.91),(2.75,.32,.7),(3.32,.24,.7)],.095)),
         (0,.51,drop(.11,277,260,.036)),(.003,.28,arc(.086,1100,2643,.07,.001)),wet=.035,dbfs=-2.5,drive=1.96,gap=BEAT/2)
    emit('Combat/RailChase',.95,(0,.45,clack(530)),(.034,.25,clack(625)),(.003,.51,whistle()),
         (0,.61,sweep(.45,440,2520,.243,.045)),(.118,.38,drop(.42,98,95,.109)),wet=.23,dbfs=-4)
    emit('Combat/EnemyWindup',.39,(0,.59,chip(1330)),(.004,.38,metal(693,.054)),
         (.002,.71,arc(.299,743,987,.113,.001)),(.065,.29,chime(83,.079,.3)),dbfs=-4)
    emit('Combat/Unblockable',.492,(0,.46,arc(.17,623,370,.118,.002)),(0,.42,puff(.171,520,2300,.084)),(0,.41,arc(.174,442,218,.12,.003)),
         (.001,.33,metal(740,.041)),(.145,.53,arc(.265,660,392,.134,.003)),(.145,.37,puff(.246,410,2900,.099)),
         (.146,.49,arc(.26,466,214,.14,.002)),(.156,.23,puff(.21,900,3870,.052)),dbfs=-4,drive=1.98)
    emit('Skills/Swallow',.87,(0,.83,sweep(.32,2130,426,.492,.049)),(0,.24,metal(989,.074)),
         (.061,.39,arc(.30,1320,594,.13)),(.299,.77,sweep(.363,380,2690,.48,.041)),
         (.38,.39,arc(.276,610,1690,.17)),(.47,.28,metal(1283,.089)),(.456,.43,drop(.26,125)),dbfs=-4)
    emit('Skills/WindStair',1.04,*[(.079*i,.46,arc(.342,330*2**(i/3.5),525*2**(i/3.5),.145)) for i in range(5)],
         *[(.075*i,.62,sweep(.312,360+137*i,1580+i*280,.35,.06)) for i in range(5)],
         (0,.32,drop(.29,99)),(.375,.31,chime(88,.126,.51)),(.379,.3,sparkle(9,.21)),wet=.2)
    emit('Skills/Daybreak',.84,(0,.84,sweep(.408,334,1784,.487,.063)),(.012,.29,arc(.257,134,408,.139)),
         (.240,1.17,crash(155)),(.244,.32,metal(431,.172)),(.266,.61,drop(.56,52,139,.171)),
         (.274,.28,sparkle(14,.263,844)),drive=2,dbfs=-3)
    emit('Skills/Sunset',1.35,(0,.71,sweep(.49,712,123,.564,.071)),(0,.21,metal(276,.094)),
         (.350,1,crash(136)),(.355,.86,drop(.84,46,152,.235)),(.388,.48,metal(196,.253,.823)),
         (.452,.39,sweep(.611,870,149,.28,.12)),(.577,.36,drop(.6,61,82,.137)),(.732,.17,metal(318,.105)),dbfs=-3,wet=.22,drive=2.11)
    emit('Skills/Tianming',2.122,(0,.84,metal(860,.154)),(0,.73,sweep(.412,161,2660,.628,.072)),
         *[(.012+.058*i,.45,chime(m,.169,.54)) for i,m in enumerate([71,76,78,80,83])],
         (.370,1.12,crash(145)),(.374,1.06,drop(.967,51.91,141,.284)),(.374,.56,puff(.63,610,11320,.119)),
         (.392,.51,metal(325,.428,1.54)),(.399,.4,sparkle(33,.69,1670)),(.414,.53,sweep(.85,1791,153,.211,.136)),
         *[(.434+i*.048,.4,chime(m,.42,1.41)) for i,m in enumerate([64,71,76,80,83])],
         dbfs=-3,wet=.25,drive=2.1)


def aux():
    emit('Combat/Switch',.312,(0,.63,clack(540)),(.058,.74,clack(730)),
         (.044,.26,metal(571,.044)),(.011,.45,sweep(.22,342,1891,.38)),dbfs=-7)
    emit('Combat/Heal',.77,(0,.33,puff(.32,500,3800,.18)),(.002,.49,chime(76,.107,.48)),
         (.092,.46,chime(83,.16,.61)),(.161,.23,chime(88,.108,.5)),dbfs=-7,wet=.26)
    emit('Combat/PerfectDodge',.416,(0,.68,sweep(.34,670,3340,.26,.042)),
         (.007,.4,arc(.25,621,1320,.103,.003)),(.056,.13,chime(88,.096,.301)),dbfs=-6)
    emit('Combat/ParryReady',.151,(0,.47,clack(378)),(.012,.31,sweep(.139,1050,435,.34,.065)),dbfs=-10,wet=.05)
    emit('Movement/Jump',.395,(0,.51,drop(.189,139,171,.039)),(.002,.43,puff(.152,900,3960,.034)),
         (.011,.63,sweep(.331,262,806,.39,.086)),(.016,.18,clack(360)),dbfs=-7)
    emit('Movement/Land',.346,(0,.49,clack(310)),(0,.92,drop(.252,78,242,.079)),
         (.005,.6,puff(.227,137,1910,.051)),(.049,.44,clack(268)),(.061,.36,puff(.174,450,5910,.027)),dbfs=-6)
    for j,f in enumerate((301,267,344,285),1):
        emit(f'Movement/Footstep0{j}',.191,(0,.68,clack(f)),(.004,.6,puff(.11,480,3450,.024)),
            (.03,.41,drop(.146,f*.41,92,.044)),dbfs=-11)
    emit('UI/MenuMove',.122,(0,.69,chip(1120)),(.002,.26,arc(.113,868,1176,.042,.001)),dbfs=-11,wet=.08)
    emit('UI/MenuConfirm',.34,(0,.22,clack(830)),(.002,.63,chime(76,.071,.282)),(.069,.52,chime(83,.073,.257)),dbfs=-8)
    emit('UI/MenuBack',.261,(0,.51,chip(985)),(.009,.52,arc(.205,831,494,.086,.004)),(.077,.29,chip(486)),dbfs=-9)
    emit('UI/MenuDenied',.258,(0,.65,clack(360)),(.061,.59,clack(254)),(.01,.4,arc(.209,249,194,.088)),dbfs=-9)
    emit('UI/StationBell',1.923,(0,.3,clack(536)),*[(a,.71,chime(n,.351,1.396)) for a,n in [(0,71),(BEAT*.75,76),(BEAT*1.25,78)]],
          (.479,.19,chime(59,.375,1.263)),dbfs=-5,wet=.31)
    emit('UI/Ticket',.601,(0,.31,puff(.106,1930,13400,.039)),(.017,.63,clack(725)),(.077,.59,clack(847)),
         (.097,.65,chime(80,.088,.392)),(.161,.54,chime(83,.092,.394)),(.21,.37,chime(88,.075,.317)),dbfs=-7)
    emit('UI/Clear',1.947,(0,.46,clack(518)),
         *[(a*BEAT,.61,chime(n,.218,.72)) for a,n in [(0,71),(.5,76),(1,78),(1.5,80),(2,83)]],
         *[(BEAT*2.5+.01*i,.48,chime(m,.267,.96)) for i,m in enumerate([64,71,80,88])],
         (.94,.46,drop(.51,82,80,.16)),(.77,.26,sparkle(17,.646,2370)),dbfs=-5,wet=.29,drive=1.76)
    emit('UI/Fail',1.68,(0,.7,clack(364)),(.085,.42,clack(292)),(0,.54,chime(71,.191,.71)),
          (.188,.61,chime(68,.21,.76)),(.375,.47,chime(63,.23,.87)),(.661,.52,chime(49,.271,.966)),
          (.66,.4,chime(61,.234,.972)),(.64,.43,drop(.76,69,107,.204)),dbfs=-5,wet=.36)
def ambient():
    d=BAR*12
    t=clock(d+.81)
    def air(lo,hi):
        x=noise(t,lo,hi,3)
        n=frames(d)
        w=np.linspace(0,1,len(x)-n)
        x[:len(w)]=x[:len(w)]*w+x[n:]*(1-w)
        return x[:n]
    u=clock(d)/d
    def mod(k,p=0):return sin(TAU*k*u+p)
    gust=(.81+.23*mod(2)+.12*mod(5,1.3)+.065*mod(13))
    mid=air(65,314)*gust*.47+air(336,930)*gust**2*.21+air(1400,4500)*gust**3*.087
    side=(.7+.21*mod(3)+.15*mod(7,.51))*air(176,1722)*.16
    for r in [1,1.015]:
        mid+=.049*sin(TAU*(4291*u+11*mod(4,.13*r)+6*mod(2,4*r)))*gust**3
    x=np.column_stack([mid+side+air(318,7150)*.046,mid-side+air(351,6600)*.044])
    save('Ambience/Wind',x*10**((-26-lufs(x))/20))
    base=.43*air(49,127)+.144*air(144,776)+.05*air(1010,4784)
    for h in range(1,7): base+=.148/h*sin(TAU*(h*1441*u+.127*h*mod(6)))
    rumble=base*(.765+.062*mod(48)+.064*mod(96)+.103*mod(4))
    y=np.zeros((frames(d+1.21),2))
    for j in range(48):
        for a,g,p in [(0,.89,-.37),(.121,.62,.36),(.18,.17,-.47)]:
            at=j*BEAT+a
            overlay(y,clack(283+R.uniform(-50,46)),at,g*(1 if j%4==0 else .7),p)
            overlay(y,drop(.21,71,65,.051),at+.006,.42*g,p)
        if j in (5,22,30,39):
            overlay(y,sweep(.87,1497,691,.414,.14),at,.37,R.choice([-.64,.64]))
    y=fold(y,frames(d))+rumble[:,None]
    save('Ambience/Rails',y*10**((-25-lufs(y))/20))
if __name__=='__main__':
    actions()
    aux()
    ambient()

