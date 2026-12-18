"""关底与街头战斗动作。按模拟帧分别组织预告、有效段和可追空档。"""
from city import *
import impact,moves
# Default frame lengths are replaced by the current tuning snapshot before export.
times={'Hook':(48,14,60),'Cut':(56,10,55),'AnchorHook':(52,15,63),'AnchorSlam':(47,10,62),'TwinWave':(50,52,58),'TwinCut':(51,9,62),'ZeroRing':(52,12,64),'ZeroCut':(47,10,62),'ZeroRush':(42,17,58)}
second=26
pause=16
follow=28
reverse=34
threats={HK:['Hook'],CT:['Cut'],AN:['AnchorHook','AnchorSlam'],TW:['TwinCut','TwinWave'],ZE:['ZeroRing','ZeroCut','ZeroRush']}
def loadtimes(source):
    global second,pause,follow,reverse
    for n,r in source.items():
        if n in times: times[n]=tuple(r)
    second,pause,follow,reverse=source['beat']
def animate(anim,name,n,keys,step=5,loop=False):
    frames={}
    for (a,q),(b,p) in zip(keys,keys[1:]):
        assert b>a,(name,a,b)
        frames[a]=q
        m=max(1,round((b-a)/step))
        for j in range(1,m):
            t=a+round(j*(b-a)/m)
            frames[t]=mix(q,p,(t-a)/(b-a))
    if keys[-1][0]<n: frames[keys[-1][0]]=keys[-1][1]
    assert 0 in frames and max(frames)<n,(name,n,frames.keys())
    anim[name]=(n,loop,frames)
def setp(p,**opts):
    return adjust(p[:11],**opts)+p[11:]
def shield(p):
    x,y,lean,tilt,l,f,a,b,fl,slip,hurt=p[:11]
    low=lean>38 and y<72
    return strain(adjust(p,x=x-4,y=y-(1 if low else 4),body=lean-(2 if low else 7),
         gaze=tilt-15,a=adjust_arm(a,-2,-2),b=adjust_arm(b,4,-3),swing=fl-11,hurt=1,drop=0),.07,.97,-2,6,.68)
def walk_and_hurt(k,out):
    model=physical[k]; q=base(k)
    x,y,lean,tilt,l,f,a,b,*_=q
    low=setp(q,y=y-5,body=lean+5,gaze=tilt+7,swing=-8,a=adjust_arm(a,-1,6),b=adjust_arm(b,3,-4))
    high=setp(q,y=y+2,body=lean-2,gaze=tilt-4,swing=10,a=adjust_arm(a,3,-6),b=adjust_arm(b,-5,3))
    animate(out,'Idle',60,[(0,q),(10,low),(21,high),(34,q),(42,low),(51,high),(60,q)],6,True)
    n,span,tiltA,tiltB={HK:(40,40,26,27),CT:(42,42,16,29),AN:(54,44,14,17),TW:(39,42,23,35),ZE:(48,41,8,14)}[k]
    steps=[]
    for j in range(13):
        t=j/12
        def foot(s):
            s%=1
            if s<.5:return (span*(1-4*s),0,0)
            r=(s-.5)*2
            return(-span*cos(pi*r),-18*sin(pi*r),15*sin(tau*r)+6*sin(pi*r))
        z=cos(tau*t)
        body=lean+6-3*z if k!=ZE else lean+2*z
        p=setp(q,y=y-4-4*sin(t*tau*2+.3),body=body,gaze=tilt+3*cos(t*tau*2),l=foot(t),r=foot(t+.5),
             a=adjust_arm(a,tiltA*z,9*z),b=adjust_arm(b,-tiltB*z,-19*z),swing=-3+9*sin(t*tau*2))
        steps.append((round(n*t),p))
    animate(out,'Walk',n,steps,5,True)
    src=moves.create(model);src.update(impact.r(model))
    ref=neutral(model)
    def fit(p,name):
        if p==ref:return q
        x2,y2,lean2,gaze,l2,f2,a2,b2,fl,drop,h=p[:11]
        if k in (AN,ZE) and f2[2]>10:f2=(f2[0],f2[1]-4,f2[2])
        prone=y2<60 and lean2<-48
        sy=(y/ref[1]) if not prone else 1
        if model==BA and k==HK:sy=1
        def feet(z,far):
            return (z[0]*min(1.1,sy),z[1]*sy,z[2])
        hit=drop if k in boss else 0
        if k==AN and (name.startswith('Hurt') or name in ('AirHit','AirHit2','Scoop','Launch','Fall','Smash','Spin','Rebound','Down')):hit=1
        if k in (HK,AN,CT) and (lean2>0 and y2<72 or prone):
            a2=F(a2[0],min(35,a2[1]),-20)
        if k==ZE and prone:y2+=14
        if k==TW and prone:y2+=1
        if k==AN and prone:y2+=9
        return setp(p,y=y2*sy,l=feet(l2,1),r=feet(f2,0),a=a2,drop=hit)
    for name in ('Jump','Launch','Spin','Fall','Hurt','HurtJab','HurtElbow','HurtKick','HurtRush','HurtHeavy','Scoop','AirHit','AirHit2','Smash','Rebound','Down','Out'):
        if name=='Out' and k in boss:continue
        count,loop,fr=src[name]
        out[name]=(count,loop,{t:fit(p,name) for t,p in fr.items()})
    if k not in boss:return
    animate(out,'Armored',6,[(0,shield(q)),(2,shield(high)),(4,low),(5,q)])
    # Guard has gone. Collapse the two identifying shapes separately from the damage flinch.
    s=setp(q,x=-8,y=y-8,body=-32,gaze=-48,a=hand(-22,-41,-51),b=hand(195,218,211),swing=29,drop=.43,hurt=1)
    o=setp(s,x=-11,y=y-13,body=-14,gaze=-31,a=hand(7,-20,-18),b=hand(173,184,198),swing=-17,drop=.77)
    bad=setp(q,x=-9,y=y-17,body={AN:29,TW:38,ZE:57}[k],gaze=51,a=F(58,33,-11),b=hand(104,78,68),swing=13,drop=1,hurt=1)
    weak=setp(bad,y=y-20,gaze=61,body=bad[2]+6,b=hand(98,76,73),swing=-6)
    animate(out,'Break',54,[(0,s),(5,o),(12,setp(o,body=5,gaze=15,swing=-23,drop=1)),(19,bad),(27,weak),(38,bad),(53,weak)],5)
    animate(out,'Broken',32,[(0,bad),(12,weak),(26,bad),(32,bad)],6,True)
    # Never let a victory tableau share the vulnerable stance.
    last=setp(o,body=-9,gaze=10,a=hand(10,-52,-45),b=hand(125,27,-23),swing=18,drop=1)
    knee=setp(bad,x=-17,y=56,l=(39,-3,-1),r=(-48,-17,19),a=F(45,23,-3),b=hand(80,36,21),body=28,gaze=32)
    if k==AN:
        beg=setp(last,x=-17,body=16,gaze=-18,a=F(1,-27,-44),b=hand(141,35,6),swing=-14)
        loss=setp(knee,y=49,body=47,gaze=61,a=F(34,10,-13),b=F(73,27,17),swing=10,drop=1.44)
    if k==TW:
        beg=setp(last,body=-16,a=two(-22,-71,-69),b=two(223,264,237),swing=21)
        loss=setp(knee,body=55,y=43,gaze=78,a=hand(30,14,-4),b=hand(74,8,3),l=(67,-4,-23),r=(-20,-5,21),drop=1.8,swing=-16)
    if k==ZE:
        beg=setp(q,y=108,body=-12,gaze=-29,a=hand(-39,-59,-23),b=hand(199,219,222),swing=-17,drop=.8,hurt=1)
        loss=setp(knee,y=51,body=54,gaze=74,a=hand(36,9,8),b=hand(66,12,9),drop=2,swing=-4)
    last2=setp(loss,y=loss[1]+4,gaze=loss[3]-12,swing=21,drop=loss[9]-.22)
    animate(out,'Out',74,[(0,s),(8,o),(16,last),(24,beg),(32,setp(beg,gaze=beg[3]-8,swing=3)),(40,knee),(46,loss),(51,last2),(58,loss),(73,loss)],5)
def collision(k,out):
    q=base(k) if k in cast else neutral(k)
    x,y,lean,tilt,l,f,a,b,*_=q
    drop=1 if k in boss+(DJ,) else 0
    start=setp(q,y=y+7,x=-10,body=-46,gaze=-73,l=(48,-16,-12),r=(-26,-18,29),a=hand(35,-38,-44),b=hand(151,101,109),swing=26,drop=drop,hurt=1)
    thrown=setp(start,y=y+4,x=-13,body=-74,gaze=-97,l=(66,-48,-17),r=(41,-19,7),a=hand(2,-12,-16),b=hand(99,3,9),swing=-47)
    trail=setp(thrown,body=-63,gaze=-68,l=(72,-60,-33),r=(33,-25,7),b=hand(94,35,44),swing=-65)
    # The same compression works against a street lock or another actor.
    wall=strain(setp(start,x=9,y=y-8,body=-9,gaze=4,l=(49,-38,-43),r=(15,-21,21),a=hand(-17,-76,-71),b=hand(72,49,17),swing=-41),.26,.76,-8,19,1)
    snap=setp(wall,y=y-14,body=16,gaze=28,a=hand(9,-31,-37),b=hand(47,15,8),swing=36)
    spring=setp(start,x=8,body=49,gaze=63,a=hand(67,20,11),b=hand(149,113,128),l=(16,-22,24),r=(-51,-22,39),swing=17)
    tuck=setp(spring,body=23,gaze=15,a=hand(25,-20,-21),b=hand(144,149,165),l=(51,-51,-31),r=(-17,-27,18),swing=-29)
    bump=setp(start,body=-19,gaze=-29,l=(25,-17,-21),r=(-35,-5,7),a=hand(4,-12,-21),b=hand(189,211,237))
    animate(out,'Flung',26,[(0,start),(3,thrown),(7,trail),(13,thrown),(20,trail),(25,thrown)],5)
    animate(out,'Collision',18,[(0,wall),(2,snap),(5,spring),(9,tuck),(13,bump),(17,start)],5)
    animate(out,'Crash',18,[(0,bump),(3,start),(7,trail),(12,thrown),(17,trail)],5)

