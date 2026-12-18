"""R02 / hit reactions. Poses are authored at contact (ticks 0 and 1 use the same silhouette).
Root X/Y displacement, contact time and hit stop remain in the battle system.
"""
from moves import *
from pathlib import Path
from math import *
from copy import deepcopy
def strain(p,turn=0,crush=1,nod=0,hunch=0,grimace=0):
    return p[:11]+(turn,crush,nod,hunch,grimace)
def r(k):
    old=create(k)
    q=neutral(k)
    x,y,lean,gaze,l,f,a,b,*_=q
    c=1 if k==DJ else 0
    stiff={BA:.68,SK:1,TR:1.15,DJ:.82}[k]
    anim={}
    def P(turn=0,crush=1,nod=0,hunch=0,g=1,**args):
        return strain(adjust(q,drop=c,hurt=g,**args),turn,crush,nod,hunch,g)
    def K(name,n,*pairs):
        keys=dict(pairs)
        assert list(keys)==sorted(keys) and min(keys)==0 and max(keys)<n and len(keys)==len(pairs)
        anim[name]=(n,False,keys)
    def src(name,index):return list(old[name][-1].values())[index]
    def step(dx,dy,angle):
        return (l[0]+dx,l[1]-dy,angle)
    def back(dx,dy,angle):
        return (f[0]+dx,f[1]-dy,angle)
    keep=adjust(q,drop=c)
    recoil=P(.14,.96,-3,6,.25,x=-4,y=y-7,body=lean+8,gaze=11,a=adjust_arm(a,7,6),b=adjust_arm(b,-4,-13),swing=-6)
    air=src("Launch",-1)
    falling=src('Fall',-1)
    stance=src('Idle',2) if k!=DJ else src('Broken',0)
    # first punch stops at the jaw, back hand is still closed; second bumps the opposite shoulder
    jab=P(.21,.96,-3,12,x=-2,y=y-3,body=lean-10*stiff,gaze=-32,
          a=adjust_arm(a,-9,-20),b=adjust_arm(b,-7,-21),swing=-17)
    chin=P(.22,.94,-1,6,x=-5,y=y-6,body=lean-15*stiff,gaze=-43,
           a=adjust_arm(a,-13,-9),b=adjust_arm(b,10,-16),swing=9)
    tuck=P(.24,.91,-4,10,x=-5,y=y-8,body=lean+5,gaze=6,a=F(70,-4),b=F(125,8),swing=12)
    K('HurtJab',25,(0,jab),(3,chin),(6,mix(chin,tuck,.41)),(9,tuck),(13,recoil),(18,stance),(24,keep))
    second=P(.62,.87,-4,29,x=-8,y=y-11,body=lean+17,gaze=34,
             a=hand(35,-9,-17),b=F(108,0),swing=23)
    whip=P(.83,.89,-3,34,x=-10,y=y-13,body=lean+22,gaze=44,
           a=hand(12,8,22),b=F(93,2),swing=9)
    K('HurtElbow',25,(0,second),(3,whip),(6,adjust_twist(whip,.5,17)),(10,tuck),(15,recoil),(21,stance),(24,keep))
    # Hip is turned out by the kick. The front foot, not the head, goes first.
    kick=P(.84,.94,-2,-19,x=6,y=y-10,body=-21,gaze=-6,l=step(-16,26,19),
           a=hand(38,-24,-36),b=hand(153,114,98),swing=-11)
    twist=P(.72,.93,1,-26,x=7,y=y-17,body=-31,gaze=-27,l=step(-40,33,34),
            a=hand(5,-31,-46),b=hand(148,137,114),swing=18)
    stop=P(.41,.92,-5,7,x=-7,y=y-19,body=-14,gaze=8,l=step(-19,17,28),
           a=hand(29,-18,-29),b=F(122,22),swing=31)
    K('HurtKick',28,(0,kick),(3,twist),(6,adjust_twist(twist,.49,-12)),(10,stop),
      (14,P(.34,.86,-1,13,x=-10,y=y-15,body=23,gaze=27,l=step(4,2,4),a=F(40,-8),b=F(112,14),swing=-8)),(19,recoil),(25,stance),(27,keep))
    # Slide punch hits the ribs of a retreating target. Follow from a low block, with one heel skating out.
    ribs=P(.46,.76,-3,20,x=-11,y=y-16,body=37,gaze=21,l=step(11,6,-4),a=hand(44,27,5),b=F(114,-12),swing=19)
    chase=P(.39,.86,-1,18,x=-15,y=y-14,body=-19,gaze=-41,l=step(13,15,5),a=hand(11,-20,-28),b=hand(145,136,152),swing=4)
    K('HurtRush',28,(0,ribs),(3,adjust_twist(ribs,.54,25)),(6,chase),(10,stop),(15,tuck),(20,recoil),(26,stance))
    # Deep fold, then a sharp reversal to the rear heel. Feet do not indicate a second launch.
    fold=P(.29,.82,-4,12,x=-14,y=y-16,body=45,gaze=47,a=hand(29,3,1),b=F(151,28,13),
           l=step(12,7,-15),swing=28)
    crush=P(.37,.81,-5,15,x=-16,y=y-19,body=55,gaze=57,a=hand(12,3,5),b=F(154,21,9),
            l=step(17,9,-12),swing=11)
    drag=P(.28,.77,-6,14,x=-18,y=y-21,body=22,gaze=43,a=hand(15,19,4),b=hand(138,74,50),
           l=step(19,12,-19),swing=-24)
    snap=P(.37,1.03,1,-16,x=-10,y=y-4,body=-39,gaze=-61,a=hand(28,-34,-46),b=hand(154,117,99),
           l=step(19,21,-8),r=back(5,0,0),swing=-16)
    bow=P(.22,1.01,0,-8,x=-12,y=y-10,body=-48,gaze=-73,a=hand(17,-20,-21),b=hand(169,138,138),
          l=step(27,26,-9),r=back(5,0,0),swing=14)
    heel=P(.26,.92,-5,0,x=-17,y=y-19,body=-26,gaze=-8,a=hand(33,-3,-10),b=hand(121,63,34),
           l=step(14,8,-17),swing=28)
    sink=P(.35,.91,-4,18,x=-12,y=y-20,body=28,gaze=35,a=hand(43,29,29),b=F(122,12,-10),swing=3)
    K('HurtHeavy',40,(0,fold),(3,crush),(5,drag),(7,snap),(10,bow),(14,heel),(19,sink),
      (24,adjust_twist(sink,.23,9)),(29,tuck),(34,recoil),(39,stance))
    # Low scoop uses the underside of the torso as its contact anchor, feet trailing.
    coil=P(.44,.83,-6,16,x=-6,y=y-23,body=35,gaze=41,a=hand(23,0,0),b=F(133,12),
           l=step(16,14,-11),r=back(7,3,0),swing=24)
    lift=P(.48,1.03,2,-11,x=-5,y=y+3,body=-28,gaze=-39,a=hand(73,22,8),b=hand(137,103,82),
           l=(32,-28,14),r=(-6,-17,25),swing=-42)
    K('Scoop',22,(0,coil),(2,drag),(4,lift),(7,src('Launch',1)),(12,src('Launch',3)),(18,air))
    # Juggle: tension alternates across a floating torso. Neither leg takes weight.
    cat=P(.51,.87,-6,17,x=-8,y=y+8,body=-19,gaze=14,a=hand(43,9,17),b=F(139,58,38),
          l=(52,-62,-37),r=(18,-32,18),swing=-4)
    curl=P(.74,.84,-5,27,x=-10,y=y+5,body=-5,gaze=26,a=hand(23,-15,-5),b=F(116,29),
           l=(49,-73,-41),r=(13,-36,8),swing=-17)
    arch=P(.35,1.03,3,-21,x=-4,y=y+9,body=-57,gaze=-85,a=hand(13,-54,-75),b=hand(145,95,87),
           l=(43,-25,3),r=(-9,-44,17),swing=-28)
    arch2=P(.46,1,0,-12,x=-5,y=y+4,body=-68,gaze=-86,a=hand(-17,-78,-94),b=hand(166,139,132),
            l=(49,-29,-7),r=(8,-52,21),swing=-15)
    K('AirHit',18,(0,cat),(3,curl),(6,cat),(9,lift),(13,src('Launch',3)),(17,air))
    K('AirHit2',18,(0,arch),(3,arch2),(6,adjust_twist(arch2,.32,0)),(10,air),(16,src('Fall',1)))
    # Downward force drives shoulders below the hip. Surrounding limbs follow upwards.
    axe=P(.32,.86,-7,8,x=-6,y=y+6,body=-95,gaze=-59,a=hand(-58,-94,-95),b=hand(192,235,236),
          l=(49,-y-4,-57),r=(56,-54,-48),swing=34)
    dive=P(.34,.9,-4,-9,x=1,y=y+13,body=-112,gaze=-95,a=hand(-85,-124,-132),b=hand(202,243,256),
           l=(38,-y-53,-75),r=(57,-y-14,-67),swing=65)
    K('Smash',18,(0,axe),(3,dive),(6,adjust_twist(dive,.15,1)),(9,axe),(13,falling))
    floor=src('Down',0)
    impact=adjust(floor,l=(70,-5,-32),r=(43,-4,-20),gaze=-86,b=hand(180,185,198),swing=17)
    bounce=adjust(floor,y=min(58,floor[1]+10),body=-79,gaze=-65,a=hand(-31,-77,-91),b=hand(188,233,253),
                  l=(50,-54,-70),r=(55,-25,-31))
    K('Down',28,(0,impact),(2,floor),(4,bounce),(7,src('Down',2)),(10,floor),
      *[(t,pose) for t,pose in old['Down'][2].items() if t>=14])
    K('Rebound',19,(0,impact),(2,bounce),(5,cat),(8,arch),(13,air),(17,src('Fall',1)))
    # The compatibility clip still works for record pulses or hits without a named source.
    anim['Hurt']=anim['HurtJab']
    if k==BA:
        guard=src('Guard',-1)
        K('Block',3,(0,strain(adjust(guard,x=-16,y=53,body=1,gaze=-16,a=F(52,-88),b=F(55,-59)),.15,.92,-4,9)),
          (1,strain(adjust(guard,x=-12,y=58,body=5,gaze=-11,a=F(47,-85),b=F(54,-61)),.1,.95,-3,6)),(2,guard))
    if k in (BA,DJ):
        broken=old['Break'][2]
        initial=P(.14,.94,-4,-5,x=-6,y=y-9,body=-22,gaze=-39,a=hand(-12,-42,-45),b=hand(176,210,225),swing=-11)
        initial=initial[:9]+(c*.43,)+initial[10:]
        K('Break',54,(0,initial),(3,src('Break',1)),*[(t,pose) for t,pose in broken.items() if t>=6])
        K('Armored',6,(0,brace(k,q)),(2,brace(k,src('Idle',1))),(4,src('Idle',1)),(5,q))
        for name,(length,loop,poses) in old.items():
            if name.endswith(('Windup','Active')) or name=='Feint':
                K(name+'Armor',length,*[(t,brace(k,po)) for t,po in poses.items()])
    return anim
def adjust_twist(p,turn,hunch):
    return p[:11]+(turn,p[12],p[13],hunch,p[15])
def brace(k,q):
    # Keep both feet, attack direction, hand shape, ear cups and the original frame index.
    x,y,lean,tilt,l,f,a,b,fl,slip,hurt=q
    grounded=lean>40 and y<65
    return strain(adjust(q,x=x-4,y=y-(1 if grounded else 5),body=lean-(3 if grounded else 8),
        gaze=tilt-17,a=adjust_arm(a,-3,-2),b=adjust_arm(b,3,-4),swing=fl-8,hurt=1,drop=0),
        .06,.99 if grounded else .94,-2,5,.7)

