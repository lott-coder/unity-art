"""母带进阶，动作时间均以 60 行动刻计。"""
from master_ink import *
from sun_motion import armor,pitch
import moves,impact,city_motion,json
schedule={'InkJet':(38,18,48),'AxleSlide':(34,26,54),'BafflePulse':(45,12,58),'KiteDrop':(46,10,50),'LyraString':(48,56,50),'LyraWell':(62,12,58),'LyraBreach':(52,12,62),'VoltDive':(42,22,56),'VoltRod':(56,12,58),'VoltWings':(64,12,64)}
def load(game):
    file=game/'Assets/Resources/Backbeat/Config/tbhazard.json'
    cfg={q['id']:tuple(q[z] for z in ('windup','active','recovery')) for q in json.loads(file.read_text(encoding='utf-8-sig'))}
    present=[]
    for k,v in schedule.items():
        if k in cfg:
            assert v[:2]==cfg[k][:2],(k,cfg[k])
            schedule[k]=cfg[k];present.append(k)
    assert len(present)==10
    assert next(c['value'] for c in json.loads((file.parent/'tbmix.json').read_text(encoding='utf-8-sig')) if c['id']=='CoastFollow')==20
    return dict(schedule,Gap=20,Loaded=present)
def basic(k,o):
    rest=start(k);d=rig(k);x,y,l,g,lf,rt,a,b,fl,*_=rest
    stance=(rest,d)
    def pulse(f):
        f=f*(.8 if k==BF else 1)
        d0,w,v,h,u=d
        return (setp(rest,y=y-4*f,body=l+4*f,gaze=g+3*f,a=pitch(a,-5*f,6*f,-5*f),b=pitch(b,8*f,-9*f,6*f),swing=15*f),(d0+f*4,w+f*.085*(k==VT),v+6*f,0,3*f*(k==KT)))
    n={IK:54,AX:38,BF:64,KT:60,LY:66,VT:46}[k]
    animate(o,'Idle',n,[(0,stance),(round(n*.18),pulse(1)),(round(n*.41),pulse(-.63)),(round(n*.58),pulse(.54)),(round(n*.81),pulse(-1)),(n,stance)],5,True)
    steps=[]
    n={IK:41,AX:36,BF:52,KT:42,LY:54,VT:40}[k]
    for i in range(13):
        f=i/12;z=cos(tau*f);u=sin(tau*f)
        def foot(s):
            s%=1;span={IK:34,AX:44,BF:36,KT:34,LY:29,VT:43}[k]
            if s<.5:return(span*(1-4*s),-2 if k==AX else -1,0)
            t=(s-.5)*2
            return(-span*cos(pi*t),-2-(8 if k==AX else 18)*sin(pi*t),13*sin(tau*t)+4*sin(pi*t))
        item= pulse(.6*cos(tau*f*2))[1]
        if k==AX:item=(360*f,1,0,0,0)
        if k==VT:item=(-61+18*z,.56-.07*u,-157+12*z,0,0)
        steps.append((round(n*f),(setp(rest,y=y-4-4*sin(2*tau*f+.26),body=l+(9 if k!=LY else 4)-3*z,gaze=g+3*u,l=foot(f),r=foot(f+.5),a=pitch(a,13*z,7*z,-5*z),b=pitch(b,-12*z,-8*z,5*z),swing=15*z-5),item)))
    animate(o,'Walk',n,steps,5,True)
    model={IK:SK,AX:SK,BF:BA,KT:TR,LY:DJ,VT:DJ}[k]
    src=moves.create(model);src.update(impact.r(model));city_motion.collision(model,src)
    def fit(q,name,t):
        x0,y0,l0,g0,lf,rt,u,w,sw,drop,h=q[:11]
        prone=y0<65 and l0<-38
        fly=name in ('Flung','Collision','Crash')
        jump=fly or name in ('AirHit','AirHit2','Jump','Launch','Spin','Fall','Smash','Rebound','Scoop')
        y0=y0*y/neutral(model)[1] if not prone else y0+(11 if k in leads else 8)
        d1=d
        if k in (IK,AX):
            if k==IK:
                d1=(-24+.26*sw,.82,0,0,0)
                if prone or l0<-35:u=F(18,-12,-13)
                elif l0>22:u=F(40,-4,-15)
            if k==AX:
                d1=(sw*3,1,0,0,0)
                lf=(lf[0],lf[1]-2,lf[2]);rt=(rt[0],rt[1]-2,rt[2])
        if k==BF:d1=(-5+sw*.15,.75 if prone or fly else .94,0,0,.81 if prone else .1)
        if k==KT:d1=(sw*.6,.35 if prone else .63 if jump else .84,sw*.2,0,-48 if prone else -13)
        if k==LY:
            d1=(52 if prone else 13+sw*.35,.77 if jump or prone else .9,0,0,0)
            if prone:u=F(14,-26,-9)
            elif l0<-35:u=F(44,3,9)
            else:u=F(65,-26,-18)
            if l0>16:u=F(56,42,16);d1=(-13,.8,0,0,0)
        if k==VT:
            d1=(-37+sw*.32,.36 if jump or prone else .48,-144+.43*sw,0,9)
            if prone:w=F(90,12,-5);u=F(24,-33,-26)
        if l0<-42:x0+=13
        if prone:
            w=hand(127,256,228) if k!=VT else F(90,12,-5)
            if k==BF:w=hand(104,7,-8)
        if k==AX and name=='Smash':y0+=9
        if k==BF and name in ('Spin','AirHit2'):y0+=7
        if fly:
            x0+=9 if l0<-20 else 0
            if l0<-40:w=hand(93,6,-6)
            if k==LY:
                d1=(14,.66,0,0,0)
                if name=='Flung':u=F(24,17,9)
            if k==BF and name=='Flung':x0+=11;lf=(lf[0]-11,lf[1],lf[2]);rt=(rt[0]-11,rt[1],rt[2])
            if k==VT:d1=(-54,.41,-81,0,15)
            if name=='Collision' and t>=13:w=hand(128,261,217)
            if name=='Flung' and k==IK:u=F(61,-41,-27);d1=(-52,.85,0,0,0)
        if k==BF and name=='Smash':w=hand(35,-12,-18)
        if k==BF and name=='Collision' and t==9:w=F(123,134,142)
        if k==BF and name=='Flung':u=F(37,-47,-55);lf=(min(53,lf[0]),lf[1],lf[2])
        if k==BF and name=='Rebound' and t>=7:y0+=4
        if k==BF:
            if l0<-26:x0+=6
            if name=='Flung':lf=(min(70,lf[0]),lf[1],lf[2]);rt=(min(63,rt[0]),rt[1],rt[2])
        if k in (IK,AX,BF,KT,VT):
            ax,ay=add((x0,-y0),v(l0-90,form[k][2]))
            shoulder=add((ax,ay),v(180+l0*.35,form[k][3]))
            handx=add(add(shoulder,v(w[0],form[k][4])),v(w[1],form[k][4]))[0]
            if handx<(-99 if k==VT else -77):
                w=hand(105,13,12) if k!=VT else F(119,9,4)
                if l0>-47:w=hand(104,270,253) if k!=VT else F(105,279,219)
        if k==LY and not prone and l0<-16 and (jump or name in ('Launch','Fall')):
            w=hand(103,16,-5)
        if k==LY and name=='Flung' and t==0:x0+=2
        if k==LY and name in ('Crash','Collision') and t>=13:x0+=4
        if k==KT and name=='HurtHeavy':x0+=5
        if k==AX and name in ('HurtHeavy','Out','Down','Fall','Rebound'):x0+=5
        if name=='Collision' and t in (2,5,9):
            u=F(59,-71,-70) if t==2 else F(100,42,36) if t==5 else F(85,-60,-36)
            if k==IK:d1=(-74,.83,0,0,0);u=F(80,-64,-67)
            if k==LY:u=F(89,38,36) if t==2 else F(108,56,50)
            if k==VT:d1=(-85,.49,-103,0,15)
        if name=='Collision' and t>=13 and k in (IK,BF):u=F(68,-22,-2)
        if name=='Collision' and t==5 and k==BF:u=F(123,108,90);x0-=12
        if name=='Collision' and t==5 and k==LY:u=F(113,64,42)
        if k==LY and name=='Crash' and t==0:x0+=5
        return setp(q,x=x0,y=y0,a=u,b=w,l=lf,r=rt,drop=1 if k in leads else 0,hurt=1),d1
    for name in 'Jump Launch Spin Fall Hurt HurtJab HurtElbow HurtKick HurtRush HurtHeavy Scoop AirHit AirHit2 Smash Rebound Down Flung Collision Crash Out'.split():
        n,loop,keys=src[name]
        o[name]=n,loop,{t:fit(p,name,t) for t,p in keys.items()}
    if k in leads:
        animate(o,'Armored',6,[(0,armor(stance)),(2,armor(pulse(-1))),(4,pulse(.4)),(5,stance)])
def attack(o,key,wind,live,finish,step=5):
    n,a,r=schedule[key]
    assert wind[-1][0]==n-1 and live[-1][0]==a-1
    animate(o,key+'Windup',n,wind,step)
    animate(o,key+'Active',a,live,3 if a<=26 else 5)
    animate(o,key+'Recovery',r,[(round(t*(r-1)),p) for t,p in finish],5)
    if 'Recovery' not in o:o['Recovery']=o[key+'Recovery']
def paintjet(o):
    q=start(IK);idle=q,rig(IK)
    def pose(t,w=1,h=0,**a):return setp(q,**a),(t,w,0,h,0)
    cock=pose(-54,y=89,body=-8,gaze=-7,a=F(22,-26,-39),b=hand(91,0,-43),swing=-21)
    pump=pose(-33,.86,.66,y=70,body=8,x=-9,gaze=3,a=F(66,-51,-32),b=F(61,-39,-25),swing=10)
    aim=pose(-8,.84,1,y=63,body=36,x=-4,l=(51,-1,0),r=(-38,-1,0),a=F(38,-8,0),b=hand(66,-24,-7),swing=21)
    jet=pose(3,1.17,1,y=72,body=21,x=2,l=(51,-1,0),r=(-38,-1,0),a=F(17,-3,3),b=hand(46,-8,-12),swing=-4)
    fan=pose(-13,.98,.88,y=77,body=11,x=-6,l=(51,-1,0),r=(-38,-1,0),a=F(23,-16,3),b=hand(47,-15,-21),swing=-25)
    end=pose(18,1.1,.95,y=67,body=30,l=(51,-1,0),r=(-38,-1,0),a=F(36,3,1),b=hand(63,-13,8),swing=11)
    spent=pose(42,.81,y=63,body=40,gaze=34,a=F(63,26,24),b=hand(136,94,87),swing=24)
    reset=pose(12,y=68,body=29,gaze=22,a=F(86,18,19),b=F(93,4,3),swing=2)
    attack(o,'InkJet',[(0,idle),(7,cock),(13,cock),(18,pump),(25,aim),(33,aim),(37,pump)],[(0,jet),(3,jet),(7,fan),(11,jet),(15,end),(17,end)],[(0,spent),(.24,spent),(.54,reset),(.77,reset),(1,idle)],4)
def skater(o):
    q=start(AX);idle=q,rig(AX)
    def pose(v,**a):return setp(q,**a),(v,1,0,0,0)
    high=pose(14,body=13,gaze=0,y=77,a=cue(10,-13),b=F(135,176))
    dip=pose(26,x=-10,y=49,body=53,gaze=19,l=(53,-2,0),r=(-44,-4,6),a=F(64,45),b=hand(125,80,64),swing=18)
    low=pose(57,x=-12,y=36,body=45,gaze=16,l=(62,-2,0),r=(-51,-5,9),a=F(72,15),b=hand(120,57,43),swing=10)
    foot=pose(81,x=-9,y=32,body=3,gaze=0,l=(83,-5,-21),r=(15,-5,-8),a=F(24,6),b=hand(148,99,110),swing=-6)
    dash=pose(100,x=8,y=28,body=-26,gaze=-8,l=(99,-6,-33),r=(37,-2,-4),a=F(54,3),b=hand(130,95,116),swing=-27)
    skid=pose(220,x=12,y=26,body=-39,gaze=-18,l=(102,-8,-45),r=(56,-3,-14),a=F(35,4),b=hand(143,94,109),swing=-34)
    slide=pose(380,x=10,y=28,body=-30,gaze=-12,l=(98,-6,-34),r=(63,-4,-15),a=F(65,4),b=hand(130,93,107),swing=-17)
    brake=pose(543,x=4,y=27,body=-17,gaze=1,l=(90,-4,-23),r=(27,-3,-12),a=F(67,28),b=hand(149,98,118),swing=9)
    sit=pose(600,y=26,body=25,gaze=32,l=(77,-3,-18),r=(11,-2,0),a=hand(56,15),b=hand(153,81,85),swing=15)
    stand=pose(660,y=44,body=43,gaze=31,l=(53,-2,0),r=(-31,-2,0),a=F(63,13),b=hand(131,58,44))
    attack(o,'AxleSlide',[(0,idle),(6,high),(12,dip),(20,low),(29,low),(33,foot)],[(0,dash),(7,skid),(13,slide),(19,skid),(25,brake)],[(0,sit),(.24,sit),(.51,stand),(.7,stand),(1,idle)],4)
def sub(o):
    q=start(BF);idle=q,rig(BF)
    def pose(t,u,h=0,**a):return setp(q,**a),(t,1,0,h,u)
    brace=pose(-21,-.1,y=69,body=19,gaze=15,a=F(83,-61),b=F(133,238),swing=11)
    lift=pose(-8,-.92,.33,y=88,body=-9,gaze=-8,a=F(48,-48),b=F(158,267),swing=-22)
    big=pose(-2,-1.28,.83,y=94,body=-12,gaze=-17,l=(52,-1,0),r=(-52,-1,0),a=F(22,-58,-74),b=F(196,269,269),swing=-35)
    hammer=pose(0,1,1,y=51,body=41,gaze=27,l=(57,-1,0),r=(-59,-3,5),a=F(65,31),b=F(126,101,85),swing=26)
    kick=pose(6,.88,.9,y=57,body=36,gaze=18,l=(57,-1,0),r=(-59,-3,5),a=F(64,20),b=F(111,89),swing=31)
    spent=pose(7,.78,y=55,body=43,gaze=42,l=(57,-1,0),r=(-59,-3,5),a=hand(70,23),b=hand(115,59),swing=7)
    grip=pose(-6,.52,y=64,body=33,gaze=25,a=F(66,12),b=F(160,99,121))
    attack(o,'BafflePulse',[(0,idle),(7,brace),(15,lift),(25,big),(37,big),(44,lift)],[(0,hammer),(3,hammer),(7,kick),(11,hammer)],[(0,spent),(.34,spent),(.55,grip),(.76,grip),(1,idle)])
def kite(o):
    q=start(KT);idle=q,rig(KT)
    def pose(angle,w,u,**kw):return setp(q,**kw),(angle,w,0,0,u)
    pay=pose(-22,1.05,18,y=92,body=-16,gaze=-27,a=two(-12,-70),b=F(109,-24),swing=-12)
    sky=pose(13,1.15,67,y=106,body=-11,gaze=-30,a=two(-52,-98,-96),b=F(167,214,208),swing=-25)
    lock=pose(-11,.98,78,y=99,body=5,gaze=9,a=cue(-35,-87,-106),b=F(123,30),swing=11)
    snap=pose(5,0,98,x=7,y=73,body=46,gaze=35,l=(54,-1,0),r=(-35,-5,9),a=two(42,43,61),b=F(147,176),swing=38)
    follow=pose(9,0,80,x=8,y=69,body=51,gaze=40,l=(54,-1,0),r=(-35,-5,9),a=two(43,48,55),b=F(139,165),swing=23)
    slack=pose(-46,0,0,y=77,body=39,gaze=36,a=hand(63,29),b=hand(113,63),swing=5)
    wind=pose(-25,.45,-43,y=83,body=28,gaze=29,a=F(72,-14),b=F(101,18))
    attack(o,'KiteDrop',[(0,idle),(9,pay),(18,sky),(26,sky),(34,lock),(41,lock),(45,sky)],[(0,snap),(4,snap),(9,follow)],[(0,slack),(.22,slack),(.46,wind),(.77,pay),(1,idle)])
def solo(o):
    q=start(LY);base=q,rig(LY)
    def m(tilt,w=1,v=0,h=0,**kw):return setp(q,**kw),(tilt,w,v,h,0)
    openp=m(-24,1.04,2,.55,y=108,body=-12,gaze=-7,a=F(52,3),b=hand(163,215,217),swing=-25)
    ready=m(-14,1,0,.58,y=96,body=4,gaze=4,a=F(59,8),b=two(59,-26,-7),swing=19)
    animate(o,'Frenzy',48,[(0,openp),(11,ready),(21,ready),(34,openp),(48,openp)],5,True)
    hold=m(-5,1,4,.36,y=102,body=-4,gaze=0,a=F(66,18),b=two(44,-7,-8),swing=-10)
    pull=m(-17,1,-7,.76,x=-5,y=95,body=-16,gaze=-7,l=(48,-1,0),r=(-29,-1,0),a=F(70,-3),b=two(72,-30,-18),swing=-27)
    bow=m(-8,1,-9,1,x=-8,y=92,body=-21,gaze=-8,l=(48,-1,0),r=(-29,-1,0),a=F(73,0),b=two(88,-46,-16),swing=-29)
    pluck=m(6,1,11,1,x=6,y=94,body=18,gaze=5,l=(53,-1,0),r=(-33,-5,11),a=F(66,12),b=two(18,-10,-5),swing=28)
    trace=m(4,1,-6,.96,x=5,y=98,body=10,gaze=3,l=(53,-1,0),r=(-33,-5,11),a=F(62,10),b=two(29,-8,-2),swing=9)
    echo=m(2,1,4,.66,x=4,y=98,body=8,gaze=0,l=(53,-1,0),r=(-33,-2,6),a=F(59,13),b=hand(32,-22,-22),swing=-11)
    after=m(-3,1,-2,.45,x=2,y=95,body=10,gaze=4,l=(53,-1,0),r=(-33,-2,6),a=F(66,13),b=hand(37,-4,-5),swing=4)
    spent=m(14,.92,y=87,body=26,gaze=29,a=F(79,22),b=hand(121,58,53),swing=20)
    lift=m(5,.96,y=96,body=10,gaze=13,a=F(74,12),b=hand(98,14,-12),swing=6)
    attack(o,'LyraString',[(0,base),(8,hold),(14,hold),(24,pull),(34,bow),(44,bow),(47,pull)],[(0,pluck),(5,pluck),(9,trace),(14,echo),(20,trace),(29,echo),(36,after),(45,echo),(55,after)],[(0,spent),(.23,spent),(.48,lift),(.73,lift),(1,base)])
    curl=m(23,.94,-2,.36,x=-4,y=82,body=28,gaze=21,l=(49,-1,0),r=(-38,-1,0),a=F(88,33,26),b=hand(74,7,17),swing=28)
    up=m(-34,.99,3,.66,x=-4,y=109,body=-14,gaze=-23,a=F(32,-22,-7),b=hand(187,261,250),swing=-31)
    close=m(-12,.97,-4,.87,x=-3,y=106,body=-5,gaze=-7,a=F(46,-12,-13),b=hand(138,259,255),swing=7)
    spiral=m(-4,.99,6,1,y=101,body=-2,gaze=12,a=F(65,-9),b=F(71,-57,-43),swing=21)
    snap=m(26,.95,9,1,x=8,y=71,body=43,gaze=36,l=(57,-1,0),r=(-45,-7,12),a=F(54,17),b=hand(56,39,64),swing=35)
    strike=m(34,.96,-5,1,x=10,y=68,body=51,gaze=35,l=(57,-1,0),r=(-45,-7,12),a=F(52,21),b=hand(53,46,62),swing=32)
    settle=m(33,.89,0,.2,x=7,y=74,body=43,gaze=39,l=(57,-1,0),r=(-45,-5,9),a=F(65,19),b=hand(101,52,59),swing=8)
    attack(o,'LyraWell',[(0,base),(11,curl),(24,up),(32,up),(43,close),(53,spiral),(61,spiral)],[(0,snap),(4,snap),(8,strike),(11,strike)],[(0,settle),(.31,settle),(.63,spent),(.79,lift),(1,base)])
    low=m(63,.94,0,.21,y=71,body=14,gaze=24,l=(53,-1,0),r=(-51,-2,3),a=F(93,44),b=two(72,34,24),swing=19)
    deep=m(71,.96,-5,.86,y=61,x=-9,body=24,gaze=23,l=(56,-1,0),r=(-52,-2,4),a=F(93,37),b=two(85,32,17),swing=30)
    coil=m(72,.96,-8,1,y=57,x=-12,body=29,gaze=27,l=(56,-1,0),r=(-52,-2,4),a=F(96,28),b=two(88,29,16),swing=17)
    wake=m(56,.91,11,1,x=8,y=67,body=31,gaze=14,l=(59,-1,0),r=(-54,-6,6),a=F(83,20),b=hand(20,-46,-47),swing=-22)
    leap=m(48,.93,-6,.92,x=11,y=78,body=9,gaze=-8,l=(59,-1,0),r=(-54,-6,6),a=F(73,29),b=hand(-6,-71,-87),swing=-35)
    wakeend=m(45,.9,1,.14,x=7,y=69,body=27,gaze=19,l=(53,-1,0),r=(-45,-7,9),a=F(82,18),b=hand(82,62,52),swing=27)
    attack(o,'LyraBreach',[(0,base),(8,curl),(17,low),(28,deep),(38,coil),(48,coil),(51,deep)],[(0,wake),(4,wake),(8,leap),(11,leap)],[(0,wakeend),(.2,wakeend),(.47,spent),(.67,lift),(1,base)])
    animate(o,'Feint',20,[(0,strike),(6,curl),(12,ready),(19,ready)],4)
    split=m(-35,.82,3,0,x=-2,y=93,body=-31,gaze=-45,a=F(51,-7),b=hand(160,212,217),swing=-31,drop=.95,hurt=1)
    droop=m(36,.84,y=82,body=38,gaze=52,a=F(79,27),b=hand(100,57,77),swing=5,drop=1,hurt=1)
    limp=m(39,.83,y=77,body=42,gaze=58,a=F(79,23),b=hand(111,62,58),swing=0,drop=1,hurt=1)
    knee=m(53,.84,x=-2,y=54,body=31,gaze=45,l=(51,-1,0),r=(-46,-9,16),a=F(58,14),b=hand(102,24,38),swing=14,drop=1,hurt=1)
    gone=m(75,.84,x=-16,y=41,body=65,gaze=73,l=(46,-1,0),r=(-54,-11,24),a=F(30,-2),b=hand(84,21,29),swing=2,drop=1.5,hurt=1)
    finishBoss(o,'LyraBreach',ready,split,droop,limp,knee,gone)
def finishBoss(o,chain,follow,snapped,bow,stagger,knee,floor):
    animate(o,'Break',54,[(0,snapped),(5,(setp(snapped[0],body=-16,gaze=-18),snapped[1])),(12,bow),(21,stagger),(37,bow),(53,stagger)],4)
    animate(o,'Broken',36,[(0,bow),(10,stagger),(23,bow),(36,bow)],5,True)
    animate(o,'Out',76,[(0,snapped),(6,bow),(11,knee),(16,floor),(19,(setp(floor[0],y=46,gaze=61),floor[1])),(25,floor),(75,floor)],4)
    for suffix in ('Windup','Active'):
        n,loop,keys=o[chain+suffix]
        keys=keys.copy()
        if suffix=='Windup':keys[0]=follow
        o['Second'+chain+suffix]=n,loop,keys
    for name,(n,loop,keys) in list(o.items()):
        if name.endswith(('Windup','Active','Feint')):
            o[name+'Armor']=n,loop,{t:armor(p) for t,p in keys.items()}
def drum(o):
    q=start(VT);base=q,rig(VT)
    def m(a1,w,a2,h=0,u=0,**kw):return setp(q,**kw),(a1,w,a2,h,u)
    bright=m(-76,.86,-107,.73,2,y=101,body=-5,gaze=-14,a=F(32,-30),b=F(149,196),swing=-27)
    charge=m(-23,.68,-97,.84,13,y=83,body=27,gaze=8,a=F(68,9),b=F(152,153),swing=11)
    animate(o,'Frenzy',40,[(0,bright),(9,charge),(16,bright),(25,charge),(31,charge),(40,bright)],4,True)
    point=m(1,.72,-165,.38,14,y=87,body=18,gaze=-4,a=F(5,1),b=F(122,88),swing=12)
    pack=m(-2,.59,-164,.62,42,y=67,x=-6,body=46,gaze=3,l=(55,-1,0),r=(-45,-3,7),a=F(24,-12),b=F(147,179),swing=23)
    tuck=m(3,.44,-172,.96,48,y=55,x=-11,body=59,gaze=8,l=(53,-1,0),r=(-48,-6,7),a=F(20,-6),b=F(158,184),swing=35)
    fly=m(-4,.52,-178,1,45,x=15,y=56,body=67,gaze=5,l=(48,-7,-13),r=(-74,-17,34),a=F(16,-4),b=F(160,179),swing=49)
    glide=m(3,.48,-164,1,41,x=18,y=49,body=73,gaze=9,l=(38,-8,-21),r=(-81,-20,33),a=F(13,-2),b=F(164,174),swing=45)
    brake=m(19,.69,-141,.47,26,x=8,y=57,body=38,gaze=17,l=(67,-4,-9),r=(-54,-5,16),a=F(41,14),b=F(147,154),swing=28)
    rest=m(17,.45,-142,.08,14,x=1,y=63,body=41,gaze=37,l=(56,-1,0),r=(-50,-6,11),a=F(65,11),b=F(142,76),swing=5)
    lift=m(-37,.47,-109,0,11,y=78,body=26,gaze=19,a=F(64,21),b=F(123,59))
    attack(o,'VoltDive',[(0,base),(7,point),(14,point),(24,pack),(31,tuck),(41,tuck)],[(0,fly),(5,glide),(9,fly),(14,glide),(18,fly),(21,brake)],[(0,rest),(.28,rest),(.52,lift),(.74,lift),(1,base)],4)
    drumroll=m(-70,.64,-39,.29,7,y=88,body=17,gaze=9,a=F(66,-24),b=F(121,42),swing=9)
    raise1=m(-101,.72,-12,.71,1,y=98,body=-8,gaze=-22,a=F(-27,-64),b=F(121,19),swing=-11)
    raise2=m(-90,.81,-75,.92,-4,y=106,body=-12,gaze=-29,a=F(-39,-69),b=F(181,257),swing=-24)
    rod=m(-82,.76,-66,1,-6,y=99,body=-5,gaze=-3,a=F(-34,-82),b=F(184,263),swing=-18)
    hit=m(139,.73,17,1,12,x=7,y=64,body=31,gaze=31,l=(52,-1,0),r=(-47,-3,9),a=F(45,37),b=F(134,34),swing=32)
    roll=m(144,.71,21,.75,17,x=7,y=68,body=24,gaze=26,l=(52,-1,0),r=(-47,-3,9),a=F(51,23),b=F(137,28),swing=26)
    slack=m(156,.5,22,.1,8,y=73,body=28,gaze=34,a=F(67,29),b=F(125,38),swing=11)
    attack(o,'VoltRod',[(0,base),(9,drumroll),(16,raise1),(27,raise2),(36,rod),(46,rod),(55,raise2)],[(0,hit),(3,hit),(7,roll),(11,hit)],[(0,slack),(.29,slack),(.51,lift),(.84,drumroll),(1,base)])
    call=m(-132,.61,-32,.4,-12,y=85,body=15,gaze=7,a=F(71,-14),b=F(106,4),swing=14)
    spread=m(-41,.97,-102,.73,5,y=97,body=-3,gaze=-6,l=(53,-1,0),r=(-52,-1,0),a=F(-8,-16),b=F(167,253),swing=-19)
    wide=m(-22,1.04,-93,1,9,y=103,body=-8,gaze=-19,l=(56,-1,0),r=(-57,-1,0),a=F(-17,-20),b=F(174,254),swing=-30)
    pull=m(-51,1.01,-103,1,-2,y=90,body=-3,gaze=7,l=(55,-1,0),r=(-54,-1,0),a=F(8,-46),b=F(162,266),swing=2)
    close=m(-137,.35,-46,1,-29,x=4,y=75,body=14,gaze=9,l=(57,-1,0),r=(-54,-4,9),a=F(82,-51),b=F(74,-41),swing=31)
    shutter=m(-135,.28,-57,1,-22,x=8,y=71,body=22,gaze=16,l=(57,-1,0),r=(-54,-4,9),a=F(76,-53),b=F(71,-33),swing=19)
    low=m(-112,.32,-45,.13,-12,x=4,y=72,body=26,gaze=19,l=(56,-1,0),r=(-52,-4,6),a=F(70,-16),b=F(105,25),swing=8)
    attack(o,'VoltWings',[(0,base),(7,call),(17,spread),(28,wide),(39,spread),(50,wide),(57,wide),(63,pull)],[(0,close),(4,close),(9,shutter),(11,shutter)],[(0,low),(.18,low),(.42,slack),(.68,lift),(1,base)])
    animate(o,'Feint',20,[(0,shutter),(6,call),(12,charge),(19,charge)],4)
    snapped=m(-62,.84,-92,0,15,x=-11,y=85,body=-34,gaze=-48,a=F(5,-41),b=F(151,195),swing=-18,drop=.9,hurt=1)
    bow=m(13,.46,-157,0,-9,y=74,body=37,gaze=49,a=F(73,18),b=F(118,86),swing=13,drop=1,hurt=1)
    limp=m(17,.39,-161,0,-13,y=68,body=44,gaze=54,a=F(72,16),b=F(123,75),swing=-6,drop=1,hurt=1)
    knee=m(13,.36,-167,0,-19,x=-8,y=53,body=41,gaze=47,l=(51,-1,0),r=(-46,-8,15),a=F(58,7),b=F(132,65),swing=22,drop=1,hurt=1)
    floor=m(2,.67,-188,0,30,x=-16,y=43,body=67,gaze=77,l=(45,-1,0),r=(-54,-11,24),a=F(40,6),b=F(107,52),swing=1,drop=1.5,hurt=1)
    finishBoss(o,'VoltDive',charge,snapped,bow,limp,knee,floor)
def rail(k,o):
    # Keep weight on the shoulder/heel as the movement reaches the far boundary.
    for key,(n,loop,keys) in list(o.items()):
        if k==AX and key.startswith(('AxleSlideActive','AxleSlideRecovery')):
            for t,(q,d) in list(keys.items()):
                x,y,lean,gaze,lf,rt,a,b,fl,loss,h=q[:11]
                xx,yy,angle=lf
                if key.endswith('Active'):
                    xx=xx-27;x-=8
                    if x<-2:x=-2
                    rt=(rt[0]-6,rt[1],rt[2])
                else:
                    xx=min(65,xx)
                    a=F(102,1,3)
                    if t>n*.5:a=pitch(a,-5,-9,-10)
                    if t>=n-1:a=q[6]
                keys[t]=(setp(q,x=x,l=(xx,yy,angle),r=rt,a=a),d)
        if k==VT and 'VoltDive' in key:
            for t,(q,d) in list(keys.items()):
                rot,wide,back,hot,ang=d
                if 'Active' in key:
                    late=t>=18
                    arm=F(93,17,11) if late else F(83,-42,-18)
                    rot=-87 if late else -110
                    keys[t]=(setp(q,x=q[0]-16,a=arm),(rot,wide,back,hot,ang))
                elif 'Recovery' in key:
                    keys[t]=(setp(q,a=F(82,18,14) if t<20 else q[6]),(-84 if t<24 else -68,wide,back,hot,ang))
def build(k):
    o={};basic(k,o)
    {IK:paintjet,AX:skater,BF:sub,KT:kite,LY:solo,VT:drum}[k](o)
    if k in (AX,VT):rail(k,o)
    return o
