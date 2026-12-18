from pin import *
# The rear shoe takes the load. On airborne impact neither shoe can be on the floor.
for w in [A,M,Rin]:
 for prefix in (['','Gun'] if w==Rin else ['']):
  for air in (False,True):
   k=prefix+('AirHurt' if air else 'Hurt')
   t,p,z=mark(w,k,0)
   if w==A:
    if air:
     q=mod(p,body=(-20,-101,-49,-35),a=((12,-118),(48,-69,-27)),b=((47,-60),(100,-76,-17)),A=((-97,-83),(-117,-37,'sign',112)),B=((-27,-165),(18,-167)),flick=42,drag=24,blink=True)
     b=mod(q,body=(-21,-97,-70,-55),a=((22,-94),(79,-59,-17)),b=((28,-137),(93,-128,-31)),A=((-92,-61),(-133,-53)),B=((-36,-143),(-49,-196)),flick=61,drag=47)
    else:
     q=mod(p,body=(-17,-98,-28,-36),a=((-56,-54),(-76,-15,0)),b=((44,-75),(65,-33,-9)),A=((-91,-106),(-127,-122,'sign',192)),B=((14,-150),(59,-141)),drag=17,flick=37,blink=True)
     b=mod(q,body=(-33,-87,-42,-51),a=((-63,-45),(-76,-15,0)),b=((29,-76),(69,-46,-28)),A=((-101,-75),(-150,-84,'sign',182)),B=((-18,-151),(12,-184)),drag=39,flick=55)
   elif w==M:
    q=mod(p,hip=(-20,-107 if air else -91),a=-47 if air else -31,h=-37,w=(-102,-98),arc=-126 if air else -153,free=(52,-127),el=(-76,-81),ef=(-4,-143),legs=((26,-122),(82,-101,-18),(21,-68),(66,-36,-6)) if air else ((-62,-46),(-73,-16,0),(27,-81),(74,-35,-14)),tail=21,flow=27,blink=True,cue=20,depth=.92)
    b=mod(q,hip=(-28,-92 if air else -81),a=-74 if air else -48,h=-56,w=(-121,-71),arc=-164 if air else -181,el=(-79,-69),free=(15,-164),ef=(-32,-148),tail=64,flow=37,legs=((42,-92),(94,-135,-37),(17,-66),(79,-59,-26)) if air else ((-67,-49),(-73,-16,0),(29,-83),(81,-56,-27)))
   else:
    q=mod(p,hip=(-18,-93),a=-42 if air else -27,h=-32,w=(-103,-110),off=(51,-132),el=(-83,-82),ef=(-4,-157),arc=-133 if prefix else -165,far=-3,legs=((16,-126),(61,-84,-15),(39,-60),(95,-71,-30)) if air else ((-51,-47),(-82,-18,5),(43,-71),(83,-28,-9)),flow=68,blink=True,sheath=162)
    b=mod(q,hip=(-32,-86),a=-63 if air else -41,h=-49,w=(-139,-86),off=(1,-170),el=(-98,-65),arc=-156 if prefix else -181,far=-43,flow=86,sheath=191,legs=((17,-129),(65,-120,-26),(46,-63),(98,-95,-42)) if air else ((-70,-52),(-82,-18,5),(22,-83),(74,-58,-21)))
   hit(w,k,0,q);new(w,k,1,b,phase='recoil')
   if air:
    for i in range(2,4):new(w,k,i,b,phase='recoil')
    # No late return to a standing drawing in midair.
    for i in list(revised[w,k]):
     if i>=9:del revised[w,k][i]
    if w==A:
     late=mod(q,body=(-12,-104,-32,-24),a=((3,-73),(25,-31,4)),b=((52,-94),(104,-61,-10)),blink=False,drag=-24)
     fall=mod(ap.fall,body=(-3,-91,8,15))
    elif w==M:
     late=mod(q,hip=(-14,-103),a=-35,h=-15,w=(-84,-94),arc=-178,tail=-64,flow=-39,blink=False)
     fall=mod(q,hip=(-9,-105),a=11,h=9,w=(-31,-134),arc=-136,legs=((-23,-82),(-54,-35,17),(47,-116),(53,-63,9)),el=(-69,-111),tail=-40,flow=32,blink=False)
    else:
     late=mod(q,a=-30,h=-21,w=(-86,-84),arc=-150 if prefix else -172,flow=-15,blink=False)
     fall=mod(q,a=13,h=8,w=(-39,-91),el=(-53,-121),off=(75,-136),arc=-118 if prefix else -153,legs=((-15,-63),(-44,-29,14),(65,-100),(80,-49,-6)),flow=26,blink=False)
    new(w,k,9,late,phase='fall');new(w,k,14,fall,phase='fall');new(w,k,18,fall,phase='fall')
   else:
    new(w,k,2,b,phase='recoil')
    new(w,k,3,mod(b,blink=False,**(dict(drag=20,flick=47) if w==A else dict(flow=32))),phase='recoil')
    new(w,k,5,mod(q,blink=False,**(dict(drag=-18) if w==A else dict(flow=-27))),phase='recover')
    new(w,k,7,p,phase='recover')

