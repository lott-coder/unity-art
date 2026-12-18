"""Pose keys for 60 Hz battle. Angles are clockwise. No world displacement in the art."""
from ink import *
def adjust(q,**changes):
    names='x y body gaze l r a b swing drop hurt'.split()
    return tuple(changes.get(a,b) for a,b in zip(names,q))
def mix(a,b,u):
    if isinstance(a,tuple):return tuple(mix(i,j,u) for i,j in zip(a,b))
    if isinstance(a,str):return b if u>=.5 else a
    return a+(b-a)*u
def armkey(a,b,c=None,mode='fist'):
    return (a,b,c if c!=None else b,mode)
def cue(a,b,c=None):
    return armkey(a,b,c,'cue')
def hand(a,b,c=None):
    return armkey(a,b,c,'reach')
def two(a,b,c=None):
    return armkey(a,b,c,'two')
F=armkey
def create(k):
    anim={}
    def keys(name,n,items,step=4,loop=False):
        assert items[0][0]==0 and items[-1][0]<=n
        frames={}
        for (t,po),(end,nxt) in zip(items,items[1:]):
            span=end-t
            assert span>0
            frames[t]=po
            count=max(1,round(span/step))
            for j in range(1,count):
                at=t+round(span*j/count)
                u=(at-t)/span
                frames[at]=mix(po,nxt,u)
        if items[-1][0]<n: frames[items[-1][0]]=items[-1][1]
        anim[name]=(n,loop,frames)
    q=neutral(k)
    def p(**opts):return adjust(q,**opts)
    x,y,lean,gaze,l,r,a,b,*_=q
    fl=1 if k in (SK,TR) else .74
    h=(1 if k==DJ else 0)
    low=p(x=-3,y=y-6,body=lean+5,gaze=gaze+5,a=adjust_arm(a,6,-7),b=adjust_arm(b,8,-6),swing=-9)
    high=p(x=2,y=y+2,body=lean-2,gaze=gaze-3,a=adjust_arm(a,-5,1),b=adjust_arm(b,-4,-9),swing=9)
    keys('Idle',60,[(0,q),(9,low),(18,high),(31,q),(38,adjust(low,gaze=gaze+2,swing=-5)),(48,adjust(high,gaze=gaze+3,swing=7)),(60,q)],5,True)
    if k==SK:
        coast=p(x=-3,y=60,body=32,gaze=8,l=(20,0,0),r=(-27,0,0),a=F(62,-52,-30),b=F(144,87,74),swing=-14)
        push=adjust(coast,x=2,y=56,body=36,r=(-54,-4,8),b=F(170,147,128),swing=6)
        fold=adjust(coast,x=5,y=63,body=29,r=(-36,-17,28),b=F(147,85,45),swing=12)
        keys('Walk',36,[(0,coast),(9,push),(18,fold),(28,adjust(coast,r=(-20,-3,6),b=F(117,13,-20))),(36,coast)],4,True)
    else:
        n={BA:52,TR:46,DJ:44}[k]
        # step length = half a walk cycle at full approach velocity
        d={BA:41,TR:46,DJ:48}[k]
        samples=[]
        for t in [i*n/12 for i in range(13)]:
            phase=t/n
            u=cos(phase*tau)
            def step(u):
                u%=1
                if u<.5:return (d*(1-4*u),0,0)
                z=(u-.5)*2
                return (-d*cos(pi*z),-18*sin(pi*z),16*sin(pi*z*2)+6*sin(pi*z))
            hip=y-4-4*sin(phase*tau*2+.34)
            stride=p(y=hip,body=lean+5-3*u,gaze=gaze+3*cos(phase*tau*2),l=step(phase),r=step(phase+.5),
                     a=adjust_arm(a,23*u,16*u),b=adjust_arm(b,-27*u,-22*u),swing=-3+8*sin(phase*tau*2))
            samples.append((round(t),stride))
        keys('Walk',n,samples,5,True)
    hurt=p(x=-9,y=y-7,body=-19,gaze=-43,a=hand(80,35,11),b=hand(142,81,65),swing=-25,hurt=1)
    snap=adjust(hurt,body=-29,x=-6,gaze=-54,b=hand(158,118,124),swing=9)
    stagger=p(x=-12,y=y-16,body=21,gaze=28,a=hand(45,2,21),b=F(135,19,-7),swing=-12)
    keys('Hurt',25,[(0,snap),(4,hurt),(12,stagger),(19,low),(24,q)],4)
    crooked=adjust(stagger,x=-13,y=y-17,body=42,gaze=55,a=hand(58,48,43),b=hand(134,55,58),hurt=1,drop=h)
    armsout=adjust(snap,x=-10,y=y-13,body=-21,gaze=-32,a=hand(3,-31,-45),b=hand(190,209,231),hurt=1,drop=h*.62)
    broken=adjust(crooked,body=33,y=y-15,gaze=40,swing=8,b=hand(104,69,57))
    keys('Break',54,[(0,adjust(snap,drop=h*.22)),(6,armsout),(14,adjust(armsout,gaze=11,body=1,drop=h)),(21,crooked),(31,broken),(44,crooked),(53,broken if k==DJ else low)],4)
    keys('Broken',32,[(0,broken),(12,crooked),(24,adjust(broken,gaze=37)),(32,broken)],5,True)
    # Positive drive jump has a high knee, a fixed gaze and a raised fist.
    jump=p(y=y-2,body=22,gaze=-6,l=(24,-47,-8),r=(-47,-16,36),a=F(5,-90,-86),b=F(151,117,90),swing=-32)
    keys('Jump',21,[(0,low),(4,p(y=y+4,body=5,gaze=-19,a=F(29,-36,-46),b=F(153,82,63))),(11,jump),(20,adjust(jump,gaze=5,body=28,r=(-39,-24,20)))],3)
    # Launch root follows gameplay Z, limbs swing back. No baked parabola.
    launched=p(y=y+8,body=-45,gaze=-69,l=(42,-23,3),r=(-20,-22,43),a=hand(69,8,-30),b=hand(168,93,74),swing=-44,hurt=1,drop=h)
    apex=adjust(launched,y=y+(16 if k==DJ else -1),body=-66,gaze=-80,l=(62,-48,-28),r=(14,-19,32),a=hand(-12,-24,-42),b=hand(162,154,145),swing=-20)
    keys('Launch',22,[(0,adjust(snap,drop=h)),(5,launched),(13,adjust(launched,gaze=-79,swing=-35)),(21,apex)],4)
    fall=adjust(apex,y=y+(13 if k==DJ else -6),body=-75,gaze=-63,l=(65,-71,-38),r=(47,-20,17),a=hand(-36,-78,-59),b=hand(184,222,247),swing=9)
    keys('Fall',20,[(0,apex),(10,fall),(19,adjust(fall,gaze=-76,l=(56,-87,-55),b=hand(203,236,260),swing=14))],5)
    spin=adjust(launched,y=y+73,body=-135,gaze=-120,l=(29,-y-65,-100),r=(58,-y-17,-75),a=hand(50,70,68),b=hand(148,126,133),swing=32)
    keys('Spin',11,[(0,launched),(4,apex),(8,spin),(10,adjust(spin,y=y+101,body=-171,gaze=-150,r=(48,-y-47,-100)))],2)
    # Back-down pose and heel-first kip. Use a heavier floor offset for the speaker boxes.
    height={BA:46,DJ:50,TR:36,SK:35}[k]
    floor=p(x=1,y=height,body=-89,gaze=-79,l=(62,-8,-59),r=(48,-5,-46),a=F(-7,-11,-11),b=hand(182,214,217) if k==BA else hand(174,202,208),swing=-48,drop=h,hurt=1)
    recline=adjust(floor,y=height+7,body=-65,gaze=-46,b=hand(160,202,186),a=F(17,-54,-28),l=(69,-29,-31),swing=-38)
    roll=adjust(floor,y=height+5,body=-21,gaze=4,l=(40,-2,0),r=(-17,0,0),a=hand(2,-8,-9),b=F(151,4,6),hurt=0,swing=-6)
    rise=p(y=y-21,x=-7,body=38,gaze=19,a=F(44,-9,-27),b=F(131,49,50),swing=-9)
    keys('Down',28,[(0,floor),(5,recline),(10,floor),(14,floor),(16,adjust(mix(floor,roll,.4),b=hand(171,147,145))),(19,roll),(23,rise),(27,low)],3)
    keys('Out',28,[(0,snap),(5,launched),(9,apex),(14,floor),(19,recline),(25,floor)],3)
    if k in (BA,DJ):
        keys('Armored',6,[(0,adjust(low,x=-6,gaze=gaze-17,a=adjust_arm(a,-2,4),b=adjust_arm(b,-7,-8))),(2,low),(5,q)],2)
    if k==SK:
        wind=p(x=-16,y=41,body=40,gaze=9,a=F(44,-50,-60),b=F(175,155,161),swing=-6)
        spring=adjust(wind,x=-8,y=43,gaze=4,body=46,swing=16,b=F(186,166,158))
        drive=p(x=12,y=46,body=57,gaze=19,a=F(111,158,147),b=F(39,-158,-154),r=(-55,-4,5),l=(21,0,0),swing=12)
        speed=adjust(drive,y=49,body=51,gaze=10,swing=-4,b=F(33,-151,-147),r=(-37,-15,22))
        keys('RushWindup',31,[(0,low),(9,wind),(21,adjust(wind,gaze=-5,x=-18,swing=10)),(27,spring),(30,adjust(spring,x=7,b=F(108,62,36)))],4)
        keys('RushActive',16,[(0,drive),(5,speed),(10,adjust(speed,y=46,swing=8)),(15,drive)],3)
        brake=p(x=-9,y=44,body=-11,gaze=-9,l=(41,-2,-11),r=(-30,0,0),a=hand(17,-18,-32),b=hand(163,133,142),swing=43)
        keys('Recovery',49,[(0,drive),(5,adjust(drive,x=20,body=63,b=hand(34,14,8))),(12,brake),(21,adjust(brake,y=49,swing=-15)),(34,low),(48,q)],4)
    if k==BA:
        guard=p(y=63,x=-7,body=14,gaze=5,a=F(47,-79),b=F(49,-58),swing=-7)
        keys('Guard',52,[(0,low),(6,guard),(13,adjust(guard,y=60,body=18,gaze=8)),(25,guard),(38,adjust(guard,gaze=-3,y=65)),(51,guard)],5)
        keys('Block',3,[(0,adjust(guard,x=-13,body=3,gaze=-5)),(1,adjust(guard,x=-11,y=59)),(2,guard)],1)
        hammer=p(x=-10,y=76,body=-16,gaze=0,a=F(-27,-87),b=F(-111,-52))
        over=adjust(hammer,x=0,y=79,body=-8,a=F(-49,-78),b=F(-84,-56))
        slam=p(x=12,y=53,body=54,gaze=28,a=F(37,54),b=F(47,42))
        keys('HammerWindup',49,[(0,guard),(10,adjust(guard,x=-14,y=55,a=F(62,-45),b=F(66,-33))),(19,p(a=F(12,-83),b=F(-24,-89))),(29,hammer),(40,over),(44,adjust(over,x=9,body=13,gaze=15)),(48,adjust(over,x=13,y=61,body=36,a=F(-11,8),b=F(-5,-31)))],4)
        keys('HammerActive',9,[(0,slam),(3,adjust(slam,y=51,gaze=38)),(8,slam)],3)
        keys('Recovery',66,[(0,slam),(9,adjust(slam,gaze=36)),(19,adjust(slam,x=7,body=46,a=F(41,52),b=F(37,42))),(31,p(y=58,body=32,gaze=30,a=F(60,30),b=F(87,44))),(47,low),(65,q)],6)
    if k==TR:
        sight=p(x=-7,y=84,body=22,gaze=15,a=cue(43,20,20),b=F(139,22,-12),swing=-11)
        lock=adjust(sight,x=-14,y=74,body=29,gaze=12,a=cue(15,15,21),b=F(105,-31,-38),swing=3)
        wave=p(x=9,y=66,body=51,gaze=6,a=hand(32,18,11),b=hand(141,92,121),swing=19)
        blast=adjust(wave,x=-8,y=69,body=43,gaze=2,b=hand(151,84,102),swing=6)
        keys('WaveWindup',57,[(0,q),(10,sight),(23,lock),(34,adjust(lock,x=-17,gaze=6,swing=11)),(46,adjust(lock,gaze=15,swing=-4)),(53,adjust(lock,x=-19,body=35,y=71)),(56,adjust(wave,x=-9,a=cue(25,16,12)))],5)
        keys('WaveActive',57,[(0,wave),(5,blast),(10,adjust(blast,x=-16,gaze=-2)),(18,blast),(31,adjust(blast,swing=13,x=0)),(47,blast),(56,adjust(blast,swing=11))],5)
        keys('Recovery',49,[(0,blast),(10,adjust(blast,body=36,a=hand(66,29,13),b=hand(122,78,99),gaze=16)),(22,stagger),(36,low),(48,q)],5)
    if k==DJ:
        drop(keys,p,q,low,snap,crooked,broken)
    return anim

def adjust_arm(p,x,y):
    return (p[0]+x,p[1]+y,p[2]+y,p[3])


def drop(keys,p,q,low,snap,crooked,broken):
    star=p(x=3,y=99,body=-7,gaze=-12,a=two(4,-57,-61),b=F(125,36,26),swing=8)
    keys('Frenzy',38,[(0,star),(7,adjust(star,x=1,y=89,gaze=4,a=two(14,-50,-53),swing=-8)),(17,star),(27,adjust(star,y=91,gaze=-3,b=F(139,39,37),swing=-9)),(38,star)],4,True)
    conduct=p(x=-9,y=97,body=-16,gaze=-15,a=cue(-35,-85,-82),b=hand(145,168,183),swing=-7)
    hold=adjust(conduct,x=-13,y=99,body=-19,gaze=4,a=cue(-50,-73,-81),b=hand(156,163,173),swing=14)
    point=p(x=12,y=75,body=38,gaze=9,a=cue(-1,5,8),b=F(153,119,111),swing=22)
    sweep=adjust(point,y=81,body=27,a=cue(-12,8,10),swing=4)
    keys('TrackWindup',57,[(0,q),(11,p(x=-4,y=85,a=cue(35,-6,-15),b=hand(143,89,112))),(22,conduct),(34,hold),(46,adjust(hold,y=93,gaze=9,b=hand(172,172,182),swing=-3)),(52,adjust(hold,x=1,body=-10,a=cue(-47,-55,-46))),(56,p(x=9,y=89,body=24,a=cue(-20,-14,-18),b=hand(168,126,104)))],4)
    keys('TrackActive',9,[(0,point),(3,adjust(point,x=16,y=73,gaze=13)),(8,sweep)],3)
    arc=p(x=-7,y=91,body=-6,gaze=-12,a=hand(-42,-90,-115),b=hand(-122,-78,-65),swing=-7)
    rear=adjust(arc,x=-13,y=98,body=-18,gaze=9,a=hand(-44,-101,-135),b=hand(-149,-124,-98),swing=12)
    slam=p(x=10,y=55,body=61,gaze=35,a=hand(31,49,13),b=hand(59,58,19),swing=22)
    land=adjust(slam,x=5,y=59,gaze=26,body=55,swing=11)
    keys('QuakeWindup',46,[(0,q),(7,p(y=78,body=18,gaze=11,a=hand(31,44,33),b=hand(71,17,28))),(14,p(a=hand(-5,-34,-41),b=hand(10,-25,-36),swing=14)),(23,arc),(34,rear),(39,adjust(arc,x=5,y=97,gaze=18)),(43,p(x=8,y=85,body=33,a=hand(-5,-4,11),b=hand(-42,-54,-40))),(45,adjust(slam,y=72,a=hand(20,26,22),b=hand(24,19,22)))],3)
    keys('QuakeActive',9,[(0,slam),(3,adjust(slam,gaze=44)),(8,land)],3)
    # Feint is still loaded. Keep the elbow above the head, hand signal open and heels planted.
    fake=p(x=-7,y=78,body=17,gaze=7,a=two(-27,-60,-68),b=F(145,43,14),swing=-7)
    count=adjust(fake,x=-11,y=89,body=-12,gaze=-4,a=two(-42,-80,-85),b=F(145,14,-6),swing=8)
    keys('Feint',16,[(0,fake),(4,count),(10,adjust(count,gaze=7)),(15,adjust(count,gaze=0,y=86,swing=-3))],3)
    signal=adjust(count,x=-16,body=-22,a=two(-42,-75,-67),b=cue(148,111,106))
    slash=adjust(point,x=9,y=74,body=37,a=two(-10,-1,9),b=cue(45,8,8),swing=29)
    keys('SecondTrackWindup',26,[(0,count),(7,signal),(15,adjust(signal,gaze=12,a=two(-27,-44,-48))),(20,adjust(signal,x=6,body=22,b=cue(75,44,29))),(25,adjust(slash,body=29,a=two(-17,-3,6),b=cue(22,28,17)))],3)
    keys('SecondTrackActive',9,[(0,slash),(3,adjust(slash,body=41,b=cue(38,2,9))),(8,sweep)],3)
    pound=adjust(rear,body=-10,gaze=8,a=two(-45,-95,-115),b=F(-92,-85,-76))
    heavy=adjust(slam,x=7,gaze=42,a=F(33,51),b=F(58,56))
    keys('SecondQuakeWindup',26,[(0,count),(6,adjust(count,a=two(-37,-88,-86),b=F(87,-42,-56))),(13,adjust(pound,b=F(-67,-94,-86))),(18,pound),(23,adjust(arc,body=32,a=F(14,5),b=F(-31,-40))),(25,adjust(heavy,y=73,b=F(29,32)))],3)
    keys('SecondQuakeActive',9,[(0,heavy),(4,adjust(heavy,y=56,gaze=37)),(8,land)],3)
    slump=p(y=71,body=38,gaze=34,a=hand(61,78,95),b=hand(126,73,96),swing=-6)
    for start,name in ((sweep,'TrackRecovery'),(land,'QuakeRecovery')):
        keys(name,70,[(0,start),(12,adjust(start,gaze=27,swing=-8)),(23,slump),(37,adjust(slump,gaze=12,body=30,swing=12)),(52,low),(69,q)],6)
    keys('Recovery',70,[(0,slump),(9,adjust(slump,gaze=43,swing=6)),(27,slump),(43,adjust(slump,gaze=19,body=25)),(56,low),(69,q)],5)
    # His last attempt to cue the next bar goes limp; the cans slide off and stay on the pavement.
    lost=p(x=-8,y=85,body=-18,gaze=-27,a=hand(-29,-29,-31),b=hand(144,165,178),drop=.52,hurt=1)
    plead=p(x=-15,y=58,body=18,gaze=4,l=(33,-2,0),r=(-53,-17,34),a=cue(-4,-22,-31),b=hand(92,63,34),swing=-16,drop=1,hurt=1)
    kneel=adjust(plead,x=-18,y=51,body=39,gaze=44,a=hand(28,25,10),b=hand(71,40,24),swing=13,drop=1.5)
    bowed=adjust(kneel,x=-20,y=42,body=60,gaze=71,a=hand(30,35,8),b=hand(74,22,14),swing=-10,drop=2)
    keys('Out',74,[(0,adjust(snap,drop=.17)),(8,lost),(15,adjust(lost,gaze=3,body=-8,drop=.8)),(23,plead),(32,adjust(plead,a=hand(-9,-14,-20),gaze=-8)),(40,kneel),(47,bowed),(54,adjust(bowed,gaze=57,body=54,drop=1.96)),(63,bowed),(73,adjust(bowed,gaze=76,swing=-8))],4)

