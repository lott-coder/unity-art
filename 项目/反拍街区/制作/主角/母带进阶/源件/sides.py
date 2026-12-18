"""Twin press and multitrack: two different dances on the same stage."""
from score import *
import drive as d
# Folding inward, then breaking the two halves apart with a springing uppercut.
openarms=mod(v.toprock,body=(-6,-105,-9,-9),A=((-92,-150),(-139,-171,'sign',194)),B=((66,-153),(125,-173,'sign',-15)),drag=-39)
clap=mod(ap.compress,body=(-7,-82,16,11),A=((42,-105),(92,-150,'strike',-47)),B=((76,-155),(100,-132,'strike',56)),Ascale=1.34,Bscale=1.26,drag=46)
catch=mod(clap,body=(23,-92,19,-7),A=((94,-100),(132,-134,'strike',-29)),B=((75,-180),(124,-163,'strike',27)),Ascale=1.46,Bscale=1.33,drag=82)
squeeze=mod(ap.shoulder,body=(31,-88,44,1),A=((140,-112),(89,-150,'strike',-143)),Ascale=1.35,B=((73,-83),(99,-120,'strike',-52)),drag=83)
split=mod(squeeze,body=(24,-87,32,-4),A=((121,-144),(73,-192,'strike',-115)),B=((2,-91),(-49,-71,'sign',175)),drag=94)
sink=mod(ap.loadfist,body=(-18,-62,34,4),A=((-43,-62),(-6,-37,'strike',28)),B=((69,-114),(93,-153)),drag=72)
upper=mod(ap.heavyhit,body=(32,-113,18,-15),A=((110,-106),(142,-181,'strike',-67)),B=((-14,-94),(-65,-113,'sign',-160)),Ascale=1.83,a=((-27,-53),(-89,-35,23)),b=((89,-65),(81,-15,0)),drag=63,ext=True)
ceiling=mod(upper,body=(21,-129,-8,-28),A=((66,-191),(86,-263,'strike',-76)),a=((-37,-77),(-69,-52,43)),b=((78,-137),(42,-76,33)),drag=-17)
openleg=mod(ceiling,body=(7,-107,-25,-24),A=((21,-213),(11,-254,'strike',-104)),B=((-81,-128),(-127,-98)),drag=-52)
crush={0:ap.guard,3:e.ear,6:openarms,9:ap.crouch,11:clap,12:catch,15:split,18:d.heelturn,20:d.turn,21:ap.shoulder,22:squeeze,25:split,28:openarms,31:d.root,34:sink,36:d.dig,37:d.scoop,38:upper,41:lift(ceiling,34),44:lift(openleg,59),47:lift(ap.air,21),49:ap.crouch,52:ap.swing,55:e.ear,57:ap.guard}
put(A,'ACrush',58,(12,22,38),crush)
put(A,'ACrushAir',58,(12,22,38),{**crush,36:ap.kickoff,37:lift(d.scoop,49),38:lift(ceiling,103),41:lift(openleg,158),44:lift(ap.air,112),47:lift(ap.air,43)})
# Distinct outward/returning trajectories under the same side-actor time.
l={0:ap.glideGuard,4:ap.gather,7:ap.stepin,10:d.turn,12:d.pierce,15:d.boring,17:d.ease,19:ap.fold,21:ap.snap,22:ap.breakKick,25:d.heelcatch,28:ap.crouch,32:d.root,36:d.dig,38:d.mountain,42:d.skyhand,45:d.hang,49:ap.compress,54:ap.guard}
r={0:ap.fold,5:d.cutin,8:ap.load,10:ap.snap,12:ap.breakKick,14:d.heelcatch,17:ap.unwind,20:ap.spear,22:v.fist,25:v.thump,28:ap.braceback,31:ap.fold,34:d.cutin,36:d.swingleg,38:d.rail,42:d.split,46:ap.fold,50:ap.crouch,54:ap.guard}
for k,seq in [('Left',l),('Right',r)]:
 put(A,'ACrush'+k,58,(12,22,38),seq)
# Matrix: call four channels out in order, make each cue unmistakable at 145 px.
stamp=mod(ap.fold,body=(-7,-125,-9,-2),a=((72,-143),(59,-63,-21)),A=((-76,-184),(-109,-219,'sign',-124)),B=((46,-177),(85,-206,'sign',-20)),drag=-28)
lead=mod(ap.compress,body=(22,-81,29,-4),a=((-54,-42),(-99,-28,17)),b=((90,-58),(77,-15,0)),A=((-24,-110),(-68,-155,'sign',-130)),B=((113,-129),(174,-124,'sign',-5)),Bscale=1.55,drag=61)
cueup=mod(d.cutin,body=(7,-112,-7,-17),a=((74,-155),(83,-81,-28)),A=((-78,-182),(-104,-241,'sign',-83)),B=((62,-194),(129,-214,'sign',-19)),Bscale=1.32,drag=-25)
fling=mod(d.heelturn,body=(0,-103,2,-5),A=((75,-163),(128,-184,'sign',-23)),B=((-69,-166),(-125,-191,'sign',-154)),a=((44,-63),(64,-15,0)),b=((-53,-61),(-76,-19,5)),drag=-37)
lowcue=mod(ap.sweep,body=(12,-64,-34,-9),a=((77,-51),(149,-42,-31)),A=((-74,-58),(-83,-11,'palm',0)),B=((72,-127),(129,-161,'sign',-20)),Bscale=1.4,drag=-4)
twist=mod(ap.wheel,body=(4,-127,-154,-128),a=((83,-154),(129,-215,-114)),b=((-13,-181),(-78,-183,48)),A=((-87,-71),(-80,-11,'palm',0)),B=((-19,-51),(2,-11,'palm',0)),turn='roll',drag=161)
freeze=mod(ap.wheel,body=(5,-152,178,149),a=((25,-218),(93,-263,-137)),b=((-59,-198),(-79,-272,-142)),A=((63,-69),(40,-11,'palm',0)),B=((-51,-53),(-51,-11,'palm',0)),ascale=1.36,bscale=1.18,drag=-143,ext=True)
handspin=mod(freeze,body=(4,-139,154,115),a=((87,-174),(161,-135,-73)),b=((-52,-199),(-12,-261,-136)),A=((76,-70),(68,-12,'palm',0)),B=((-7,-47),(-62,-94,'sign',-126)),turn='roll',drag=115)
hammerheel=mod(handspin,body=(9,-118,141,100),a=((94,-107),(149,-44,-51)),b=((-53,-146),(-87,-211,-144)),A=((80,-63),(56,-11,'palm',0)),B=((5,-43),(-30,-11,'palm',0)),ascale=1.61,bscale=1.32,drag=70)
disk=mod(ap.wheel,body=(10,-147,173,142),a=((89,-92),(146,-27,-11)),b=((-69,-92),(-136,-36,25)),A=((66,-58),(52,-11,'palm',0)),B=((-38,-54),(-48,-11,'palm',0)),ascale=1.7,bscale=1.48,drag=134)
matrix={0:ap.guard,3:openarms,6:stamp,8:mod(stamp,drag=-44),10:lead,13:clap,16:openarms,18:ap.fold,19:cueup,22:v.toprock,25:d.step,27:d.heelturn,28:fling,31:d.step,33:ap.lower,35:g.heel,37:lowcue,40:ap.hand,42:ap.tuck,44:twist,46:freeze,49:mod(freeze,drag=-128,flick=12),51:handspin,53:v.inverted,54:hammerheel,55:disk,58:mod(disk,body=(12,-138,176,144),drag=81),60:ap.tuck,62:ap.hand,65:g.retrieve,67:ap.crouch,70:ap.swing,72:e.ear,75:ap.guard}
put(A,'AMatrix',76,(10,19,28,37,55),matrix)
put(A,'AMatrixAir',76,(10,19,28,37,55),{**matrix,51:lift(handspin,40),53:lift(v.inverted,121),54:lift(hammerheel,144),55:lift(disk,120),58:lift(hammerheel,63),60:disk,62:ap.tuck,64:ap.hand})
for k,seq in [('Left',{0:ap.glideGuard,4:d.turn,7:ap.spear,10:d.pierce,13:d.boring,16:v.toprock,19:ap.fold,23:d.cutin,26:d.swingleg,28:d.rail,31:d.split,34:d.heelcatch,37:lowcue,41:ap.hand,45:twist,49:handspin,53:v.inverted,55:disk,59:ap.tuck,63:ap.hand,67:ap.crouch,70:ap.tap}),
 ('Right',{0:d.cutin,5:ap.fold,10:d.heelturn,14:ap.unwind,17:ap.drive,19:v.fist,22:v.thump,25:ap.braceback,28:ap.compress,32:d.root,35:d.dig,37:d.mountain,41:d.hang,46:ap.fold,49:d.swingleg,52:d.rail,55:hammerheel,59:ap.tuck,63:ap.hand,67:ap.crouch,70:ap.tap})]:
 put(A,'AMatrix'+k,76,(10,19,28,37,55),seq)

