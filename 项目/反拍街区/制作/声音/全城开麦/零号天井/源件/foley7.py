"""Zero Court. Receiver, aerial fracture, crown contacts and two independent alarm pairs."""
from zero7 import *
from stage5 import ribs
def sample(k):
    p=W7/(k+'.wav')
    if p.exists():return sf.read(p,always_2d=True)[0]
    if (HERE/'母版'/(k+'.wav')).exists():return sf.read(HERE/'母版'/(k+'.wav'))[0]
    return action.load(k)
def finish(q,p=.46,drive=1.71,room=.078,slot=.352,low=45,write=True):
    y=q.print(p,drive,room,slot,low,True)
    if write:save(W7/(q.key+'.wav'),y)
    return y
def arm(d,h=347,flip=1):
    t=ts(d)
    x=note(d,h,.029,.093,.37)+.29*rasp(d,1019,6144,.011,.00019)
    x+=.25*shell(d,h*1.431,.026)+.23*rasp(d,4990,10870,.017)
    x+=.48*drag(d,608 if flip>0 else 3549,3157 if flip>0 else 237,True)
    return np.tanh(x)*env(t,.0001,.02)
def choirs(q,at,d,pitches,level,motion=0):
    for j,m in enumerate(pitches):
        q.a(at+.006*j,patch7('Vault',m,d),level,.47*(-1)**j+motion)
def court():
    q=Cue('ZeroCourt',1.185)
    q.a(.001,skin(.266,63),.57)
    q.a(.041,tuner(.194),.194,-.26)
    for side in [-1,1]:
        q.a(.032,airy(.702,210,3170,0,1.63),.094,np.linspace(.04,.81,n(.702))*side)
    for j,(at,m) in enumerate(((.03,53),(.163,60),(.303,65),(.461,72))):
        q.a(at,patch7('Mast',m,.351),.31,.41*(-1)**j)
    q.a(.514,arm(.239,376),.279,.25)
    q.a(.613,arm(.217,254),.246,-.33)
    choirs(q,.427,.666,[53,60,65],.089)
    q.a(.717,swoop(.334,172,59,.035,.149),.326)
    finish(q,.434,1.64,.172,.486,40)
def morph():
    # 78 frames. Fracture 0-15; receiver collapses 16-28; air pocket 30-44;
    # crown ratchets outward 46-66; electronic inhalation 68-77, no victory tonic.
    q=Cue('ZeroMorph',78/60)
    q.a(0,rind(.261,71),.78)
    q.a(.004,shell(.221,334,.044),.31,-.12)
    q.a(.014,grit(.254,41),.481,.29)
    q.a(.033,wheel(.308,1.18,-.019),.585,-.21)
    for j,at in enumerate((.057,.121,.166,.233)):
        q.a(at,arm(.156,543-j*86,-1),.27,.51*(-1)**j)
    q.a(.18,swoop(.274,411,78,.033,.116,.88),.598)
    for side in [-1,1]:q.a(.183,drag(.27,1794,120),.32,np.linspace(.77,.018,n(.27))*side)
    q.a(.31,tuner(.142),.139)
    q.a(.455,dust(.363),.029)
    for j,frame in enumerate([45,49,52,56,59,61,64,66]):
        q.a(frame/60,arm(.116,203+j*49),.293+j*.014,(-1)**j*(.164+.067*j))
    q.a(.75,airy(.52,254,1287,0,1.4),.132)
    q.a(.883,wheel(.307,-.137,-1.19),.326,.34)
    choirs(q,.83,.39,[41,48,54,60],.113)
    q.a(1.043,swoop(.219,153,405,.038,.072,1.32),.271)
    y=finish(q,.558,2.17,.111,.452,36,False)
    t=ts(1.30)
    y*=interp(t,0,1,.339,1,.448,.43,.49,.043,.726,.043,.754,.54,.863,1.12,1.214,1.12,1.299,0)[:,None]
    save(W7/'ZeroMorph.wav',y)
def conductor():
    q=Cue('CrownIntro',.546)
    q.a(0,skin(.326,62),.881)
    for side in (-1,1):q.a(.013,arm(.123,271 if side<0 else 402),.399,.57*side)
    choirs(q,.033,.362,[41,48,54],.156)
    q.a(.133,patch7('Valve',29,.254),.389)
    q.a(.17,wheel(.18,-1.25,.19),.28,-.17)
    finish(q,.437,1.98,.076,.66,39)
    q=Cue('CrownHurt',.115)
    for j,h in enumerate((434,601,361)):q.a(.012*j,arm(.078,h,-1),.47-j*.08,.22*(-1)**j)
    finish(q,.297,1.63,.024,.599,151)
    q=Cue('CrownBreak',.557)
    q.a(0,body(.156,92,1.18),.928)
    q.a(.005,shell(.131,526,.024),.249,.28)
    q.a(.053,rind(.304,58,1.28),1.332)
    q.a(.059,smack(.118,121,.036,.875),.838)
    q.a(.068,grit(.32,25),.29,-.21)
    for j,at in enumerate((.097,.158,.228,.267)):
        q.a(at,arm(.193,553-j*107,-1),.398,.51*(-1)**j)
    q.a(.129,swoop(.287,363,79,.013,.158,.66),.361)
    finish(q,.534,2.39,.114,.495,35)
    q=Cue('CrownDown',1.047)
    q.a(0,skin(.394,52),.876)
    q.a(.003,shell(.217,213,.048),.31)
    q.a(.01,grit(.401,41),.393,-.32)
    for i,(m,t) in enumerate([(65,.018),(60,.082),(56,.148),(53,.214),(48,.327),(41,.449)]):
        q.a(t,patch7('Relay',m,.183),.217,.38*(-1)**i)
        q.a(t+.009,arm(.184,168+52*(5-i),-1),.243,.49*(-1)**(i+1))
    q.a(.246,wheel(.419,-1.37,.09),.523,-.18)
    q.a(.388,swoop(.423,286,44,.021,.217),.485)
    for s in (-1,1):q.a(.469,airy(.48,915,2634),.109,np.linspace(.08,.77,n(.48))*s)
    q.x*=env(ts(1.047),.0001,.214)[:,None]
    finish(q,.477,1.81,.144,.389,35)
    for k,f in [('CrownHit',91),('ZeroMuteHit',135),('ZeroCrashHit',65)]:
        q=Cue(k,.261 if k!='ZeroMuteHit' else .193)
        q.a(0,smack(.15,f,.027,.818),.84)
        q.a(.003,rind(.191,f*.79),.78)
        if k=='ZeroMuteHit':
            q.a(.006,rasp(.105,738,1816,.035),.351,.24)
            q.a(.011,swoop(.134,875,135,.004,.058,.76),.484)
            q.a(.01,arm(.134,382,-1),.394,-.32)
        elif k=='ZeroCrashHit':
            q.a(.008,skin(.211,67),.811)
            q.a(.026,grit(.148,17),.259,-.28)
            q.a(.021,transient(.176,57,.064),.695)
        else:
            q.a(.012,arm(.156,286),.457,-.23)
            q.a(.062,arm(.12,535,-1),.234,.31)
        finish(q,.549,2.34,.077,.446,36)
def danger(k,partial=1,write=True):
    mute=k=='ZeroMute'
    d=(68 if mute else 44)/60
    q=Cue('Warn'+k,d)
    # Contrasting contours in mono. Mute pulls two shutters apart, Crash ratchets closed.
    seq=[(0,1048),(.117,1323),(.334,1048),(.452,1323),(.733,1048)] if mute else [(0,635),(.169,481),(.294,364),(.402,264)]
    for j,(at,h) in enumerate(seq):
        dur=.156 if mute else .142
        t=ts(dur);p=phase(h*(1+.097*np.exp(-t/.012)))
        r=2.018 if mute else [3.55,4.25,5.03,6.53][j]
        x=.51*np.sin(p)+.218*np.sin(1.506*p)+.591*partial*np.sin(r*p)
        q.a(at,x*env(t,.002,dur*.53)*np.exp(-t/(dur*.8)),.723 if j==0 else .646,.115*(-1)**j)
        q.a(at,rasp(.053,1690,5108,.009),.17)
    if mute:
        for sign in [-1,1]:
            q.a(.005,arm(.189,457+sign*96),.211,.355*sign)
            q.a(.117,airy(.629,532,3417),.123,np.linspace(.03,.72,n(.629))*sign)
            q.a(.198,swoop(.531,399,616+sign*112,.098,.111),.182,.33*sign)
        q.a(.701,note(.306,785,.101,.048),.156)
        q.a(.753,drag(.258,4518,851,True),.201,.253)
    else:
        for j,at in enumerate((.012,.18,.308,.411)):
            q.a(at,arm(.109,375-54*j,-1),.411,.39*(-1)**j)
            q.a(at,skin(.137,133-16*j),.352)
        q.a(.16,swoop(.497,332,68,.04,.177,.77),.372)
        q.a(.375,airy(.263,371,1779),.172)
    q.x*=env(ts(d),.0001,.071)[:,None]
    return finish(q,.409,1.58,.052,0,71,write)
def launch():
    for k in ['ZeroMute','ZeroCrash']:
        mute=k=='ZeroMute'
        q=Cue('Fire'+k,.139)
        if mute:
            q.a(.001,rasp(.115,744,1917,.034,.00031),.63)
            q.a(.009,swoop(.109,1489,348,.003,.039),.671)
            for side in [-1,1]:
                q.a(.003,drag(.124,3951,305,True),.508,np.linspace(.713,.07,n(.124))*side)
        else:
            q.a(0,skin(.137,58),1.09)
            q.a(.002,swoop(.125,396,65,.001,.053,.381),.569)
            q.a(.003,rasp(.089,334,1050,.023),.449)
            q.a(.011,grit(.113,17),.23,-.28)
        q.x*=env(ts(.139),.0001,.036)[:,None]
        finish(q,.466,1.99,.045,.334,39)
    q=Cue('ZeroCrashGap',.262)
    q.a(.007,wheel(.133,.99,.029),.489,-.294)
    q.a(.034,arm(.156,321,-1),.462,.31)
    q.a(.111,arm(.11,226,-1),.331,-.23)
    q.a(.007,swoop(.198,280,119,.016,.096),.383)
    finish(q,.291,1.45,.051,.354,84)
def evade():
    # A gap of air opening at centre and splitting outward, under 10 action frames.
    # No pitch alarm, snare, impact or metallic contact; it may overlap ZeroCrashGap.
    q=Cue('ZeroEvade',.147)
    for side in (-1,1):
        q.a(.002,airy(.127,763,6713,0,.713),.22,np.linspace(0,.73,n(.127))*side)
        q.a(.021,drag(.105,653,7893,True),.177,side*.32)
    q.a(.015,swoop(.094,594,1189,.009,.046,1.42),.383)
    q.a(.043,note(.09,1175,.024,.038,.039),.103)
    finish(q,.327,1.38,.025,.693,209)
if __name__=='__main__':
    court();morph();conductor()
    danger('ZeroMute');danger('ZeroCrash',1.50);launch();evade()
