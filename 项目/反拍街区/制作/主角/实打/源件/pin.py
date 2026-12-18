"""New contact drawings. Preserve every other exposure and the animation clock."""
from index_hit import *
revised={};hits={};phases={}
def new(w,k,t,body,z=0,phase='through'):
 assert 0<=t<orig[w,k][0]
 if (w,k) not in revised:revised[w,k]=dict(orig[w,k][2])
 revised[w,k][t]=('custom',z,body) if z else body
 phases[w,k,t]=phase
def mark(w,k,t=None):
 t=t if t is not None else measure(k)['strike']
 hits.setdefault((w,k),[]).append(t)
 return (t,*bare(pose(w,k,t)))
def hit(w,k,t,po,z=0):new(w,k,t,po,z,'contact')
def alter(w,k,t,/,**kw):
 p,z=bare(pose(w,k,t))
 new(w,k,t,mod(p,**kw),z,'prepare')
def off(p,x=0,y=0):return (p[0]+x,p[1]+y,*p[2:])
def legshift(legs,x,y):
 a,b,c,d=legs
 return (off(a,x,y),b,off(c,x,y),d)
def source(w,q):
 po,z=bare(q)
 if w==A:
  import re
  s=ap.draw(po)
  return re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"',f'width="768" height="800" viewBox="-384 {-576+z} 768 800"',s,count=1),(384,576)
 if w==M:return e.compose(w,po,z),(384,840)
 return v.svg(po if type(po)==list else v.layers(po),1,(-416,-688+z,832,944)),(416,688)

