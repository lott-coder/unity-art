"""High follow-through. Keep game footprint and ground slots untouched."""
from finale import *
def lofted(q,z,legs,**val):
 return 'custom',z,mod(q,legs=legs,**val)
toe=((-54,-56),(-81,-34,18),(60,-62),(45,-26,11))
leap=((-48,-62),(-91,-56,30),(65,-94),(24,-40,33))
knees=((-43,-94),(-91,-69,48),(57,-127),(55,-72,29))
whip=((-29,-65),(-84,-79,54),(68,-73),(46,-28,16))
def add(who,key,updates):
 n,loop,original=book[who,key]
 clip(who,key+'High',n,{**original,**updates},loop,strikes[who,key])
add(M,'BatDrop',{
 2:lofted(crown,15,toe,hip=(-6,-114),h=-13),4:lofted(cleaver,104,leap,hip=(2,-104),w=(8,-216),arc=-98,h=-12,el=(-49,-174),ef=(52,-167)),
 6:lofted(chop,182,knees,hip=(11,-103),a=9,w=(82,-184),arc=-61,h=-22,el=(31,-144),ef=(66,-139),tail=11),
 7:lofted(star,187,whip,hip=(10,-105),a=28,h=-11,w=(89,-157),arc=-6,el=(54,-144),ef=(44,-113),tail=41,flow=68),
 10:lofted(press,131,whip,w=(115,-92),a=48,h=18,arc=31,tail=53),
 12:lofted(bottom,53,toe,a=53,h=24,arc=28),14:bottom})
add(M,'BatSpin',{
 1:mod(e.reload,hip=(-15,-78),h=-8),
 2:lofted(sling,21,toe,hip=(-12,-106),h=-16),
 4:lofted(e.edge,102,leap,hip=(3,-97),h=-14,w=(42,-118),arc=-190),
 5:lofted(loft,137,leap,w=(74,-90),arc=-17,hip=(10,-85),h=-18),
 6:lofted(pluck,169,knees,w=(85,-158),arc=-41,el=(61,-99),hip=(9,-109),a=5,h=-26,tail=29),
 9:lofted(e.moon,178,knees,h=-26,w=(70,-183),arc=-63),
 11:lofted(e.peak,115,leap,w=(39,-203),arc=-76),14:lofted(e.reach,32,toe),16:fold})
add(M,'BatAlt',{
 2:mod(e.windup,hip=(-27,-77),h=-14,tail=-24),
 4:lofted(e.launch,74,leap,h=-18),
 6:lofted(e.pivot,155,knees,h=-11,w=(-21,-153),tail=13),
 7:lofted(e.hit,183,knees,w=(68,-154),arc=-37,h=-15,depth=.59),
 8:lofted(flatcut,196,whip,hip=(7,-105),w=(90,-147),arc=-4,h=-6,a=33,el=(57,-111),ef=(53,-157),tail=44),
 11:lofted(pullback,174,knees,a=42,h=8),
 14:lofted(e.spin,101,leap,tail=61),17:lofted(e.trip,16,toe,tail=64),19:e.trip})
add(Rin,'BladeU',{
 8:mod(pull,h=-19,arc=-131),10:mod(edge,h=-24,arc=-93),11:mod(jab,arc=-71,h=-18,w=(72,-166),el=(31,-120)),
 12:mod(slice,hip=(22,-122),a=11,h=-24,w=(83,-194),arc=-57,off=(-63,-115),el=(43,-151),ef=(9,-130),sw=1.64,depth=1.21,flow=-19,legs=((-6,-62),(-77,-35,30),(78,-72),(72,-15,0))),
 15:mod(slice,hip=(31,-105),a=24,h=-14,w=(129,-172),arc=-39,el=(85,-132),flow=-8,sw=1.48),17:mod(slice,arc=-11)})
if __name__=='__main__':
 from grid import grid
 for k in ('BatDrop','BatSpin','BatAlt','BladeU'):
  who=Rin if k=='BladeU' else M
  n,_,d=book[who,k+'High']
  if k=='BatDrop':cells=[]
  for t in [strikes[who,k][0]+j for j in [-4,-2,-1,0,3,6]]:
   art,(x,y)=source(who,get(who,k+'High',t))
   cells.append((k+' '+str(t),raster(art),x,y))
 grid(cells,'High.png',6,.45,236,275)

