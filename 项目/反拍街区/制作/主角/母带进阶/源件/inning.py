"""Two longer phrases for Mio. Stepped bases vs. a vertical toss and skyward salute."""
from score import *
import bat as b
import finale
# Three stepping pivots. The third base uses the leading leg as the axle.
tag=mod(e.guard,hip=(-9,-96),a=2,w=(-57,-149),arc=-121,el=(-73,-96),free=(86,-175),ef=(51,-111),legs=e.wide,h=-6,tail=-18)
liftleg=mod(v.stepup,hip=(-31,-104),arc=-143,w=(-74,-168),el=(-89,-115),h=-1,tail=-12)
step=mod(e.windup,hip=(-4,-75),w=(-32,-116),arc=-159,tail=-4,legs=b.heel['legs'])
first=mod(e.hit,hip=(31,-72),a=48,h=-2,w=(137,-76),arc=-7,el=(85,-63),ef=(103,-89),batwidth=1.4,depth=1.17,legs=e.lunge,flow=97,tail=49)
follow=mod(first,hip=(24,-75),w=(104,-131),arc=-48,el=(67,-78),ef=(109,-89),tail=57,flow=114)
switch=mod(e.spin,hip=(8,-102),a=15,h=-6,w=(24,-156),arc=-138,el=(-23,-106),ef=(56,-109),legs=((-66,-66),(-81,-19,6),(35,-123),(76,-72,-14)),tail=32,flow=86)
step2=mod(e.turn,hip=(2,-87),a=3,h=-7,w=(-53,-143),arc=-180,tail=-23,legs=e.wide,el=(-78,-115),ef=(9,-96),free=None)
second=mod(e.blast,hip=(23,-109),a=11,h=-14,w=(121,-157),arc=-18,el=(61,-131),ef=(79,-177),tail=14,depth=1.22,batwidth=1.36,legs=((-33,-55),(-70,-20,10),(66,-72),(61,-16,0)),flow=49)
wrap=mod(second,w=(54,-211),arc=-96,el=(12,-152),ef=(63,-133),h=-22,tail=24,flow=91)
squat=mod(v.tight,hip=(-25,-71),w=(-73,-130),arc=-163,el=(-94,-80),ef=(-14,-97),h=4,tail=-17,flow=-24)
rip=mod(v.finalbat,hip=(47,-84),w=(154,-126),arc=1,a=39,h=0,el=(110,-122),ef=(88,-144),legs=((-15,-97),(-68,-77,55),(86,-71),(79,-16,0)),flow=90,tail=61)
twist=mod(rip,hip=(35,-106),w=(126,-165),arc=-34,a=34,h=-17,el=(94,-113),ef=(69,-169),tail=47,flow=113)
collar=mod(e.past,hip=(23,-108),a=26,h=-11,w=(69,-198),arc=-88,el=(6,-143),ef=(64,-121),legs=rip['legs'],tail=59)
bow=mod(e.guard,hip=(15,-87),a=39,h=27,w=(-29,-76),arc=-196,free=(91,-71),ef=(72,-116),el=(5,-131),tail=51,legs=e.wide)
triple={0:e.idle,3:tag,5:liftleg,7:step,9:b.pivot,10:first,13:follow,16:switch,19:step2,21:b.snare,23:b.reel,24:second,27:wrap,30:b.pullaway,33:liftleg,36:squat,38:mod(squat,tail=-23,flow=-43),39:b.dig,41:v.driveheel,43:mod(e.hit,arc=-31,depth=.77),44:rip,47:twist,49:collar,52:v.twirl,55:e.balance,58:bow,61:tag,64:e.idle}
for beat in [False,True]:
 for air in [False,True]:
  seq=dict(triple)
  if beat:seq.update({39:v.perfect,41:mod(v.driveheel,a=36,h=-4,tail=43),43:mod(first,arc=-19,depth=.75),44:lift(mod(rip,w=(156,-142),arc=-12,legs=v.whip,flow=113),23),47:b.toss(twist,55,v.knees),49:b.toss(collar,43,v.leap),52:b.toss(v.twirl,21,v.toe),55:e.trip})
  if air:seq.update({41:mod(v.driveheel,h=-19,a=7),43:mod(b.under,h=-18),44:mod(b.spring if beat else b.rising,hip=(24,-126),a=4,w=(109,-184),arc=-43 if beat else -33,h=-24,el=(70,-149),ef=(41,-155),batwidth=1.63 if beat else 1.42,depth=1.22),47:lift(b.reach,48 if beat else 13),49:lift(b.sail,27 if beat else 0)})
  put(M,'MTriple'+('Beat' if beat else '')+('Air' if air else ''),66,(10,24,44),seq)
# Stars: tip up a ball (ball supplied by VFX), track it, hit through, send showers with the bat.
wait=mod(e.listen,hip=(-7,-112),a=-3,h=0,w=(-29,-133),arc=-152,el=(-61,-101),free=(66,-112),ef=(32,-94),cue=-39,legs=e.wide)
tip=mod(e.guard,hip=(-11,-96),a=13,h=13,w=(36,-108),arc=3,el=(-24,-87),free=(99,-148),ef=(48,-108),legs=e.wide)
toss=mod(tip,hip=(4,-122),a=-6,h=-26,w=(54,-138),arc=-16,el=(-3,-117),free=(93,-209),ef=(47,-148),tail=-9,flow=-12)
see=mod(toss,hip=(-4,-121),w=(57,-170),arc=-33,free=(99,-244),ef=(61,-203),el=(0,-146),h=-42,tail=-19)
sight=mod(v.point,h=-47,free=(93,-248),ef=(68,-183),w=(-56,-112),arc=-146,el=(-79,-147),tail=-9)
coil=mod(v.perfect,hip=(-43,-97),w=(-107,-173),el=(-118,-105),ef=(-42,-120),h=-17,tail=-32)
slam=mod(b.spring,hip=(36,-114),w=(133,-167),a=17,h=-24,arc=-38,el=(89,-123),ef=(69,-168),tail=29,flow=91,depth=1.26)
flare=mod(slam,hip=(39,-117),a=13,h=-26,w=(127,-185),arc=-44,legs=v.whip,tail=32,flow=87,batwidth=1.77)
watch=mod(b.pullaway,hip=(-7,-113),h=-32,w=(-32,-192),arc=-145,free=(99,-193),ef=(43,-123),tail=-32)
signal=mod(toss,hip=(2,-123),a=-8,h=-27,w=(42,-241),arc=-87,el=(13,-174),ef=(46,-122),free=(111,-98),batwidth=1.34,tail=-21,flow=-16)
pointdown=mod(e.blast,hip=(13,-99),a=21,h=5,w=(120,-113),arc=14,el=(57,-91),free=(-75,-154),ef=(-33,-116),legs=e.wide,tail=29,flow=49,batwidth=1.52)
salute=mod(pointdown,hip=(19,-111),a=7,h=-7,w=(103,-146),arc=-4,el=(36,-125),free=(-93,-161),ef=(-47,-117),tail=3,flow=19,smile=True)
stars={0:e.guard,3:wait,6:tip,8:mod(tip,hip=(-13,-83),free=(92,-121)),10:toss,13:see,16:sight,20:v.point,23:finale.cap,26:liftleg,30:v.track,34:v.stepup,38:coil,39:mod(coil,tail=-40),40:b.dig,41:b.round,42:slam,45:b.reach,48:b.sail,51:watch,54:signal,56:mod(signal,w=(87,-210),arc=-63),58:pointdown,61:mod(pointdown,arc=9,flow=81),64:salute,68:tag,71:bow,75:e.guard,78:e.idle}
for beat in [False,True]:
 for air in [False,True]:
  seq=dict(stars)
  if beat:seq.update({40:mod(b.load,tail=-36,h=-27),41:b.toss(b.round,25,v.toe,h=-21),42:lift(flare,66),45:b.toss(b.reach,117,v.knees),48:b.toss(b.sail,84,v.leap),51:b.toss(watch,27,v.toe),54:mod(signal,hip=(1,-102),h=-18,tail=27),56:mod(signal,w=(86,-211),arc=-57),58:mod(pointdown,hip=(36,-79),legs=e.lunge,a=39,w=(149,-87),arc=20,tail=49,depth=1.32,flow=72),61:mod(pointdown,hip=(25,-99),arc=10,tail=47,flow=79)})
  if air:
   seq[42]=lift(mod(flare,arc=-52 if beat else -45),96 if beat else 27)
   seq[58]=mod(salute,w=(131,-181),arc=-29 if beat else -18,h=-27,el=(69,-134),free=(-95,-103),batwidth=1.65 if beat else 1.4)
   if beat:seq[58]=mod(seq[58],a=-9,hip=(-12,-126),w=(92,-214),el=(29,-168),free=(-114,-141),ef=(-66,-116),legs=b.finish['legs'],tail=-22,flow=-16,arc=-44)
  put(M,'MStars'+('Beat' if beat else '')+('Air' if air else ''),80,(10,42,58),seq)

