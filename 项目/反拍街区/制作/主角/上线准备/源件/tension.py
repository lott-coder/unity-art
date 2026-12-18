from duet import *
# Both the straight and slide touch the guard, then hold a wound wrist below the visor.
def take(key,last):return {t:q for t,q in e.mio[key][2] if t<=last}
soft=mod(e.drag,hip=(8,-91),a=21,h=9,arc=-149,tail=19,w=(53,-133),el=(58,-99),flow=33)
wait=mod(e.guard,hip=(-11,-95),legs=e.wide,h=12,a=3,w=(7,-149),arc=-124,el=(-54,-109),ef=(45,-104),free=(57,-150),flow=3,tail=-15)
ear=mod(wait,h=4,hip=(-14,-97),arc=-113,w=(-11,-151),free=(54,-160),el=(-62,-107),ef=(48,-118),tail=-12)
count=mod(ear,a=-1,hip=(-19,-89),h=-2,arc=-129,tail=-6,w=(-28,-158),free=(61,-153),el=(-72,-113),flow=-15,legs=((-51,-59),(-72,-16,0),(50,-68),(60,-22,6)))
ready=mod(count,hip=(-21,-83),h=-4,w=(-46,-150),arc=-144,tail=-10,flow=-21,el=(-85,-105),free=None,ef=(6,-102))
early=mod(count,hip=(-20,-85),arc=-131,h=4,free=None,ef=(2,-96))
for k in ['BatJab','BatDash']:
 seq={**take(k,9),11:soft,14:wait,17:mod(wait,h=13,blink=True,tail=-11),20:ear,24:mod(ear,arc=-116,h=1,tail=-19),27:count,31:mod(count,h=2,tail=-11),34:early,36:ready,37:e.wind}
 action(M,k+'Live',5,38,seq,k)
# The end of a horizontal miss and a lofted contact take different paths to a common overhead coil.
check=mod(e.settle,w=(49,-138),a=24,hip=(1,-86),legs=e.wide,arc=-71,free=(-24,-106),tail=31,el=(14,-96),flow=39)
fold=mod(e.settle,hip=(-2,-99),legs=e.wide,w=(30,-161),arc=-107,tail=12,free=None,ef=(48,-119),el=(-18,-130),flow=20)
brace=mod(e.pull,w=(-38,-176),arc=-112,hip=(-17,-98),a=-6,h=2,el=(-73,-143),ef=(-5,-121),flow=-9,tail=-8)
tight=mod(brace,w=(-53,-184),arc=-119,hip=(-23,-93),h=-5,a=-13,flow=-25,tail=-17,el=(-89,-134),ef=(-15,-138))
hold=mod(tight,a=-16,h=-8,w=(-68,-188),hip=(-28,-91),arc=-127,el=(-99,-132),tail=-23)
wait2={18:brace,22:mod(brace,arc=-115,tail=-14),25:tight,29:mod(tight,h=-2,tail=-23),32:hold,33:brace}
action(M,'BatSweepLive',7,34,{**take('BatSweep',12),14:check,16:fold,**wait2},'BatSweep')
action(M,'BatBeatLive',6,34,{**take('BatBeat',11),13:mod(e.reach,legs=e.wide,arc=-99,w=(38,-189),tail=29),15:fold,**wait2},'BatBeat')
# Downstroke, pull and rise, or a flat line drive. Keep a visible third beat even against armor.
crown=mod(e.high,legs=e.wide,w=(-9,-223),arc=-113,hip=(-10,-109),a=-4,h=5,el=(-60,-171),ef=(24,-187))
cleaver=mod(crown,hip=(7,-103),a=20,w=(65,-204),arc=-62,el=(9,-177),ef=(73,-164),flow=18,front=True)
chop=mod(e.hit,hip=(24,-95),w=(109,-164),arc=-32,depth=1.02,el=(76,-137),ef=(97,-130),tail=24)
star=mod(e.hit,hip=(34,-81),a=51,h=12,legs=((-27,-55),(-92,-29,15),(84,-64),(67,-16,0)),w=(129,-106),arc=15,depth=1.18,batwidth=1.52,el=(104,-143),ef=(87,-111),front=True,flow=112,tail=50)
press=mod(star,hip=(33,-70),w=(112,-86),arc=28,depth=1,el=(91,-101),ef=(74,-82),tail=57,a=63,flow=120)
bottom=mod(press,hip=(27,-63),w=(105,-64),arc=19,depth=.96,a=65,el=(86,-93),ef=(73,-63),h=31,tail=67)
action(M,'BatDrop',7,32,{0:tight,2:crown,4:cleaver,6:chop,7:star,10:press,12:bottom,15:e.over,18:e.edge,21:e.tuck,25:e.guard,30:e.idle})
sling=mod(e.turn,hip=(-8,-84),arc=-185,tail=33,flow=35)
loft=mod(e.skim,hip=(18,-77),w=(95,-76),arc=-17,el=(54,-62),legs=e.lunge,flow=77,tail=48)
pluck=mod(e.moon,hip=(19,-104),a=12,w=(115,-114),arc=-39,legs=e.lunge,depth=1.09,el=(76,-89),ef=(93,-124),batwidth=1.38,tail=42,flow=69)
action(M,'BatSpin',6,29,{0:brace,1:e.reload,2:sling,4:e.edge,5:loft,6:pluck,9:e.moon,11:e.peak,14:e.reach,17:fold,20:check,23:e.guard,27:e.idle})
flatcut=mod(e.blast,hip=(31,-96),w=(137,-143),arc=-2,depth=1.13,legs=((-18,-62),(-86,-33,21),(88,-66),(71,-16,0)),a=39,h=-2,el=(98,-114),ef=(84,-156),tail=35,flow=94,batwidth=1.39)
pullback=mod(e.past,hip=(27,-87),w=(131,-142),arc=-23,tail=49,flow=117)
action(M,'BatAlt',8,34,{0:hold,2:e.windup,4:e.launch,6:e.pivot,7:mod(e.hit,arc=-18),8:flatcut,11:pullback,14:e.spin,17:e.trip,20:e.balance,24:e.turn,28:e.guard,32:e.idle})
# Charge. Plant the heel before the barrel reaches the foreshortened center of the turn.
load=mod(e.windup,hip=(-41,-87),w=(-94,-174),arc=-149,tail=-26,flow=-23)
push=mod(e.launch,hip=(-11,-79),a=12,w=(1,-137),arc=-166,legs=((-56,-44),(-81,-19,4),(62,-54),(74,-16,0)))
full=mod(e.blast,hip=(40,-89),w=(148,-134),el=(106,-129),ef=(91,-155),arc=-18,batwidth=1.56,tail=46,depth=1.17,flow=112,legs=((-16,-64),(-78,-58,38),(99,-65),(75,-16,0)))
roundoff=mod(e.past,hip=(38,-91),w=(125,-167),arc=-51,a=47,flow=129,tail=66)
twirl=mod(e.spin,w=(54,-154),arc=-158,tail=71,flow=134,legs=((-33,-72),(-68,-94,61),(70,-59),(73,-16,0)))
for isbeat in [False,True]:
 action(M,'BatChargeBeat' if isbeat else 'BatChargeLive',7,35,{0:e.ready,1:load if isbeat else e.windup,3:push,5:e.pivot,6:mod(e.hit,arc=-13,depth=.69),7:full if isbeat else mod(flatcut,arc=-14,w=(135,-127),tail=24),10:roundoff if isbeat else pullback,13:twirl if isbeat else e.spin,16:e.trip,20:e.balance,24:e.turn,28:e.tuck,31:e.guard,34:e.idle},'BatCharge')
# Hammer. Weight transfers from rear foot through the hip as the lead shoe locks.
fist=mod(ap.heavyhit,body=(47,-88,49,8),A=((142,-126),(197,-112,'strike',13)),Ascale=1.82,drag=118,flick=-29,b=((106,-64),(73,-15,0)))
thump=mod(ap.thud,body=(52,-72,63,19),A=((145,-92),(189,-76,'strike',27)),Ascale=1.69,drag=125)
loadf=mod(ap.loadfist,body=(-29,-71,-15,4),A=((-104,-148),(-103,-193,'strike',-38)),drag=-38,flick=18)
clip(A,'HammerLive',43,{**dict(ap.book['Hammer'][2]),9:loadf,14:fist,17:thump,19:ap.spill},contact=(14,))
action(A,'DriveChargeLive',7,35,{**dict(e.apai['DriveCharge'][2]),2:loadf,7:mod(fist,body=(54,-84,55,5),A=((151,-119),(210,-110,'strike',11)),Ascale=1.91,drag=120),10:thump},'DriveCharge')
# Back hook somersault. Hands carry the pelvis past the shoulders before the other foot plants.
hook1=mod(ap.plant,body=(0,-66,-24,8),a=((67,-78),(83,-34,-14)),A=((-71,-49),(-89,-11,'palm',0)))
hook2=mod(ap.hand,body=(2,-80,-78,-41),a=((74,-95),(112,-71,-52)),b=((62,-62),(63,-24,-27)),drag=-15)
hook3=mod(ap.lift,body=(10,-95,-102,-69),a=((89,-119),(167,-155,-56)),b=((51,-122),(82,-92,-21)),ascale=1.38,drag=45,flick=-18)
hook4=mod(ap.riseK,body=(0,-127,-142,-105),a=((28,-195),(79,-247,-86)),b=((39,-159),(84,-185,-64)),A=((-35,-56),(-41,-11,'palm',0)),B=((-76,-51),(-99,-11,'palm',0)),drag=81)
hook5=mod(ap.swivel,body=(-5,-142,-189,-148),a=((-61,-193),(-86,-242,-138)),b=((48,-163),(31,-215,-78)),A=((47,-68),(42,-11,'palm',0)),B=((-55,-63),(-57,-11,'palm',0)))
hook6=mod(ap.swivel,body=(-24,-105,-242,-260),a=((-81,-102),(-122,-67,-25)),b=((-25,-154),(-82,-175,-93)),A=((54,-67),(66,-11,'palm',0)),B=((46,-51),(82,-11,'palm',0)),drag=102)
hook7=mod(ap.lower,body=(-26,-72,63,37),a=((-67,-56),(-78,-15,0)),b=((23,-61),(49,-15,0)),A=((43,-68),(67,-11,'palm',-24)),B=((95,-73),(106,-38)))
action(A,'DriveAlt',7,31,{0:old('Duck',12),2:ap.lower,3:hook1,5:hook2,6:mod(hook3,a=((78,-95),(145,-104,-43))),7:hook3,10:hook4,12:hook5,14:hook6,16:hook7,18:ap.lower,21:ap.crouch,24:ap.compress,28:ap.guard,30:ap.base})

