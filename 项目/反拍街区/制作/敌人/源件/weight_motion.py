"""RC4 hit stop is applied to actors. These drawings use unpaused ticks."""
import json
from pathlib import Path
import moves,impact,city,city_motion as cm,city_attacks as ca,gates_motion as gm,crown_motion as cr,sun_motion as sm,master_motion as mm
from moves import F,hand,mix,svg
from city_motion import setp
src=Path(__file__).resolve().parent
pixel=dict(Skater=88,Bass=90,Treble=100,Drop=92,ZeroCrown=94)
for z in (cm.density,gm.density2,sm.pixel,mm.pixel):pixel.update(z)
def configure(game):
    for f in [cr.config,gm.load,sm.load,mm.load]:f(game)
def draw(k,p):
    if k=='ZeroCrown':return cr.make(p)
    if k in gm.density2:return gm.make(k,p)
    if k in sm.pixel:return sm.make(k,p)
    if k in mm.pixel:return mm.make(k,p)
    return city.paint(k,p)
def original(k):
    if k in moves.roles:
        d=moves.create(k);d.update(impact.r(k));cm.collision(k,d)
        return d
    if k in cm.cast:return ca.poses(k)
    if k in gm.density2:return gm.build(k)
    if k=='ZeroCrown':return cr.build()
    if k in sm.pixel:return sm.build(k)
    return mm.build(k)
def base(q):return q[0] if len(q)==2 else q
def attach(q,p):return (p,q[1]) if len(q)==2 else p
def shift(a,x=0,y=0,z=0):return (a[0]+x,a[1]+y,a[2]+z)+a[3:]
def press(q,dx=0,dy=0,dl=0,dg=0,near=(0,0,0),far=(0,0,0),heel=(0,0,0),toe=(0,0,0),wind=0,shape=None,**kw):
    p=base(q);x,y,l,g,u,v,a,b,f=p[:9]
    a0=dict(x=x+dx,y=y+dy,body=l+dl,gaze=g+dg,l=shift(u,*toe),r=shift(v,*heel),a=shift(a,*far),b=shift(b,*near),swing=f+wind)
    a0.update(kw)
    p=setp(p,**a0)
    if shape:p=impact.strain(p,*shape)
    return attach(q,p)
def strike(k,d):
    # Return patches by action tick. Later keys remain references to the original cels.
    z={}; short=k in ['Skater','Axle','Skip']; mass=k in ['Bass','Baffle','Anchor','Surge']
    loose=k in ['Prism','Kite','Treble','Cutter','Flag']
    f=.73 if mass else 1.14 if loose else 1
    h=lambda n,t=0:d[n][2][t]
    def put(n,t,p):z.setdefault(n,{})[t]=p
    # Jaw stop, leading shoulder snaps under the ear. Keep the rear hand tightly closed.
    j=h('HurtJab')
    put('HurtJab',0,press(j,-4,0,-12*f,-19,near=(-8,-14,-8),far=(7,-13,-9),wind=-18,shape=(.13,.93,-5,18,1)))
    put('HurtJab',2,press(h('HurtJab',3),-3,1,-12*f,-12,near=(13,7,17),far=(-13,2,7),wind=23,shape=(.29,1,-1,1,1)))
    # Turn and buckle the ribcage in the opposite direction. Front shoe sticks.
    put('HurtElbow',0,press(h('HurtElbow'),-6,-4,9*f,14,near=(16,17,8),far=(-19,-14,-6),wind=15,shape=(.71,.77,-8,42,1)))
    put('HurtElbow',2,press(h('HurtElbow',3),-4,-4,7,16,near=(5,9,7),far=(-13,-11,-6),wind=-27,shape=(.79,.84,-6,30,1)))
    put('HurtKick',0,press(h('HurtKick'),6,-5,-5,16,toe=(35,-10,-46),near=(5,9,14),far=(-23,-8,-3),wind=24,shape=(.75,.88,-5,-35,1)))
    put('HurtKick',2,press(h('HurtKick',3),5,-6,-6,-17,toe=(23,-13,-32),near=(17,11,21),far=(-8,-9,-5),wind=18,shape=(.51,.97,0,-29,1)))
    put('HurtRush',0,press(h('HurtRush'),-10,1,10,14,near=(23,-12,-9),far=(-17,-11,-8),toe=(3,-7,2),wind=18,shape=(.37,.72,-7,24,1)))
    # Drive the belt backwards while the upper body folds across it. Tension breaks at tick five.
    fold=press(h('HurtHeavy'),-9,-3,12*f,19,far=(-11,-22,-11),near=(11,-18,-27),toe=(3,-6,-5),wind=25,shape=(.25,.74,-8,17,1))
    peak=press(h('HurtHeavy',3),-8,-4,10*f,16,far=(-9,-11,-8),near=(8,-13,-14),toe=(3,-5,1),wind=-29,shape=(.42,.75,-7,21,1))
    put('HurtHeavy',0,fold);put('HurtHeavy',2,peak)
    put('HurtHeavy',5,press(h('HurtHeavy',5),-4,-1,-12,-12,near=(-10,14,11),far=(-11,-18,-8),wind=-24,shape=(.21,.82,-3,1,1)))
    put('HurtHeavy',7,press(h('HurtHeavy',7),6,2,-9,-16,near=(-9,-4,-1),far=(-16,-14,-12),wind=-22,shape=(.22,1.06,3,-22,1)))
    # Broadside bat. Forearm follows the twist across the stomach, then opens with the far shoulder.
    bat=press(h('HurtHeavy'),-7,-5,-10,1,near=(-55,-9,12),far=(-35,-25,-19),wind=-62,toe=(-12,-19,22),shape=(.76,.70,-8,-32,1))
    bat2=press(h('HurtHeavy',3),-4,-5,-47,-38,near=(-52,3,12),far=(-21,-61,-31),wind=31,toe=(-25,-20,27),shape=(.85,.82,-6,-44,1))
    put('HurtBat',0,bat);put('HurtBat',2,bat2)
    put('HurtBat',5,press(h('HurtHeavy',7),4,-8,16,39,near=(-59,-67,-55),far=(-47,-41,-46),wind=38,shape=(.64,.91,-3,22,1)))
    # The blade rolls a shoulder back and up, diagonal from the planted heel to the raised hand.
    blade=press(h('HurtJab'),-8,-9,body=-17*f,gaze=-6,near=(27,68,89),far=(-58,-21,-26),wind=54,toe=(8,-9,-14),shape=(.55,.89,-8,-38,1))
    slash=press(h('HurtJab',3),-7,-7,body=-32*f,gaze=-44,near=(31,104,133),far=(-36,-28,-10),wind=-48,toe=(11,-13,-8),shape=(.34,1.02,1,-28,1))
    put('HurtBlade',0,blade);put('HurtBlade',2,slash)
    put('HurtBlade',5,press(h('HurtElbow',6),-3,0,body=-3,gaze=15,near=(26,52,43),far=(5,-9,-13),wind=24,shape=(.69,.83,-4,25,1)))
    # Keep the knees tucked until force reaches the chin. The launch remains distinct from a voluntary jump.
    put('Launch',0,press(h('Launch'),3,4,body=-16,gaze=-67,far=(-22,-21,-14),near=(-21,-31,-27),toe=(12,-14,9),heel=(11,-4,10),wind=23,shape=(.19,.83,-7,9,1)))
    put('Launch',2,press(h('Launch'),3,6,body=-43,gaze=-80,near=(-7,-22,-19),far=(-22,-11,2),toe=(12,-17,13),heel=(20,-8,9),wind=-37,shape=(.17,1.08,5,-22,1)))
    put('AirHit',0,press(h('AirHit'),-6,-4,12,16,near=(9,-12,-8),far=(9,-6,-5),toe=(-4,-7,-6),wind=-21,shape=(.67,.76,-7,31,1)))
    put('AirHit2',0,press(h('AirHit2'),2,2,14,15,near=(-17,-13,-17),far=(7,-9,0),wind=31,shape=(.37,.87,-5,-31,1)))
    put('Smash',0,press(h('Smash'),2,5,-8,2,near=(12,4,7),far=(-13,-4,1),wind=-14,shape=(.23,.73,-6,7,1)))
    put('Scoop',0,press(h('Scoop'),-5,3,9,13,near=(5,-6,-3),far=(-11,-6,-2),toe=(7,-8,-6),wind=13,shape=(.33,.74,-7,19,1)))
    put('Flung',0,press(fold,4,9,-15,-18,near=(-21,9,5),far=(-14,-8,-9),toe=(0,-8,-3),heel=(8,-6,11),wind=-14,shape=(.24,.69,-8,24,1)))
    put('Flung',2,press(h('Flung'),7,2,13,24,near=(-36,-59,-42),far=(-4,-9,-8),wind=-37,shape=(.32,.91,1,-15,1)))
    put('OutHeavy',0,fold);put('OutHeavy',2,z['Flung'][2])
    put('Out',0,press(h('Out'),-3,1,-8,-11,near=(3,4,7),far=(-4,-13,-11),wind=-14,shape=(.21,.91,-5,-15,1)))
    if 'Break' in d:
        put('Break',0,press(h('Break'),-4,-5,-8,-20,near=(4,15,16),far=(-11,-16,-7),wind=-23,shape=(.08,.90,-5,-23,1)))
    for n in ('Armored','SplitArmored'):
        if n in d:put(n,0,brace(h(n),k))
    return z
def brace(p,k):
    x,y,l,g=base(p)[:4]
    low=y<67 or l>37
    return press(p,-6,-1 if low else -5,-3 if low else -8,-13,near=(6,-4,0),far=(5,-6,-4),wind=-14,shape=(.14,.92 if low else .87,-6,14,.85),hurt=1)

def attack(k,d,z):
    def put(n,t,p):z.setdefault(n,{})[t]=p
    # Shoulder first, rear leg untucks, forearm crosses the chest. Opposite arm trails.
    if k=='Skater':
        spring=d['RushWindup'][2][27]
        put('RushWindup',24,press(spring,-13,5,-14,-10,near=(-28,-9,0),far=(21,27,21),wind=-37))
        put('RushWindup',27,press(spring,-8,-4,4,-6,near=(-8,6,0),far=(20,15,15),wind=-17,shape=(.22,.84,-6,13,0)))
        put('RushWindup',30,press(spring,5,-5,3,2,b=F(78,-103,-98),a=F(145,186,178),wind=22,shape=(.23,.85,-3,19,0)))
        drive=d['RushActive'][2][0]
        a=press(drive,x=18,y=45,body=65,gaze=18,l=(33,0,0),r=(-60,-11,18),a=F(128,168,147),b=F(42,-183,-178),swing=41,shape=(.19,.96,-6,17,0))
        b=press(a,4,-3,4,7,near=(-7,-4,-11),far=(13,11,19),heel=(-6,-9,6),wind=-22,shape=(.18,.90,-7,24,0))
        c=press(a,-5,3,-10,-9,near=(12,7,13),far=(15,-5,10),heel=(25,-10,17),wind=-48,shape=(.21,1,-2,10,0))
        for t,q in [(0,a),(2,b),(5,c),(7,press(c,2,-3,4,4,heel=(-7,3,-6),wind=14)),(10,a),(12,b),(15,a)]:put('RushActive',t,q)
        put('Recovery',0,b)
        put('Recovery',5,press(a,3,-3,4,12,near=(5,182,179),heel=(4,6,-5),wind=-31))
        put('Recovery',9,press(d['Recovery'][2][12],6,-3,body=19,gaze=26,near=(-26,-11,3),far=(12,25,13),wind=-32,shape=(.26,.81,-4,13,0)))
    if k=='Bass':
        guard=d['Guard'][2]
        for t,p in guard.items():
            if t>=6:put('Guard',t,press(p,2,-2,3,-3,near=(0,-9,-6),far=(-9,-9,-11),shape=(.04,.95,-6,5,0)))
        put('Block',0,press(d['Block'][2][0],-8,-2,-7,-5,a=F(64,-89,-92),b=F(63,-79,-74),toe=(8,-1,0),wind=-15,shape=(.19,.82,-8,12,.73),hurt=1))
        put('Block',1,press(d['Block'][2][1],-4,-4,-3,-9,a=F(60,-88,-92),b=F(57,-74,-74),shape=(.12,.86,-6,6,.45)))
        put('Block',2,z['Guard'][max(guard)])
        for t,p in d['HammerWindup'][2].items():
            if 29<=t<=44:put('HammerWindup',t,press(p,-4,4,-9,-8,near=(-10,-14,-9),far=(-8,-17,-9),wind=-9,shape=(.05,1.06,1,-5,0)))
        put('HammerWindup',48,press(d['HammerWindup'][2][48],-4,7,-13,-2,a=F(-30,-43),b=F(-38,-52),wind=16))
        slam=d['HammerActive'][2][0]
        a=press(slam,x=18,y=48,body=61,gaze=34,l=(48,-2,0),r=(-48,-3,5),a=F(22,45),b=F(37,41),swing=38,shape=(.05,.92,-4,4,0))
        b=press(a,3,-4,5,9,near=(-9,-7,-8),far=(-8,-7,-4),wind=-14,shape=(.1,.86,-6,7,0))
        c=press(a,-3,5,-5,-3,near=(-8,-11,-5),far=(-7,-14,-11),wind=-47)
        for t in d['HammerActive'][2]:put('HammerActive',t,a if t==0 else b if t<5 else c)
        put('Recovery',0,c)
        for t,q in list(d['Recovery'][2].items())[1:3]:put('Recovery',t,press(q,3,-2,3,10,near=(-4,-4,-5),wind=14))
    # Preserve hand-held gear and release anchors. Set strain into the hips, shoulders and trailing arm.
    for n,(dur,loop,keys) in d.items():
        if k in ('Skater','Bass') or not n.endswith(('Windup','Active','Recovery')):continue
        slam=any(a in n for a in ('Quake','Slam','Crash','Roll','BafflePulse','Press','Drop','Rod','Well','Column','Cut','Pair'))
        dash=any(a in n for a in ('Rush','Dive','Slide'))
        high=any(a in n for a in ('Flood','Breach','Wings','Mute','Eclipse'))
        if n.endswith('Windup'):
            t=list(keys)[-2];q=keys[t]
            put(n,t,press(q,-3 if not high else 0,4 if slam else -4,-6 if slam else 6,-5,near=(-4,-7,-3),far=(-3,-4,-2),wind=-18,shape=(.1,1.04 if slam else .91,-3,-6 if slam else 9,0)))
        if n.endswith('Active'):
            for i,(t,q) in enumerate(keys.items()):
                if not dash and i>1:continue
                if dash and i>2 and i!=len(keys)-1:continue
                if k=='Axle':
                    put(n,t,press(q,4,2,(-7,6)[i%2],(-9,5)[i%2],near=(-11,6,3),far=(-4,-9,-9),wind=18-i*6,shape=(.15,.91,-4,-9,0)))
                elif dash:
                    put(n,t,press(q,(-1 if i>1 else 3),(2,-2)[i%2],(4,-3)[i%2],(5,-5)[i%2],near=(8,6,-2),wind=(16,-21)[i%2],shape=(.13,(.96,.89)[i%2],-4,9,0)))
                elif high:
                    put(n,t,press(q,0,4-i*5,-6+i*7,-8+i*11,near=(-5,-8,-2),far=(-5,-7,-3),wind=-12+i*22,shape=(.08,1.07-i*.09,1,-8+i*12,0)))
                elif slam:
                    put(n,t,press(q,3,0 if not i else -2,4+i*2,5+i*6,near=(-3,-4,-2),far=(-3,-3,-2),wind=14-i*31,shape=(.11,.91-i*.05,-4,6,0)))
                else:
                    put(n,t,press(q,4-i*9,0 if not i else -3,4-i*10,-6+i*4,near=(5,-5,-2),far=(-3,-4,-4),wind=18-i*39,shape=(.12,.99-i*.10,-4,11-i*15,0)))
        if n.endswith('Recovery'):
            q=keys[0]
            put(n,0,press(q,-3 if dash else 2,1,(-5 if dash else 4),11,near=(-4,4,3),far=(-3,-3,-1),wind=18,shape=(.12,.91,-4,10,0)))
    # While the weapon is committed, contact can occur at any point. Keep the exact weapon state.
    for n,(dur,loop,keys) in d.items():
        if not n.endswith('Armor'):continue
        plain=n[:-5]
        for i,(t,p) in enumerate(keys.items()):
            alt=z.get(plain,{}).get(t)
            if alt is not None:put(n,t,brace(alt,k))
            elif k in ('Bass','Drop') or i==0:put(n,t,brace(p,k))
def build(k):
    d=original(k);z=strike(k,d);attack(k,d,z);clearance(k,z)
    z['Hurt']=z['HurtJab']
    return d,z

def clearance(k,z):
    q=z['Flung']
    q[0]=press(q[0],far=(10,-22,-11))
    if k=='Anchor':
        import anchor_wall
        q[0]=press(q[0],x=-8,body=19,a=hand(72,-88,-86),b=hand(114,28,48),swing=6)
        q[2]=anchor_wall.artwork()[0]
    if k in ('Twin','Cutter'):
        q[0]=press(q[0],dx=8,body=29,swing=13,far=(31,-4,-12))
    if k in ('Hooker','Skip','Ink','Axle','Baffle','Bass','Flag','Volt'):
        q[0]=press(q[0],body=33,far=(23,-6,-9))
    if k in ('Skip','Baffle'):q[2]=press(q[2],dx=-8,far=(4,-9,-11))
    if k=='Surge':
        q[0]=press(q[0],a=(50,-34,-83,'fist',0))
        q[2]=press(q[2],b=(121,36,161,'fist',0))
        z['HurtBat'][5]=press(z['HurtBat'][5],b=(135,20,186,'fist',0))
        for n in ('SurgeRollActive','SurgeRollActiveArmor'):
            for t in z[n]:z[n][t]=press(z[n][t],far=(-3,-1,-3),near=(5,3,5),dy=1)
    if k=='Prism':q[0]=press(q[0],a=(25,-51,-65,'fist',0))
    if k=='Lyra':
        q[0]=press(q[0],far=(3,19,5))
        q[2]=press(q[2],dx=-14)
    if k=='Baffle':
        z['HurtHeavy'][5]=press(z['HurtHeavy'][5],dy=5)
        z['BafflePulseRecovery'][0]=press(z['BafflePulseRecovery'][0],dy=3)
    if k=='Drop':
        # Lift the coat's free edge while keeping both foot contacts.
        for n,a in z.items():
            for t,p in a.items():
                if n.endswith('Armor') or (n,t) in [('HurtBlade',2),('Break',0),('Launch',2),('HurtHeavy',7)]:
                    a[t]=press(p,swing=-base(p)[2]*1.26+7)
        for n in ('QuakeActive','SecondQuakeActive'):
            for tick in z[n]:z[n][tick]=press(z[n][tick],dy=4,near=(-4,-3,-3),far=(-4,-3,-3))
    if k=='Twin':q[0]=press(q[0],dx=15,body=22,swing=-3,near=(-23,-6,1),far=(6,-7,-9))
    if k=='Baffle':q[0]=press(q[0],far=(8,-11,-3),dx=-4)
    if k=='Lyra':q[0]=press(q[0],dx=-6)
    z['OutHeavy'][2]=q[2]

    # A full forward step can put the attacker within a metre. Buckle below the ribs,
    # then let the shoulders travel behind the planted foot, visible above the glove.
    s=q[2]
    if k in ('Skater','Bass','Skip','Ink','Axle','Baffle','Flag','Treble','Kite','Cutter','Hooker'):
        q[0]=press(s,dx=-12,dy=-10,body=-23,gaze=-3,near=(14,24,29),far=(-23,10,-3),wind=6,shape=(.20,.80,-7,-18,1))
    else:
        q[0]=press(q[0],dx=-5,dy=4,body=-12,gaze=15,near=(-34,21,14),far=(-18,-4,-3),wind=-46,shape=(.22,.73,-7,-19,1))

    if k=='Cutter':q[0]=press(q[0],dx=4)

    if k=='Skater':
        # Tuck the chin until the recoil. Keep the cap above even the full bat swing.
        q[0]=press(q[0],x=-27,y=83,body=-38,gaze=-26,near=(-26,-12,-21),far=(-7,-12,-13),toe=(-6,-10,0),heel=(6,-7,0),wind=-12,shape=(.17,.78,-6,-12,1))
        q[2]=press(q[2],x=-12,y=81,body=-52,gaze=-72,near=(16,12,8),far=(-15,3,7),toe=(10,-13,1),heel=(27,-1,-14),wind=-22,shape=(.14,.99,1,-14,1))
        z['OutHeavy'][2]=q[2]
