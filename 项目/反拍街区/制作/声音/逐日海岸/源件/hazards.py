"""Two independent wheel directions, flag and the three solar signals."""
from stunt import *
# Duration bound to the earliest point the same warning channel may be reused.
moves={
'SkipWheel':('去轮',46,24,[(0,763),(.098,911),(.224,1192),(.401,1532)]),
'SkipReturn':('回轮',12,24,[(0,1514),(.066,857)]),
'FlagPress':('落旗',48,10,[(0,896),(.224,895),(.481,597)]),
'HelioRoll':('逐日',50,44,[(0,452),(.171,678),(.317,452),(.433,678),(.527,452)]),
'HelioEclipse':('合蚀',68,10,[(0,1328),(.168,972),(.419,1239),(.592,996),(.79,1089)]),
'HelioFlare':('日珥',46,10,[(0,582),(.117,716),(.212,887),(.311,1122),(.397,1434)])}
def rolling(d,flip,fast,h=522):
    t=ts(d);v=t/d
    rate=9+17*(1-v if flip else v)
    y=rasp(d,381,1471,d*.89)*(.62+.331*np.cos(phase(rate*1.41)))
    y+=.37*rasp(d,5960,9146,d*.82)*(.55+.45*np.cos(phase(rate)))
    y+=.24*np.sin(phase(h+rate*11))+.23*noise(t,129,372)
    return np.tanh(y*1.23)*env(t,.003 if fast else .047,d*.46)
def warning(k,partial=1,store=True):
    name,w,_,pitches=moves[k]
    d=(w-(2 if w==12 else 4))/60
    q=Cue('Warn'+k,d)
    for j,(at,f) in enumerate(pitches):
        t=ts(.093 if w==12 else .142 if k!='HelioEclipse' else .197)
        p=phase(f*(1+.083*np.exp(-t/.008)))
        r=2.17 if f>918 else 2.73 if f>690 else 3.69 if f>502 else 4.78
        bell0=.51*np.sin(p)+.21*np.sin(1.514*p)+.649*partial*np.sin(r*p)
        q.a(at,bell0*env(t,.0017,len(t)/R*.52)*np.exp(-t/(len(t)/R*.87)),.771 if not j else .64,.14*(-1)**j)
        q.a(at,rasp(.061,3494,8417,.009),.181)
    if k.startswith('Skip'):
        rev=k=='SkipReturn'
        q.a(.006,rolling(d*.88,rev,False,616),.189,np.linspace(.5,-.48,n(d*.88))*(1 if rev else -1))
        q.a(.018,steel(d*.81,1190 if rev else 836,.059),.139,-.31)
    elif k=='FlagPress':
        for j,at in enumerate((.007,.197,.434)):
            q.a(at,airy(.173,736,4311,24),.246,.23*(-1)**j)
            q.a(at+.023,bolt(.106,256),.29,-.33)
        q.a(.141,drag(.459,438,2229),.165,-.21)
    elif k=='HelioRoll':
        q.a(.002,rolling(.688,False,False,356),.159)
        for j,(at,h) in enumerate(pitches):
            q.a(at+.004,skin(.164,124-j*11),.36,(-1)**j*.29)
    elif k=='HelioEclipse':
        for s in (-1,1):
            q.a(.011,drag(.95,643,2651),.193,np.linspace(.81,.013,n(.95))*s)
            q.a(.019,swoop(.907,647+284*s,647,.21,.114,1.43),.148,.47*s)
            q.a(.428,steel(.379,543+149*s,.081),.101,-.31*s)
    else:
        q.a(.004,airy(.584,228,3462,13),.151)
        q.a(.124,swoop(.467,172,731,.095,.083),.243,.23)
        q.a(.045,rasp(.312,4732,11119,.087),.124,-.216)
    q.x*=env(ts(d),.00013,.017 if w==12 else .054)[:,None]
    return done(q,'独立预告',name+' · 预告',.413,1.68,.048,0,83,store)
def fire(k):
    d=dict(SkipWheel=.341,SkipReturn=.354,FlagPress=.137,HelioRoll=.469,HelioEclipse=.137,HelioFlare=.139)[k]
    q=Cue('Fire'+k,d)
    if k.startswith('Skip'):
        rev=k=='SkipReturn';s=-1 if rev else 1
        q.a(0,steel(.131,662 if rev else 884,.036),.54,-s*.32)
        q.a(.003,rolling(d-.006,rev,True),.592,np.linspace(-.5,.53,n(d-.006))*s)
        q.a(.002,swoop(.209,1480 if rev else 374,413 if rev else 1216,.004,.066),.318,.27*s)
    if k=='FlagPress':
        q.a(.001,rasp(.125,360,2264,.032),.751)
        q.a(.003,rind(.131,83),.837);q.a(.008,drag(.113,4701,390,True),.571,-.27)
        q.a(.014,bolt(.083,521),.41,.19)
    if k=='HelioRoll':
        q.a(0,skin(.222,61),.941)
        q.a(.009,rolling(.419,False,True,294),.514,np.linspace(-.472,.41,n(.419)))
        for j in range(4):q.a(.012+.081*j,steel(.146,378-34*j,.029),.339,(-1)**j*.22)
    if k=='HelioEclipse':
        for s in (-1,1):
            q.a(.001,drag(.114,4122,291,True),.621,np.linspace(.71,.03,n(.114))*s)
            q.a(.003,swoop(.11,773+383*s,204,.002,.042),.41,.328*s)
        q.a(.021,shell(.099,442,.024),.551)
    if k=='HelioFlare':
        q.a(.001,swoop(.126,413,63,.002,.058,.52),.731)
        q.a(.003,rasp(.122,1241,10271,.031),.739)
        q.a(.007,grit(.116,23),.24,.322);q.a(.004,skin(.134,94),.701)
    q.x*=env(ts(d),.0001,.038)[:,None]
    done(q,'真实出手',moves[k][0]+' · 出手',.461,1.96,.048,.421,41)
def boss():
    q=Cue('HelioIntro',1.162)
    q.a(0,skin(.45,57),.848)
    for i,at in enumerate((.043,.192,.361,.491,.562)):
        q.a(at,steel(.249,431-i*37,.078),.239,.42*(-1)**i)
    for j,h in enumerate([53,60,65,66]):
        q.a(.069+j*.139,voice('Eclipse',h,.392),.37,.24*(-1)**j)
    q.a(.627,rolling(.513,True,False,214),.211)
    done(q,'日轮','发令官登场',.489,1.82,.156,.45,36)
    q=Cue('HelioPhase',.823)
    q.a(0,shell(.33,231,.054),.56);q.a(.003,rind(.288,59),1.12)
    for s in (-1,1):
        q.a(.012,drag(.461,586,4945),.489,np.linspace(.04,.79,n(.461))*s)
        for j in range(3):q.a(.113+j*.123,steel(.222,373+116*j+54*s,.057),.29,.51*s)
    q.a(.534,swoop(.236,233,72,.003,.094),.43)
    done(q,'日轮','巨环分裂',.478,1.91,.122,.53,39)
    q=Cue('HelioGap',.261);q.a(0,bolt(.111,491),.581,-.28);q.a(.061,bolt(.13,648),.417,.31)
    q.a(.012,wheel(.207,.81,.047),.399);q.a(.033,airy(.198,429,1841),.189)
    done(q,'日轮','合蚀追拍间隔',.309,1.54,.052,.39,115)
    q=Cue('HelioBreak',.543);q.a(.002,smack(.156,89,.044,.771),.893)
    q.a(.03,rind(.394,57,1.41),1.173);q.a(.044,grit(.365,34),.447)
    for j,at in enumerate((.057,.174,.26,.321,.371)):q.a(at,steel(.159,483-59*j,.047),.466,.41*(-1)**j)
    done(q,'日轮','真破势',.565,2.37,.101,.512,32)
    q=Cue('HelioDown',1.161);q.a(.001,skin(.355,59),.821)
    for s in (-1,1):
        q.a(.01,rolling(.57,True,False,183+75*s),.248,np.linspace(0,.68,n(.57))*s)
        q.a(.143,airy(.861,352,6174),.137,np.linspace(.04,.81,n(.861))*s)
    for j,p in enumerate((65,60,53,48)):q.a(.041+j*.127,voice('Eclipse',p,.243),.261,.38*(-1)**j)
    bell(q,[(.524,72),(.61,76),(.741,77)],'Chime',.322,.162)
    done(q,'日轮','日冕散开',.49,1.84,.132,.39,38)
    for k,h,nm in [('HelioHit',72,'主角被日轮打中'),('SkipHit',136,'飞轮实打'),('FlagHit',89,'落旗实打')]:
        q=Cue(k,.242)
        q.a(0,smack(.158,h,.034,.827),.883);q.a(.003,rind(.231,h*.84),1.002)
        if k=='FlagHit':q.a(.014,drag(.169,3279,263,True),.52,.233);q.a(.024,grit(.134,17),.219,-.21)
        else:q.a(.013,steel(.175,h*5,.044),.396,.311);q.a(.042,transient(.19,h,.054),.491)
        done(q,'实打受伤',nm,.544,2.21,.071,.526,36)
if __name__=='__main__':
    for k in moves:warning(k,1.45 if k=='HelioRoll' else 1.91 if k=='FlagPress' else 1);fire(k)
    boss();label('hazards');print(len(made))
