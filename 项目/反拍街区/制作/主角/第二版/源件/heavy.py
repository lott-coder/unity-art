"""BACKBEAT R2 | master poses. Positive Y down, neutral footprint at (0,0)."""
from pathlib import Path
import sys,copy
HERE=Path(__file__).resolve().parent
REV=HERE.parent
sys.path.insert(0,str(REV.parent/'源件'))
import ink
from landing import *
apply()
original=copy.deepcopy(book)

# Perspective redraw of the fingerless glove, enlarged towards the foreground.
base_hand=ink.hand
def weight(pt,a,shape,front,power):
 if shape!='strike':return base_hand(pt,a,shape,front,power)
 # Punching surface is a single readable plane, with a separate curled thumb.
 c=path(I,'M-14-8L-9-15L7-18L15-16L22-9L23 7L17 14L6 16L-9 12L-17 5Z',2.7)
 c+=path(S,'M4-14L13-14L19-9L21-2L20 7L14 11L4 8Z')
 c+=path(F,'M5-13L14-13L19-8L17-5L9-6L15-4L20-3L20 3L10 1L17 4L18 7L10 7L3 3Z')
 c+=line(I,'M9-6L19-5M9 0L21 2M6 5L15 8',1.9)
 c+=path(W,'M10-12H14L17-9L11-10Z')
 c+=path(D,'M-14 3L-11-10L-4-13L7-15L11-8L6-4L9 6L14 10L10 14L-5 10Z',2.7)
 c+=path(P,'M-11-5L-5-12L6-13L8-9L-5-7L-9-1Z')
 c+=path(A,'M-5-4L4-6L1-1L7-1L-3 7L0 1L-6 2Z')+path(F,'M-1 10L5 8L13 11L9 13Z')
 c+=line(W,'M-10-7L-9-1M-8 2L-6 5',1.9)
 return group('HeavyGlove'+str(front),tr(pt,a,power,power),c)
ink.hand=weight
# The shoulder rolls across the collar, while the gaze stays on the target.
original_head=ink.head
def watch(pt,angle,turn,blink,flick):
 if turn=='roll':return original_head((pt[0]-7,pt[1]-9),angle,'right',blink,flick)
 return original_head(pt,angle,turn,blink,flick)
ink.head=watch
original_torso=ink.torso
def roll(hip,a,turn,lag):return original_torso(hip,a,'back' if turn=='roll' else turn,lag)
ink.torso=roll
# The crouching transition is shared by the first and second punches.
hinge=pose((4,-107,19,4),((-32,-59),(-59,-16,1)),((49,-60),(51,-15,0)),((-16,-124),(20,-146)),((67,-122),(80,-153)),twist=.28,drag=22)
catch=pose((-7,-96,8,12),((-38,-51),(-62,-15,0)),((47,-55),(50,-15,0)),((-46,-126),(-6,-135)),((44,-113),(69,-142)),twist=.8,drag=34,flick=10)
sink=pose((-17,-82,6,11),((-58,-50),(-65,-15,0)),((39,-57),(57,-15,0)),((-80,-119),(-45,-127,'strike',-12)),((34,-115),(72,-130)),Ascale=1.04,drag=18,flick=-9)
drawback=pose((-24,-80,-11,0),((-66,-51),(-65,-15,0)),((29,-57),(58,-15,0)),((-103,-155),(-75,-177,'strike',-20)),((16,-108),(59,-113)),Ascale=1.18,drag=-16,flick=7)
loadfist=pose((-21,-77,-10,7),((-68,-50),(-65,-15,0)),((33,-55),(58,-15,0)),((-96,-146),(-88,-184,'strike',-28)),((21,-110),(65,-101)),Ascale=1.18,drag=-24,flick=14)
stepin=pose((2,-87,12,5),((-48,-54),(-75,-18,5)),((52,-53),(69,-15,0)),((-65,-169),(-44,-203,'strike',-28)),((54,-107),(85,-122)),Ascale=1.24,drag=-6,flick=-9)
wheelover=pose((21,-98,28,4),((-32,-54),(-84,-23,13)),((69,-63),(74,-15,0)),((31,-205),(79,-201,'strike',2)),((39,-105),(21,-85)),Ascale=1.36,twist=-.25,drag=37,shield=True,flick=-18)
drive=pose((32,-96,40,11),((-27,-56),(-90,-25,17)),((82,-63),(74,-15,0)),((110,-167),(148,-169,'strike',16)),((0,-103),(-29,-81)),turn='roll',twist=-.88,Ascale=1.46,drag=76,flick=-18,shield=True)
heavyhit=pose((46,-85,51,11),((-24,-45),(-90,-26,20)),((100,-59),(73,-15,0)),((143,-111),(191,-108,'strike',11)),((27,-110),(-14,-95)),turn='roll',twist=-1.08,Ascale=1.62,drag=101,flick=-25,shield=True)
thud=change(heavyhit,body=(48,-75,59,16),A=((139,-99),(183,-80,'strike',23)),drag=105,flick=-16,Ascale=1.53)
spill=pose((41,-67,68,27),((-23,-38),(-84,-23,12)),((98,-51),(73,-15,0)),((129,-81),(161,-48,'strike',41)),((21,-91),(-21,-101)),turn='roll',twist=-1,Ascale=1.32,drag=97,flick=4,shield=True)
overshoot=change(spill,body=(36,-63,67,25),A=((115,-69),(138,-33,'strike',63)),a=((-22,-36),(-77,-21,9)),drag=73,flick=12,Ascale=1.17)
braceback=pose((24,-68,56,17),((-31,-39),(-69,-19,6)),((84,-56),(73,-15,0)),((96,-73),(105,-37,'strike',77)),((2,-98),(-33,-87)),twist=-.66,drag=49,flick=9)
walkback=pose((11,-83,36,5),((-33,-49),(-57,-15,0)),((73,-58),(68,-15,0)),((57,-81),(87,-78)),((29,-127),(3,-101)),twist=-.39,drag=26,flick=-8)
upback=change(compress,body=(1,-97,23,8),A=((-16,-113),(24,-101)),B=((63,-120),(76,-145)),drag=43)

# LR pursuit is a straight line from heel through shoulder. Smaller exposed fist and no raised elbow.
glideGuard=pose((-2,-51,51,6),((-56,-33),(-111,-18,5)),((54,-50),(90,-23,-15)),((-25,-65),(-64,-46)),((78,-84),(99,-110)),drag=97,flick=8)
gather=pose((4,-72,40,2),((-57,-46),(-99,-22,11)),((62,-49),(74,-15,0)),((-17,-89),(-52,-81)),((61,-108),(38,-102)),drag=88,twist=.8,flick=-11)
spear=pose((12,-83,44,-2),((-43,-56),(-103,-38,24)),((69,-66),(65,-16,2)),((-11,-99),(-68,-92)),((94,-103),(120,-119)),Bscale=1.16,drag=98,flick=-21)
pursue=change(spear,body=(17,-88,48,0),a=((-51,-62),(-121,-40,23)),b=((78,-66),(58,-16,2)),A=((-14,-96),(-64,-84)),B=((121,-125),(178,-127)),drag=92,Bscale=1.21)
sprint=change(pursue,body=(18,-82,51,3),a=((-45,-55),(-112,-31,20)),B=((112,-120),(163,-126)),drag=78)
brake=pose((16,-90,38,9),((-31,-52),(-92,-22,10)),((67,-60),(56,-15,0)),((-19,-103),(-43,-78)),((98,-113),(134,-140)),drag=73)
retard=pose((10,-95,28,8),((-32,-55),(-75,-19,6)),((61,-59),(53,-15,0)),((-33,-116),(-5,-100)),((82,-119),(108,-145)),drag=55)
# LK sweeps the floor then rises behind the heel. Reuse the final kick arc into Chase.
slit=pose((-7,-44,12,1),((-65,-34),(-104,-17,2)),((58,-34),(128,-26,-12)),((-64,-53),(-87,-11,'palm',0)),((57,-84),(89,-111)),drag=87,twist=.7,bscale=1.17)
skim=pose((-4,-45,-31,-6),((-38,-32),(-76,-17,3)),((70,-41),(145,-26,-19)),((-84,-43),(-105,-11,'palm',0)),((16,-105),(59,-128)),drag=43,legs=1,twist=.65,bscale=1.22,cross=True)
climb=pose((2,-54,-60,-9),((68,-44),(150,-45,-36)),((42,-58),(12,-21,11)),((-96,-45),(-105,-11,'palm',0)),((-40,-79),(-3,-109)),drag=0,cross=True,ascale=1.24)
fish=pose((14,-79,-86,-30),((83,-69),(152,-87,-62)),((69,-73),(67,-15,0)),((-46,-36),(-50,-11,'palm',0)),((-102,-50),(-105,-11,'palm',0)),drag=30,plant=True,ascale=1.26)
flickup=change(lift,body=(16,-91,-99,-57),a=((78,-117),(137,-162,-83)),b=((64,-63),(85,-31,18)),B=((-105,-49),(-105,-11,'palm',0)),drag=42,ascale=1.27)
sitting=change(plant,body=(-6,-59,-43,2),a=((53,-58),(69,-15,0)),A=((-84,-46),(-93,-11,'palm',0)),drag=2)
# Air U draws both hands above the crown with both knees behind the hips. No heel below the fists.
foldUp=pose((0,-95,-18,-13),((-17,-54),(-68,-53,31)),((54,-89),(18,-45,33)),((-79,-169),(-69,-221)),((12,-178),(-34,-220)),drag=-17,flick=12)
clasp=pose((0,-95,-31,-8),((-28,-46),(-87,-59,37)),((61,-88),(29,-39,10)),((-95,-176),(-78,-229,'strike',-53)),((-23,-186),(-56,-226,'strike',-128)),Ascale=1.25,Bscale=1.1,drag=-46,flick=15)
arch=pose((0,-94,-4,0),((-46,-51),(-91,-78,53)),((46,-64),(2,-33,24)),((-38,-210),(12,-240,'strike',-15)),((60,-202),(32,-233,'strike',-99)),Ascale=1.36,drag=11,flick=-9)
swingDown=pose((0,-93,47,14),((-49,-59),(-97,-106,73)),((22,-50),(-26,-22,36)),((83,-181),(135,-152,'strike',39)),((101,-117),(133,-133,'strike',50)),Ascale=1.36,drag=56,flick=-11,shield=True)
clobber=pose((-4,-87,84,49),((-62,-93),(-88,-147,86)),((-46,-41),(-109,-57,39)),((69,-26),(93,19,'strike',77)),((113,-42),(119,9,'strike',92)),twist=-.73,Ascale=1.53,Bscale=1.22,drag=123,flick=-22,shield=True)
plunge=change(clobber,body=(-9,-92,90,61),a=((-66,-109),(-83,-161,97)),b=((-54,-45),(-112,-78,51)),A=((64,-29),(85,22,'strike',81)),B=((111,-38),(112,14,'strike',89)),drag=133,flick=-6)
downHold=change(plunge,body=(-12,-88,92,54),a=((-65,-105),(-101,-155,82)),b=((-52,-43),(-118,-69,55)),drag=109,flick=7)

cut=pose((1,-89,66,25),((-60,-77),(-108,-126,76)),((-6,-45),(-70,-31,15)),((99,-111),(142,-75,'strike',52)),((119,-82),(139,-56,'strike',67)),Ascale=1.48,Bscale=1.21,drag=94,flick=-15,shield=True)
lower=pose((0,-69,-14,9),((52,-60),(72,-15,0)),((-41,-54),(-47,-15,0)),((-64,-65),(-80,-34,'palm',-12)),((38,-96),(73,-111)),twist=.65,cross=True,drag=0)
recoil=pose((0,-87,-65,-35),((55,-97),(79,-62,-28)),((19,-70),(15,-23,10)),((-84,-51),(-78,-11,'palm',0)),((-61,-70),(-28,-45)),drag=1,cross=True,twist=.7)
swing=pose((0,-98,1,-11),((44,-99),(37,-52,3)),((-35,-63),(-66,-24,15)),((-58,-117),(-91,-83)),((43,-128),(76,-162)),drag=-7,flick=17,legs=1)
slideIn=pose((9,-63,51,9),((-42,-42),(-91,-21,10)),((61,-52),(75,-15,0)),((-14,-89),(-43,-71)),((87,-68),(116,-63)),drag=71,flick=9)
clip("Slide",15,(0,compress),(1,slideIn),(2,glideGuard),*original["Slide"][2][2:])
# The earliest buffered kick can replace Chase on its second displayed tick.
# Tuck once, turn the hips out, then share the folded-knee pose with AirLeft.
clip("Chase",11,(0,flickup),(1,recoil),(2,snatch),(3,changeleg),(4,swing),(6,kickoff),(8,original["Jump"][2][2][1]))
clip("Jump",16,(0,kickoff),(2,original["Jump"][2][2][1]),(5,air),*original["Jump"][2][4:])
clip("AirLeft",18,(0,snatch),(1,changeleg),*original["AirLeft"][2][1:])
clip("Elbow",21,*original["Elbow"][2][:5],(9,pull),*original["Elbow"][2][6:])
clip("Lift",31,*original['Lift'][2][:2],(3,lower),*original['Lift'][2][2:-2],(24,lower),(25,crouch),*original['Lift'][2][-2:])
clip("Hammer",43,(0,hinge),(2,catch),(4,sink),(6,drawback),(9,loadfist),(11,stepin),(12,wheelover),(13,drive),(14,heavyhit),(17,thud),(20,spill),(24,overshoot),(28,braceback),(32,walkback),(35,upback),(38,guard),(41,base))
clip("RushPunch",23,(0,glideGuard),(2,gather),(4,spear),(6,pursue),(7,sprint),(8,brake),(9,retard),(10,reel),(12,hinge),(14,compress),(17,guard),(20,base))
clip("Scoop",31,(0,glideGuard),(2,slit),(4,skim),(6,climb),(7,fish),(9,flickup),(11,riseK),(14,flickup),(16,fish),(18,tuck),(20,hand),(22,sitting),(23,lower),(24,crouch),(26,compress),(29,base))
clip("AirHammer",36,(0,apex),(2,foldUp),(4,clasp),(6,arch),(7,swingDown),(8,cut),(9,clobber),(13,plunge),(20,downHold),(28,plunge),(33,downHold))
