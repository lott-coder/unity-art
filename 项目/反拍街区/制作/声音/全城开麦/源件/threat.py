"""Danger lane. One Warn per telegraph, one Fire per release. Never infer a second event."""
from action import *
import score
# Cap lengths to ensure the last motif has decayed even for a short follow-up.
# warning, length, independent whistle notes (offset seconds, Hz), release duration, release start/end
calls={
'Hook':(.374,[(0,717),(.093,946),(.192,731)],.127,860,214),
'Cut':(.416,[(0,1456),(.157,932)],.119,3410,170),
'AnchorHook':(.444,[(0,537),(.119,786),(.235,526)],.131,629,122),
'AnchorSlam':(.427,[(0,486),(.179,363)],.117,342,60),
'TwinWave':(.416,[(0,878),(.114,876),(.219,1104)],.126,519,183),
'TwinCut':(.436,[(0,1534),(.091,1530),(.215,979)],.12,2880,156),
'ZeroRing':(.407,[(0,587),(.133,740),(.212,586)],.126,396,92),
'ZeroCut':(.415,[(0,1319),(.074,937),(.211,661)],.119,2109,117),
'ZeroRush':(.341,[(0,678),(.081,914),(.163,1209)],.123,465,1483),
'ZeroReturn':(.269,[(0,1275),(.061,946),(.132,1340)],.106,1732,286)}
def links(d,rate=.035,h=903,scale=1):
    x=np.zeros(n(d))
    for j,at in enumerate(np.arange(0,d-.035,rate)):
        z=shell(.057,h*rand(.78,1.18),.01)*.32+rasp(.057,2430,9450,.006)*.44
        i=n(at);x[i:i+len(z)]+=z[:len(x)-i]*rand(.72,1)
    return unit(x*env(ts(d),.0003,.019))*scale
def warning(k,boost=1,tight=True):
    d,seq,_,_,_=calls[k]
    q=Cue('Warn'+k,d)
    for j,(at,h) in enumerate(seq):
        l=min(.139 if len(seq)==3 else .189,d-at-.031, .088 if k=='ZeroReturn' else 1)
        t=ts(l);p=phase(h*(1+.094*np.exp(-t/.014)))
        edge=(4.68 if h<475 else 4.04 if h<700 else 3.06 if h<1030 else 2.01)
        x=.59*np.sin(p)+.38*np.sin(2.02*p)+(.61 if j==0 else .47)*np.sin(edge*p)*boost
        if k.startswith('Twin'):x+=.27*np.sin(p*1.029)
        if tight:x*=np.exp(-t/(.033 if k=='Hook' else .083 if k in ('AnchorHook','ZeroRing') else .147))
        q.a(at,x*env(t,.003,l*.45),.77 if j==0 else .682,(-1)**j*.108)
        q.a(at,rasp(.043,1412,4290,.008),.199)
    if k.endswith('Hook'):
        q.a(.006,links(d*.87,.04 if k=='Hook' else .056,963 if k=='Hook' else 586),.52,-.23)
        q.a(.097,swoop(d-.119,285,790,.036,.064),.27,.24)
    elif k.endswith('Cut'):
        q.a(.014,swoop(d-.046,1740 if k!='ZeroCut' else 1459,312,.084,.081,1.5),.37)
        q.a(.05,airy(d-.065,4700,530),.151,-.25)
    elif k in ('AnchorSlam','ZeroRing'):
        q.a(.018,swoop(d-.057,255,74,.015,.093),.43)
        if k=='AnchorSlam':q.a(.107,shell(.217,177,.054),.31,-.29)
        else:q.a(.039,swoop(d-.103,721,366,.084,.063,1.6),.23)
    elif k=='TwinWave':
        q.a(.014,swoop(d-.055,367,605,.055,.072,1.56),.41)
        q.a(.069,swoop(d-.093,461,743,.061,.077,1.36),.268)
    else:
        side=-1 if k=='ZeroReturn' else 1
        q.a(.025,drag(d-.053,742,3820),.47,np.linspace(-.57,.57,n(d-.053))*side)
        q.a(.012,swoop(d-.041,456 if side>0 else 1308,1400 if side>0 else 403,.023,.057),.37)
    q.x*=env(ts(d),.00014,.052)[:,None]
    return q.print(.474 if k=='Hook' else .426,1.71,.034,0,84,True)
def shoot(k):
    _,_,l,h,z=calls[k]
    q=Cue('Fire'+k,l)
    q.a(0,swoop(l,h,z,.001,.061,.62),.52)
    q.a(0,smack(.079,129,.013,.36),.52)
    if k.endswith('Hook'):q.a(.004,links(l-.008,.016,1130 if k=='Hook' else 646),.78)
    if k.endswith('Cut'):q.a(.003,rasp(.089,930,8400,.024),.47)
    if k in ('AnchorSlam','ZeroRing','TwinWave'):q.a(0,rind(l,61),.91)
    if k in ('ZeroRush','ZeroReturn'):
        q.a(.002,drag(l-.005,539,5080,True),.47,np.linspace(-.58,.58,n(l-.005))*(1 if k=='ZeroRush' else -1))
    if k.startswith('Twin'):q.a(.013,swoop(.083,h*.73,z*1.19,.006,.037),.23,.36)
    q.x*=env(ts(l),.00005,.044)[:,None]
    q.print(.489,1.96,.047,.18)
def enemy():
    for k in calls:
        save(OUT/('Warn'+k+'.wav'),warning(k))
        shoot(k)
    for k,d,dir in [('HookReel',.296,-1),('HookPull',.237,1)]:
        q=Cue(k,d);q.a(0,links(d,.027 if dir<0 else .038,802),.67,np.linspace(-.52,.52,n(d))*dir)
        q.a(.018,drag(d-.027,1363,325,True),.75)
        if dir>0:q.a(.002,rind(.169,84),.81)
        q.print(.446,1.98,.067,.4)
    q=Cue('ZeroGap',.169)
    q.a(0,swoop(.142,490,723,.004,.058),.43,-.14)
    q.a(.018,wheel(.107,-.79,.08),.46,.33)
    q.a(.068,note(.096,1466,.028),.279)
    q.print(.412,1.54,.043,.1)
def bosses():
    for k,base,voice in [('Anchor',43,'Bari'),('Twin',60,'Glass'),('Zero',53,'Reed')]:
        for event,secs in [('Intro',1.18),('Phase',.825),('Break',.481),('Down',.782)]:
            q=Cue(k+event,secs)
            if event=='Break':
                q.a(0,body(.142,98,1.19));q.a(.017,grit(.124,22),.49,-.32)
                q.a(.071,smack(.165,91,.047,.91),.93);q.a(.073,rind(.273,64,1.46),1.28)
                q.a(.093,grit(.257,26),.23,.28)
            else:
                q.a(.003,rind(.375,61 if event!='Down' else 53,1.36),.76)
                if event=='Down':q.a(.055,swoop(.547,324,49,.084,.231),.41)
                else:q.a(.008,wheel(.214,1.03,-1.47),.46,-.24)
            if k=='Anchor':
                q.a(.01,links(secs*.65,.045,499),.57,-.34)
                q.a(.127,shell(.291,136,.107),.25,.27)
            if k=='Twin':
                for j,at in enumerate((.01,.062)):q.a(at,score.patch('Glass',base+12+j*7,.237),.46,.52*(-1)**j)
            if k=='Zero':
                for at in (.002,.088,.175):q.a(at,tuner(.058),.37,.16)
                q.a(.041,swoop(.319,363,84,.024,.096,1.7),.35)
            seq={'Intro':[(0,0),(.256,7),(.462,1),(.717,0)],'Phase':[(0,0),(.131,7),(.257,12),(.435,13)],
                 'Break':[(.114,7),(.213,-1)],'Down':[(0,12),(.136,7),(.249,1),(.418,0)]}[event]
            for j,(at,off) in enumerate(seq):
                q.a(at,score.patch(voice,base+off,min(secs-at,.31 if event!='Break' else .175)),.477 if event!='Break' else .233,.19*(-1)**j)
            if event=='Down':q.a(.386,drag(.33,1590,118,True),.43)
            q.print(.551 if event=='Break' else .495,2.31 if event=='Break' else 1.71,.102,.424,38)
if __name__=='__main__':
    import score
    enemy();bosses()




