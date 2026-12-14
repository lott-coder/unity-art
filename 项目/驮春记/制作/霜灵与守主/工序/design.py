from PIL import Image,ImageDraw,ImageFont
from math import *
from pathlib import Path
S=3; W,H=310,245
names=['Hantuan','Xueque','Keguan','Shibei','Duanxian','Shuangguan']
width=[1.65,2.2,2.3,3.8,6.35,5.05]
pal=['#20324a','#32718b','#86cbd1','#fff4d8','#d45844','#efad53','#664039','#a9acb0','#eab180','#cf8190']
def panel(i,view):
 im=Image.new('RGB',(W*S,H*S),'#e6dfcf'); d=ImageDraw.Draw(im)
 a=radians([38,0,90,180,0][view]); e=radians([22,0,0,0,90][view])
 sc=W*S/width[i];h=width[i]*[.32,.32,.28,.3,.245,.34][i] if view!=4 else 0
 def project(x,y,z):
  y1=x*sin(a)+y*cos(a); q=1/(1-(y1*cos(e)+(z-h)*sin(e))*.18/width[i]) if not view else 1
  return W*S/2+(x*cos(a)-y*sin(a))*sc*q,H*S/2-((.43 if view==4 and i==4 else 0)+cos(e)*(z-h)-sin(e)*y1)*sc*q
 for z in [0,h,h*2]:
  v=project(0,0,z)[1];d.line((0,v,W*S,v),'#cbc4b7',2)
 items=[]
 def add(c,pts,w=0,depth=0):
  k=sum((x*sin(a)+y*cos(a))*cos(e)+z*sin(e) for x,y,z in pts)/len(pts)
  items.append((k+depth,c,pts,w))
 def ball(c,x,y,z,u,v,w):add(c,[(x,y,z)],(u,v,w))
 def line(c,w,*p):add(c,p,w)
 if i in (0,1):
  ball(2,0,0,.46+.28*i,.48-.18*i,.41,.42-.14*i);ball(3,0,.24,.45+.32*i,.4-.13*i,.24,.31-.08*i)
  for s in (-1,1):
   if not i:
    line(1,.18,(s*.18,-.12,.65),(s*.36,-.08,1.06));ball(0,s*.19,.13,.095,.13,.18,.09)
    line(5,.07,(s*.2,.33,.24),(s*.39,.12,.29))
   else:
    add(1,[(s*x,y,z) for x,y,z in [(.15,.15,.72),(.53,.14,.95),(.95,-.3,1.12),(.54,-.42,.76),(.15,-.28,.65)]])
    line(0,.07,(s*.18,.45,.83),(s*.03,.49,.78))
   ball(0,s*(.16-.06*i),.46,.49+.32*i,.048,.035,.062)
  ball(5 if i else 6,0,.5,.42+.33*i,.06,.09,.04)
 if i in (2,3,5):
  t=i==5;k=i==3;R=1.55 if k else 1
  z=1.37 if t else .51*R;Y=.83 if t else .54*R;Z=2.12 if t else .66*R
  ball(8 if t else 1,0,-.06,z,.42*R,.76*R,.405*R)
  if t:line(8,.47,(0,.3,z),(0,Y,Z))
  ball(3,0,Y,Z,.34*R,.35*R,.33*R)
  ball(6,0,Y+.33*R,Z-.09*R,.1*R,.12*R,.08*R)
  for s in [-1,1]:
   line(6,.14*R,(s*.17*R,Y-.15,Z+.14*R),(s*.46*R,Y-.16,Z+.34*R))
   ball(0,s*.168*R,Y+.29*R,Z,.06*R,.05*R,.067*R)
   for f in [-1,1]:
    line(6,(.12 if t else .235)*R,(s*.25*R,f*.4*R,z),(s*.25*R,f*.28*R,z*.72),(s*.25*R,f*.52*R,z*.43),(s*.25*R,f*.51*R-.055,.14),(s*.25*R,f*.5*R+.04,.04))
    ball(8 if t else 1,s*.23*R,f*.43*R,z*.93,.16*R,.265*R,z*.31)
   if t:
    line(1,.105,(s*.15,Y,2.32),(s*.31,Y-.15,2.72),(s*.77,Y-.42,2.98),(s*.92,Y-.4,3.37))
    line(2,.083,(s*.52,Y-.29,2.83),(s*.46,Y-.21,3.25))
    ball(9,s*.46,Y-.21,3.25,.09,.09,.09)
   if k:
    for u in range(3):ball(7,s*.26,-.66+u*.39,1.52,.34,.32,.26)
    ball(4,s*.38,.49,1.13,.33,.4,.48)
   else:
    for j in range(4):line(2,.148,(s*.23,-.51+j*.27,z+.27),(s*.4,-.6+j*.27,z+.61))
 if i==4:
  for s in [-1,1]:
   add(1,[(s*x,y,z) for x,y,z in [(0,.75,1.24),(.94,.61,1.35),(1.78,.35,1.58),(2.53,-.69,1.66),(1.42,-.22,1.32),(.72,-.61,1.18),(0,-.8,1)]])
   line(5,.05,(0,.52,1.25),(s*1.75,.28,1.59),(s*2.47,-.64,1.68))
   line(4,.19,(s*.14,-.3,1),(s*.72,-1.93,.76),(s*1.22,-2.24,.39))
   ball(5,s*1.24,.06,1.55,.3,.32,.08)
  ball(3,0,.27,1.18,.45,.69,.35);ball(0,0,.71,1.32,.41,.4,.35)
  for s in [-1,1]:ball(3,s*.21,1.04,1.37,.111,.1,.13)
 for _,c,p,w in sorted(items,key=lambda t:t[0]):
  pts=[project(*v) for v in p]
  if len(p)==1:
   x,y=pts[0];u,v,r=w;u,v=hypot(u*cos(a),v*sin(a))*sc,hypot(hypot(u*sin(a),v*cos(a))*sin(e),r*cos(e))*sc
   d.ellipse((x-u,y-v,x+u,y+v),pal[c],pal[0],2)
  elif w:d.line(pts,pal[c],int(sc*w),'curve')
  else:d.polygon(pts,pal[c],pal[0],3)
 return im.resize((W,H),Image.Resampling.LANCZOS)
if __name__=='__main__':
 grid=Image.new('RGB',(W*5,H*6))
 for i,n in enumerate(names):
  for v in range(5):
   pic=panel(i,v);grid.paste(pic,(W*v,H*i))
   if v in [1,2,3]:pic.save('校验/'+n+str(v)+'.png')
 grid.save('校验/Design.png')


