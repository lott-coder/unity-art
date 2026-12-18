"""海岸赛会。关键点用60Hz的实际行动刻。"""
from sun_ink import *
import moves,impact,city_motion,json
schedule={'SkipWheel':(46,60,48),'FlagPress':(48,10,52),'HelioRoll':(50,44,58),'HelioEclipse':(68,10,60),'HelioFlare':(46,10,66)}
gap=18
def load(project):
    cfg=project/'Assets/Resources/Backbeat/Config'
    h={r['id']:r for r in json.loads((cfg/'tbhazard.json').read_text(encoding='utf-8-sig'))}
    mixdata={r["id"]:r["value"] for r in json.loads((cfg/"tbmix.json").read_text(encoding="utf-8-sig"))}
    assert mixdata["WheelOut"]==24 and mixdata["HelioFollow"]==gap
    for i,k in enumerate(schedule):
        assert k in h,k
        if k in h:
            row=h[k]; times=tuple(row[x] for x in ('windup','active','recovery'))
            assert times[:2]==schedule[k][:2],(k,times)
            schedule[k]=times
    return dict(schedule,ReturnTiming=[24,12,24],Gap=gap,Loaded=[k for k in schedule if k in h])
def pitch(p,a,b,c=0):return (p[0]+a,p[1]+b,p[2]+c,p[3])
def armor(item):
    q,d=item
    x,y,l,g,left,right,a,b,fl,drop,h=q[:11]
    return strain(setp(q,x=x-3,y=y-2,body=l-6,gaze=g-14,swing=fl-9,hurt=1),.07,.965,-3,5,.72),d
def shared(k,out):
    q=start(k);d=rig(k)
    x,y,l,g,left,right,a,b,fl,*_=q
    def at(**changes):return setp(q,**changes)
    def drift(z):
        if k==SKP:return (-16+z*9,1,0,1,0)
        if k==FLG:return (-102+z*4,.76+.08*z,0,1,0)
        return (z*13,1,0,.94,z*2)
    rest=(q,d)
    low=(at(body=l+4,gaze=g+5,y=y-4,swing=12,a=pitch(a,-4,11,8),b=pitch(b,5,-4,-7)),drift(1))
    high=(at(body=l-3,gaze=g-4,y=y+3,swing=-12,a=pitch(a,2,-6),b=pitch(b,-3,6,6)),drift(-1))
    animate(out,'Idle',60,[(0,rest),(9,low),(18,high),(30,rest),(39,low),(48,high),(60,rest)],5,True)
    steps=[]
    n=36 if k==SKP else 44 if k==FLG else 50
    for i in range(13):
        t=i/12; z=cos(t*tau)
        def foot(s):
            s%=1;span=42 if k==SKP else 38
            if s<.5:return (span*(1-4*s),-3 if k==SKP else -1,0)
            v=(s-.5)*2
            return (-span*cos(pi*v),-3-(10 if k==SKP else 18)*sin(pi*v),12*sin(tau*v)+4*sin(pi*v))
        steps.append((round(n*t),(at(body=l+(11 if k==SKP else 5)-3*z,y=y-5-4*sin(2*t*tau+.2),gaze=g+4*z,l=foot(t),r=foot(t+.5),a=pitch(a,14*z,10*z,-7*z),b=pitch(b,-11*z,-9*z,5*z),swing=-6+15*z),drift(z))))
    animate(out,'Walk',n,steps,5,True)
    model={SKP:SK,FLG:TR,HEL:DJ}[k]
    src=moves.create(model);src.update(impact.r(model));extra={};city_motion.collision(model,extra);src.update(extra)
    ratio=y/neutral(model)[1]
    def fit(pose,name,t):
        x0,y0,l0,g0,lf,rt,u,w,swing,loss,h=pose[:11]
        prone=y0<65 and l0<-38
        jump=name in ('AirHit','AirHit2','Jump','Launch','Spin','Fall','Smash','Rebound','Flung','Collision','Crash','Scoop')
        y0=y0*ratio if not prone else y0+(10 if k==HEL else 6)
        if k==SKP:
            lf=(lf[0],lf[1]-3,lf[2]);rt=(rt[0],rt[1]-3,rt[2])
            gear=(-24+.5*swing,1,0,1,0)
            if not jump and y0<64:u=F(18,-23,-9)
            if prone:u=F(12,-25,-30)
            if l0<-42:x0+=14
        if k==FLG:
            gear=(-55+min(6,swing*.37),.32 if jump else .44,0,1,0)
            if name=="Down" and t==19:
                w=F(149,13,9);gear=(-82,.36,0,1,0)
            elif prone:
                w=F(32,-11,-4);gear=(-4,.22,0,1,0)
            elif l0<-38:
                w=F(95,7,10);gear=(-40,.38,0,1,0)
            elif l0>22:
                w=F(128,79,0);gear=(-105,.41,0,1,0)
            else:
                w=F(121+min(10,.11*swing),71,8);gear=(-92+.43*swing,.49,0,1,0)
        if k==HEL:
            if prone:x0+=14
            if jump and l0<-40:x0+=15
            gear=(swing, .86,.85,.24 if prone else .59,38 if prone else 26)
        return setp(pose,x=x0,y=y0,a=u,b=w,l=lf,r=rt,drop=1 if k==HEL else 0,hurt=1),gear
    for name in 'Jump Launch Spin Fall Hurt HurtJab HurtElbow HurtKick HurtRush HurtHeavy Scoop AirHit AirHit2 Smash Rebound Down Flung Collision Crash'.split():
        n,loop,keys=src[name]
        out[name]=n,loop,{t:fit(pose,name,t) for t,pose in keys.items()}
    if k!=HEL:
        n,loop,keys=src['Out']
        out['Out']=n,loop,{t:fit(pose,'Out',t) for t,pose in keys.items()}
        return
    animate(out,'Armored',6,[(0,armor(rest)),(2,armor(high)),(4,low),(5,rest)])
    snapped=(at(x=-7,y=81,body=-29,gaze=-46,a=hand(0,-31,-28),b=hand(167,185,193),swing=-17,drop=.8,hurt=1),(13,.89,1.25,.8,7))
    bow=(at(x=-6,y=76,body=32,gaze=51,a=hand(61,64,63),b=hand(121,75,71),swing=8,drop=1,hurt=1),(27,.9,.9,.53,39))
    stagger=(setp(bow[0],y=71,gaze=62,body=41,swing=-3),(23,.89,.83,.46,42))
    knee=(setp(bow[0],x=-7,y=53,gaze=41,body=43,a=F(52,34,11),b=hand(117,61,64),r=(-34,-9,17)),(8,.94,1.1,.28,45))
    floor=(setp(knee[0],x=-10,y=43,body=67,gaze=81,a=F(31,8,4),b=hand(92,24,11),drop=1.45),(0,1,1.52,.135,52))
    animate(out,'Break',54,[(0,snapped),(5,(setp(snapped[0],body=-15,gaze=-19),snapped[1])),(13,bow),(22,stagger),(36,bow),(53,stagger)])
    animate(out,'Broken',36,[(0,bow),(10,stagger),(23,bow),(36,bow)],6,True)
    animate(out,'Out',72,[(0,snapped),(6,bow),(11,knee),(16,floor),(19,(setp(floor[0],y=45,gaze=63),floor[1])),(23,floor),(39,floor),(71,floor)],4)
def skip(out):
    q=start(SKP);d=rig(SKP);base=(q,d)
    def m(theta,hold=1,**kw):return setp(q,**kw),(theta,hold,0,1,0)
    n,a,r=schedule['SkipWheel']
    mark=m(-46,body=14,y=74,gaze=-7,a=F(18,-36,-36),b=cue(104,-10,-15),swing=-13)
    load=m(-124,x=-11,body=6,y=56,gaze=6,l=(51,-3,0),r=(-39,-3,0),a=F(117,91,5),b=cue(58,-22,-2),swing=24)
    wind=m(-163,x=-16,body=-3,y=52,gaze=1,l=(58,-3,0),r=(-44,-3,0),a=F(154,141,156),b=hand(31,-13,-6),swing=17)
    whip=m(-8,x=4,body=36,y=56,gaze=5,l=(55,-3,0),r=(-47,-3,0),a=F(73,37,26),b=F(142,121,134),swing=-25)
    send=m(0,0,x=15,body=56,y=45,gaze=15,l=(49,-3,0),r=(-51,-8,22),a=hand(36,15,11),b=hand(169,198,194),swing=-31)
    glide=m(0,0,x=11,body=42,y=55,gaze=3,a=hand(41,-4,-9),b=F(152,140),swing=-10)
    recall=m(0,0,y=73,body=9,gaze=-14,a=hand(2,-58,-77),b=cue(89,-43,-31),swing=23)
    pull=m(0,0,x=-4,y=61,body=-9,gaze=4,a=F(54,-61,-98),b=F(115,2,-20),swing=5)
    reach=m(0,0,y=50,body=36,gaze=11,a=hand(64,14,14),b=hand(157,133,136),swing=11)
    catch=m(6,y=54,body=36,gaze=16,a=F(51,11,16),b=F(152,128,107),swing=11)
    recoil=m(-17,y=50,body=23,gaze=23,a=F(75,-5,2),b=F(124,100,49),swing=-11)
    animate(out,'SkipWheelWindup',n,[(0,base),(8,mark),(14,mark),(24,load),(36,wind),(41,wind),(45,whip)],4)
    animate(out,'SkipWheelActive',a,[(0,send),(5,send),(13,glide),(23,glide),(24,recall),(31,recall),(35,(setp(recall[0],gaze=2),recall[1])),(36,pull),(40,pull),(53,reach),(59,reach)],5)
    animate(out,'SkipWheelRecovery',r,[(0,catch),(6,recoil),(15,recoil),(r-9,(setp(recoil[0],y=61,gaze=4),recoil[1])),(r-1,base)],6)
    # Return reuses Active's absolute age, including the 24/12 lead-in.
    out['SecondSkipWheelActive']=out['SkipWheelActive']
    out['Recovery']=out['SkipWheelRecovery']
def flagpress(out):
    q=start(FLG);base=q,rig(FLG)
    def f(angle,spread,**kw):return setp(q,**kw),(angle,spread,0,1,0)
    n,a,r=schedule['FlagPress']
    coil=f(-90,.82,y=86,body=4,gaze=7,a=hand(31,2),b=F(139,58),swing=-22)
    up=f(-88,1,y=103,body=-9,gaze=-19,a=cue(19,-15,-15),b=F(211,287,-28),swing=21)
    peak=f(-93,.98,y=108,body=-15,gaze=-8,a=cue(28,-4,-8),b=F(224,299,-48),swing=8)
    swing=f(-55,.93,y=87,body=7,gaze=14,a=hand(63,-3),b=F(273,333,-18),swing=-31)
    snap=f(12,.95,x=9,y=49,body=62,gaze=34,l=(48,-1,0),r=(-43,-4,8),a=F(51,19),b=F(43,22,21),swing=21)
    lean=f(2,.66,x=5,y=59,body=55,gaze=39,a=F(51,19),b=F(53,19,21),swing=4)
    rest=f(-10,.43,x=-2,y=67,body=36,gaze=28,a=hand(62,-9),b=F(73,31,6),swing=-9)
    tuck=f(-55,.39,y=83,body=11,gaze=19,a=hand(49,29),b=F(119,53),swing=13)
    animate(out,'FlagPressWindup',n,[(0,base),(6,coil),(16,up),(28,peak),(39,up),(43,peak),(47,swing)],4)
    animate(out,'FlagPressActive',a,[(0,snap),(4,snap),(9,lean)],3)
    animate(out,'FlagPressRecovery',r,[(0,lean),(9,rest),(r//2,rest),(r-11,tuck),(r-1,base)],6)
    out['Recovery']=out['FlagPressRecovery']

def marshal(out):
    q=start(HEL);base=q,rig(HEL)
    def pose(rot,w=1,h=.94,dy=0,split=0,**kw):return setp(q,**kw),(rot,w,split,h,dy)
    proud=pose(20,.92,.99,-4,.96,y=94,body=7,gaze=-9,a=cue(35,-31,-28),b=F(164,211,210),swing=18)
    chase=pose(39,.93,.94,-2,1.17,y=86,body=17,gaze=3,a=cue(47,-18,-6),b=F(151,186,209),swing=3)
    animate(out,'Frenzy',42,[(0,proud),(10,chase),(20,proud),(31,chase),(42,proud)],5,True)
    n,a,r=schedule['HelioRoll']
    call=pose(26,.88,.99,-7,y=99,body=-12,gaze=-21,a=cue(-22,-68,-84),b=F(99,-10,-68),swing=-9)
    setline=pose(50,.86,1,-3,y=83,body=19,gaze=0,a=cue(5,0,-5),b=F(134,214,207),swing=29)
    bank=pose(87,.71,1,2,x=-6,y=76,body=8,gaze=-5,l=(55,-1,0),r=(-38,-1,0),a=cue(13,-4,-5),b=F(148,224,201),swing=21)
    drive=pose(132,.56,.76,4,x=11,y=66,body=48,gaze=11,l=(53,-1,0),r=(-46,-8,16),a=hand(7,6,-8),b=hand(57,-3,-6),swing=30)
    point=pose(160,.66,.8,7,x=8,y=71,body=39,gaze=9,a=cue(23,-7,-5),b=F(68,6,6),swing=17)
    spent=pose(190,.85,.63,26,x=3,y=75,body=33,gaze=24,a=hand(58,29,37),b=F(127,82,92),swing=-7)
    animate(out,'HelioRollWindup',n,[(0,base),(9,call),(17,call),(23,setline),(35,bank),(45,bank),(49,setline)],5)
    animate(out,'HelioRollActive',a,[(0,drive),(5,drive),(14,point),(26,point),(38,(setp(point[0],y=74,gaze=16),point[1])),(43,point)],6)
    animate(out,'HelioRollRecovery',r,[(0,spent),(12,spent),(r//2,(setp(spent[0],y=71,gaze=31),spent[1])),(r-12,(setp(spent[0],gaze=9,y=88),rig(HEL))),(r-1,base)],6)
    n,a,r=schedule['HelioEclipse']
    span=pose(11,1,1,-9,y=96,body=-5,gaze=-16,a=hand(-20,-32,-35),b=hand(194,212,216),swing=-21)
    wide=pose(25,1.08,1.07,-6,y=101,body=-7,gaze=-9,a=hand(-12,-45,-58),b=hand(191,228,244),swing=9)
    close=pose(55,.84,1,-2,y=89,body=7,gaze=9,a=hand(-7,-86,-93),b=hand(164,264,265),swing=23)
    clap=pose(81,.47,1.04,-11,x=4,y=81,body=29,gaze=13,a=hand(34,-58,-84),b=hand(15,-32,-74),swing=-6)
    settle=pose(100,.57,.93,5,y=75,body=32,gaze=24,a=hand(52,-55,-74),b=hand(21,-28,-61),swing=-14)
    sleep=pose(116,.87,.67,27,y=74,body=26,gaze=34,a=F(65,58,48),b=F(112,84,74),swing=6)
    animate(out,'HelioEclipseWindup',n,[(0,base),(10,span),(21,wide),(36,span),(51,wide),(60,wide),(67,close)],6)
    animate(out,'HelioEclipseActive',a,[(0,clap),(4,clap),(9,settle)],4)
    animate(out,'HelioEclipseRecovery',r,[(0,settle),(9,sleep),(r//2,sleep),(r-13,spent),(r-1,base)],6)
    pivot=pose(120,.87,.79,11,1.27,y=87,body=-7,gaze=-24,a=F(-7,-67,-93),b=F(188,213,253),swing=19)
    animate(out,'Feint',gap,[(0,settle),(6,pivot),(13,pivot),(17,chase)],4)
    n,a,r=schedule['HelioFlare']
    crawl=pose(30,1,.53,48,y=68,body=33,gaze=8,a=F(47,27,19),b=F(107,54,40),swing=-12)
    coil=pose(76,1.1,.36,55,x=-6,y=57,body=36,gaze=-1,l=(56,-1,0),r=(-44,-1,0),a=F(76,27,11),b=F(129,121,111),swing=15)
    low=pose(102,1.03,.27,53,x=-9,y=53,body=48,gaze=6,l=(59,-1,0),r=(-47,-1,0),a=F(88,33,12),b=F(142,132,133),swing=17)
    sweep=pose(141,1.15,.19,61,x=4,y=57,body=42,gaze=19,l=(56,-1,0),r=(-56,-5,11),a=hand(41,14,4),b=hand(144,170,175),swing=-28)
    tail=pose(166,1.05,.28,51,x=6,y=57,body=48,gaze=21,l=(56,-1,0),r=(-47,-3,7),a=hand(55,13,7),b=hand(145,145,131),swing=-5)
    animate(out,'HelioFlareWindup',n,[(0,base),(10,crawl),(18,coil),(31,low),(40,low),(45,coil)],5)
    animate(out,'HelioFlareActive',a,[(0,sweep),(4,sweep),(9,tail)],4)
    animate(out,'HelioFlareRecovery',r,[(0,tail),(10,crawl),(r//2,crawl),(r-16,sleep),(r-1,base)],6)
    out['Recovery']=out['HelioRollRecovery']
    def separate(item):
        p,d=item
        r,w,s,h,y=d
        return p,(r,.9*w,max(.93,s),h,y)
    for name,(n,loop,keys) in list(out.items()):
        if name in ('Idle','Walk','Armored') or name.startswith('Helio'):
            out['Split'+name]=n,loop,{t:separate(p) for t,p in keys.items()}
    for suffix in ('Windup','Active'):
        key='HelioFlare'+suffix
        n,loop,keys=out['Split'+key]
        keys=keys.copy()
        if suffix=='Windup':keys[0]=chase
        out['Second'+key]=n,loop,keys
    for name,(n,loop,keys) in list(out.items()):
        if name.endswith(('Windup','Active','Feint')):
            out[name+'Armor']=n,loop,{t:armor(p) for t,p in keys.items()}
def build(k):
    out={}
    shared(k,out)
    {SKP:skip,FLG:flagpress,HEL:marshal}[k](out)
    return out

