"""Room cues, launcher, warnings and enemy signal design. Reuses only the game's authored instruments."""
from matrix import *
def data(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
def tab(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read(path):return json.loads(path.read_text('utf-8-sig'))
def book(key):return read(cfg/('tb'+key+'.json'))
def catalog(key):return {r['id']:r for r in book(key)}
def finish(q,group,title,peak=.48,focus=.46,wet=.058,lo=47,drive=1.88,writing=True):
    x=q.print(peak,drive,wet,focus,lo,True)
    if writing:
        assert q.key not in made,q.key
        made[q.key]=[group,title]
        save(W/(q.key+'.wav'),x)
    return x
def close(name):
    data(F/(name+'.json'),made);print(name,len(made));made.clear()
def arc(d,f=98):
    t=ts(d);u=t/d
    v=np.sin(phase(f*(1.2+.35*np.sin(36*t)+.07*np.sin(267*t))))
    w=np.tanh(v*4)*(.45+.55*np.sin(47*t))+.18*noise(t,1421,9570)
    return (w*.39+grit(d,round(147*d))*.75+rasp(d,5854,11400,d*.52)*.35)*env(t,.0017,.026)
def foam(d,h=800):
    t=ts(d)
    x=noise(t,h*.27,h*3)*(.5+.43*np.cos(t*33)**2)+.32*noise(t,4471,9201)
    for i in range(int(d*55)):
        j=n(rand(0,d-.031));x[j:j+n(.025)]+=note(.025,rand(236,1482),.008,.62)*rand(.18,.523)
    return x*env(t,.008,min(.14,d*.38))
def gliss(q,at,seq,step=.034,g=.36,kind='Harp',dur=.203,side=.52):
    for i,m in enumerate(seq):
        q.a(at+step*i,live(kind,m,dur),g*(1-.22*i/len(seq)),side*(2*i/max(1,len(seq)-1)-1))
def pan(d,p=.65):return np.linspace(-p,p,n(d))
def artist(ly):
    k='Lyra' if ly else 'Volt';stageName='TideHall' if ly else 'StormDeck';name='鲸弦' if ly else '霆翼'
    q=Cue(stageName,1.23 if ly else 1.14)
    if ly:
        q.a(.001,foam(1.193),.6,pan(1.193))
        q.a(.032,hum(1.051,159),.39)
        gliss(q,.135,[62,69,74,77,81,84,86],.069,.331,dur=.51)
        for i in range(3):q.a(.177+.239*i,shell(.21,450+i*93,.047),.134,-.52)
    else:
        q.a(0,airy(1.1,222,3881,27),.46,pan(1.1,-.76));q.a(.033,arc(.611,137),.57)
        q.a(.37,swoop(.63,170,56,.007,.36),.65);q.a(.461,rasp(.623,102,584,.275),.79)
        for i in range(3):q.a(.13+i*.107,bolt(.162,381+142*i),.35,.44*(-1)**i)
    finish(q,'首领','潮鸣水剧场' if ly else '引雷云台',.44,.56,.158)
    q=Cue(k+'Intro',.73)
    if ly:
        gliss(q,0,[57,62,65,69,74,77],.045,.75,dur=.429)
        q.a(.02,hum(.68,195),.66);q.a(.227,foam(.417),.48)
    else:
        for i,h in enumerate([177,214,132,83]):q.a([0,.066,.197,.282][i],skin(.275,h),.72,(-1)**i*.43)
        q.a(.069,arc(.594),.58);q.a(.278,circuit(.347,136),.65)
    finish(q,'首领',name+'登场',.47,.65,.128)
    q=Cue(k+'Phase',.739)
    if ly:
        gliss(q,0,[81,77,74,72,69,65,62],.031,.63,dur=.35)
        gliss(q,.214,[62,65,69,74,77,81,86],.044,.54,dur=.246,side=-.64)
        q.a(.194,hum(.5,228,-1),.61)
    else:
        for i in range(7):q.a(i*.067,skin(.16,88+i*14),.75,.49*(-1)**i)
        for side in (-.63,.63):q.a(.397,arc(.308,185+37*side),.48,side)
    q.a(.002,wheel(.2,1.71,.77),.3);finish(q,'首领',name+'半血',.47,.57,.092)
    q=Cue(k+'Gap',.293)
    if ly:
        q.a(.002,hum(.283,344,-1),.74);gliss(q,.011,[57,64,69],.043,.43,dur=.126)
    else:
        for i in range(2):q.a(.096*i,skin(.163,155-i*46),.47,.28*(-1)**i)
        q.a(.008,arc(.264,173),.51)
    finish(q,'首领',name+'追拍间隙',.353,.36,.083)
    q=Cue(k+'Break',.57)
    q.a(0,smack(.132,79,.031,.89),1.06);q.a(.003,rind(.311,65,1.351),.84)
    if ly:
        for i,f in enumerate([1552,1368,1470,1177,651]):
            q.a(.012+i*.031,swoop(.181,f,f*.196,.001,.053,.41),.376,.55*(-1)**i)
        q.a(.093,foam(.469),.416)
    else:
        for i in range(5):q.a(.019+i*.049,steel(.223,845-i*157,.071),.421,.66*(-1)**i)
        q.a(.085,arc(.412,112),.49);q.a(.303,skin(.247,92),.63)
    finish(q,'首领',name+'破势',.576,.36,.067,38,2.37)
    q=Cue(k+'Down',1.135)
    if ly:
        gliss(q,0,[81,77,74,72,69,65,62,57,50],.061,.63,dur=.439)
        q.a(.093,hum(.873,170),.57);q.a(.175,foam(.93),.547,pan(.93,-.73))
    else:
        for i in range(6):q.a(.071*i,skin(.364,174-i*20),.767,.43*(-1)**i)
        q.a(.013,arc(.593,148),.699);q.a(.39,drag(.626,2851,187),.685)
        q.a(.458,rasp(.617,76,529,.247),.63)
    q.a(.004,smack(.161,69),.96);q.a(.013,rind(.541,52,1.42),.73)
    finish(q,'首领',name+'落败',.496,.53,.128,37)
# role, windup, active, hand-placed pulses and signature contour
haz={
'InkJet':('喷漆横喷','Ink',38,18,[(0,687),(.076,931),(.295,766)]),
'AxleSlide':('滚轴飞铲','Axle',34,26,[(0,494),(.108,764),(.223,1055),(.327,1371)]),
'BafflePulse':('贝斯箱震','Baffle',45,12,[(0,415),(.211,418),(.423,559)]),
'KiteDrop':('风筝坠剪','Kite',46,10,[(0,1510),(.115,1247),(.317,783),(.478,466)]),
'LyraString':('拨潮','Lyra',48,56,[(0,587),(.089,880),(.167,1175),(.349,880),(.501,1175)]),
'LyraWell':('涡心','Lyra',62,12,[(0,1397),(.243,698),(.419,1047),(.582,784),(.716,880)]),
'LyraBreach':('鲸跃','Lyra',52,12,[(0,440),(.156,523),(.263,659),(.365,880),(.511,1319)]),
'VoltDive':('掠空','Volt',42,22,[(0,740),(.064,741),(.202,1109),(.283,1109),(.439,1480)]),
'VoltRod':('接地','Volt',56,12,[(0,1480),(.184,740),(.361,1480),(.523,494),(.674,370)]),
'VoltWings':('翼幕','Volt',64,12,[(0,622),(.089,1175),(.312,699),(.444,1047),(.641,830),(.783,831)])}
def warning(k,partial=1,write=True):
    title,role,w,a,seq=haz[k]
    d=(w-4)/60;q=Cue('Warn'+k,d)
    for j,(at,f) in enumerate(seq):
        dur=min(.157,d-at-.006);t=ts(dur)
        p=phase(f*(1+.071*np.exp(-t/.006)))
        v=2.048 if f>940 else 2.786 if f>637 else 4.566
        x=.608*np.sin(p)+.235*np.sin(1.499*p)+.773*partial*np.sin(v*p)
        q.a(at,x*dec(t,.083,.0013,.036),.78 if not j else .646,(-1)**j*.125)
        if role=='Lyra':q.a(at,harp(dur,f*.5),.318,.23*(-1)**j)
        elif role=='Volt':q.a(at,skin(.138,135+j*21),.39,.36*(-1)**j)
        else:q.a(at,rasp(.081,4319,9046,.009),.241)
    if role=='Ink':
        for i in range(3):q.a(.119*i,bolt(.094,879-i*157),.361,.38*(-1)**i)
        q.a(.14,rasp(.319,5839,10847,.176),.31)
    elif role=='Axle':
        for i in range(8):q.a(.012+.075*i-.0031*i*i,bolt(.056,256+i*53),.284,-.3+i*.087)
        q.a(.015,drag(.402,334,2327),.237)
    elif role=='Baffle':
        for i in range(3):q.a(.207*i,circuit(.192,104+14*i),.417)
        q.a(.081,shell(.434,338,.206),.115)
    elif role=='Kite':
        q.a(.053,airy(.56,5343,687,41),.459,pan(.56));q.a(.156,ribs(.391,True),.241)
    elif k=='LyraString':
        q.a(.026,foam(.605),.218,pan(.605));q.a(.057,steel(.542,775,.181),.302)
    elif k=='LyraWell':
        for s in (-.77,.77):q.a(.024,foam(.879),.19,np.linspace(s,0,n(.879)))
        q.a(.074,hum(.818,324),.363)
    elif k=='LyraBreach':
        q.a(.013,swoop(.698,112,892,.019,.076,1.48),.247);q.a(.078,hum(.618,187),.342)
    elif k=='VoltDive':q.a(.019,arc(.545,127),.296,pan(.545))
    elif k=='VoltRod':
        for i in range(3):q.a(.173*i,arc(.163,207-i*47),.33)
        q.a(.061,swoop(.649,1358,161,.01,.121),.231)
    else:
        for s in (-.722,.722):q.a(.021,arc(.878,148+s*36),.21,np.linspace(s,0,n(.878)))
        q.a(.196,circuit(.687,187),.244)
    q.x*=env(ts(d),.0002,.051)[:,None]
    return finish(q,'预告',title+'预告',.42,0,.033,91,1.63,write)
def fire(k):
    title,role,w,a,seq=haz[k]
    d=min((a-1.24)/60,{'LyraString':.649,'AxleSlide':.389}.get(k,.351))
    q=Cue('Fire'+k,d)
    if role=='Ink':
        q.a(0,bolt(.071,544),.454);q.a(.002,foam(d-.006,1551),.833,pan(d-.006))
        q.a(.015,rasp(d-.021,5849,12873,.198),.511)
    if role=='Axle':
        q.a(.001,drag(d-.008,2147,276),.784,pan(d-.008))
        for j in range(5):q.a(.069*j,smack(.079,255-j*29,.012,.81),.43,.12*j-.26)
    if role=='Baffle':
        q.a(0,circuit(d,128),.86);q.a(.002,swoop(d-.006,361,61,.002,.037,.41),.811);q.a(.006,grit(d-.01,14),.305)
    if role=='Kite':
        q.a(0,airy(d,6318,411,32),.954);q.a(.002,ribs(d-.006,True),.731)
        q.a(.029,rasp(.081,532,1846,.018),.47)
    if k=='LyraString':
        q.a(0,harp(.614,523),.694);q.a(0,drag(.524,867,4108),.585,pan(.524));q.a(.024,foam(.602),.623)
        q.a(.02,steel(.382,688,.156),.27)
    if k=='LyraWell':
        q.a(0,foam(d,689),.89);q.a(.002,hum(d,291),.668)
        for s in [-1,1]:q.a(.007,drag(d-.011,3692,364),.394,pan(d-.011,.53*s))
    if k=='LyraBreach':
        q.a(0,swoop(d,103,931,.003,.051),.697);q.a(.003,foam(d-.006,1694),.712)
        gliss(q,.001,[57,64,69,76],.018,.33,dur=.104)
    if k=='VoltDive':
        q.a(.002,arc(.312,192),.638,pan(.312,-.723));q.a(.001,airy(.324,5672,221,32),.814,pan(.324))
        q.a(.006,circuit(.211,167),.504)
    if k=='VoltRod':
        q.a(.001,arc(d-.008,122),.8);q.a(0,skin(d,104),.713);q.a(0,rasp(.105,4309,11743,.032),.316)
    if k=='VoltWings':
        for s in [-1,1]:
            q.a(.002,arc(d-.006,147+41*s),.63,np.linspace(.88*s,0,n(d-.006)))
            q.a(.013,steel(.146,474+s*82),.516,.34*s)
    finish(q,'出手',title+'出手',.483,.38,.068)
def damage(role):
    label0={'Ink':'喷漆手','Axle':'滚轴客','Kite':'风筝客','Baffle':'贝斯盾','Lyra':'鲸弦','Volt':'霆翼'}[role]
    q=Cue(role+'Hit',.24)
    q.a(0,smack(.132,109,.026,.74),.879);q.a(.004,rind(.226,75,1.295),.791)
    if role=='Ink':q.a(.006,foam(.204,1941),.57)
    elif role=='Axle':q.a(.001,drag(.169,3164,264),.47);q.a(.045,bolt(.087,479),.38)
    elif role=='Baffle':q.a(.009,circuit(.213,132),.66)
    elif role=='Kite':q.a(.001,airy(.166,5341,627),.41);q.a(.011,ribs(.144,True),.43)
    elif role=='Lyra':q.a(.002,harp(.213,587),.41);q.a(.013,foam(.205,1117),.383)
    else:q.a(.011,arc(.184,185),.486);q.a(.001,skin(.183,131),.476)
    finish(q,'受创',label0+'打实',.547,.48,.066,38,2.25)
if __name__=='__main__':
    for flag in (True,False):artist(flag)
    tune={'LyraBreach':1.65,'VoltRod':1.65,'InkJet':1.65,'AxleSlide':1.65,'BafflePulse':2.,'KiteDrop':2.}
    for k in haz:warning(k,tune.get(k,1));fire(k)
    for role in ('Ink','Axle','Baffle','Kite','Lyra','Volt'):damage(role)
    close('stage')
