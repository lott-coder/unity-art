"""Rin: switch every phrase in Flash; rake the sky and execute one uninterrupted draw in Grid."""
from score import *
import blade as d
import power as f
import charge as c
# Flash steps. The weapon crossing the abdomen always fits inside the original turn.
hot=mod(v.slidegun,a=44,h=-1,hip=(22,-63),w=(122,-66),arc=-13,off=(97,-118),far=-4,el=(58,-67),ef=(78,-103),flow=17,gd=1.26)
tap=mod(v.one,hip=(12,-76),legs=d.heel,a=36,h=6,w=(14,-92),off=(83,-104),far=7,el=(-35,-105),ef=(69,-67),flow=47)
shift=mod(v.lock,hip=(6,-67),legs=d.heel,a=22,w=(-31,-91),off=(19,-98),flow=27,h=-5)
half=mod(v.sheath,hip=(12,-73),a=37,h=-4,w=(11,-112),off=(-14,-88),el=(-36,-134),legs=d.heel,flow=5,depth=.29)
slash=mod(v.cutback,hip=(35,-72),w=(133,-124),a=39,h=0,arc=-21,el=(76,-94),off=(-59,-67),ef=(7,-118),legs=d.straddle,depth=1.25,sw=1.61,flow=32,front=False)
flick=mod(v.high,hip=(16,-99),w=(83,-184),arc=-39,legs=d.heel,flow=57)
swap=mod(d.guntrail,hip=(4,-88),w=(72,-92),arc=6,off=(75,-145),far=9,h=-4,legs=v.crouch,flow=41)
randomshot=mod(v.toss,w=(122,-111),arc=3,off=(97,-169),far=-13,h=0,hip=(8,-122),a=11,el=(48,-104),ef=(37,-152),legs=v.knees,flow=7)
fall=mod(v.one,hip=(-1,-99),a=22,h=6,legs=v.whip,w=(-23,-83),off=(101,-96),far=3,ef=(72,-143),flow=53)
wait=mod(c.loaded,hip=(-23,-61),flow=23,h=-7,sheath=177)
cut=mod(f.flash,hip=(44,-69),a=51,h=-4,w=(158,-91),arc=-19,sw=1.79,depth=1.24,legs=((-31,-48),(-114,-29,17),(95,-53),(83,-15,0)),el=(95,-74),flow=23)
end=mod(cut,a=62,w=(154,-72),arc=11,depth=1.18,el=(108,-89),flow=71)
seal=mod(v.throughback,hip=(7,-89),a=16,h=22,w=(-77,-104),arc=-189,el=(-46,-151),off=(8,-92),ef=(66,-121),flow=63)
base={0:v.idle,1:v.sheath,3:v.lock,4:v.one,6:v.both,7:hot,9:d.scatter,10:tap,11:shift,12:half,14:v.dipblade,15:slash,17:flick,18:v.recoil,19:half,20:shift,21:tap,22:swap,23:lift(d.crossfire,34),24:lift(randomshot,74),27:lift(v.toss,102),29:lift(fall,58),31:shift,33:wait,35:mod(wait,flow=-3),37:f.openblade,38:f.knife,39:cut,42:end,44:seal,46:f.close,48:c.drawin,50:v.lock,52:v.sheath,54:v.coil,56:v.idle}
for gun in (False,True):
 for air in (False,True):
  seq=dict(base)
  if gun:seq.update({0:v.gunidle,1:v.sight,3:v.cross,4:v.peel,50:v.one,52:v.cross,54:v.sight,56:v.gunidle})
  if air:seq.update({37:mod(f.openblade,h=-25),38:mod(f.knife,h=-25,arc=-117,w=(38,-130)),39:mod(slash,hip=(32,-119),a=19,h=-22,w=(126,-158),arc=-39,el=(61,-117),flow=6),42:mod(flick,arc=-58,h=-26),44:v.recoil})
  put(Rin,'RFlash'+('Gun' if gun else '')+('Air' if air else ''),57,(7,15,24,39),seq)
# Grid. Four angular headings and a diagonal falling finish. Retain sight line over both weapons.
west=mod(d.spring,hip=(4,-85),w=(-99,-114),arc=-172,off=(120,-154),far=-23,a=6,h=-14,legs=v.stride,el=(-70,-150),ef=(58,-119),gd=1.18,flow=-5)
bridge=mod(west,w=(-45,-190),arc=-110,off=(77,-176),far=-49,el=(-64,-138),ef=(40,-115),h=-22,flow=23)
high=mod(west,hip=(4,-116),w=(-85,-201),arc=-129,off=(113,-182),far=-25,el=(-49,-138),ef=(45,-147),a=-4,h=-18,flow=-8,gd=1.25)
facingback=mod(d.gunpivot,w=(-115,-149),arc=-153,off=(95,-165),far=-28,a=2,h=-16,legs=v.stride,hip=(0,-97),flow=18)
split=mod(facingback,w=(-108,-181),arc=-151,off=(122,-122),far=9,el=(-65,-135),ef=(61,-108),gd=1.27,flow=-18)
vault=mod(d.xspin,hip=(0,-107),a=-3,h=-9,legs=v.knees,arc=-149,far=-40,w=(-107,-173),off=(94,-201),flow=24,gd=1.25)
scissors=mod(vault,w=(-111,-114),arc=147,off=(121,-91),far=38,el=(-69,-165),ef=(61,-142),h=4,legs=v.whip,flow=44)
cross=mod(vault,w=(47,-226),arc=-40,off=(-25,-230),far=-144,el=(-41,-191),ef=(63,-192),h=-23,flow=-16)
shower=mod(scissors,w=(127,-69),arc=42,off=(-127,-107),far=136,h=17,el=(71,-103),ef=(-68,-142),front=False,flow=53)
unwind=mod(v.one,hip=(-8,-102),w=(-35,-98),off=(72,-182),far=-34,el=(-78,-138),ef=(34,-141),legs=v.whip,flow=59)
sheathed=mod(v.lock,hip=(-9,-67),a=35,h=23,legs=v.crouch,flow=63)
twist=mod(v.sheath,hip=(-23,-89),w=(-54,-120),off=(16,-118),a=-3,h=9,turn=True,back=True,legs=v.crouch,arc=-173,depth=.29,flow=49)
vanish=mod(v.throughback,hip=(-17,-73),w=(-48,-162),arc=-173,el=(-11,-113),a=12,legs=v.crouch,depth=.67,h=-1,flow=26)
rise=mod(d.highguard,w=(-53,-215),arc=-127,off=(-15,-196),legs=v.toe,flow=-9)
apex=mod(d.stamp,hip=(-6,-113),w=(5,-221),off=(13,-193),legs=v.knees,arc=-98,a=6,h=19,flow=21)
impact=mod(d.down,w=(115,-157),arc=29,off=(91,-176),el=(82,-94),ef=(48,-126),legs=d.straddle,a=29,h=11,hip=(28,-92),depth=1.35,sw=1.82,flow=89,front=False)
smash=mod(d.bury,arc=19,w=(133,-78),off=(96,-92),depth=1.13,flow=103,sw=1.68)
line={0:v.idle,1:v.sheath,2:v.lock,3:v.one,4:v.cross,6:v.both,7:west,9:bridge,11:high,13:facingback,14:split,16:mod(facingback,h=1,flow=55),18:d.guntrail,19:lift(f.uncoil,27),20:lift(vault,60),21:lift(cross,94),24:lift(vault,138),27:lift(scissors,141),29:lift(d.xspin,117),31:lift(shower,93),34:lift(unwind,36),36:sheathed,39:twist,42:vanish,44:rise,46:lift(apex,38),48:lift(d.wheel,55),50:lift(d.cleave,24),51:impact,54:smash,56:d.bury,59:seal,61:f.close,63:c.drawin,65:v.lock,67:v.sheath,70:v.coil,72:v.idle}
for gun in (False,True):
 for air in (False,True):
  seq=dict(line)
  if gun:seq.update({0:v.gunidle,1:v.sight,2:v.peel,3:v.both,65:v.one,67:v.cross,70:v.sight,72:v.gunidle})
  if air:seq.update({46:lift(apex,81),48:lift(d.wheel,149),50:lift(d.cleave,132),51:lift(mod(impact,legs=v.whip,a=44,h=14),117),54:lift(mod(smash,legs=v.leap),41)})
  put(Rin,'RGrid'+('Gun' if gun else '')+('Air' if air else ''),73,(7,14,21,31,51),seq)

