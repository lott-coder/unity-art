"""Two hammers, a folding reflector. All timings in seconds; callbacks own actual releases."""
from stage5 import *
import action
def read5(k):
    p=W5/(k+'.wav')
    return sf.read(p,always_2d=True)[0] if p.exists() else action.load(k)
def finish(q,peak=.46,drive=1.83,wet=.081,slot=.31,lo=42,write=True):
    y=q.print(peak,drive,wet,slot,lo,True)
    if write:save(W5/(q.key+'.wav'),y)
    return y
def spray(d,tilt=1):
    t=ts(d);u=t/d
    a=noise(t,70,330);b=noise(t,370,1440);c=noise(t,4900,9300)
    w=u if tilt>0 else 1-u
    return unit((a*(1-w)+b*.52+c*(.13+.35*w))*(.88+.09*np.cos(42*t)+.03*noise(t,0,74))*env(t,.03,.064))
def flash(d,high,dir):
    t=ts(d)
    w=glide(t,high*.52 if dir>0 else high,high if dir>0 else high*.41,d,1.13)
    p=phase(w)
    return unit((np.sin(p)+.39*np.sin(p*2.009)+.38*noise(t,3890,10310))*dec(t,d*.31,.0019,.026))
# Each warning is allowed to vanish before its release, leaving about 3-6 ticks of lead-out.
ev={
'SurgeRoll':(54,56,[(0,508),(.112,701),(.311,508),(.444,701)]),
'SurgeFlood':(62,12,[(0,689),(.258,531),(.478,415)]),
'PrismPair':(55,9,[(0,1089),(.054,1332),(.286,1089),(.34,1332)]),
'PrismRow':(52,9,[(0,824),(.173,824),(.343,824)]),
'PrismColumn':(50,9,[(0,789),(.116,1032),(.24,1372),(.379,1730)])}
def alert(k,mix=1,write=True):
    frames,_,seq=ev[k]
    d=(frames-4)/60
    q=Cue('Warn'+k,d)
    if k=='SurgeRoll':mix*=1.68
    for j,(at,f) in enumerate(seq):
        l=.128 if k!='SurgeFlood' else .203
        if k=='PrismPair':l=.079
        t=ts(l)
        p=phase(f*(1+.069*np.exp(-t/.009)))
        ratio=4.36 if f<510 else 3.64 if f<775 else 2.91 if f<1030 else 2.012
        y=.45*np.sin(p)+.226*np.sin(1.54*p)+.66*np.sin(ratio*p)*mix
        q.a(at,y*env(t,.002,l*.63)*np.exp(-t/(l*.82)),.734 if not j else .681,.16*(-1)**j)
        q.a(at,rasp(.044,1460,4820,.009),.182)
    if k=='SurgeRoll':
        for j,at in enumerate([.005,.12,.32,.45]):
            q.a(at,skin(.185,132 if j%2==0 else 155),.401,(-1)**j*.29)
        q.a(.13,spray(.614),.355)
        q.a(.454,swoop(.286,291,508,.038,.08),.192)
    elif k=='SurgeFlood':
        for side in [-1,1]:
            q.a(.042,spray(.747,-1),.39,np.linspace(.81,.06,n(.747))*side)
        q.a(.094,swoop(.694,386,147,.068,.159),.239)
        q.a(.599,skin(.246,142),.359)
    elif k=='PrismPair':
        for j,at in enumerate((.002,.264)):
            q.a(at,ribs(.215,False),.374,.37*(-1)**j)
            q.a(at+.135,flash(.18,1012,1),.23,.39*(-1)**(j+1))
        q.a(.482,note(.236,1332,.073,.018),.242)
    elif k=='PrismRow':
        q.a(.01,ribs(.191),.329,-.27)
        q.a(.083,swoop(.555,620,620,.076,.14,1,.05),.264,np.linspace(-.7,.71,n(.555)))
        q.a(.383,ribs(.217,True),.303,.35)
    else:
        q.a(.008,ribs(.177,True),.314,.26)
        q.a(.112,swoop(.472,460,1664,.048,.126,1.21),.226)
        q.a(.37,flash(.284,1815,1),.24,-.37)
    q.x*=env(ts(d),.00012,.065)[:,None]
    return finish(q,.358 if k=='SurgeFlood' else .419,1.53,.044,0,87,write)
def release(k):
    d={'SurgeRoll':.398,'SurgeFlood':.174,'PrismPair':.123,'PrismRow':.125,'PrismColumn':.122}[k]
    q=Cue('Fire'+k,d)
    if k=='SurgeRoll':
        q.a(0,skin(.295,67,1.21),1.02)
        q.a(.013,skin(.194,106,1.42),.55,.24)
        q.a(.021,rasp(.141,179,744,.038),.28)
        for side in (-1,1):q.a(.046,spray(.34,1),.715,np.linspace(.02,.79,n(.34))*side)
    elif k=='SurgeFlood':
        for side in (-1,1):q.a(0,spray(.169),.81,np.linspace(.86,.14,n(.169))*side)
        q.a(0,swoop(.15,112,768,.005,.069),.54)
        q.a(.003,rasp(.11,191,587,.024),.61)
    elif k=='PrismPair':
        # Single hinge contact, two simultaneous spectral reflections.
        q.a(0,ribs(.11,True),.74)
        for f,side in [(1398,-.5),(1097,.5)]:q.a(.001,flash(.111,f,-1),.635,side)
        q.a(0,smack(.081,175,.012,.52),.42)
    elif k=='PrismRow':
        q.a(0,flash(.11,984,1),.59,-.19)
        q.a(.001,drag(.114,571,5380),.934,np.linspace(-.8,.81,n(.114)))
        q.a(.001,rasp(.054,212,764,.011),.321)
    else:
        q.a(0,flash(.113,2310,-1),.63)
        q.a(.004,swoop(.108,1549,191,.002,.038),.41)
        q.a(0,ribs(.113,True),.713)
    q.x*=env(ts(d),.00009,.026)[:,None]
    finish(q,.473,1.99,.051,.23,39)
def places():
    q=Cue('Sluice',.996)
    q.a(0,shell(.333,125,.057),.32,-.19)
    q.a(.053,rind(.39,59,1.13),.59)
    for side in [-1,1]:q.a(.042,spray(.872),.535,np.linspace(.036,.68,n(.872))*side)
    for i in range(4):q.a(.243+i*.099,shell(.134,233-i*16,.024),.143,.26*(-1)**i)
    finish(q,.37,1.64,.105,.55,38)
    q=Cue('Spire',.971)
    q.a(.013,airy(.811,288,3660),.192)
    for j,m in enumerate((61,68,73,76,80)):
        q.a(j*.097,patch5('Refract',m,.419),.407,.44*(-1)**j)
    q.a(.238,ribs(.266),.319,.35);q.a(.61,ribs(.193,True),.207,-.42)
    finish(q,.366,1.56,.153,.47)
def actors():
    for nm in scores:
        surge=nm=='Surge'
        q=Cue(nm+'Intro',.952)
        seq=[(0,38),(.107,45),(.304,38),(.404,50),(.556,38)] if surge else [(0,73),(.067,76),(.116,80),(.256,71),(.379,68),(.519,61)]
        for j,(at,m) in enumerate(seq):
            q.a(at,patch5('Skin' if surge else 'Plectrum',m,.297),.68,(-1)**j*.24)
        q.a(.023,wheel(.215,1.17,-.42),.368,-.15)
        if surge:q.a(.365,patch5('Gate',50,.413),.356)
        else:q.a(.386,ribs(.195,True),.64,.36)
        finish(q,.413,1.72,.129,.36)
        q=Cue(nm+'Hit',.196)
        q.a(0,body(.147,96 if surge else 131,1.18))
        q.a(.002,rind(.166,74 if surge else 102),.72)
        if surge:
            q.a(.014,skin(.138,108),.516,.18)
            q.a(.024,spray(.144),.421,-.22)
        else:
            q.a(.013,ribs(.111,True),.562,-.29)
            q.a(.008,flash(.162,1466,-1),.373,.19)
        finish(q,.553,2.58,.087,.392)
        q=Cue(nm+'Gap',.267)
        if surge:
            q.a(0,skin(.167,132),.44)
            q.a(.031,spray(.212,-1),.373,-.23)
            q.a(.055,swoop(.161,218,497,.019,.068),.33)
        else:
            q.a(.002,ribs(.164,True),.445)
            q.a(.082,flash(.141,1347,1),.241,-.32)
            q.a(.036,airy(.195,385,1492),.136)
        q.x*=env(ts(.267),.00016,.048)[:,None];finish(q,.302,1.49,.061,.33,109)
        q=Cue(nm+'Phase',.691)
        q.a(0,wheel(.218,-1.22,.58),.413,.29)
        for j,at in enumerate([.007,.154,.231,.331,.465]):
            m=([38,45,50,53,57] if surge else [61,68,73,76,80])[j]
            q.a(at,patch5('Skin' if surge else 'Refract',m,.194),.52,(-1)**j*.33)
        if surge:q.a(.227,patch5('Gate',50,.383),.37)
        else:q.a(.129,ribs(.359),.42)
        finish(q,.409,1.66,.124,.549)
        q=Cue(nm+'Break',.479)
        q.a(0,smack(.138,128,.024,.984),.91)
        q.a(.052,body(.151,79),.841)
        q.a(.055,rind(.302,63,1.29),.981)
        q.a(.071,grit(.288,24),.31,.29)
        if surge:
            for at,m,p in [(.102,143,-.46),(.166,111,.44)]:
                q.a(at,skin(.259,m),.49,p);q.a(at,pole(.099,m/156),.37,p)
        else:
            q.a(.08,ribs(.235,True),.72,-.27)
            for j,m in enumerate((88,81,75)):q.a(.107+j*.041,patch5('Refract',m,.16),.243,.42*(-1)**j)
        finish(q,.528,2.43,.103,.53,39)
        q=Cue(nm+'Down',.794)
        q.a(.012,rind(.47,59,1.32),.712)
        if surge:
            for j,m in enumerate((131,98,78)):
                q.a(.01+j*.154,skin(.271,m),.56,.33*(-1)**j)
            q.a(.169,spray(.524,-1),.49)
            q.a(.176,swoop(.369,216,54,.021,.183),.33)
        else:
            for j,m in enumerate((80,76,71,68,61)):
                q.a(.006+j*.078,patch5('Plectrum',m,.249),.51,.43*(-1)**j)
            q.a(.259,ribs(.275,True),.52,-.37)
            q.a(.42,grit(.213,15),.219)
        finish(q,.458,1.72,.151,.38,37)
if __name__=='__main__':
    for k in ev:alert(k);release(k)
    places();actors()

