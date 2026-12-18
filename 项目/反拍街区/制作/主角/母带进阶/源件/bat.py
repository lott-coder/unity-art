"""Mio. Slide, catch with the knob, release through the crown of the swing."""
from score import *
def prior_m(k,t):return e.current(e.mio[k][2],t)
# Hook the belt line with the knob and rotate the barrel through a half-circle.
snare=mod(e.turn,hip=(-9,-87),a=19,h=-5,w=(73,-131),arc=-171,el=(8,-99),free=(-45,-134),flow=49)
hook=mod(snare,hip=(21,-74),a=44,w=(129,-103),arc=-202,el=(81,-92),ef=(9,-124),tail=44,free=(-23,-146),front=True,depth=.68,flow=101)
reel=mod(hook,hip=(12,-68),a=32,w=(92,-83),arc=-231,el=(44,-89),ef=(53,-124),free=None,depth=.51,tail=27)
under=mod(e.hit,hip=(16,-65),a=19,h=-12,w=(81,-67),arc=15,el=(47,-61),ef=(63,-99),legs=e.wide,tail=32)
reverse=mod(e.hit,hip=(26,-108),a=-7,h=-26,w=(109,-149),arc=-57,el=(56,-117),ef=(-29,-126),free=(-95,-140),depth=1.10,batwidth=1.37,tail=-4,flow=9)
finish=mod(reverse,hip=(32,-128),a=-13,free=(-86,-175),w=(78,-203),arc=-73,el=(37,-151),ef=(4,-178),legs=((-22,-89),(-59,-52,41),(64,-69),(68,-16,0)),tail=-2,flow=11)
pullaway=mod(e.pull,hip=(2,-112),a=-21,w=(-37,-195),arc=-112,h=-22,el=(-84,-155),free=(73,-148),ef=(16,-121),tail=-42)
reelseq={0:v.brace,1:snare,3:hook,4:reel,6:under,7:reverse,9:finish,12:pullaway,15:v.fold,18:v.ear,22:e.guard,26:e.idle}
put(M,'MReel',30,7,reelseq)
def toss(q,z,legs,**kw):return lift(mod(q,legs=legs,**kw),z)
put(M,'MReelHigh',30,7,{**reelseq,3:toss(hook,38,v.toe,h=-15),4:toss(reel,82,v.leap,h=-26),6:toss(under,139,v.knees,w=(68,-112),h=-29),7:toss(reverse,174,v.whip,w=(91,-157),h=-19),9:toss(finish,183,v.knees),12:toss(pullaway,115,v.leap),14:toss(v.fold,37,v.toe),15:mod(v.fold,hip=(-7,-83),tail=-14)})
# The late clock is identical to the shipped 14–30 window.
heel=prior_m('BatSlide',0)
pitch=mod(heel,hip=(-8,-51),a=51,h=12,w=(-3,-68),arc=-126,el=(-25,-87),free=(111,-66),ef=(83,-48),flow=109)
line=mod(hook,legs=heel['legs'],hip=(24,-55),a=45,h=-5,w=(151,-75),arc=-181,depth=.87,el=(95,-61),free=(-37,-52),ef=(18,-54),tail=56,flow=114)
stolen=mod(line,hip=(37,-53),a=55,h=-7,w=(177,-78),arc=-188,depth=1.05,el=(133,-76),free=(-21,-43),ef=(43,-57),front=True,tail=72,flow=128)
finishslide=mod(stolen,hip=(27,-64),a=56,w=(156,-95),arc=-178,el=(109,-92),tail=47,legs=e.lunge)
put(M,'MSteal',38,6,{0:heel,2:pitch,4:line,5:mod(line,w=(162,-78),arc=-182),6:stolen,8:finishslide,10:mod(v.soft,w=(86,-115),arc=-147),**{t:p for t,p in v.book[M,'BatDashLive'][2].items() if t>=11}})
# Broad rising U. Hold and release pivot on the rear cleat, not an overhead windup.
load=mod(e.ready,hip=(-31,-76),a=-8,h=7,w=(-64,-104),arc=-183,el=(-96,-94),ef=(-19,-93),tail=-4,flow=-20)
sink=mod(load,hip=(-26,-70),a=9,w=(-33,-80),arc=-164,legs=e.wide,el=(-68,-118),ef=(25,-88),tail=-8)
dig=mod(e.turn,hip=(-11,-58),a=42,h=8,w=(29,-48),arc=-169,el=(-5,-51),ef=(54,-87),free=None,depth=.78,tail=47,flow=64)
pivot=mod(dig,hip=(2,-59),w=(55,-57),arc=-208,depth=.39,tail=54)
round=mod(e.hit,hip=(16,-65),a=33,h=1,w=(96,-66),arc=15,el=(69,-52),ef=(64,-89),legs=e.lunge,flow=83,tail=39)
rising=mod(reverse,free=None,hip=(30,-103),a=19,w=(122,-141),arc=-39,depth=1.21,batwidth=1.59,el=(81,-118),ef=(78,-154),legs=e.lunge,tail=27,flow=65)
reach=mod(finish,free=None,hip=(24,-127),a=-11,h=-29,w=(86,-217),arc=-68,tail=1,flow=9,el=(46,-186),ef=(31,-156),depth=1.2)
sail=mod(reach,hip=(9,-118),a=-24,w=(23,-222),arc=-108,el=(-41,-202),ef=(-12,-163),tail=-27,flow=-40)
put(M,'MArc',37,10,{0:e.guard,2:load,5:sink,7:dig,8:pivot,9:round,10:rising,13:reach,16:sail,19:pullaway,22:e.pull,25:v.fold,29:v.wait,34:e.idle})
spring=mod(rising,hip=(35,-119),w=(126,-174),arc=-43,el=(86,-125),ef=(64,-169),legs=((-16,-60),(-84,-52,31),(88,-63),(77,-16,0)),a=12,h=-21,tail=26,flow=74,depth=1.28)
takeoff=mod(spring,a=2,h=-24,w=(105,-176),arc=-50,tail=31,legs=v.whip)
for beat in [False,True]:
 arc={0:prior_m('Charge',32),1:load,3:dig,5:pivot,6:round,7:spring,10:reach,13:sail,16:pullaway,19:e.pull,23:v.fold,26:v.wait,31:e.idle}
 if beat:arc.update({1:mod(load,hip=(-44,-69),tail=-28),5:mod(pivot,w=(39,-53),tail=63),6:mod(round,tail=49),7:lift(takeoff,33),10:toss(reach,73,v.knees,tail=25),13:toss(sail,50,v.leap,tail=15),16:toss(pullaway,11,v.toe),19:mod(e.pull,hip=(-16,-74),h=14,tail=-38)})
 put(M,'MArcFull'+('Beat' if beat else ''),35,7,arc)
# Comet: clasp both hands, show the barrel above the face before the full-body fold.
aloft=prior_m('BatDive',0)
spin=mod(e.turn,hip=(-12,-118),a=9,h=16,w=(-51,-176),arc=-172,el=(-76,-141),ef=(13,-139),free=None,legs=v.knees,tail=-23)
top=mod(v.crown,legs=v.knees,w=(13,-230),arc=-101,h=16,tail=4)
swing=mod(v.chop,legs=v.leap,hip=(17,-89),a=38,h=21,w=(105,-132),arc=-9,el=(82,-164),ef=(66,-102),flow=96)
comet=mod(e.hit,hip=(21,-103),a=71,h=49,w=(112,-34),arc=68,depth=1.14,batwidth=1.65,el=(79,-82),ef=(135,-87),legs=((-25,-157),(-94,-161,81),(-19,-43),(-74,-88,58)),tail=85,flow=148,front=True)
sinkair=mod(comet,hip=(19,-84),a=88,h=64,w=(100,-2),arc=79,el=(66,-51),ef=(143,-47),flow=163,tail=96)
put(M,'MComet',34,9,{0:aloft,2:spin,4:top,6:mod(top,arc=-68,w=(64,-211)),8:swing,9:comet,12:sinkair,16:mod(sinkair,arc=97,w=(86,1),tail=115,depth=.94),20:prior_m('BatDive',19),25:prior_m('BatDive',26),30:aloft})

