from carve import *
roots();node(B+'/Mass');egg((0,-9,-1),(14,8,19),Fur,32)
for s in (-1,1):
 for j in (-10,10):egg((9*s,-13,j),(3.6,4,4),Night)
node(H);egg((0,-8,16.5),(9,7.2,9),Fur,36)
for s in [-1,1]:
 egg((s*7,1,15),(3,5,2),Ink);egg((s*5,-7,23.5),(1,1,.8),Coal)
stroke([(0,-9,22),(0,-9,25),(0,-11,27),(0,-12,27)],[4,3,2,2.2],Cloud,20,20,cap=True)
node(D)
for j,(x,z) in enumerate(path):
 a,b=path[j-1];panel([(0,0,0),(x,0,z),(a,0,b)],Honey)
for x,z,w,l,h in [(-4,-11,7,5,4),(-9,-4,4,5,3),(9,-3,4,5,4),(-8,8,4,5,2)]:
 plank((x,h/2,z),(w,h,l),Elm)
 if x!=-8:
  for s in [-1,1]:beam((x,h+1.2,z),(x+s*(w*.5+.44),h,z),l+1,.3,Tile)
 else:tor((x,4,z),Z,2,.15,Bronze)
node(K)
rod((0,0,.6),(0,4,.6),.7,Bark)
for a,b,z in [(-3,5,0),(2.8,5,-1),(0,7,2)]:
 rod((0,2,.6),(a,b,z),.33,Bark);egg((a,b,z),(2.3,1.25,2),Pink)
save('gray')
