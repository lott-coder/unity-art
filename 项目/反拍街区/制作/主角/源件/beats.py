"""Keys use 60 Hz tick numbers. Author in profile with the ground at y = 0."""
from ink import *
def pose(body,a,b,A,B,**etc):
 return dict(body=body,a=a,b=b,A=A,B=B,**etc)
def change(p,**kw):return {**p,**kw}
def shift(pts,x=0,y=0):return tuple((p[0]+x,p[1]+y,*p[2:]) for p in pts)
home=((-36,-62),(-52,-15,0))
toe=((43,-71),(47,-15,0))
base=pose((-6,-111,10,4),home,toe,((-49,-132),(-12,-126)),((50,-136),(70,-168)),drag=7)
jab=pose((9,-107,26,-4),((-25,-62),(-67,-15,0)),((58,-64),(54,-15,0)),((-24,-139),(14,-161)),((93,-150),(152,-148)),Bscale=1.17,drag=40)
lift=pose((14,-95,-106,-74),((54,-145),(111,-197,-116)),((75,-81),(102,-40,22)),((-43,-36),(-55,-11,'palm',0)),((-95,-45),(-119,-11,'palm',0)),drag=45,ascale=1.25,plant=True)


book={}
def clip(name,end,*keys,loop=False):
 assert keys[0][0]==0 and keys[-1][0]<end and all(b[0]>a[0] for a,b in zip(keys,keys[1:]))
 book[name]=(end,loop,keys)
def inbet(a,b,t):
 if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)) and len(a)==len(b):return tuple(inbet(x,y,t) for x,y in zip(a,b))
 if type(a) in (int,float) and type(b) in (int,float):return a*(1-t)+b*t
 return b if t>=.5 else a
def tween(a,b,t=.5):
 defaults={'ascale':1,'bscale':1,'Ascale':1,'Bscale':1,'twist':1,'drag':0,'flick':0}
 return {k:inbet(a.get(k,defaults.get(k)),b.get(k,defaults.get(k)),t) for k in a.keys()|b.keys()}
# 60 Hz, one key per exposed cel. Recovery is cut off by the next move at Link.
compress=pose((-11,-100,15,11),((-43,-56),home[1]),((48,-63),toe[1]),((-53,-127),(-25,-146)),((52,-118),(63,-149)),drag=14,flick=-11)
guard=pose((-1,-116,5,-4),((-30,-67),home[1]),((43,-74),toe[1]),((-42,-122),(-5,-135)),((48,-145),(64,-177)),drag=-9,flick=5)
jabBack=change(compress,B=((41,-129),(48,-157)),A=((-53,-130),(-22,-118)),twist=.78,flick=6)
flick=change(jab,body=(6,-108,23,-1),A=((-19,-141),(12,-154)),B=((90,-151),(144,-152)),drag=46,flick=-11)
reel=pose((4,-105,18,3),((-29,-64),(-62,-15,0)),((52,-62),(53,-15,0)),((-32,-130),(3,-145)),((74,-137),(107,-157)),drag=31)
clip('Jab',19,(0,base),(2,jabBack),(4,tween(jabBack,jab,.5)),(5,jab),(7,flick),(9,reel),(12,tween(reel,guard)),(15,guard),(17,base))
coil=pose((-6,-96,-3,-10),((-33,-51),(-61,-15,0)),((51,-57),toe[1]),((-54,-137),(-15,-152)),((39,-137),(65,-160)),drag=13)
elbow=pose((21,-98,38,-9),((-24,-54),(-70,-19,7)),((64,-54),(55,-15,0)),((120,-132),(69,-156)),((3,-132),(-31,-113)),twist=-.84,turn='back',drag=46,shield=True)
elbow=change(elbow,turn='right')
hook=change(elbow,body=(23,-97,43,-5),A=((116,-121),(69,-149)),B=((-7,-135),(-20,-101)),drag=52)
pull=pose((8,-101,25,6),((-26,-57),(-61,-17,4)),((56,-57),toe[1]),((80,-110),(43,-146)),((-25,-121),(-11,-95)),twist=-.8,drag=48,shield=True)
clip('Elbow',21,(0,reel),(2,coil),(4,change(coil,body=(6,-100,22,3),A=((50,-124),(15,-151)),twist=-.35)),(6,elbow),(8,hook),(10,pull),(13,change(compress,A=((9,-125),(47,-131)))),(16,guard),(19,base))
crouch=pose((-15,-74,30,15),((-59,-48),(-47,-15,0)),((43,-62),(58,-15,0)),((-50,-95),(-16,-83)),((57,-109),(79,-132)),drag=35)
sweep=pose((17,-50,-49,-5),((83,-42),(155,-31,-21)),((-35,-42),(-27,-15,0)),((-94,-39),(-109,-11,'palm',0)),((8,-110),(45,-125)),twist=1,drag=-40,cross=True,ascale=1.17)
retract=change(sweep,body=(11,-54,-41,2),a=((79,-58),(119,-26,-14)),A=((-92,-51),(-109,-11,'palm',0)),flick=-8)
low=pose((-6,-62,-18,4),((55,-68),(87,-15,0)),((-41,-46),(-49,-15,0)),((-78,-55),(-96,-11,'palm',0)),((33,-96),(64,-120)),cross=True,twist=.7)
clip('Sweep',26,(0,base),(3,crouch),(6,low),(8,tween(low,sweep,.54)),(9,sweep),(12,change(sweep,body=(16,-49,-50,-8),a=((80,-41),(155,-24,-9)),drag=-25)),(15,retract),(18,low),(21,crouch),(24,compress),(25,base))
duck=pose((5,-55,57,3),((-48,-47),(-90,-19,7)),((53,-59),(39,-15,0)),((-6,-54),(-45,-31)),((100,-56),(137,-66)),drag=33,Bscale=1.15)
dive=pose((-7,-61,44,13),((-56,-48),(-80,-18,6)),((48,-60),toe[1]),((-41,-80),(-65,-48)),((82,-63),(98,-22,'palm',-9)),drag=53)
clip('Duck',24,(0,reel),(2,compress),(4,crouch),(6,tween(crouch,duck,.55)),(7,duck),(10,change(duck,B=((94,-57),(129,-59)),flick=-10)),(12,dive),(15,crouch),(19,compress),(22,base))
brace=pose((-6,-79,21,16),((37,-67),(62,-15,0)),((-53,-47),(-61,-15,0)),((20,-89),(-10,-70)),((-53,-109),(-89,-74)),turn='back',twist=-1,drag=37)
shoulder=pose((22,-78,51,5),((79,-61),(65,-15,0)),((-32,-53),(-84,-21,9)),((64,-64),(25,-73)),((-6,-101),(-44,-80)),turn='back',twist=-1,drag=72)
# Show the back patch on contact. The tucked fist follows the leading shoulder.
shoulder=change(shoulder,A=((126,-109),(86,-74)),body=(30,-85,38,-4),shield=True)
unwind=change(shoulder,body=(18,-93,38,6),A=((89,-103),(50,-86)),turn='right',B=((-13,-123),(-48,-96)),drag=55)
clip('Shoulder',24,(0,retract),(2,low),(4,brace),(6,tween(brace,shoulder)),(8,shoulder),(11,change(shoulder,A=((118,-105),(82,-71)),flick=17)),(13,unwind),(16,change(brace,turn='right')),(20,compress),(23,base))
load=pose((6,-99,-17,-6),((66,-111),(52,-58,19)),((-33,-57),(-55,-15,0)),((-62,-118),(-98,-91)),((22,-128),(49,-160)),cross=True,drag=10)
breakKick=pose((35,-110,-50,-15),((107,-109),(177,-120,-88)),((-6,-63),(-25,-15,0)),((-59,-109),(-94,-92)),((6,-141),(41,-161)),cross=True,ascale=1.34,drag=-37)
snap=change(breakKick,body=(30,-107,-44,-10),a=((97,-112),(169,-105,-85)),drag=-46,flick=9)
fold=change(load,body=(12,-99,-28,-3),a=((75,-116),(91,-60,-35)),drag=-26)
clip('Break',36,(0,unwind),(3,brace),(5,change(crouch,turn='front')),(7,load),(10,change(load,body=(9,-106,-25,-11),a=((76,-124),(74,-66,1)))),(11,tween(load,breakKick,.55)),(12,breakKick),(16,snap),(19,change(snap,a=((93,-113),(142,-80,-60)))),(22,fold),(25,load),(28,low),(31,compress),(34,base))


# Floorwork. Both hands acquire the floor then the hips travel above the shoulder.
plant=pose((0,-65,-56,7),((55,-60),(78,-15,0)),((-23,-51),(-43,-15,0)),((-90,-40),(-104,-11,'palm',0)),((-9,-77),(24,-97)),drag=-21)
hand=pose((2,-72,-89,-49),((49,-110),(77,-65,-40)),((48,-60),(85,-18,4)),((-79,-35),(-73,-11,'palm',0)),((-105,-47),(-119,-11,'palm',0)),drag=-11,plant=True)
riseK=change(lift,body=(15,-101,-108,-73),a=((51,-151),(90,-217,-94)),b=((70,-90),(108,-55,12)),drag=32,flick=-11)
tuck=change(hand,body=(6,-87,-96,-54),a=((49,-118),(95,-102,-56)),b=((62,-67),(78,-24,-13)),A=((-57,-45),(-55,-11,'palm',0)))
lift=change(lift,A=((-50,-40),(-55,-11,'palm',0)),a=((63,-143),(117,-197,-115)))
clip('Lift',31,(0,pull),(2,compress),(4,plant),(6,hand),(7,tuck),(8,tween(tuck,lift,.48)),(9,lift),(12,riseK),(15,change(riseK,a=((43,-153),(66,-206,-82)),b=((62,-98),(107,-71,-5)))),(18,tuck),(21,hand),(23,plant),(26,compress),(29,base))
diveHand=pose((1,-80,90,56),((-62,-56),(-106,-20,9)),((-48,-99),(-66,-52,36)),((89,-55),(113,-11,'palm',0)),((49,-38),(38,-11,'palm',0)),turn='back',drag=-12)
swivel=pose((5,-110,133,90),((-63,-88),(-127,-58,17)),((17,-156),(67,-180,-56)),((86,-53),(98,-11,'palm',0)),((13,-51),(5,-11,'palm',0)),turn='back',drag=16)
def mill(t,face='back',rotor=0):
 # Foreshortened scissors at opposite phases of a horizontal orbit
 def kick(t):
  v=sin(r(t));u=cos(r(t))
  return ((76*u+6*v,-141-38*v),(156*u,-148-80*v,-84-71*u))
 u=cos(r(t));v=sin(r(t)); left=((-62,-53),(-61,-11,'palm',0));right=((60,-53),(61,-11,'palm',0))
 ax=181+rotor
 z=pose((0,-147,ax,ax-27),kick(t),kick(t+180),right,left,plant=True,turn=face,twist=1,legs=0 if v<=0 else 1,ascale=1.16-v*.20,bscale=1.16+v*.20,drag=-48-25*u,flick=18*v)
 return z
wheel=mill(0,'back',-7)
exitWheel=pose((0,-106,-125,-95),((68,-87),(119,-67,-48)),((-3,-149),(27,-190,-73)),((-91,-45),(-100,-11,'palm',0)),((-22,-50),(-20,-11,'palm',0)),drag=17)
clip('Windmill',40,(0,dive),(2,diveHand),(4,swivel),(6,mill(119,'back',-14)),(8,mill(65,'back',-10)),(10,mill(26,'back',-7)),(11,wheel),(13,mill(-35,'right',4)),(15,mill(-78,'right',9)),(17,mill(-123,'right',10)),(19,mill(-174,'right',6)),(21,mill(-223,'back',-3)),(23,mill(-271,'back',-9)),(25,mill(-314,'back',-8)),(27,mill(-359,'right',8)),(29,exitWheel),(31,tuck),(33,plant),(35,crouch),(37,compress),(39,base))
# Air silhouettes share the same root as the ground moves. No baked jump arc.
kickoff=pose((3,-121,21,-13),((-37,-77),(-59,-28,13)),((61,-111),(41,-66,20)),((-27,-138),(-69,-132)),((63,-151),(75,-196)),drag=10)
air=pose((0,-115,11,-2),((-35,-69),(-84,-61,34)),((59,-109),(49,-67,20)),((-42,-146),(-83,-155)),((59,-135),(89,-158)),drag=33)
apex=change(air,body=(-4,-106,5,7),a=((-22,-56),(-68,-35,23)),b=((57,-93),(41,-47,14)),A=((-55,-147),(-88,-174)),B=((63,-135),(96,-128)),drag=40,flick=-12)
fall=pose((-2,-108,5,9),((-33,-62),(-78,-39,21)),((50,-82),(65,-31,-17)),((-58,-153),(-93,-187)),((58,-138),(79,-164)),drag=56,flick=-16)
drop=change(fall,body=(0,-114,9,13),a=((-29,-61),(-57,-18,5)),b=((45,-76),(55,-19,-6)),A=((-48,-172),(-77,-205)),B=((63,-146),(80,-172)),drag=68)
land=pose((-11,-62,47,19),((-60,-40),(-56,-15,0)),((49,-55),(59,-15,0)),((-39,-46),(-26,-11,'palm',0)),((88,-103),(112,-126)),drag=37,flick=16)
clip('Jump',16,(0,compress),(2,kickoff),(5,change(kickoff,body=(4,-125,17,-10),drag=-6)),(8,air),(12,change(air,drag=21,flick=-5)),(15,tween(air,apex)))
clip('Chase',11,(0,riseK),(2,tuck),(4,change(low,body=(-2,-81,-24,-17),b=((-32,-63),(-61,-29,7)),A=((-68,-87),(-93,-43)))),(6,kickoff),(9,air))
clip('Apex',14,(0,tween(air,apex)),(4,apex),(9,tween(apex,fall)))
clip('Fall',16,(0,fall),(5,tween(fall,drop)),(10,drop))
clip('Land',5,(0,land),(2,crouch),(4,compress))
left=pose((23,-94,-26,-13),((-16,-60),(-62,-85,38)),((94,-115),(160,-154,-87)),((-62,-114),(-102,-105)),((29,-134),(64,-163)),legs=1,bscale=1.23,drag=-26,cross=True)
right=pose((25,-91,-53,-7),((93,-91),(166,-80,-77)),((-7,-52),(-59,-63,35)),((-77,-101),(-111,-65)),((7,-133),(32,-157)),ascale=1.28,cross=True,drag=-43)
changeleg=pose((3,-97,-12,0),((56,-92),(21,-49,27)),((55,-128),(79,-74,-32)),((-61,-118),(-86,-82)),((26,-118),(59,-140)),drag=-11,cross=True)
clip('AirLeft',18,(0,air),(2,change(air,b=((62,-132),(63,-84,-15)),drag=9)),(4,tween(air,left,.62)),(5,left),(8,change(left,b=((93,-117),(158,-137,-78)),flick=-10)),(9,changeleg),(12,apex),(16,fall))
snatch=change(fold,b=((-17,-44),(-65,-59,29)))
clip('AirRight',20,(0,changeleg),(2,change(changeleg,body=(4,-96,-29,-9),a=((67,-113),(66,-58,-21)))),(4,tween(changeleg,right,.63)),(6,right),(9,change(right,a=((92,-89),(161,-66,-71)),drag=-48)),(10,snatch),(13,change(changeleg,a=((55,-87),(60,-52,-25)))),(16,apex),(19,fall))
slam=pose((17,-94,-14,19),((60,-42),(99,6,-18)),((-20,-61),(-56,-95,50)),((-61,-152),(-88,-185)),((46,-110),(83,-93)),ascale=1.26,drag=66,cross=True)
hammer=pose((17,-93,35,32),((50,-29),(62,24,-11)),((-39,-72),(-69,-99,39)),((47,-56),(84,-27)),((96,-117),(117,-88)),ascale=1.32,drag=109,cross=True,shield=True)
axe=pose((9,-99,-43,8),((64,-142),(75,-204,-118)),((-10,-56),(-59,-40,39)),((-67,-107),(-107,-81)),((16,-135),(53,-122)),ascale=1.14,drag=0,cross=True)
clip('Slam',26,(0,apex),(2,change(changeleg,body=(0,-98,-11,14),A=((-61,-153),(-73,-191)))),(4,tween(changeleg,slam,.55)),(6,slam),(10,change(slam,a=((60,-40),(94,9,-17)),drag=86)),(15,change(slam,A=((-62,-155),(-85,-196)),drag=102)),(21,change(slam,drag=79,flick=-14)))
clip('Bounce',28,(0,snatch),(2,axe),(4,change(axe,a=((80,-125),(134,-145,-86)),body=(11,-91,-30,12))),(6,change(right,body=(11,-88,1,15),a=((81,-76),(134,-29,-46)))),(7,hammer),(11,change(hammer,body=(14,-96,44,34),drag=102)),(16,change(hammer,A=((52,-51),(93,-35)),drag=118)),(23,change(hammer,drag=96,flick=-13)))



# Groove: one accented downbeat, cross-body shift, listening gesture over beat four.
bounce=change(compress,A=((-53,-123),(-18,-115)),B=((52,-122),(74,-143)),body=(-13,-97,11,11),drag=0)
lean=change(base,body=(2,-111,7,-1),A=((-41,-130),(-3,-145)),B=((58,-135),(79,-163)),drag=-12,flick=5)
tap=change(guard,body=(-3,-113,3,-8),A=((-56,-158),(-19,-191)),B=((47,-123),(81,-133)),shield=True,drag=6)
clip('Idle',96,(0,base),(4,bounce),(8,change(compress,drag=17,flick=9)),(12,lean),(17,change(guard,drag=-7,flick=7)),(21,tween(guard,base)),(24,base),(28,change(bounce,body=(-4,-98,16,9),drag=15)),(32,compress),(36,lean),(41,change(lean,blink=True)),(44,base),(48,change(compress,B=((51,-136),(77,-161)))),(52,bounce),(56,base),(60,change(lean,A=((-54,-138),(-13,-163)))),(64,tap),(69,change(tap,body=(-7,-109,8,2),A=((-52,-150),(-14,-189)),blink=True)),(73,change(tap,body=(-7,-101,8,8),A=((-52,-139),(-12,-178)),drag=-12)),(77,change(tap,body=(-6,-106,6,-1),flick=-7)),(82,tap),(87,change(lean,A=((-48,-134),(-16,-153)))),(92,guard),loop=True)
# One stride covers 32 ticks. Grounded keys cancel 5.5 world units per second at 120 px per unit.
stride=[((48,-77),(60,-15,0)),((47,-68),(27,-15,0)),((38,-68),(-6,-15,0)),((14,-64),(-39,-15,0)),((-21,-63),(-72,-18,6)),((-30,-71),(-92,-41,30)),((-23,-66),(-78,-76,65)),((16,-55),(-38,-70,61)),((46,-73),(8,-37,31)),((61,-94),(53,-34,-7)),((58,-87),(70,-24,-11))]
# Arm keys are delayed through the passing pose and brake earlier than the foot.
swing=[((-41,-144),(-75,-115)),((-35,-131),(-70,-99)),((-19,-123),(-39,-85)),((11,-116),(48,-111)),((48,-123),(82,-147)),((65,-145),(91,-181)),((60,-145),(84,-186)),((50,-125),(88,-144)),((26,-114),(60,-100)),((-3,-119),(-2,-79)),((-30,-137),(-59,-110))]
def runner(n):
 h=[-113,-99,-98,-109,-118,-119,-112,-99,-98,-109,-118][n]
 b=(n+5)%10
 return pose((0,h,23+4*sin(n*.628),2+4*sin(n*1.257)),stride[n],stride[b],swing[n],swing[b],twist=.88*cos(n*.628),drag=57+13*sin(n*1.257),flick=10*cos(n*1.257),shield=n in (4,5))
clip('Run',32,*[(t,runner(j)) for j,t in enumerate([0,3,6,9,12,16,19,22,25,28])],loop=True)
def depth(j,away):
 # Street line crossings are short skater chassés. alternate load and release
 phase=j%4;near=j<4;dy=1 if away else -1
 deep=[-18.48,0,18.48,22][phase]*dy
 feet=((-37,-63),( -41,-15+deep,0)),((42,-74),(41,-15-deep,0))
 legs=list(feet);moving=1 if near else 0
 legs[moving]=(((-19,46)[moving],[-73,-90,-93,-80][phase]),((-28,39)[moving],[-44,-66,-54,-32][phase],[-3,12,19,6][phase]))
 if not near:
  legs[1]=((41,-65),(40,-15+deep,0))
 if phase==3: legs[0 if near else 1]=(((-37,42)[0 if near else 1],-64),((-41,40)[0 if near else 1],-27,12))
 s=-cos(j*m.pi/4)
 return pose((s*[1,9,7,1][phase],[-110,-98,-105,-111][phase]+deep*.40,6+4*s,4+dy*4),*legs,((-52,-142+10*s),(-65+24*s,-159+37*s)),((57,-140-12*s),(65+15*s,-157-34*s)),turn=('back' if away else 'front'),twist=.86,drag=16*s,flick=6*s)
for n,away in [('In',True),('Out',False)]:
 clip(n,24,*[(3*i,depth(i,away)) for i in range(8)],loop=True)
slip=pose((-10,-44,52,8),((-71,-33),(-120,-17,2)),((59,-45),(108,-16,-17)),((-33,-59),(-89,-37)),((82,-67),(106,-95)),drag=113)
slip=change(slip,b=((59,-45),(108,-24,-17)))
glide=pose((9,-79,73,2),((-52,-90),(-124,-92,58)),((48,-55),(5,-30,22)),((15,-102),(-38,-113)),((96,-64),(139,-73)),drag=104)
clip('Slide',15,(0,compress),(1,dive),(3,slip),(6,change(slip,body=(-6,-39,60,5),drag=118)),(9,change(slip,A=((-34,-54),(-82,-23)),flick=-7)),(11,land),(13,compress),(14,base))
clip('AirSlide',15,(0,air),(1,tween(air,glide,.65)),(3,glide),(7,change(glide,body=(10,-73,74,4),a=((-55,-83),(-130,-74,42)),drag=124)),(10,tween(glide,air,.44)),(12,air),(14,apex))
swap=pose((6,-78,-20,-6),((-38,-44),(-84,-16,1)),((61,-68),(87,-15,0)),((-73,-101),(-100,-75)),((45,-91),(78,-61)),turn='left',drag=-72)
pivot=change(swap,turn='back',body=(3,-81,-4,-1),A=((-54,-119),(-93,-131)),B=((66,-107),(98,-129)),drag=-52)
clip('Swap',7,(0,swap),(1,pivot),(2,change(pivot,turn='right',body=(1,-89,8,-7))),(4,compress),(6,base))
clip('AirSwap',7,(0,change(apex,turn='left',body=(0,-91,-18,-7),drag=-89)),(1,change(air,turn='back',drag=-52)),(3,change(air,turn='right',drag=-20)),(5,air),(6,apex))
# Back roll, down and comeback.
stun=pose((-21,-95,-32,-29),((-40,-53),(-76,-15,0)),((31,-69),(59,-15,0)),((-92,-103),(-83,-64)),((0,-125),(37,-145)),blink=True,drag=-46,flick=14)
hit=change(stun,body=(-13,-103,-12,-17),A=((-66,-112),(-42,-82)),drag=-5)
cramp=change(crouch,body=(-16,-85,38,31),A=((-45,-98),(-7,-101)),B=((58,-94),(84,-71)),blink=True)
tumble=change(stun,body=(-20,-96,-75,-52),a=((32,-41),(85,-51,-46)),b=((19,-117),(75,-98,-51)),A=((-86,-73),(-119,-44)),B=((-31,-162),(-2,-191)))
floor=pose((-3,-52,-87,-62),((44,-37),(101,-24,-29)),((39,-66),(79,-16,0)),((-68,-28),(-109,-13,'palm',0)),((-58,-63),(-91,-42)),blink=True,drag=-30)
flat=change(floor,a=((48,-30),(103,-26,-40)),b=((39,-47),(89,-23,-30)),body=(1,-52,-87,-81),A=((-62,-28),(-90,-11,'palm',0)),B=((-65,-56),(-107,-39)),drag=-44)
sit=change(low,body=(-14,-49,-36,19),a=((39,-55),(84,-15,0)),b=((46,-73),(64,-15,0)),A=((-93,-47),(-108,-11,'palm',0)),B=((14,-83),(45,-61)),blink=True)
clip('Hurt',21,(0,hit),(2,stun),(5,change(stun,drag=-31)),(8,hit),(11,cramp),(14,change(cramp,blink=False)),(17,compress),(20,base))
clip('AirHurt',21,(0,change(hit,a=air['a'],b=air['b'])),(3,tumble),(8,change(tumble,body=(-16,-92,-51,-51))),(12,change(apex,blink=True)),(17,fall))
clip('Down',26,(0,stun),(3,tumble),(6,floor),(9,change(tumble,body=(-4,-56,-80,-60))),(12,flat),(18,change(flat,body=(1,-52,-87,-78))))
clip('Rise',19,(0,flat),(3,floor),(6,sit),(9,low),(12,crouch),(15,compress),(18,base))
clip('Lose',53,(0,stun),(4,tumble),(7,floor),(10,change(tumble,body=(-4,-56,-80,-60))),(14,flat),(20,sit),(26,change(sit,body=(-14,-52,-23,31),B=((18,-66),(47,-49)))),(32,sit),(36,floor),(40,flat),(48,change(flat,drag=-51)))
salute=pose((5,-115,-11,-15),((-27,-64),(-61,-15,0)),((51,-65),(57,-15,0)),((-63,-162),(-27,-195)),((42,-204),(65,-252,'sign',-57)),drag=-18,turn='front',shield=True)
clip('Win',72,(0,base),(4,bounce),(8,tap),(13,change(tap,body=(-7,-101,8,6),blink=True)),(17,change(guard,B=((53,-162),(77,-183,'sign',-35)))),(21,salute),(26,change(salute,body=(4,-118,-14,-19),drag=-32)),(32,salute),(39,change(salute,B=((46,-194),(76,-234,'sign',-39)),blink=True)),(43,salute),(52,change(salute,body=(6,-112,-8,-12),drag=-6)),(60,salute),(68,change(salute,drag=-10)))


