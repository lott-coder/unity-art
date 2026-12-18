"""A. Weight over one hip, release, then catch the returning limb."""
from score import *
# Hip unwinds anticlockwise from the previous shoulder impact.
step=mod(ap.unwind,body=(5,-77,33,14),A=((87,-117),(38,-138)),B=((-5,-92),(-64,-73)),drag=85)
heelturn=mod(ap.shoulder,body=(-13,-86,6,8),a=((43,-64),(62,-15,0)),b=((-64,-96),(-111,-53,35)),A=((64,-122),(89,-84)),B=((-68,-165),(-87,-130)),drag=8)
cutin=mod(ap.fold,body=(-2,-98,-28,-7),a=((67,-103),(79,-56,-23)),b=((-45,-62),(-67,-18,5)),A=((-102,-108),(-127,-67)),B=((21,-170),(59,-151)),drag=-40)
swingleg=mod(ap.breakKick,body=(1,-121,-56,-23),a=((57,-161),(109,-117,-79)),b=((47,-87),(74,-32,-17)),A=((-110,-99),(-126,-52,'sign',125)),B=((-27,-145),(12,-183)),ascale=1.21)
rail=mod(swingleg,body=(8,-122,-63,-23),a=((82,-155),(154,-194,-110)),b=((81,-104),(160,-87,-54)),A=((-108,-113),(-138,-67,'sign',115)),B=((-21,-157),(1,-204)),ascale=1.52,bscale=1.23,drag=-59)
rail2=mod(rail,body=(3,-116,-70,-29),a=((74,-173),(111,-223,-120)),b=((74,-126),(155,-108,-62)),drag=-86)
split=mod(swingleg,a=((54,-173),(56,-226,-112)),b=((37,-84),(100,-53,-24)),body=(-4,-103,-66,-38))
heelcatch=mod(ap.fold,body=(-7,-90,-40,-10),a=((65,-131),(113,-96,-44)),A=((-87,-101),(-89,-42)),drag=-81)
put(A,'AFracture',32,9,{0:ap.unwind,2:step,4:heelturn,6:cutin,8:swingleg,9:rail,11:rail2,14:split,16:heelcatch,18:ap.fold,21:ap.crouch,24:ap.compress,27:ap.swing,30:ap.guard})
# Borer. Let the lower shoulder turn under, so it reads differently from RushPunch.
screw=mod(ap.glideGuard,body=(2,-53,64,14),A=((34,-83),(-14,-121,'strike',-148)),B=((95,-41),(89,-83)),drag=112)
turn=mod(ap.shoulder,body=(23,-62,57,3),a=((80,-56),(64,-15,0)),b=((-47,-35),(-111,-28,18)),A=((117,-96),(71,-129,'strike',-130)),Ascale=1.28,drag=84)
pierce=mod(ap.heavyhit,body=(32,-56,68,4),a=((-42,-38),(-120,-28,17)),b=((97,-54),(75,-15,0)),A=((127,-84),(192,-101,'strike',-13)),B=((53,-45),(6,-66)),Ascale=1.6,flick=-28,drag=131)
boring=mod(pierce,body=(45,-65,55,1),A=((132,-87),(192,-117,'strike',-26)),drag=113,Ascale=1.43)
ease=mod(ap.elbow,body=(31,-83,37,6),a=((-28,-49),(-78,-27,20)),b=((79,-61),(65,-15,0)),A=((105,-87),(135,-147,'strike',-61)),drag=83)
put(A,'ABorer',24,6,{0:ap.slip,2:screw,4:turn,5:mod(turn,A=((114,-85),(143,-106,'strike',-39))),6:pierce,8:boring,10:ease,12:ap.spear,15:ap.brake,18:ap.compress,21:ap.guard,23:ap.base})
# Low palms, scooping under the chin. Open, upturned palm design replaces the punch hand.
root=mod(ap.crouch,body=(-22,-76,27,6),a=((-65,-54),(-92,-18,5)),b=((47,-52),(67,-15,0)),A=((-61,-88),(-32,-31,'palm',9)),B=((61,-96),(81,-51,'palm',7)),drag=56)
earth=mod(root,body=(-25,-56,53,8),A=((-38,-45),(-12,-11,'palm',0)),B=((77,-72),(106,-13,'palm',0)),drag=96)
dig=mod(earth,body=(4,-55,49,0),A=((43,-34),(89,-13,'palm',-4)),B=((100,-64),(131,-44,'palm',-15)),Ascale=1.39,drag=107)
scoop=mod(ap.drive,body=(23,-85,38,-10),A=((83,-62),(141,-75,'palm',-21)),B=((44,-103),(68,-94,'palm',-21)),Ascale=1.62,drag=89)
mountain=mod(ap.drive,body=(38,-119,14,-21),a=((-28,-62),(-85,-41,25)),b=((94,-67),(75,-15,0)),A=((99,-116),(149,-178,'palm',-49)),B=((8,-124),(-39,-115,'sign',174)),Ascale=1.92,drag=45)
skyhand=mod(mountain,body=(35,-133,-14,-33),A=((67,-191),(94,-258,'palm',-69)),a=((-19,-100),(-73,-70,55)),b=((68,-78),(76,-21,8)),drag=-6)
hang=mod(skyhand,body=(14,-119,-21,-29),ext=True,A=((17,-224),(10,-266,'palm',-89)),a=((-45,-63),(-72,-29,16)),drag=-44)
returnhand=mod(ap.guard,body=(-10,-104,-14,-6),A=((-73,-186),(-89,-222,'palm',-152)),drag=-41)
put(A,'AQuake',40,13,{0:ap.hinge,3:root,6:earth,9:mod(earth,body=(-30,-51,55,12),drag=121),11:dig,12:scoop,13:mountain,15:skyhand,18:hang,21:returnhand,24:ap.fold,28:ap.compress,33:ap.guard,38:ap.base})
# Aerial corkscrew: trail arm and foot point backward around the forward folded knee.
coil=mod(ap.air,body=(-10,-118,-26,-2),a=((51,-173),(14,-101,23)),b=((-55,-79),(-97,-109,65)),A=((-117,-137),(-125,-184)),B=((20,-212),(67,-183)),drag=-51)
back=mod(ap.shoulder,body=(5,-107,22,28),a=((-47,-65),(-91,-101,66)),b=((64,-119),(9,-77,12)),A=((79,-189),(29,-222)),B=((-27,-170),(-63,-205)),drag=43)
dive=mod(ap.air,body=(9,-93,47,39),a=((82,-73),(15,-120,40)),b=((-57,-131),(-87,-182,86)),A=((-12,-208),(-72,-207,'sign',176)),B=((127,-116),(118,-171)),drag=89)
meteor=mod(dive,body=(36,-84,71,53),a=((113,0),(48,-52,29)),b=((-11,-138),(-61,-173,72)),A=((18,-172),(-47,-199,'sign',191)),B=((153,-57),(163,-104)),ascale=1.35,drag=135,shield=True)
plunge=mod(meteor,body=(32,-71,79,70),a=((107,11),(34,-20,27)),b=((-5,-125),(-35,-188,75)),drag=151)
put(A,'AMeteor',34,9,{0:ap.air,2:coil,4:back,6:mod(back,body=(8,-103,43,27)),8:dive,9:meteor,12:plunge,16:mod(plunge,drag=134,flick=19),21:dive,24:ap.foldUp,27:ap.air,31:ap.fall})

