"""Character cels. Keep existing move timing, pivots and combat clock. x right, y down."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parent;home=base.parent
sys.path.insert(0,str(home.parent/'全城开麦'/'源件'))
import encore as e
from encore import ap,mod,at,blend,Image,pos
import zipfile,hashlib
from functools import lru_cache
M='Mio';A='Apai'
book={}
def ref(w,k,t):
 return ('old',w,k,t)
def keys(who,key,timeline):
 assert all(x<y for x,y in zip(timeline,list(timeline)[1:])) and next(iter(timeline))==0 and max(timeline)<60
 book[who,key]=timeline
def old(who,a=0,b=59,key='Ultimate'):
 return {t:ref(who,key,t) for t,p in (e.mio if who==M else e.apai)[key][2] if a<=t<=b}
# The first breaker is the existing sweep to a two-hand freeze.
# Return left hand to the floor and pivot through a second sweep at belt height.
pivot=mod(ap.tuck,body=(11,-86,-94,-61),a=((68,-132),(139,-123,-56)),b=((65,-76),(79,-25,14)),drag=31)
unfold=mod(ap.plant,body=(7,-63,-60,-6),a=((63,-69),(101,-24,-12)),b=((-17,-42),(-40,-15,0)),A=((-79,-49),(-97,-11,'palm',0)),drag=9)
switch=ap.pose((-6,-57,-21,-4),((45,-76),(55,-22,-14)),((-42,-43),(-33,-15,0)),((-71,-61),(-95,-11,'palm',1)),((24,-117),(60,-133)),twist=.6,drag=-34,cross=True)
stepout=mod(switch,body=(2,-64,-36,-11),a=((63,-92),(92,-52,-33)),A=((-85,-61),(-95,-11,'palm',0)),B=((8,-128),(34,-161)),ascale=1.12,drag=-23)
wind=mod(ap.sweep,body=(6,-75,-43,-13),a=((74,-88),(123,-68,-28)),b=((-38,-54),(-29,-15,0)),A=((-91,-64),(-95,-11,'palm',0)),B=((-2,-140),(24,-173)),ascale=1.18,drag=-12)
heel=mod(wind,body=(16,-79,-48,-10),a=((79,-111),(134,-86,-27)),b=((-32,-57),(-24,-15,0)),B=((-8,-146),(12,-185)),ascale=1.25,drag=4)
drive=mod(heel,body=(18,-72,-52,-7),a=((92,-87),(166,-93,-42)),A=((-96,-64),(-95,-11,'palm',0)),B=((-17,-138),(8,-174)),flick=-10,drag=-8)
retrieve=mod(wind,body=(8,-64,-39,3),a=((61,-95),(112,-55,-24)),B=((17,-114),(54,-147)),drag=-38)
downstep=mod(ap.lower,body=(2,-67,-10,13),a=((55,-71),(69,-16,0)),b=((-43,-49),(-41,-15,0)),A=((-66,-60),(-87,-18,'palm',-16)),drag=-4)
# The heel stays planted as the fists go above the headset. Throw with the back leg.
feet=((60,-66),(69,-15,0))
prep=ap.pose((-9,-83,-4,11),((-49,-44),(-55,-15,0)),feet,((-68,-91),(-35,-120)),((42,-108),(32,-139)),drag=35,flick=5)
drawback=mod(prep,body=(-19,-97,-21,2),A=((-105,-152),(-81,-200,'strike',-63)),B=((-26,-173),(-59,-206,'strike',-104)),Ascale=1.12,Bscale=1.08,drag=2,flick=11)
raiseup=mod(drawback,body=(-16,-114,-19,-9),A=((-108,-182),(-84,-236,'strike',-36)),B=((-23,-211),(-60,-241,'strike',-113)),drag=-39,Ascale=1.28,flick=17)
over=mod(raiseup,body=(3,-117,3,-5),a=((-33,-65),(-55,-19,6)),A=((-27,-228),(26,-263,'strike',-10)),B=((67,-214),(54,-253,'strike',-91)),drag=-10,Ascale=1.36,Bscale=1.12)
crush=ap.pose((20,-97,29,1),((-21,-62),(-73,-24,13)),((74,-66),(69,-15,0)),((76,-197),(125,-209,'strike',10)),((115,-148),(146,-188,'strike',-19)),turn='roll',twist=-.53,Ascale=1.5,Bscale=1.21,drag=52,flick=-22,shield=True)
# Ground impact. Lower fist crosses the common impact socket y=151 at x~165.
stop=ap.pose((32,-86,48,8),((-20,-50),(-79,-25,16)),((90,-59),(69,-15,0)),((105,-157),(166,-135,'strike',23)),((124,-117),(148,-110,'strike',27)),turn='roll',twist=-.97,Ascale=1.58,Bscale=1.25,drag=96,flick=-23,shield=True)
dip=mod(stop,body=(40,-76,57,16),A=((116,-132),(166,-98,'strike',35)),B=((115,-94),(146,-80,'strike',46)),drag=116)
follow=mod(stop,body=(38,-65,68,27),A=((124,-79),(151,-39,'strike',60)),B=((139,-96),(164,-61,'strike',62)),a=((-22,-37),(-80,-26,17)),drag=122,flick=0)
# Echo arrives behind the target, steps through a crossed straight without overshooting.
# Keep the head clear of the receiver. The lead foot catches the stride before the fist.
ghostfoot=((-89,-56),(-128,-22,11))
ghostlow=ap.pose((-70,-60,31,2),((-115,-42),(-149,-16,0)),((-10,-65),(8,-31,-15)),((-96,-79),(-135,-61)),((-12,-81),(22,-110)),drag=66)
ghostopen=mod(ghostlow,body=(-66,-72,23,0),a=((-110,-47),(-147,-17,2)),b=((-5,-73),(16,-17,1)),B=((-31,-89),(9,-122)),drag=52)
ghostplant=mod(ghostopen,body=(-62,-88,9,-1),a=ghostfoot,b=((-7,-64),(16,-15,0)),A=((-121,-112),(-144,-78)),B=((-20,-103),(7,-141)),drag=31)
ghostcoil=mod(ghostplant,body=(-60,-93,0,1),A=((-127,-128),(-119,-81)),B=((-4,-105),(-29,-135)),drag=18,twist=.63)
preCross=mod(ghostcoil,body=(-49,-92,8,1),A=((-103,-120),(-101,-84)),B=((17,-118),(48,-138,'strike',-13)),drag=48,twist=1)
counter=ap.pose((-36,-95,16,-3),((-85,-59),(-128,-22,11)),((23,-59),(16,-15,0)),((-85,-107),(-119,-88)),((55,-141),(112,-147,'strike',-6)),drag=68,flick=-11,Bscale=1.39)
retract=mod(counter,body=(-31,-90,21,2),B=((46,-122),(99,-136,'strike',1)),drag=78)
ghostclose=mod(retract,body=(-32,-86,17,2),A=((-71,-100),(-75,-64)),B=((17,-103),(59,-132,'strike',-15)),drag=60)
ghostreturn=mod(ap.guard,body=(-18,-91,11,-1),a=((-65,-61),(-87,-16,1)),b=((32,-59),(20,-15,0)),A=((-62,-107),(-36,-115)),B=((27,-96),(56,-136)),drag=31)
echo={0:ap.compress,12:ap.glideGuard,15:ghostlow,17:ghostopen,19:ghostplant,21:ghostcoil,23:preCross,24:counter,27:retract,29:ghostclose,31:ghostreturn,33:ap.hinge,36:ap.guard,46:ap.base}
keys(A,'UltimateEchoGround',echo)
aFront={**old(A,0,11),13:pivot,15:unfold,17:switch,19:stepout,21:wind,23:heel,24:drive}
aRear={27:heel,29:retrieve,31:switch,33:downstep,35:prep,37:drawback,39:raiseup,41:over,43:crush,44:stop,47:dip,49:follow,51:ap.braceback,54:ap.walkback,56:ap.guard,59:ap.tap}
keys(A,'UltimateGround',{**aFront,**aRear})
# Mio pivots about the ball of her front foot. A 3/4 turn brings the barrel across her chest.
stride=((-27,-65),(-57,-19,6),(54,-66),(47,-16,0))
dropheel=pos(8,-112,7,-9,stride,(52,-189),-104,-11,(-49,-127),el=(4,-155),twist=-.51,flow=-25)
sling=pos(7,-97,25,1,((-43,-61),(-74,-37,24),(60,-64),(47,-16,0)),(46,-133),-156,29,(-59,-101),el=(85,-97),turn=True,back=True,twist=-1,flow=78)
backside=pos(1,-86,13,8,e.wide,(-32,-123),-184,46,(68,-92),el=(-59,-88),turn=True,back=True,twist=-.2,flow=98)
plant=pos(-12,-84,-9,12,e.wide,(-71,-133),-163,5,(50,-143),el=(-56,-87),flow=61)
lead=pos(6,-80,28,6,e.wide,(32,-99),-105,-5,(-38,-119),.52,twist=-.47,el=(3,-86),flow=58,front=True)
whistle=pos(14,-86,36,4,e.lunge,(100,-109),-26,21,(-45,-127),.86,twist=-1,el=(70,-88),flow=92,batwidth=1.12,front=True)
backhand=pos(20,-91,36,3,e.lunge,(112,-133),-9,39,(-39,-114),.95,twist=-1,el=(77,-108),flow=103,batwidth=1.21,front=True,back=True)
brake=mod(backhand,hip=(22,-81),w=(116,-110),arc=6,tail=58,free=(-12,-137),el=(73,-84),flow=117)
catch=mod(e.cross,w=(78,-87),arc=12,tail=33,legs=e.lunge)
takeback=mod(e.turn,w=(18,-139),arc=-174,tail=38,el=(58,-99),depth=.79,flow=93)
windup=mod(e.windup,legs=((-69,-47),(-72,-16,0),(24,-113),(41,-65,17)),flow=-21,tail=-26)
left=mod(windup,hip=(-32,-91),a=-17,h=1,w=(-79,-178),arc=-143,tail=-11,el=(-104,-122),flow=-33)
fire=mod(e.launch,hip=(-4,-93),a=12,w=(-7,-154),tail=-20,flow=9)
breakout=mod(e.pivot,hip=(13,-94),w=(79,-110),arc=-75,tail=-2,depth=.53)
breakthru=mod(e.hit,hip=(24,-99),w=(107,-126),arc=-19,depth=.75,el=(94,-105),ef=(79,-162),tail=14)
clout=mod(e.blast,hip=(33,-91),a=36,h=-5,w=(126,-135),arc=-11,depth=1.07,batwidth=1.47,tail=38,el=(96,-106),ef=(66,-151),flow=114,legs=((-20,-61),(-86,-37,25),(91,-66),(69,-16,0)))
flyby=mod(e.past,hip=(31,-91),legs=((-19,-61),(-81,-55,37),(87,-59),(69,-16,0)),w=(127,-162),arc=-40,flow=119)
hook=mod(e.spin,hip=(22,-89),legs=((-26,-55),(-79,-74,55),(72,-56),(69,-16,0)),w=(77,-131),arc=-156,depth=.84,flow=127)
mFront={**old(M,0,10),12:dropheel,14:sling,16:backside,18:plant,20:lead,22:whistle,24:backhand}
mRear={27:brake,29:catch,31:takeback,33:e.reload,35:windup,38:left,40:fire,42:breakout,43:breakthru,44:clout,47:flyby,50:hook,53:e.turn,55:e.tuck,57:e.guard,59:e.listen}
keys(M,'UltimateGround',{**mFront,**mRear})


# Change lane only after the second strike. Keep the current exposure through stop.
def high(who,t,offset,replace=None):
 p=dict((e.mio if who==M else e.apai)['Ultimate'][2])[t]
 z,po=e.arcpose(who,'Ultimate',t,p)
 return ('custom',offset,po if replace is None else replace)
keys(A,'UltimateRise',{**aFront,27:retrieve,28:downstep,29:ap.swing,30:high(A,16,25),32:high(A,18,75),34:high(A,28,136),36:high(A,34,226),38:high(A,36,241),**old(A,39)})
keys(A,'UltimateLand',{**old(A,0,24),26:high(A,26,187),28:high(A,28,153),30:high(A,32,123),32:high(A,34,102),34:high(A,34,41),36:prep,**{t:p for t,p in aRear.items() if t>=37}})
keys(M,'UltimateRise',{**mFront,27:brake,29:catch,30:e.land,32:high(M,31,55),34:high(M,34,104),36:high(M,36,132),**old(M,39)})
keys(M,'UltimateLand',{**old(M,0,24),27:high(M,27,154),29:high(M,29,103),31:high(M,31,48),33:e.land,34:e.reload,**{t:p for t,p in mRear.items() if t>=35}})
def source(who,po):
 if isinstance(po,tuple):
  if po[0]=='custom':
   return e.compose(who,po[2],po[1]),((384,840) if who==M else (256,680))
  _,w,k,t=po
  origin=dict((e.mio if w==M else e.apai)[k][2])[t]
  z,cel=e.arcpose(w,k,t,origin)
  if z or origin!=cel:return e.compose(w,cel,z),((384,840) if w==M else (256,680))
  po=origin
 return (e.imageof(po),(384,480)) if who==M else (ap.draw(po),(256,320))
def at(keys,t):return next(v for u,v in reversed(keys.items()) if u<=t)
def sheet():
 from PIL import ImageDraw,ImageFont
 font=ImageFont.truetype('consolab.ttf',14)
 for w,key in [(M,'UltimateGround'),(A,'UltimateGround'),(A,'UltimateEchoGround')]:
  frames=book[w,key];n=5;out=Image.new('RGB',(1500,238*((len(frames)+4)//5)),'#2f2942');pen=ImageDraw.Draw(out)
  for i,(t,po) in enumerate(frames.items()):
   src,(ox,oy)=source(w,po);im=e.raster(src)
   x0=i%n*300;y0=i//n*238
   x=x0+139;y=y0+210
   pen.line((x0,y,x0+299,y),'#6f658b')
   pen.line((x,y-4,x,y+4),'#e5ece1',2)
   l,b,r,g=im.getbbox()
   if g-oy>7 or oy-g>6:print(w,key,t,'floor',g-oy)
   fac=.54
   im=im.crop((l,b,r,g)).resize((round((r-l)*fac),round((g-b)*fac)),Image.Resampling.LANCZOS)
   out.paste(im,(round(x+(l-ox)*fac),round(y+(b-oy)*fac)),im)
   pen.text((x0+8,y0+212),f'{w}  {t:02d} F',font=font,fill='#00feec' if t in (8,24,44) else '#fff3cf')
  out.save(home/'预览'/(w+key+'.png'))
if __name__=='__main__':sheet()
