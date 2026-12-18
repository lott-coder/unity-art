from tension import *
def z(po,height):return ('custom',height,po)
# STREET CLOSER. The center dancer does a top-rock, sweeps and scissors, then springs off his hands.
showhand=mod(ap.salute,body=(-4,-116,-4,-11),A=((-74,-166),(-104,-199,'sign',-126)),B=((58,-176),(96,-205,'sign',-41)),drag=-13)
toprock=mod(ap.swing,body=(1,-112,-15,0),A=((-63,-140),(-109,-157,'sign',-173)),B=((37,-154),(91,-161,'sign',-11)))
openkick=mod(ap.breakKick,body=(14,-101,-34,-4),a=((86,-93),(161,-83,-49)),A=((-88,-136),(-111,-166,'sign',-130)),B=((36,-133),(47,-167)),drag=-28)
frozen=mod(ap.tuck,body=(4,-105,-104,-71),a=((76,-124),(145,-132,-46)),b=((13,-160),(-25,-189,28)),ascale=1.29,drag=61)
crab=mod(g.heel,body=(12,-80,-44,-11),b=((-31,-52),(-38,-15,0)),a=((96,-117),(177,-104,-46)),ascale=1.34)
inverted=mod(ap.wheel,body=(1,-143,175,122),a=((-67,-158),(-141,-125,23)),b=((71,-161),(149,-157,-23)),B=((-48,-59),(-63,-11,'palm',0)),A=((59,-65),(59,-11,'palm',0)),ascale=1.17,bscale=1.21)
flying=mod(ap.foldUp,body=(-12,-88,-16,-6),A=((-75,-174),(-28,-222,'strike',-24)),B=((21,-182),(-4,-224,'strike',-71)),Ascale=1.35,Bscale=1.26)
center=mod(ap.clobber,body=(-10,-81,76,43),A=((68,-44),(98,-4,'strike',75)),B=((92,-44),(134,-8,'strike',66)),Ascale=1.76,Bscale=1.48)
power=mod(g.stop,body=(29,-73,56,9),A=((115,-138),(153,-96,'strike',36)),B=((112,-101),(149,-77,'strike',40)),Ascale=1.76,Bscale=1.45)
pressdown=mod(g.follow,body=(25,-62,76,34),A=((95,-68),(106,-42,'strike',74)),B=((125,-69),(144,-39,'strike',70)),Ascale=1.67)
a0={0:ap.ear if hasattr(ap,'ear') else e.ear,2:showhand,5:toprock,7:ap.fold,8:openkick,10:ap.fold,12:ap.lower,14:g.heel,15:crab,18:g.retrieve,20:ap.hand,22:frozen,24:ap.riseK,26:hook4,28:hook5,29:inverted,31:hook6,33:hook7,35:ap.crouch,36:ap.kickoff,38:z(flying,55),40:z(e.crow,122),42:z(e.sky,151),44:z(ap.cut,120),45:z(center,136),46:power,49:pressdown,51:g.downstep,53:ap.crouch,55:ap.swing,57:showhand,60:ap.tap}
a1={**a0,38:z(flying,81),40:z(e.crow,167),42:z(e.sky,227),44:z(ap.cut,220),45:z(center,221),46:z(center,175),49:z(center,89),51:pressdown,53:g.downstep,55:ap.crouch,57:showhand}
for tag,frames in [('',a0),('Air',a1)]:clip(A,'DriveFinal'+tag,62,frames,contact=(8,15,22,29,46))
# Two counter-rhythms. Both drawn towards the receiver, flipped by the actor facing.
left={0:ap.glideGuard,3:ap.gather,6:g.preCross,8:g.counter,10:g.retract,12:g.ghostclose,15:ap.fold,17:g.switch,19:g.stepout,21:g.heel,22:crab,25:g.retrieve,27:ap.lower,29:ap.guard,32:e.ear,36:showhand,40:ap.guard,44:ap.stepin,46:power,49:pressdown,52:g.downstep,55:ap.guard,60:ap.tap}
right={0:ap.guard,3:e.ear,6:ap.crouch,8:ap.fold,11:ap.unwind,13:ap.load,15:ap.breakKick,17:ap.snap,20:ap.fold,22:ap.glideGuard,24:ap.gather,26:ap.stepin,28:ap.drive,29:fist,31:thump,34:ap.braceback,37:ap.walkback,40:ap.compress,43:g.preCross,46:g.counter,49:g.retract,52:g.ghostreturn,55:ap.guard,60:ap.tap}
for side,seq,contacts in [('Left',left,(8,22,46)),('Right',right,(15,29,46))]:
 clip(A,'Drive'+side,62,seq,contact=contacts)
 airseq=dict(seq)
 if side=='Left':airseq.update({12:ap.swing,15:ap.kickoff,17:z(e.whip,38),19:z(e.highkick,78),21:z(ap.snatch,101),22:z(ap.left,125),25:z(ap.changeleg,86),27:z(ap.air,42)})
 else:airseq.update({11:ap.kickoff,13:z(ap.snatch,27),15:z(ap.left,63),17:z(ap.changeleg,35),20:ap.swing,24:ap.kickoff,26:z(ap.air,71),28:z(e.whip,97),29:z(ap.right,129),31:z(ap.changeleg,94),34:z(ap.air,42)})
 clip(A,'Drive'+side+'Air',62,airseq,contact=contacts)
# BOTTOM OF THE NINTH. Tip it up, watch, spot the seam, commit the heel and follow all the way around.
pop=mod(e.moon,hip=(22,-101),legs=e.lunge,w=(130,-121),arc=-23,tail=32,depth=1.11,batwidth=1.26)
look=mod(e.reach,h=-31,hip=(4,-117),legs=e.wide,w=(58,-203),arc=-74,tail=21)
point=mod(e.throw,hip=(-7,-120),a=-4,h=-27,w=(-50,-152),arc=-125,free=(115,-179),ef=(80,-151),legs=e.wide,cue=-18)
cap=mod(e.listen,hip=(-17,-105),a=4,h=9,legs=e.wide,free=(43,-196),ef=(65,-147),arc=-142,tail=-20)
takeaim=mod(tight,hip=(-24,-100),legs=((-57,-64),(-72,-16,0),(40,-77),(61,-26,9)),h=-14,tail=-6)
breathe=mod(takeaim,hip=(-27,-93),a=-14,h=-9,w=(-72,-181),arc=-129,el=(-92,-136),flow=-26)
stepup=mod(load,hip=(-36,-99),legs=((-62,-61),(-72,-16,0),(25,-131),(39,-74,14)),w=(-92,-172),arc=-132,el=(-109,-122),h=-9,tail=-19)
track=mod(stepup,h=-16,arc=-145,hip=(-38,-92),tail=-29,legs=((-63,-58),(-72,-16,0),(23,-116),(43,-61,17)))
perfect=mod(track,hip=(-42,-88),a=-22,w=(-99,-179),arc=-136,h=-7,tail=-17,smile=True,flow=-42)
driveheel=mod(push,legs=((-48,-45),(-88,-22,13),(69,-58),(82,-16,0)),a=19,hip=(4,-78),h=-5,w=(27,-141),el=(-9,-118),arc=-167,flow=28)
finalbat=mod(full,hip=(48,-91),a=48,w=(156,-135),arc=-9,el=(114,-127),ef=(98,-145),tail=59,batwidth=1.66,depth=1.27,legs=((-14,-56),(-87,-64,44),(103,-73),(79,-16,0)),flow=123)
baseball={0:e.listen,3:e.wind,5:e.load,7:e.edge,9:loft,10:pop,13:e.peak,16:look,19:e.settle,22:point,26:mod(point,arc=-151,h=-18,tail=-9),29:cap,32:takeaim,34:breathe,38:stepup,43:track,47:mod(track,tail=-12,arc=-147),51:track,52:load,54:push,56:g.breakout,57:g.breakthru,58:flatcut,61:pullback,64:twirl,67:e.trip,70:e.turn,73:cap,76:e.throw,79:e.listen}
for beat in (False,True):
 for flyingtarget in (False,True):
  mseq=dict(baseball)
  if beat:mseq.update({52:perfect,54:driveheel,56:mod(e.pivot,w=(88,-134),arc=-62,depth=.63,tail=4),57:mod(chop,arc=-21,depth=.81),58:finalbat,61:roundoff,64:mod(twirl,arc=-176),67:mod(e.trip,tail=73),70:g.takeback})
  if flyingtarget:mseq.update({54:mod(driveheel,h=-24),56:mod(g.breakout,w=(81,-142),h=-25),57:mod(chop,arc=-52),58:mod(mseq[58],w=(134,-177),arc=-36,hip=(30,-113),a=19,h=-22,el=(91,-126),ef=(87,-171)),61:mod(roundoff,arc=-68)})
  clip(M,'BatFinal'+('Beat' if beat else '')+('Air' if flyingtarget else ''),80,mseq,contact=(10,58))
# CONCERTO. Three distinct recoils. Leading muzzle, off hand, matched double, turn and iai.
mark=mod(crack,w=(-51,-94),arc=-158,hip=(12,-104),far=-1)
markback=mod(rebound,w=(-34,-118),arc=-118,far=-21)
flourish=mod(cross,w=(33,-183),off=(54,-149),far=-109,arc=-54,flow=28)
sheathe=mod(lock,back=True,turn=True,w=(-33,-86),el=(-72,-109),hip=(-14,-74),h=16,a=18,flow=39)
coilcut=mod(sheath,hip=(-22,-66),a=37,h=15,back=True,turn=True,legs=crouch,w=(-66,-71),arc=-181,flow=22,el=(-28,-97))
burst=mod(slice,w=(145,-146),arc=-14,hip=(43,-84),a=54,legs=((-27,-49),(-115,-29,21),(108,-64),(81,-15,0)),sw=1.61,depth=1.19,flow=27,el=(98,-99),ef=(22,-128),h=-1)
followcut=mod(burst,w=(141,-89),arc=9,tail=54,a=63,flow=54)
rseq={0:idle,1:sheath,2:one,4:sight,5:aim,6:mark,8:markback,10:cross,11:both,12:nearshot,14:kickback,16:both,17:fire,18:salvo,21:shock,23:flourish,25:one,27:sheathe,29:coilcut,31:behind,33:spin,34:dipblade,35:burst,38:followcut,40:through,42:bury,44:spin,46:behind,48:coil,51:idle}
for dual in (False,True):
 for up in (False,True):
  seq=dict(rseq)
  if dual:seq.update({0:gunidle,1:sight,2:cross,46:sheath,48:one,50:sight,51:gunidle})
  if up:seq.update({32:mod(behind,h=-11),33:mod(spin,h=-14),34:fromhip,35:mod(burst,hip=(41,-105),a=24,w=(121,-135),arc=-38,el=(83,-112),h=-19),38:high,40:recoil,42:gather})
  r('RinFinal'+('Gun' if dual else '')+('Air' if up else ''),54,seq,hits=(6,12,18,35))
def source(w,q):
 if w==Rin:return draw(q),(416,512)
 s,origin=g.source(w,q)
 if w==A and isinstance(q,dict) and q.get('Ascale',1)>1.7:
  s=s.replace('width="512"','width="640"').replace('viewBox="-256 -320 512 384"','viewBox="-320 -320 640 384"')
  origin=(320,320)
 return s,origin

