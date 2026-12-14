import bpy, math,os,sys,random, json
from mathutils import Vector as V, Matrix,Quaternion as Q,Euler
from math import *
from collections import defaultdict
exec(open(W+'/design.py',encoding='utf8').read().split('from math import *')[-1].split("if __name__==")[0])
O=bpy.path.abspath('//exports/')
scene=bpy.context.scene
if bpy.context.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
for obj in list(bpy.data.objects):bpy.data.objects.remove(obj,do_unlink=True)
for col in list(bpy.data.collections):bpy.data.collections.remove(col)
for lib in (bpy.data.meshes,bpy.data.armatures,bpy.data.actions,bpy.data.materials,bpy.data.collections,bpy.data.images):
 for item in list(lib):
  if item.users==0:lib.remove(item)
scene.render.fps=30
rng=random.Random(16)
pi2=2*pi
mats=[]
for tag,metal,gloss in [('Dye',0,.73),('Hammered',.47,.38),('Lacquer',.04,.34),('Spring',.08,.37)]:
 m=bpy.data.materials.new('TS_'+tag);m.use_nodes=True
 tree=m.node_tree;bs=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED');im=tree.nodes.new('ShaderNodeTexImage');im.location=(-410,270)
 im.image=bpy.data.images.load(W+'/MountainDyes.png',check_existing=True);tree.links.new(im.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=gloss;bs.inputs['Metallic'].default_value=metal
 if tag=='Spring':
  tree.links.new(im.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.56
 mats.append(m)
im.image.reload();im.image.pack()
class Mesh:
 def __init__(self):
  self.v=[];self.f=[];self.uv=[];self.ma=[];self.weights=defaultdict(list)
 def add(self,rings,c,b,n,mi=0,close=True,cap=True,offset=0):
  v,f,u,ma=self.v,self.f,self.uv,self.ma
  k=len(v);length=len(rings)
  for j,ps in enumerate(rings):
   ww=b if not isinstance(b,list) else b[j]
   for name,weight in (ww if isinstance(ww,dict) else {ww:1}).items():
    self.weights[name,weight].extend(range(len(v),len(v)+len(ps)))
   v.extend(ps)
  def uv(a,h):return ((c%8+.024+.952*a)/8,1-(c//8+.024+.952*(1-h))/8)
  mc=1 if c in [48,49,50,51] else mi
  for j in range(length-1):
   a=k+j*n
   for l in range(n if close else n-1):
    p=(l+1)%n;f.append((a+l,a+p,a+p+n,a+l+n));ma.append(mc)
    l0=l/(n if close else n-1);l1=(l+1)/(n if close else n-1);z0=j/(length-1);z1=(j+1)/(length-1)
    u.extend((uv(l0,z0),uv(l1,z0),uv(l1,z1),uv(l0,z1)))
  if cap:
   for a,z,d in [(k,0,-1),(k+n*(length-1),1,1)]:
    f.append(tuple(range(a,a+n))[::d]);ma.append(mc);u.extend([uv(.5+.39*cos(pi2*l/n),.5+.39*sin(pi2*l/n)) for l in range(n)][::d])
 def make(self,name,rig):
  me=bpy.data.meshes.new(name)
  me.from_pydata([tuple(v*sc for v in pt) for pt in self.v],[],self.f)
  me.update()
  ob=bpy.data.objects.new(name,me);coll.objects.link(ob);ob.location.x=off
  keys=sorted(set(self.ma))
  for k in keys:me.materials.append(mats[k])
  me.polygons.foreach_set('material_index',[keys.index(mi) for mi in self.ma])
  me.polygons.foreach_set('use_smooth',[len(p)<5 for p in self.f])
  me.uv_layers.new().data.foreach_set('uv',[v for t in self.uv for v in t])
  if rig:
   for (n,a),vs in self.weights.items():
    vg=ob.vertex_groups.get(n) or ob.vertex_groups.new(name=n);vg.add(vs,a,'REPLACE')
   ob.modifiers.new('Tailoring','ARMATURE').object=rig
   ob.parent=rig;ob.location.x=0
  return ob
def group(s):
 global M
 M=parts[s]
def lathe(b,c,p,n=20,at=(0,0,0),rot=None,mi=0,fn=None,cap=True):
 ox,oy,oz=at;R=rot.to_matrix() if rot else None;rr=[]
 for j,row in enumerate(p):
  z,rx,ry,*xy=row;dx,dy=(xy+[0,0])[:2];rr.append([])
  for l in range(n):
   a=pi2*l/n;v=(-rx*sin(a)+dx,ry*cos(a)+dy,z)
   if fn:v=fn(*v,a,j)
   if R:v=R@V(v)
   rr[-1].append((v[0]+ox,v[1]+oy,v[2]+oz))
 M.add(rr,c,b,n,mi,cap=cap)
def oval(b,c,at,size,n=12,m=8,rot=None,mi=0):
 x,y,z=size
 lathe(b,c,[(sin(t)*z,cos(t)*x,cos(t)*y)for t in [-1.52+j*3.04/m for j in range(m+1)]],n,at,rot,mi)
def along(a,b):return (V(b)-V(a)).to_track_quat('Z','Y')
def hose(b,c,ps,r,n=8,mi=0,flat=1,closed=False):
 ps=list(map(V,ps));rs=r if isinstance(r,list) else [r]*len(ps);rr=[]
 if closed:ps=ps+[ps[0]];rs=rs+[rs[0]]
 for j,(pt,rad) in enumerate(zip(ps,rs)):
  D=(ps[(j+1)%(len(ps)-1) if closed else min(j+1,len(ps)-1)]-ps[(j-1)%(len(ps)-1) if closed else max(0,j-1)]).normalized()
  if j==0:
   u=(V((0,1,0)) if abs(D.y)<.94 else V((1,0,0))).cross(D).normalized()
  else:u=old.rotation_difference(D)@u
  v=D.cross(u);old=D
  rr.append([tuple(pt+rad*(cos(a)*u+flat*sin(a)*v)) for a in [pi2*l/n for l in range(n)]])
 if closed:rr[-1]=rr[0]
 M.add(rr,c,b,n,mi,cap=not closed)
def ring(b,c,at,x,y,r,n=32,rot=None,mi=0):
 R=rot if rot else Q()
 hose(b,c,[V(at)+R@V((x*sin(a),y*cos(a),0)) for a in [pi2*j/n for j in range(n)]],r,6,mi,closed=True)
def flower(b,at,r,c=36,back=False,angle=0):
 for j in range(5):
  a=pi2*j/5+angle
  oval(b,c,V(at)+V((.52*r*sin(a),0,.52*r*cos(a))),(.325*r,.21*r,.52*r),8,5,Q((0,1,0),a))
 oval(b,51,V(at)+V((0,r*(.16 if back else -.16),0)),(.305*r,.205*r,.305*r),9,5)
def twig(b,c,ps,r):hose(b,c,ps,r,6)
def key(k):return '.L' if k>0 else '.R'
def ske():
 global H,E,B
 H='Head';E='Chest';B='Hips'
 bones={'Root':(None,(0,0,0)),B:('Root',(0,0,77)),E:(B,(0,0,95)),H:(E,(0,0,129)),'Fringe':(E,(-18,8,128)),'Pack':(E,(0,15,115))}
 for k in (-1,1):
  p=key(k);x=k*w*19
  bones.update({'Arm'+p:(E,(x,0,121)),'Fore'+p:('Arm'+p,(x+12*k,0,97)),'Hand'+p:('Fore'+p,(x+23*k,0,75)),'Thigh'+p:(B,(11*w*k,0,77)),'Shin'+p:('Thigh'+p,(11*w*k,-2,43)),'Boot'+p:('Shin'+p,(11*w*k,0,9)),'Eye'+p:(H,(k*6.65,-16.5,145))})
 for k in [-1,1]:bones['Brow'+key(k)]=(H,(k*6,-16,151))
 bones['Mouth']=(H,(0,-16.5,138))
 if i==0:bones.update({'PalmBud':('Hand.R',(-44,-4,69)),'Tea':('Hand.R',(-44,-4,69)),'FinalSeed':(E,(0,32,104))})
 else:bones['Token']=(E,(0,-37,102))
 return bones
def shape():
 group('Coat')
 lathe([B,B,B,B,{B:.62,E:.38},E,E,E,E,E],co,[(68,24*w,16),(69,25*w,16.5),(74,24*w,16),(84,19*w,14),(92,17.6*w,13),(99,18.7*w,14),(112,22*w,15),(120,22*w,13.5),(124,18*w,12),(129,9,9)],32)
 lathe(B,lo,[(60,25.8*w+1.7,17.55),(62,26*w+1.7,18.1),(72,23*w+1,16.1),(80,20*w,13)],28)
 lathe(E,9,[(120,7,7),(124,8,7),(135,8,7)],18)
 for k in [-1,1]:
  q=key(k);x=w*11*k;X=19*w*k;A='Arm'+q;F='Fore'+q;D='Hand'+q;T='Thigh'+q;J='Shin'+q;K='Boot'+q
  group('TravelWear')
  lathe(T,lo,[(40,6.91,7),(44,8.21,9),(48,8.04,9.1),(53,9.3,9.63),(58,10.22,10.54),(69,11.4,11),(78,10,10)],16,(x,0,0));oval(J,lo,(x,-1,43),(7.75,8,7))
  lathe(J,lo,[(16,5.8,6),(31,7.8,8.4),(39,9,8.9),(44,7.4,7.5)],16,(x,-1,0))
  lathe(J,4,[(7,7,7.1),(13,7,7.8),(22,7.8,8.7),(30,8.7,9),(31,9,9)],16,(x,0,0))
  lathe(K,4,[(1.5,7,12,0,-4.5),(3,7.65,13.2,0,-5),(7.2,7.35,12.6,0,-5),(9,7.1,11,0,-4),(12,6.9,8,0,-1),(15,6,6)],20,(x,0,0))
  lathe(K,7,[(0,6.9,12.4),(1,7.6,13.4),(3,7.65,13.4)],20,(x,-5,0))
  # sleeves taper across a softly bound elbow
  v1=(X,0,121);v2=(X+12*k,0,97);v3=(X+23*k,0,75)
  tailoring(k,x,X,A,F,D,J,K,v3)
  details(k,x,X,A,F,D,J,K,v3)
 group('Face')
 group('Hair')
 oval(H,h,(0,4.7,151),(19.6,16.5,19),28,15)
 oval(H,h,(0,.31,160.24),(19.25,17.55,11.84),44,19)
 if i<3:
  for k in ([-1,1] if i==2 else [1]):
   r=[10.6,13,7.65][i];oval(H,h,(13*k if i==2 else 0,9,167),(r,r,1.08*r),20,12)
 else:
  lathe(H,lo,[(161,24,23),(163,26,25),(165,20,20),(166,17,17)],32)
  lathe(H,co,[(164,18,18),(169,16,16),(175,13,14),(178,8,10),(179,3,3)],28)
 group('Collar')
 ring(E,15,(0,0,122),20*w,13.5,5.6)
 ring(E,t,(0,0,127),16*w,13,5.6)
 if i==0:
  group('Scarf');hose('Fringe',25,[(-18,8,128),(-24,18,116),(-27,22,94),(-31,25,84)],[4,5,4.6,6],10,flat=.3)
  group('Casket')
  lathe('Pack',46,[(77,3,4),(80,12,8),(87,18,11),(99,20.8,12.6),(111,18.7,12),(122,12.7,9),(129,6,5),(132,.7,.8)],32,(0,23,0))
  oval('Pack',20,(0,33,103),(13,4.3,17),22,12)
  group('SeedCarried');oval('Pack',30,(0,37,103),(8,5.2,11.8),22,13,mi=3)
  hose('Pack',31,[(0,39,110),(-2,38,122),(1,35,130)],[1.6,1.3,.7])
  for k in [-1,1]:oval('Pack',30,(k*6,36,127+k*3),(7,2,3.5),12,6,Q((0,1,0),k*-.42),3)
 if i==1 and rough:
  group('Bib');oval(B,43,(0,-13,81),(18,5.6,22),22,14)
 if i==2:
  for k in (-1,1):hose(E,45,[(-16*k,18,61),(25*k,18,144)],1.3)
 if i==3:oval(E,49,(0,17,98),(16,6,21),22,12)
 if not rough:finish();extras()



