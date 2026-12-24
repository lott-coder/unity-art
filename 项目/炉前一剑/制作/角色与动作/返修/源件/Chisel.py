from Smith import *
def tor(m,col,p,r,t,n=24,q=6,axis=Y):
 mat=frame(axis);m.grid(col,[[p+mat@A((r+t*cos(a))*sin(b),t*sin(a),(r+t*cos(a))*cos(b)) for b in np.linspace(0,2*pi,n+1)] for a in np.linspace(0,2*pi,q+1)])
def diamond(m,p,size):
 for i in range(4):
  mat=rz(90*i+45)
  m.box(6,p+mat@A(0,size,0),(.005+size,.0095,.012),mat)
  m.box(7,p+mat@A(0,size+.005,.012),(.002+size,.0025,.0025),mat,.001)
def tile(m,col,a,b,lo,hi,rd,rt=None,ox=0,rivet=False,ed=False,arc=0):
 # tapered curved lamella with folded lip
 if rt is None:rt=rd
 def at(u,v,z):
  t=mix(a,b,u);w,d=mix(A(*rd),A(*rt),v)
  return A(ox+(w+z)*sin(t),mix(lo,hi,v)+arc*(1-(u*2-1)**2),(d+z)*cos(t))
 g=lambda u,v,z:at(u,v,z)
 seg=max(2,ceil((b-a)*6))
 rows=[[g(u,v,z) for u in np.linspace(e,1-e,seg+1)] for v,z,e in [(0,-.004,.036),(.04,0,.008),(.932,0,.008),(1,-.003,.045)]]
 m.grid(col,rows)
 back=[[g(u,v,-.013) for u in np.linspace(.036,.964,seg+1)] for v in (0,1)]
 m.grid(10,back,True);m.grid(6 if ed else 10,[back[0],rows[0]]);m.grid(10,[rows[-1],back[-1]])
 for k,u in [(0,.033),(-1,.967)]:
  m.grid(10,[[g(u,v,-.013),rows[j][k]] for j,v in enumerate([0,.04,.932,1])],k==0)
 if rivet:m.ball(6,at(.46,.23,.001),(.0055,.0055,.0055),6,l=4)
 if ed:m.grid(6,[[g(u,v,z) for u in np.linspace(0,1,seg+1)] for v,z in [(0,-.002),(.027,.004),(.112,.004),(.137,.001)]])
def weapon(e):
 m=Shape();m.reg('Grip',r=rx(90))
 length=1.56 if e else 1.32;h=-.345 if e else -.25
 m.band(12,(h+.114)/2,.114-h,.026,.026)
 for i,y in enumerate(np.arange(h+.019,.1,.024)):
  m.band(8 if e else 22,y,.023,.029,.029,.001,12)
 if not e:
  for d in (-1,1):
   m.line(24,[A(.029*sin(t*d),mix(h,.10,t/(18*pi)),.029*cos(t*d)) for t in np.linspace(0,18*pi,125)],.003,4)
 m.band(6,h,.048,.039,.039);m.band(7,h+.016,.005,.04,.04)
 m.band(6,.09,.031,.034,.034)
 if e:
  m.box(6,A(0,.118,0),(.048,.024,.115),b=.009)
  m.box(7,A(0,.127,0),(.05,.007,.116),b=.004)
 else:
  tor(m,6,A(0,.116,0),.078,.009,36,8);tor(m,7,A(0,.117,0),.04,.009,26)
  for i in range(8):m.box(6,ry(i*45)@A(0,.116,.058),(.009,.009,.018),ry(i*45))
 m.band(6,.139,.03,.027,.042 if not e else .065)
 # edge on local -Y, bevel to a razor ridge, centres return to straight datum at tip
 if e:stations=[(.15,.056,-.061),(.38,.073,-.065),(.89,.086,-.082),(1.19,.079,-.123),(1.27,.071,-.141),(1.388,.059,-.113),(1.56,-.046,-.047)]
 else:stations=[(.15,.034,-.031),(.53,.037,-.027),(.83,.033,-.026),(1.07,.024,-.032),(1.212,.007,-.038),(1.32,-.046,-.047)]
 # align the clipping point to the blade tip marker
 rows=[]
 for y,raw,back in stations:
  v=.046*(y/length)**4;w=(.022 if e else .012)*(.12 if y==length else 1)
  rows.append([A(w*x,y,mix(back,raw,u)+v) for x,u in [(-.68,0),(.68,0),(1,.09),(.98,.69),(.05,1),(-.05,1),(-.98,.69),(-1,.09),(-.68,0)]])
 for j,c in enumerate([18,18,17 if not e else 24,19,19,19,17 if not e else 24,18]):
  m.grid(c,[row[j:j+2] for row in rows],True)
 return m
