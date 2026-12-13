import bpy, math, os, json, bmesh, time
from math import *
from mathutils import Vector as V, Matrix, Quaternion, Euler
from collections import defaultdict
out=bpy.path.abspath('//exports/')
sc=bpy.context.scene
if bpy.context.mode != 'OBJECT': bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
bpy.data.orphans_purge(do_recursive=True)
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
sc.render.fps=30
sc.frame_start=1;sc.frame_end=361
sc.unit_settings.system='METRIC'
sc.view_settings.view_transform='Standard'
# Each swatch spans a dark hem, base mid and a light-facing tint.
palette=dict(
skin='ffd7bd', cheek='ec927e', lip='bf5650', shade='c27663', ink='1d172c',lash='27152b',white='fff9ef',light='ffffff',
teal='17dded',pupil='102238',iris='106f97',water='77fff9',
hair='172448', base='10152e', strand='233864',hi='385584',streak='587ca7',edge='6099c7',
coat='f7f4e5',silk='fffef8',fold='ced3da',silver='9caac1',red='ec3029',rose='ff5541',wine='9c1831',orange='ff672a',tan='814429',hide='492336',
gold='f3b346',sun='ffde85',metal='c27c36',night='172139',navy='263758',blue='445878',sock='353953',boot='282038',rubber='19172a',suit='35314a',steel='7996aa',aqua='47faf8',ice='c5ffff',cy='058893',core='fffad8',amber='ff8c15',ruby='cf3022')
def lin(t):
 return [(int(t[i:i+2],16)/255)**2.2 for i in (0,2,4)]
mats={}
for k,c in palette.items():
 m=bpy.data.materials.new('Mx_'+k);m.use_nodes=True
 rgb=lin(c);m.diffuse_color=(*rgb,1)
 bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 bs.inputs['Base Color'].default_value=(*rgb,1)
 emit=1.3 if k in ('aqua','ice','core','light','amber','water') else .29
 bs.inputs['Emission Color'].default_value=(*rgb,1)
 bs.inputs['Emission Strength'].default_value=emit
 met=k in ('metal','gold','steel','sun','silver')
 bs.inputs['Metallic'].default_value=.42 if met else .03
 bs.inputs['Roughness'].default_value=.32 if met else .62
 bs.inputs['Specular IOR Level'].default_value=.22
 mats[k]=m
meshes=defaultdict(lambda:[[],[],[],[]]);part='Face'
def mix(a,b,t):return a+(b-a)*t
def clamp(t):return max(0,min(1,t))
def sm(t):t=clamp(t);return t*t*(3-2*t)
def around(a,b,t):
 if t<=0:return {a:1}
 if t>=1:return {b:1}
 return {a:1-t,b:t}
def weights(w,p,t):
 if callable(w): w=w(*p,t)
 return {w:1} if isinstance(w,str) else w
def vert(p,w,t=0):
 v,f,m,g=meshes[part];v.append(tuple(q*.01 for q in p));g.append(weights(w,p,t));return len(v)-1
def face(idx,mat):
 v,f,m,g=meshes[part];f.append(idx);m.append(mat)
def profile(rows,n=3):
 a=[V(p) for p in rows];out=[]
 for i in range(len(a)-1):
  x=a[i];y=a[i+1];u=(y-a[max(0,i-1)])*.5;v=(a[min(len(a)-1,i+2)]-x)*.5
  for j in range(n):
   t=j/n;out.append(x.lerp(y,sm(t))+t*(1-t)*((1-t)*u-t*v))
 out.append(a[-1]);return out
def grid(rows,mat,w,closed=True,cap=True,flip=False):
 old=None
 for i,r in enumerate(rows):
  t=i/(len(rows)-1);idx=[vert(p,w,t) for p in r];n=len(idx)
  if old is None:
   if closed and cap: face(idx[::-1],mat(0,0) if callable(mat) else mat)
  else:
   for j in range(n if closed else n-1):
    k=(j+1)%n;q=[old[j],old[k],idx[k],idx[j]]
    face(q[::-1] if flip else q,mat((i-.5)/(len(rows)-1),j) if callable(mat) else mat)
  old=idx
 if closed and cap:face(idx,mat(1,0) if callable(mat) else mat)
def loft(rows,mat,w,n=24,steps=2,mod=None,power=1,cap=True):
 rings=[]
 for z,x,y,rx,ry in profile(rows,steps):
  r=[]
  for j in range(n):
   a=tau*j/n;xx=x+rx*copysign(abs(sin(a))**power,sin(a));yy=y-ry*copysign(abs(cos(a))**power,cos(a))
   r.append(mod(xx,yy,z,a) if mod else (xx,yy,z))
  rings.append(r)
 grid(rings,mat,w,True,cap)
def tube(pts,r,mat,w,n=7,steps=3,guide=(0,-1,0),cap=True):
 rows=[]
 for i,p in enumerate(pts):
  rr=r[i] if isinstance(r,list) else r
  if type(rr) not in (tuple,list):rr=(rr,rr)
  rows.append((*p,*rr))
 ps=profile(rows,steps);rings=[];last=None
 for i,p in enumerate(ps):
  t=(V(ps[min(i+1,len(ps)-1)][:3])-V(ps[max(i-1,0)][:3])).normalized()
  u=t.cross(V(guide) if last is None else last).normalized()
  if u.length<.01:u=t.cross(V((1,0,0))).normalized()
  v=u.cross(t).normalized();last=v
  rings.append([V(p[:3])+v*(max(.005,p[4])*cos(tau*j/n))+u*(max(.005,p[3])*sin(tau*j/n)) for j in range(n)])
 grid(rings,mat,w,True,cap)
def wire(pts,r,mat,w,steps=3):tube(pts,r,mat,w,6,steps)
def patch(pts,mat,w,depth=.04):
 a=[vert(p,w) for p in pts];b=[vert((x,y+depth,z),w) for x,y,z in pts]
 face(a,mat);face(b[::-1],mat)
 for j in range(len(a)):face([a[j-1],b[j-1],b[j],a[j]],mat)
def gem(p,r,mat,w,n=14):
 x,y,z=p;rx,ry,rz=r
 loft([(z+rz*sin(a),x,y,rx*cos(a),ry*cos(a)) for a in [-1.49,-1.07,-.56,0,.56,1.07,1.49]],mat,w,n,1)
def ellipse(x,y,z,rx,ry,r,mat,w,n=32):
 tube([(x+rx*sin(a),y-ry*cos(a),z) for a in [i*tau/n for i in range(n+1)]],r,mat,w,6,1,(0,0,1))
bones={}
def bone(name,pos,parent='Root',tail=None):
 bones[name]=(V(pos),parent,V(tail) if tail else V(pos)+V((0,3,0)))
bone('Root',(0,0,0),None)
bone('Hips',(0,0,90));bone('Spine',(0,0,103),'Hips');bone('Chest',(0,0,121),'Spine');bone('Neck',(0,0,139),'Chest')
bone('Head',(0,-1,148),'Neck');bone('Blink',(0,-10,156.25),'Head');bone('Look',(0,-10,156.25),'Blink');bone('Brow',(0,-10,160),'Head')
sides=[(-1,'R'),(1,'L')]
for s,d in sides:
 bone('Thigh_'+d,(s*8,0,90),'Hips');bone('Knee_'+d,(s*8,-2,50),'Thigh_'+d);bone('Foot_'+d,(s*8,0,9),'Knee_'+d)
 bone('Clavicle_'+d,(s*5,0,135),'Chest');bone('Arm_'+d,(s*17,0,135),'Clavicle_'+d);bone('Elbow_'+d,(s*22,0,107),'Arm_'+d);bone('Hand_'+d,(s*25,-3,82),'Elbow_'+d)
for j,p in enumerate([(0,10,167),(0,20,154),(0,23,134),(0,30,115)]):bone('Tail'+str(j),p,'Head' if not j else 'Tail'+str(j-1))
for s,d in sides:
 for j,p in enumerate([(s*3,8,141),(s*13,22,132),(s*22,35,118)]):bone('Silk'+d+str(j),p,'Chest' if not j else 'Silk'+d+str(j-1))
bone('Ticket',(-23,-5,73),'Hand_R')
for n in ['Arc_L','Arc_R','SunWheel']:bone(n,(0,0,0))
def trunk(x,y,z,t):
 return around('Hips','Spine',sm((z-94)/15)) if z<110 else around('Spine','Chest',sm((z-110)/18))
def legs(d):
 return lambda x,y,z,t: around('Knee_'+d,'Thigh_'+d,sm((z-44)/12)) if z>20 else around('Foot_'+d,'Knee_'+d,sm((z-6)/10))
def arms(d):
 return lambda x,y,z,t: around('Elbow_'+d,'Arm_'+d,sm((z-101)/12)) if z<121 else around('Arm_'+d,'Clavicle_'+d,sm((z-130)/10)*.4)
def chain(name,vals):
 def w(x,y,z,t):
  for i,(a,b) in enumerate(vals):
   if z>=a:return around(name+str(i),name+str(i+1),sm((b-z)/(b-a)))
  return name+str(len(vals))
 return w
