from pin import *
# Fold the elbows at the point of contact. The barrel climbs after the pause.
plant=((-36,-52),(-91,-23,12),(77,-59),(68,-16,0))
pivot=((-32,-54),(-87,-35,24),(82,-67),(74,-16,0))
twist=((-24,-55),(-84,-45,31),(91,-64),(74,-16,0))
def bat(q,x,y,ax,tilt,hand,theta,lenx,width,el,ef,**kw):
 return mod(q,hip=(x,y),a=ax,h=tilt,w=hand,arc=theta,depth=lenx,batwidth=width,el=el,ef=ef,**kw)
for k in ['BatJabLive','BatDashLive','MSteal']:
 t,p,z=mark(M,k);slide=k!='BatJabLive';low=k=='MSteal'
 x=117 if slide else 91;y=-88 if low else -112 if slide else -133
 h=mod(p,w=(x,y),el=(x-47,y+31),ef=(x-61,y-14),arc=-171 if low else -181,hip=(17 if slide else 11,-57 if low else -82 if slide else -93),a=47 if slide else 24,h=-7,tail=9,depth=.86,batwidth=1.16,flow=29,front=False)
 if low:h=mod(h,free=(-55,-83),ef=(-17,-114))
 hit(M,k,t,h)
 new(M,k,t+1,mod(p,w=(p['w'][0]+4,y-1),arc=-184,tail=47,flow=84))
t,p,z=mark(M,'BatBack')
hit(M,'BatBack',t,mod(p,w=(53,-132),a=-3,hip=(-7,-104),arc=-5,el=(-9,-87),tail=-32,depth=.78,flow=-16,batwidth=1.22))
new(M,'BatBack',t+1,mod(p,w=(91,-149),arc=-19,tail=25,h=-12,flow=9))
# The last low exposure coils under the arm, not through the visor.
for k in ('BatBeatLive','MArc','MArcFull','MArcFullBeat','BatLift','BatSpin','MReel','BatReturn'):
 t,p,z=mark(M,k)
 full=k.startswith('MArcFull');sweet=k.endswith('Beat') or k=='BatBeatLive'
 pre=bare(pose(M,k,t-1))[0]
 if k in ('BatBeatLive','MArc','MArcFull','MArcFullBeat'):
  new(M,k,t-1,bat(pre,1,-63,40,-6,(59,-60),14,.74,1.1,(6,-50),(34,-98),legs=plant,tail=-12,flow=-15,free=None),0,'prepare')
 if k=='BatBeatLive':
  q=bat(p,12,-84,19,-14,(64,-92),-20,.91,1.4,(4,-86),(64,-131),legs=((-33,-63),(-75,-27,16),(77,-101),(59,-43,12)),free=(-75,-114),tail=6,flow=31)
 elif k.startswith('MArc'):
  q=bat(p,13 if full else 18,-81 if full else -90,22 if full else 25,-15 if sweet else -6,(56,-84) if full else (87,-94),-20 if sweet else -15,.95 if full else 1.06,1.68 if sweet else 1.42,(3,-70) if full else (36,-79),(41,-126) if full else (63,-123),legs=twist if sweet else pivot,tail=-8,flow=21,free=None,front=False)
  if full:alter(M,k,3,hip=(-22,-65),a=32,h=-3,w=(6,-59),arc=-186,tail=-23,flow=-31,legs=plant)
 else:
  q=mod(p,w=(65,-89 if k!='BatReturn' else -103),arc=-23 if k=='MReel' else -17,hip=(8,-90),a=16,h=-10,el=(18,-77),ef=(41,-123),tail=0,flow=26,depth=.9,batwidth=1.33,legs=plant)
 hit(M,k,t,q)
 if k.startswith('MArc'):
  new(M,k,t+1,bat(p,31,-103,14,-18,(113,-138),-36,1.17,1.61 if sweet else 1.39,(61,-96),(73,-151),legs=pivot,tail=34,flow=72))
  new(M,k,t+2,p,z)
 else:new(M,k,t+1,mod(p,tail=34,flow=69),z)
# Drive the bat into the inside edge of the target before showing the full extension.
for k in ['BatSweepLive','BatSwing','BatChargeLive','BatChargeBeat','BatBreak','BatAlt']:
 t,p,z=mark(M,k);full=k.startswith('BatCharge');sweet=k=='BatChargeBeat';long=k in ['BatSwing','BatBreak'];short=k=='BatSweepLive'
 if full or long:
  if full:
   alter(M,k,3,hip=(-24,-75),a=5,h=-7,w=(-42,-133),arc=-164,depth=.95,tail=-29,flow=-31,legs=plant)
  alter(M,k,t-1,hip=(5,-76),a=26,h=-6,w=(47,-96),arc=-74 if not full else -40,depth=.33,el=(0,-78),ef=(58,-129),tail=-6,legs=plant,flow=6,front=False)
 x=91 if long else 56 if full else 63
 y=-93 if short else -119 if k=='BatAlt' else -111
 q=bat(p,10 if short else 17,-82 if short else -87,16 if short else 29,-5,(x,y),3 if short else -4 if sweet else -1,.82 if not long else 1.04,1.64 if sweet else 1.4 if full else 1.25,(x-53,y+38),(x-27,y-30),legs=pivot if not short else plant,tail=6,flow=27,free=None,front=False)
 if sweet:q=mod(q,hip=(22,-78),a=34,h=-5,legs=twist,el=(4,-69),ef=(39,-139),tail=-8,flow=6)
 hit(M,k,t,q)
 new(M,k,t+1,mod(p,hip=(39 if full else 25,-87),a=44 if full else 34,w=(132 if full else 115,-112 if not short else -90),arc=-8 if full else 2,depth=1.21 if full else 1.03,el=(78,-88),ef=(84,-127),tail=46,flow=87,legs=twist if sweet else pivot))
 if full:new(M,k,t+2,mod(p,w=(152 if sweet else 138,-138),a=49,flow=123,tail=61,legs=((-21,-72),(-84,-68,45),(97,-60),(74,-16,0)) if sweet else pivot))
# High follow-ups retain the height reached by the original pursuit.
for k in ('BatDrop','BatDropHigh','BatAltHigh','BatSpinHigh','MReelHigh'):
 t,p,z=mark(M,k);down='Drop' in k;blade='Alt' in k
 q=mod(p,w=(65,-146 if z else -130),arc=(-8 if z else 9) if down else -1 if blade else -21,el=(9,-122),ef=(42,-170),a=p['a']-10,h=p['h']-4,hip=off(p['hip'],-10),tail=p['tail']-17,flow=28,depth=.89,batwidth=1.41,front=False)
 if not z:q=mod(q,el=(19,-92),ef=(58,-135))
 hit(M,k,t,q,z)
 new(M,k,t+1,mod(p,w=off(p['w'],8,7 if down else -4),arc=p['arc']+(11 if down else -2),tail=p['tail']+10),z)
for k in ['BatAirJ','BatAirJJ','BatSlam','BatBounce','BatDive','MComet','BatScoop','BatSlide','BatPress','BatLow']:
 t,p,z=mark(M,k);down=k in ['BatSlam','BatBounce','BatDive','MComet']
 q=mod(p,hip=off(p['hip'],-5,-6 if down else 0),w=off(p['w'],-13,-18 if down else -2),a=p['a']-9,arc=p['arc']-(15 if down else 3),depth=p.get('depth',1)*.94,flow=p.get('flow',21)-26,batwidth=p.get('batwidth',1)*1.08,tail=p['tail']-13)
 hit(M,k,t,q)
 new(M,k,t+1,mod(p,tail=p['tail']+10,flow=p.get('flow',21)+21))

