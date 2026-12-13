# 逆晓列车 | 夜行客 / 原创角色源稿 · Blender 5.1
# 仅在本美术会话专用空场景运行。建模坐标 Z 上，-Y 前，1 单位 = 1m。
import bpy,bmesh,os,json,math
from math import pi,sin,cos,radians as rad,sqrt,atan2
from mathutils import Vector as V, Matrix as M, Euler
from collections import defaultdict
from pathlib import Path
out=Path(bpy.path.abspath('//exports'))
sc=bpy.context.scene
ctx=bpy.context
names=['Puppet','Crow','Guard','Beast','Keeper','Stag','Ray','Conductor']
# 色卡：墨，月蓝，晴夜，髹红，朱，象牙，磨金，灯芯，赤玉，暗金
colors=[('Sumi','13122b',.18,.39),('Night','292650',.22,.41),('Iris','4c5283',.34,.34),('Wine','861c38',.24,.34),('Lacquer','e33827',.24,.26),('Bone','fff1d5',.22,.31),('Sun','ffbe55',.63,.25),('Flare','fff087',.15,.24),('Signal','ff3a19',.24,.24),('Brass','a75829',.58,.36)]
K,N,B,D,R,I,G,L,F,T=range(len(colors))
def lin(c):
 return tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def clear():
 sc.timeline_markers.clear()
 if ctx.object and ctx.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 bpy.data.orphans_purge(do_recursive=True)
 sc.frame_start=0;sc.render.fps=30;sc.frame_set(0)
 global mats
 mats=[]
 for name,c,m,r in colors:
  a=bpy.data.materials.new('NX_'+name);a.diffuse_color=lin(c);a.use_nodes=True
  bs=next(n for n in a.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
  for k,v in [('Base Color',lin(c)),('Metallic',m),('Roughness',r)]:bs.inputs[k].default_value=v
  if name in ('Flare','Signal'):
   bs.inputs['Emission Color'].default_value=lin(c);bs.inputs['Emission Strength'].default_value=1.7
  mats.append(a)
def begin(id,size=1):
 global vs,fs,ws,ms,sm,bones,tag,S,poses,key,idn
 idn=id;tag=names[id];S=size
 vs=[];fs=[];ws=defaultdict(lambda:defaultdict(list));ms=[];sm=[];bones={};poses={};key=[]
 bone('Root',(0,0,0),None)
 bone('Contact',(0,0,0),'Root')
def bone(b,p,parent='Contact'):
 assert b not in bones
 bones[b]=(V(p),parent)
 return b
def v(p,b):
 j=len(vs);vs.append(tuple(V(p)*S))
 if type(b)==str:ws[b][1].append(j)
 else:
  a,c,t=b;t=round(min(max(t,0),1),4)
  if t<1:ws[a][1-t].append(j)
  if t>0:ws[c][t].append(j)
 return j
def face(f,c,s=True):
 fs.append(tuple(f));ms.append(c);sm.append(s)
def sew(a,b,c,loop=True,s=True):
 for k in range(len(a) if loop else len(a)-1):
  l=(k+1)%len(a)
  face((a[k],a[l],b[l],b[k]),c(k) if callable(c) else c,s)
def ease(t):return t*t*(3-2*t)
def spline(ps,steps):
 if steps==1:return ps
 r=[]
 for i in range(len(ps)-1):
  a,b,c,d=[V(ps[max(0,min(k,len(ps)-1))][:3]) for k in [i-1,i,i+1,i+2]]
  for j in range(steps):
   t=j/steps
   z=b.lerp(c,ease(t))+.5*t*(1-t)*((c-a)*(1-t)-(d-b)*t)
   r.append((*z,*[u+(w-u)*ease(t) for u,w in zip(ps[i][3:],ps[i+1][3:])]))
 return r+[ps[-1]]
def sp(x,p):return math.copysign(abs(x)**p,x)
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def sweep(b,c,path,n=12,steps=1,ref=X,power=1,twist=0,axis=None,mod=None):
 # cross sections (x,y,z,half width[,depth])
 ps=spline(path,steps);last=None
 for i,row in enumerate(ps):
  u=i/(len(ps)-1);o=V(row[:3]);r=row[3];q=row[4] if len(row)>4 else r
  ax=V(axis) if axis!=None else (V(ps[min(i+1,len(ps)-1)][:3])-V(ps[max(i-1,0)][:3])).normalized()
  if abs(ax.dot(ref))>.995:ref=Y if abs(ax.y)<.99 else Z
  e=ax.cross(ref).normalized();h=e.cross(ax).normalized()
  if twist:e,h=e*cos(twist)-h*sin(twist),e*sin(twist)+h*cos(twist)
  line=[]
  for j in range(n):
   a=2*pi*j/n;pt=o+h*sp(cos(a),power)*r+e*sp(sin(a),power)*q
   if mod:pt=mod(pt,a,u)
   line.append(v(pt,b(u,pt) if callable(b) else b))
  if last:sew(last,line,c(i-1) if callable(c) else c)
  else:face(line[::-1],c(0) if callable(c) else c,False)
  last=line
 face(line,c(len(ps)-2) if callable(c) else c,False)
def lathe(b,c,rows,n=24,p=1,steps=1,mod=None):
 sweep(b,c,rows,n,steps,X,p,axis=Z,mod=mod)
def cord(b,c,pts,r=.009,n=7,steps=2):
 sweep(b,c,[(*a,r if isinstance(r,(float,int)) else r[j]) for j,a in enumerate(pts)],n,steps)
def coin(b,c,o,r,d,axis=-Y,n=24,k=1):
 o=V(o);ax=V(axis).normalized()
 sweep(b,c,[(*(o+ax*d*h),r*w,r*k*w) for h,w in [(-.5,.85),(-.3,1),(.29,1),(.48,.91),(.5,.86)]],n,ref=X if abs(ax.x)<.95 else Y)
def ring(b,c,o,r,w,ax=-Y,seg=40,n=8,k=1,a=0,end=2*pi):
 ax=V(ax).normalized();h=ax.cross(X if abs(ax.x)<.95 else Y).normalized();e=h.cross(ax)
 for i in range(seg+1):
  t=a+(end-a)*i/seg;out=e*cos(t)+h*sin(t);p=V(o)+r*(e*cos(t)+k*h*sin(t))
  row=[v(p+w*(ax*cos(2*pi*j/n)+out*sin(2*pi*j/n)),b) for j in range(n)]
  if not i:first=row
  else:
   if i==seg and end-a>=2*pi-.0001:
    # caps meet at seam, smooth via same vertices
    pass
   sew(old,row,c)
  old=row
 face(row,c,False);face(first[::-1],c,False)
def gem(b,c,o,w,h,d,ax=-Y):
 a=V(ax).normalized();o=V(o)
 sweep(b,c,[(*(o+a*d*t),w*s,h*s) for t,s in [(-.3,.84),(0,1),(.38,.84),(1,.06)]],4,ref=X if abs(a.x)<.98 else Y)
 sm[-14:]=[False]*14
def sheet(b,c,fn,thick=.008,nu=8,nv=10,rim=None,back=None,off=Y):
 sides=[]
 for side in (0,1):
  rows=[]
  for i in range(nv+1):
   t=i/nv;row=[]
   for j in range(nu+1):
    u=j/nu;p=V(fn(u,t));a=off(u,t) if callable(off) else off
    row.append(v(p+V(a)*thick*side,b(u,t) if callable(b) else b))
   if i:
    col=back if side and back!=None else c
    sew(rows[-1],row,lambda j:col((j+.5)/nu,(i-.5)/nv) if callable(col) else col,False)
   rows.append(row)
  sides.append(rows[0][:-1]+[a[-1] for a in rows[:-1]]+rows[-1][:0:-1]+[a[0] for a in rows[:0:-1]])
 sew(*sides,rim if rim!=None else c(.5,.5) if callable(c) else c,True,False)
def edge(b,c,fn,r=.008,n=12):
 cord(b,c,[fn(i/n) for i in range(n+1)],r,6,1)
def leaf(b,c,a,m,z,w,d,ref=X,vein=None,steps=10,slope=.0):
 a,m,z=V(a),V(m),V(z)
 def fn(t):
  return a*(1-t)**2+m*2*t*(1-t)+z*t*t
 ps=[]
 for j in range(steps+1):
  t=j/steps;k=(.07+.93*(1-t)**.75)*(.4+.96*sin(t*pi)**.78)*(1+slope*t)
  ps.append((*fn(t),k*w,k*d))
 sweep(b,c,ps,8,ref=ref,power=1.45)
 if vein!=None:
  ax=(z-a).normalized().cross(ref).normalized()
  edge(b,vein,lambda t:fn(t)+ax*d*(.08+.94*(1-t)**.7)*(.4+.96*sin(t*pi)**.78),d*.21,steps)
def finish():
 assert all(x in bones for x in ws),set(ws)-set(bones)
 mesh=bpy.data.meshes.new(tag+'_Silk');mesh.from_pydata(vs,[],fs);mesh.update()
 assert not mesh.validate(),tag
 for i in sorted(set(ms)):mesh.materials.append(mats[i])
 mp={i:j for j,i in enumerate(sorted(set(ms)))}
 mesh.polygons.foreach_set("material_index",[mp[i] for i in ms]);mesh.polygons.foreach_set('use_smooth',sm)
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free();mesh.update()
 obj=bpy.data.objects.new(tag+'_Skin',mesh);sc.collection.objects.link(obj)
 for name,ds in ws.items():
  g=obj.vertex_groups.new(name=name)
  for w,ids in ds.items():g.add(ids,w,'REPLACE')
 arm=bpy.data.armatures.new(tag);rig=bpy.data.objects.new(tag,arm);sc.collection.objects.link(rig)
 ctx.view_layer.objects.active=rig;rig.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for name,(p,parent) in bones.items():
  bone=arm.edit_bones.new(name);bone.head=p*S;bone.tail=p*S+Y*.082*S
  if parent:bone.parent=arm.edit_bones[parent]
 bpy.ops.object.mode_set(mode='OBJECT');arm.display_type='OCTAHEDRAL'
 mod=obj.modifiers.new('Tailoring','ARMATURE');mod.object=rig;obj.parent=rig
 mesh.calc_loop_triangles()
 print(tag,len(vs),'verts',len(mesh.loop_triangles),'tris',len(bones),'joints',tuple(round(v,3) for v in obj.dimensions))
 return rig,obj


def dial(b,o,r,solid=True,c=G,scale=1):
 o=V(o)
 if solid:
  coin(b,K,o,r,.14*r,n=64)
  coin(b,G,o-Y*.065*r,r*.955,r*.045,n=64)
  coin(b,I,o-Y*.092*r,r*.87,r*.03,n=64)
  coin(b,N,o-Y*.115*r,r*.70,r*.01,n=64)
  ring(b,T,o+Y*.06*r,r*.89,.02*r,Y,64)
  ring(b,G,o+Y*.07*r,r*.65,.01*r,Y,64)
 for l in ([-1,1] if solid else [1]):
  p=o-Y*l*.13*r
  ring(b,c,p,r,.024*r,seg=72);ring(b,c,p,r*.725,.012*r,seg=56)
  for j in range(48):
   t=j*pi/24;dr=V((sin(t),0,cos(t)))
   big=j%4==0
   if not big and not solid:continue
   a=(.69 if big else .87)*r;z=(1.095 if big and j%12==0 else .95)*r
   sweep(b,(D if big else N) if solid and l>0 else (L if big else c),[(*(p+dr*d),r*w,.022*r) for d,w in [(a,.009),(a+.055*r,.036 if big else .012),(z,.011)]],6,ref=Y)
  if solid:
   coin(b,G,p,.14*r,.075*r);coin(b,F,p-Y*.05*r,.087*r,.04*r)
   for t,j in ((.5,.67),(2.5,.53)):
    dr=V((sin(t),0,cos(t)))
    leaf(b,c,p-dr*.16*r,p+dr*.3*r,p+dr*j*r,r*.062,.023*r,ref=dr.cross(Y))
def hand(side,b,o,w,white):
 p=V(o);s=side
 def H(x,y,z):return tuple(p+V((x*s,y,z))*w)
 c=I if white else K
 lathe(b,c,[(*H(0,0,.014),.042*w,.04*w),(*H(0,-.01,-.035),.043*w,.056*w),(*H(.006,-.013,-.082),.037*w,.057*w),(*H(.005,-.011,-.097),.026*w,.045*w)],12,.84,2)
 for j in range(4):
  y=j*.026-.053;l=[.084,.099,.09,.067][j];bend=[.35,1,1.15,1.32][j]
  def finger(x,t,dy):return H(.013-x*bend,y+dy,-.077-l*t)
  sweep(b,c,[(*finger(x,t,dy),w*r,w*r*.78) for x,t,r,dy in [(0,0,.015,0),(0,.43,.016,-.003),(.012,.63,.015,-.005),(.031,.82,.013,-.006),(.047,.91,.012,-.005),(.053,.89,.006,-.004)]],8,2)
  cord(b,G if j==0 else (B if not white else T),[finger(0,.34,-.003),finger(0,.40,-.003)],.0153*w,8,1)
  gem(b,G,H(.04,y,-.073),.008*w,.015*w,.005*w,X*s)
 sweep(b,c,[(*H(x,y,z),w*r) for x,y,z,r in [(-.015,-.02,-.016,.017),(-.035,-.054,-.047,.023),(-.045,-.065,-.071,.018),(-.061,-.045,-.099,.014),(-.063,-.034,-.104,.006)]],9,2)
 gem(b,G,H(.046,-.018,-.042),.018*w,.028*w,.007*w,X*s)
def human(i):
 guard=i==2;chief=i==7;clock=i==4;doll=i==0
 begin(i,{0:.91,2:1.19,4:1.105,7:1.25}[i])
 w=1.51 if guard else .93 if doll else 1
 leg=1.36 if guard else .92 if doll else 1
 hip=bone('Hips',(0,0,.94));b=bone('Chest',(0,0,1.1),hip)
 hd=bone('Head',(0,-.028,1.565),b)
 shell=[R,N,I,N][[0,2,4,7].index(i)]
 accent=[I,R,N,R][[0,2,4,7].index(i)]
 def body(t,p):return (hip,b,(p.z-.97)/.24)
 lathe(hip,K,[(0,0,.84,.13*w,.102),(0,0,.935,.18*w,.127),(0,.01,1.04,.136*w,.11)],24,.9,2)
 lathe(body,shell,[(0,.01,.94,.172*w,.13*w),(0,.01,1.065,.137*w,.109*w),(0,0,1.16,.145*w,.116*w),(0,-.008,1.335,.203*w,.14*w),(0,0,1.437,.227*w,.131*w),(0,.003,1.489,.191*w,.11*w),(0,0,1.53,.09,.078)],32,.87,3)
 lathe(b,K,[(0,0,1.46,.085,.082),(0,0,1.58,.075,.069),(0,-.03,1.63,.085,.081)])
 for z,r,d,c,tr in [(1.01,.178,.143,K,.079),(1.044,.174,.14,G,.011),(.976,.188,.149,T,.01),(1.515,.119,.101,D,.102),(1.56,.12,.104,G,.009)]:
  if z<1.1:r*=w;d*=w
  lathe(hip if z<1.1 else b,c,[(0,0,z+tr*t,r*u,d*u) for t,u in [(-.5,.95),(-.37,1),(.41,1),(.5,.94)]],32,.8)
 coin(hip,G,(0,-.145*w,1.012),.061,.028)
 coin(hip,N,(0,-.162*w,1.012),.046,.013)
 gem(hip,F,(0,-.17*w,1.012),.021,.038,.01)
 # breastpiece behind flaps
 coin(b,K,(0,-.146*w,1.336),.114,.026)
 ring(b,G,(0,-.16*w,1.336),.105,.01)
 if chief:
  # dawn sun, truncated at the train horizon
  coin(b,D,(0,-.163,1.336),.091,.009)
  def sun(u,t):
   return (.057*(2*u-1),-.183,1.316+.061*(1-t)*sqrt(max(.002,1-(u*2-1)**2)))
  sheet(b,L,sun,.007,24,3,G)
  for j in range(7):
   angle=j*pi/6
   d=V((cos(angle),0,sin(angle)))
   o=V((0,-.18,1.321))
   cord(b,G,[o+d*.065,o+d*(.092 if j%2==0 else .084)],[.007,.002],7,1)
  for j in range(3):
   edge(b,L if j==0 else G,lambda u:((u-.5)*(.158-j*.035),-.18,1.306-.017*j),.004,3)
 else:gem(b,R,(0,-.164*w,1.336),.075,.105,.022)
 for s in [-1,1]:
  suf='L' if s<0 else 'R'
  x=.108*leg*s;k=.164*leg*s;f=.185*leg*s
  th=bone('Thigh'+suf,(x,0,.922),hip);sh=bone('Shin'+suf,(k,-.046,.511),th);ft=bone('Foot'+suf,(f,.014,.112),sh)
  lathe(th,N if not guard else B,[(k,-.04,.49,.063*leg,.062*leg),(k,-.03,.573,.075*leg,.084*leg),(.91*k,0,.655,.086*leg,.095*leg),(x,0,.828,.101*leg,.113*leg),(x,0,.91,.091*leg,.099*leg),(x,0,.962,.069*leg,.064*leg)],18,.93,2)
  lathe(sh,K,[(f,.012,.086,.045*leg,.062*leg),(f,.015,.193,.053*leg,.06*leg),(.96*f,.023,.364,.073*leg,.088*leg),(k,-.02,.45,.067*leg,.076*leg),(k,-.037,.533,.068*leg,.07*leg)],20,.82,3)
  for h,r,c,d in [(.438,.079,G,.016),(.417,.08,accent,.031),(.178,.063,T,.022),(.206,.061,G,.009)]:
   xx=k if h>.4 else f
   lathe(sh,c,[(xx,-.016 if h>.4 else .016,h+j*d,r*leg*u,r*1.15*leg*u) for j,u in [(-.5,.96),(-.3,1),(.36,1),(.5,.94)]],16,.84)
  gem(sh,(I if guard else accent),(k,-.046-.072*leg,.488),.081*leg,.097,.043)
  gem(sh,G,(k,-.083-.072*leg,.489),.021,.039,.01)
  cord(sh,B,[(k,-.025-.074*leg,.416),(f,-.066*leg,.34),(f,-.047*leg,.2)],.009)
  for c,rr in [(K,[(0,-.065,.081,.163),(.027,-.065,.084,.165),(.044,-.063,.081,.158)]),(B if guard else D if doll else N,[(.039,-.063,.081,.159),(.068,-.069,.082,.16),(.096,-.045,.077,.129),(.12,.002,.065,.083),(.165,.012,.054,.065)])]:
   lathe(ft,c,[(f+s*(-y)*.19,y*leg,z,r*leg,q*leg) for z,y,r,q in rr],20,.72,2)
  lathe(ft,G,[(f+s*.013,-.063*leg,z,.083*leg,.164*leg) for z in (.031,.041)],20,.71)
  # split flared coat, ribbed facing, lining & piped hem
  hem=bone('Hem'+suf,(.12*s,0,1.01),hip)
  length=.33 if doll else .38 if guard else .81 if chief else .68
  def tail(u,t):
   a=.08+.88*t+u*(pi-.08-.91*t)
   rr=(.184*w+(.178+.07*w)*t**1.12)*(1+.057*t*sin(7*pi*u+1.3*t))
   return (s*rr*sin(a),.028+t*t*.14-rr*(.91+.054*cos(u*8*pi))*cos(a),1.002-t*length*(.72+.28*sin(pi*u*.6)-.062*cos(u*pi*5)**6))
  sheet(hem,lambda u,t:G if .888<t<.945 else accent if .94<t or u<.075 else shell,tail,.012,18,18,G,D,lambda u,t:V((-s*sin(u*pi),cos(u*pi),0)))
  for j in (0,.33,.72,1):edge(hem,G if j==0 else T,lambda t:tail(j,t),.005)
  edge(hem,G,lambda u:tail(u,1),.008,18)
  for j in (.16,.53,.87):
   gem(hem,G,V(tail(j,.83))+V((s*sin(pi*j),-cos(pi*j),0))*.005,.016,.041,.008,(s*sin(pi*j),-cos(pi*j),0))
  if chief or clock:
   cb=bone('Mantle'+suf,(s*.123,.08,1.47),b)
   def cape(u,t):
    a=.14+u*1.81;rr=(.24+.35*t+.039*sin(7*pi*u+2*t)*t)
    return (s*sin(a)*rr,.026+rr*cos(a)+t**2*.39,1.51-.076*u-t*(1.18 if chief else .62)*(.98-.38*u**3+.07*sin(4*pi*u)))
   sheet(cb,lambda u,t:G if .90<t<.94 or .83<u<.88 else D if u>.87 else (N if chief else R),cape,.014,23,25,G,R if chief else D,lambda u,t:(-s*sin(u*2),-cos(u*2),0))
   for j in (0,.16,.85,1):edge(cb,G,lambda t:cape(j,t),.007)
   edge(cb,G,lambda u:cape(u,1),.009,32)
   for j in range(4):
    edge(cb,T,lambda t:cape((j+.48+t*.3)/5,.84-t*.24),.005)
  flap=bone('Lapel'+suf,(.188*w*s,-.1*w,1.404),b)
  def lap(u,t):
   return (s*(u*(.166+.049*sin(t*pi))*w+.001),-(.168+.035*sin(pi*t)-.077*u*u-.034*t**3)*w,1.486-.369*t+.035*u-.09*u*t)
  sheet(flap,shell,lap,.016,12,10,T,D)
  def facing(u,t):
   return (s*(.002+.084*u+.096*(1-t)**1.9)*w,-(.208+.018*sin(t*pi)-.018*t)*w,1.536-.389*t-.025*u-.062*sin(u*pi)*max(1-t*3,0))
  sheet(flap,accent if not guard else N,facing,.014,8,12,G)
  edge(flap,G,lambda t:facing(0,t),.008)
  for j in range(4):
   coin(flap,G,V(lap(.66,.37+.166*j))-Y*.02,.014,.012,n=12)
  # segmented arm, sleeve, epaulette, hand
  a=.245*w*s;e=.339*w*s;g=.414*w*s
  up=bone('Arm'+suf,(a,0,1.413),b);lo=bone('Elbow'+suf,(e,-.01,1.105),up);ha=bone('Hand'+suf,(g,-.152,.891),lo)
  l=1.58 if guard else .94 if doll else 1.04
  lathe(up,shell if not clock else N,[(e,-.01,1.074,.056*l,.062*l),(e,-.01,1.134,.08*l,.084*l),(.5*(e+a),0,1.29,.087*l,.091*l),(a,0,1.413,.099*l,.111*l),(a,0,1.473,.079*l,.061*l)],20,.9,3)
  coin(lo,K,(e,-.012,1.11),.083*l,.147*l,X*s)
  coin(lo,G,(e+.075*l*s,-.012,1.11),.052*l,.014,X*s)
  coin(lo,D,(e+.084*l*s,-.012,1.11),.036*l,.015,X*s)
  sweep(lo,B if guard else shell,[(g,-.149,.872,.053*l,.06*l),(g,-.127,.923,.079*l,.081*l),(.5*(g+e),-.083,1.012,.095*l,.089*l),(e,-.024,1.081,.076*l,.078*l),(e,-.01,1.111,.067*l,.067*l)],18,3,power=.8)
  for t,col,h,r in [(.0,K,.048,.073),(.11,G,.017,.085),(.23,accent,.028,.093),(.32,G,.009,.094)]:
   p=V((g,-.154,.884)).lerp(V((e,-.013,1.111)),t)
   sweep(lo,col,[(*(p+V((-.2*s,.55,.8))*h*k),r*l*j) for k,j in [(-.5,.94),(-.36,1),(.34,1),(.5,.92)]],16)
  hand(s,ha,(g,-.152,.891),l,clock or chief)
  for j in range(3 if guard else 2):
   z=1.348+j*.076;x1=a+.02*s*l
   lathe(up,([R,N,R] if guard else [N,accent])[j],[(x1,0,z+t*l,r*l,q*l) for t,r,q in [(-.043,.134,.146),(.005,.135,.151),(.055,.111,.137),(.079,.071,.097),(.094,.024,.048)]],20,.78,2,lambda p,angle,t:p+Z*(.026*s*cos(angle)))
   lathe(up,G,[(x1,0,z+t*l,.137*l,.153*l) for t in [-.042,-.028]],20,.78,mod=lambda p,angle,t:p+Z*(.026*s*cos(angle)))
  coin(up,T,(a,-.145*l,1.415),.051*l,.032)
  gem(up,L if chief else G,(a,-.165*l,1.415),.028*l,.046*l,.011)
  if doll:
   for j in range(2):
    end=(g+s*(.15-j*.102),-.46+j*.16,.43+j*.068)
    leaf(lo,I if not j else R,(g,-.089,1.05),(g+s*.18,-.382+j*.05,.75),end,.072,.024,ref=X,vein=G)
   coin(lo,G,(g+.054*s,-.173,.91),.062,.055,X*s)
   ring(lo,G,(g+.094*s,-.174,.91),.037,.008,X*s,20)
  if guard:
   lathe(lo,R,[(g+s*.026,-.143,.9,.162,.158),(g+s*.027,-.124,.98,.183,.17),(e+s*.067,-.067,1.116,.151,.142)],16,.53)
   for q in range(3):gem(lo,G,(g+s*(q-1)*.08,-.302,.96),.029,.048,.01)
  if clock or chief:
   cord(up,G,[(a+.023*s,-.13,1.45),(a+.115*s,-.097,1.321),(a+.13*s,.034,1.347),(a+.04*s,.12,1.437)],.009)
   for u in range(5):
    xx=a+s*(.081+.012*u);yy=-.105+.04*u
    cord(up,G,[(xx,yy,1.39),(xx+s*.041,yy,1.31),(xx+s*.046,yy,1.25+.014*u)],[.009,.014,.004])





 # carved mask over a recessed articulated hood
 lathe(hd,K,[(0,-.044,1.564,.053,.061),(0,-.051,1.609,.088,.083),(0,-.041,1.711,.124,.123),(0,-.019,1.791,.128,.123),(0,-.011,1.843,.083,.092),(0,-.011,1.86,.019,.024)],26,.91,3)
 mask=G if clock else B if guard else I
 for s in (-1,1):
  def maskpiece(u,t):
   return (s*(.001+u*(.123-.069*t*t)), -.188+.018*t+.093*u**1.6-.021*(1-u)*sin(pi*t),1.706+.031*u+.024*u*u-t*(.112+.027*u)+.007*cos(6*u)*t)
  sheet(hd,mask,maskpiece,.019,12,9,T)
  edge(hd,G,lambda u:maskpiece(u,0),.004)
  edge(hd,T,lambda t:maskpiece(.49,t),.0025)
  # split glowing eye slit
  leaf(hd,F if not guard else L,(.009*s,-.185,1.724),(.052*s,-.184,1.736),(.113*s,-.111,1.784),.0165,.011,ref=Z)
  leaf(hd,mask,(.002*s,-.194,1.733),(.058*s,-.192,1.78),(.127*s,-.091,1.823),.028,.017,ref=Z)
  coin(hd,T,(.119*s,-.027,1.699),.057,.034,X*s)
  coin(hd,G,(.14*s,-.027,1.699),.043,.019,X*s)
  gem(hd,R,(.153*s,-.027,1.699),.024,.037,.008,X*s)
  if clock or chief:
   for j in range(3):
    leaf(hd,G if j!=1 else I,(.118*s,.004,1.673+j*.023),(.168*s,.039,1.748+j*.045),(.174*s,.142+j*.02,1.82+j*.045),.025,.011,ref=Z)
  if guard:
   leaf(hd,R,(.127*s,0,1.7),(.17*s,.02,1.76),(.19*s,.059,1.87),.051,.026,ref=Y)
 gem(hd,G,(0,-.207,1.713),.018,.055,.012)
 if doll or chief:
  tilt=rad(-17 if doll else 0)
  def hat(p,a,t):
   o=V((0,-.021,1.81))
   return o+M.Rotation(tilt,3,'Y')@(p-o)
  for c,z,r,q,y,h in [(K,1.787,.148,.143,-.024,.068),(G,1.784,.151,.144,-.024,.011),(R if doll else N,1.843,.184,.184,-.015,.089),(G,1.891,.177,.171,-.009,.01)]:
   lathe(hd,c,[(0,y,z+t*h,r*k,q*k) for t,k in [(-.5,.83),(-.32,.93),(.18,1.02),(.4,1),(.5,.95)]],28,.87,2,hat)
  def visor(u,t):
   a=(u-.5)*2.94
   return hat(V((.154*sin(a)*(1+.03*t),-.036-(.135+.102*t)*cos(a),1.796-.026*t-.034*(2*u-1)**2)),0,t)
  sheet(hd,K,visor,.011,22,4,G,B,Z)
  edge(hd,G,lambda u:visor(u,1),.006,20)
  med=hat(V((0,-.19,1.835)),0,0)
  coin(hd,G,med,.054,.018);coin(hd,D,med-Y*.013,.041,.014)
  gem(hd,L,med-Y*.021,.021,.035,.012)
  if chief:
   # crimson cheek inlay and trailing fine gilt chain
   for s,su in sides:
    leaf(hd,D,(s*.014,-.207,1.691),(s*.038,-.209,1.656),(s*.08,-.151,1.659),.009,.006,ref=Z)
    cord(hd,G,[(s*.152,-.027,1.682),(s*.159,-.06,1.602),(s*.136,-.086,1.569),(s*.101,-.134,1.619)],.0033,6,3)
  if doll:
   # perforated ticket through band
   def ticket(u,t):return (-.11-.134*t+.082*u,-.145+.025*t-.021*u,1.821+.267*t+.039*u)
   sheet(hd,I,ticket,.006,6,10,T)
   for t in (.23,.83,.89):edge(hd,D,lambda u:V(ticket(u,t))-Y*.003,.005)
   for j in range(4):coin(hd,K,V(ticket(j*.22+.16,.72))-Y*.004,.005,.003,n=8)
   gem(hd,R,V(ticket(.5,.52))-Y*.007,.017,.03,.004)
 elif clock:
  for j in range(-2,3):
   leaf(hd,G if not j%2 else I,(j*.041,-.123,1.768),(j*.065,-.108,1.86),(j*.087,-.063,2.023-.046*abs(j)),.038,.019)
  gem(hd,L,(0,-.152,1.821),.028,.079,.016)
 else:
  lathe(hd,R,[(0,-.018,1.779,.156,.173),(0,-.018,1.815,.155,.162),(0,-.018,1.876,.105,.106),(0,-.018,1.89,.046,.05)],24,.68,2)
  lathe(hd,G,[(0,-.018,z,.159,.175) for z in [1.779,1.796]],24,.66)
  coin(hd,G,(0,-.188,1.824),.044,.02);coin(hd,F,(0,-.202,1.824),.033,.018)
 if clock or chief:
  facebone=bone('Dial',(0,.347,1.462 if clock else 1.803),b)
  dial(facebone,bones[facebone][0],.699 if clock else .454,clock,G if clock else L)
  if chief:
   ring(facebone,G,(0,.34,1.803),.51,.009,seg=64)
   # baton and fluted ferrule, oriented along palm
   sweep('HandR',G,[(.40,y,z,r) for y,z,r in [(.018,.731,.023),(-.152,.771,.016),(-.281,.805,.025),(-.39,.83,.014),(-.88,.969,.007)]],10)
   gem('HandR',L,(.40,-.891,.972),.022,.06,.011)
  else:
   # watch pendulum
   pb=bone('Bob',(0,-.197,.994),hip)
   for s in [-1,1]:cord(pb,G,[(s*.039,-.17,1.026),(s*.021,-.18,.783),(s*.016,-.214,.561)],.009)
   coin(pb,G,(0,-.209,.523),.089,.034)
   coin(pb,D,(0,-.23,.523),.067,.022)
   gem(pb,L,(0,-.248,.518),.028,.056,.011)
   leaf('HandR',I,(.413,-.13,.782),(.671,-.229,.802),(1.077,-.51,1.142),.094,.041,ref=Z,vein=G)
   leaf('HandR',G,(.412,-.144,.779),(.711,-.237,.75),(.954,-.47,.924),.058,.03,ref=Z)
 if guard:
  # twin rounded sliding gate with enamel borders, warning slats, inset crossing bars
  for s in [-1,1]:
   for c,y,ww,h in [(K,-.194,.177,.325),(G,-.242,.163,.312),(R,-.276,.155,.299),(D,-.289,.134,.268)]:
    lathe(b,c,[(s*.178,y,1.147+h*t,ww*f,.067*f) for t,f in [(-1,.77),(-.93,.939),(-.81,1),(.8,1),(.935,.936),(1,.69)]],16,.34)
   for j in range(4):
    x=s*(.06+.063*j)
    sweep(b,N,[(x,-.351,.936,.016,.014),(x,-.354,1.315,.016,.014)],8,power=.54)
   for j in [-1,1]:
    cord(b,G,[(s*.059,-.374,1.132+j*.054),(s*.267,-.374,1.132+j*.227)],.026,8,1)
   for x in [.069,.275]:
    for z in [.909,1.368]:coin(b,I,(s*x,-.359,z),.019,.029,n=10)
  coin(b,K,(0,-.38,1.141),.126,.054);ring(b,G,(0,-.414,1.141),.105,.014)
  coin(b,D,(0,-.418,1.141),.089,.018)
  for k in range(-1,2):
   x=.042*k
   cord(b,G,[(x,-.43,1.074+.017*abs(k)),(x,-.43,1.208-.017*abs(k))],.011,8,1)
  cord(b,I,[(-.078,-.443,1.142),(.078,-.443,1.142)],.014,8,1)
  for k in [-2,-1,0,1,2]:
   x=k*.019
   cord(hd,K,[(x,-.211+.009*abs(k),1.611),(x,-.215+.008*abs(k),1.667)],.006,7,1)
 return finish()
def scene_setup(pitch=.12,yaw=.28):
 sc.render.engine='CYCLES';sc.cycles.samples=3;sc.cycles.use_denoising=True
 sc.world=bpy.data.worlds.new('Studio');sc.world.use_nodes=True
 bg=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.145,.18,.265,1)
 sc.render.film_transparent=False
 cam=bpy.data.objects.new('Look',bpy.data.cameras.new('Look'));sc.collection.objects.link(cam);sc.camera=cam
 cam.data.type='ORTHO'
 for j,(pos,energy,col) in enumerate([((-3,-4,5),535,(1,.86,.76)),((3,-3,3),314,(.55,.78,1)),((1.4,3.2,4.8),1000,(1,.67,.38))]):
  lt=bpy.data.lights.new('Light','AREA');lt.energy=energy;lt.color=col;lt.shape='DISK';lt.size=3.8
  obj=bpy.data.objects.new('Lamp',lt);sc.collection.objects.link(obj)
  obj.location=pos;obj.rotation_euler=(V((0,0,1))-V(pos)).to_track_quat('-Z','Y').to_euler()
 sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG'
def look(n,sz=700,angle=.38,tilt=.135,ratio=.85,mag=1.17):
 ctx.view_layer.update()
 dg=ctx.evaluated_depsgraph_get()
 points=[a.matrix_world@V(j) for ob in sc.objects if ob.type=='MESH' and not ob.hide_render for a in (ob.evaluated_get(dg),) for j in a.bound_box]
 cam=sc.camera;rot=Euler((pi/2-tilt,0,angle),'XYZ');cam.rotation_euler=rot
 inv=rot.to_matrix().inverted()
 local=[inv@p for p in points];lo=V(map(min,zip(*local)));hi=V(map(max,zip(*local)))
 cam.location=rot.to_matrix()@((lo+hi)/2+Z*15)
 cam.data.ortho_scale=max((hi-lo).x/ratio,(hi-lo).y)*mag*max(1,ratio)
 sc.render.resolution_x=int(sz*ratio);sc.render.resolution_y=sz
 sc.render.filepath=str(out/(n+'.png'));bpy.ops.render.render(write_still=True)



sides=((-1,'L'),(1,'R'))
def quad(i):
 deer=i==5;begin(i,1.93 if deer else .885)
 body=bone('Body',(0,.12,.91));neck=bone('Neck',(0,-.52,1.04),body)
 h=bone('Head',(0,-.935,1.764) if deer else (0,-.858,1.012),neck)
 tail=bone('Tail',(0,.691,1.056),body);t2=bone('Plume',(0,1.174,.97),tail)
 sweep(body,N,[(0,.892,.993,.058,.105),(0,.765,.949,.254,.26),(0,.51,.925,.296,.291),(0,.247,.945,.25,.237),(0,-.153,.911,.278,.338),(0,-.494,.95,.329,.405),(0,-.676,1.011,.302,.321),(0,-.834,1.039,.155,.227)],24,4)
 # dorsal ridge, plated ribs
 for j in range(6):
  y=-.58+j*.212;z=1.28-.117*sin(j*pi/5)
  leaf(body,R if j<3 else B,(0,y-.149,z-.061),(0,y-.037,z+.11),(0,y+.214,z+.046),.167,.079)
 for s,su in sides:
  for j in range(4):
   x=(.27 if j==0 else .235)*s;y=-.372+.214*j
   leaf(body,(R if j<2 else B) if not deer else (I if j<2 else R),(x,y-.193,1.18),(x*1.31,y-.079,.93),(x*.71,y+.251,.66+j*.028),.142,.062,ref=Y,vein=G)
  for front in [True,False]:
   # long pastern, angled hock and cloven toe
   x=s*(.227 if front else .21);y=-.525 if front else .553;k=y+(.082 if front else -.19);a=y+(.008 if front else .106);q=y-.063
   name=('Fore' if front else 'Rear')+su
   upper=bone(name,(x,y,.954),body);low=bone('Knee'+name,(x*1.24,k,.581),upper);toe=bone('Hoof'+name,(x*1.41,a,.225),low)
   l=.91 if deer else 1.11
   lathe(upper,B if front else N,[(x*1.23,k,.55,.065*l,.075*l),(x*1.24,k,.651,.091*l,.105*l),(x*1.17,y,.869,.131*l,.186*l),(x*1.08,y,1.044,.135*l,.175*l),(x,y-.025,1.16,.098*l,.111*l),(x,y-.03,1.212,.026*l,.028*l)],16,.92,3)
   lathe(low,K,[(x*1.41,a,.201,.051*l,.049*l),(x*1.38,a,.314,.059*l,.067*l),(x*1.29,.32*a+.68*k,.49,.074*l,.084*l),(x*1.24,k,.595,.081*l,.085*l)],16,.91,3)
   for bn,xx,yy,zz,r in [(upper,x*1.66,y,.979,.161 if front else .123),(low,x*1.55,k,.584,.071),(toe,x*1.59,a,.231,.05)]:
    coin(bn,G,(xx,yy,zz),r,.068,X*s)
    coin(bn,K,(xx+.034*s,yy,zz),r*.805,.038,X*s)
    gem(bn,F if front else I,(xx+.06*s,yy,zz),r*.417,r*.661,.019,X*s)
   lathe(toe,D,[(x*1.45,q,.061,.071*l,.092),(x*1.44,q,.125,.087*l,.107),(x*1.42,a,.205,.068*l,.072),(x*1.41,a,.257,.062*l,.061)],16,.82,2)
   lathe(toe,G,[(x*1.45,q,z,.092*l,.108) for z in [.088,.109]],16,.7)
   for n in ([-1,1] if deer else [-1,0,1]):
    xx=x*1.45+.047*n
    lathe(toe,I if deer else B,[(xx,q-.048,.001,.049,.131),(xx,q-.05,.044,.05,.131),(xx,q-.061,.073,.045,.108),(xx,q-.045,.101,.036,.078)],14,.65)
    if not deer:leaf(toe,G,(xx,q-.101,.073),(xx,q-.214,.086),(xx,q-.24,.006),.034,.034)
   if front:
    leaf(upper,G if deer else R,(x*1.11,y-.172,1.178),(x*1.97,y-.177,1.315),(x*1.9,y+.23,1.314),.139,.091)
    for j in range(3):
     leaf(upper,R if j in [0,2] else I,(x*1.7,y+.01,1.102-.074*j),(x*2,y+.103,1.184-.11*j),(x*2.04,y+.458,1.28-.13*j),.102,.046,ref=Z)
 if deer:
  sweep(neck,N,[(0,-.47,1.022,.284,.309),(0,-.651,1.22,.262,.339),(0,-.76,1.441,.189,.216),(0,-.781,1.67,.135,.183),(0,-.912,1.83,.144,.143)],22,3)
  for j in range(5):
   y=-.895+.009*j;z=1.54-.105*j
   lathe(neck,([G,R,I,R,D])[j],[(0,y+.18,z-.106,.197+.032*j,.225+.026*j),(0,y+.18,z-.021,.223+.035*j,.269+.027*j),(0,y+.18,z,.214+.035*j,.25+.027*j)],20,.82,mod=lambda p,a,t:p+Z*(.064*sin(a)))
   leaf(neck,R if j%2 else G,(0,-.709,z+.142),(0,-.493,z+.235),(0,-.239+.024*j,z+.276),.103,.091)
  for s,su in sides:
   ant=bone('Antler'+su,(s*.119,-.807,1.876),h)
   glow=bone('Beacon'+su,(s*.119,-.807,1.876),ant)
   for arr in [[(.119,-.807,1.871,.095),(.346,-.779,2.135,.081),(.642,-.72,2.201,.078),(.946,-.626,2.237,.069),(1.109,-.491,2.455,.047),(1.188,-.416,2.856,.008)],[(.409,-.764,2.14,.062),(.457,-.706,2.432,.05),(.382,-.69,2.72,.004)],[(.724,-.696,2.18,.059),(.818,-.763,2.497,.05),(.694,-.771,2.901,.008)],[(.836,-.689,2.48,.043),(.99,-.711,2.636,.028),(1.022,-.688,2.803,.004)],[(1.055,-.545,2.351,.045),(1.315,-.54,2.405,.035),(1.538,-.52,2.586,.007)]]:
    sweep(ant,T,[(x*s,y,z,r) for x,y,z,r in arr],10,4,ref=Y,power=.69)
    sweep(glow,L,[(x*s,y,z,r*1.097) for x,y,z,r in arr],10,4,ref=Y,power=.69)
   for x,y,z in [(.427,-.763,2.215),(.812,-.724,2.39),(1.13,-.534,2.466)]:
    coin(ant,K,(x*s,y,z),.112,.113);ring(ant,G,(x*s,y-.061,z),.097,.016)
    coin(ant,F,(x*s,y-.064,z),.072,.038)
    coin(glow,L,(x*s,y-.088,z),.086,.028)
   leaf(h,I,(s*.09,-.883,1.84),(s*.328,-.833,1.991),(s*.546,-.711,2.032),.109,.07,ref=Z)
   leaf(h,D,(s*.16,-.926,1.849),(s*.328,-.884,1.972),(s*.51,-.749,2.02),.059,.041,ref=Z)
  leaf(tail,I,(0,.677,1.118),(0,.894,1.223),(0,1.077,1.008),.151,.102)
  for j in [-1,1]:leaf(tail,R,(.087*j,.731,1.077),(.159*j,.931,1.018),(.148*j,1.056,.735),.076,.053)
 else:
  sweep(neck,N,[(0,-.512,.953,.249,.324),(0,-.772,1.042,.252,.283),(0,-.931,1.002,.191,.227)],20,3)
  for s,su in sides:
   leaf(h,N,(s*.149,-.845,1.093),(s*.213,-.736,1.346),(s*.285,-.612,1.579),.105,.07)
   leaf(h,R,(s*.149,-.902,1.112),(s*.214,-.802,1.346),(s*.266,-.666,1.52),.075,.037)
   for j in range(5):
    leaf(neck,[R,R,G,R,D][j],(s*.128,-.776,1.26-j*.117),(s*.339,-.735,1.426-j*.163),(s*(.273+.056*j),-.165,1.587-j*.224),.146,.071,ref=Z)
  sweep(tail,D,[(0,.679,1.059,.106),(0,.966,1.173,.115),(0,1.204,.956,.111)],16,4)
  for j in [-1,0,1]:
   leaf(t2,R if j==0 else I,(j*.046,1.123,1.023),(j*.124,1.518,.605),(j*.135,1.865-.155*abs(j),1.125),.147,.094)
 # long bridge and signal lantern between brows
 z=1.787 if deer else 1.022
 sweep(h,I if deer else B,[(0,-.745,z,.098,.134),(0,-.883,z+.021,.208,.194),(0,-1.044,z,.189,.184),(0,-1.188,z-.066,.129,.12),(0,-1.348,z-.143,.107,.088),(0,-1.399,z-.152,.077,.058)],20,3,power=.83)
 jaw=bone('Jaw',(0,-.97,z-.09),h)
 sweep(jaw,N,[(0,-.95,z-.06,.14,.109),(0,-1.185,z-.149,.105,.081),(0,-1.366,z-.216,.086,.049)],14,3)
 coin(h,K,(0,-1.385,z-.133),.082,.061,k=.624)
 for s,su in sides:
  leaf(h,K,(.067*s,-1.214,z+.017),(.186*s,-1.193,z+.062),(.211*s,-.91,z+.109),.071,.044,ref=Z)
  leaf(h,L,(.077*s,-1.241,z+.027),(.199*s,-1.249,z+.059),(.25*s,-.958,z+.107),.032,.03,ref=Z)
  leaf(h,G if deer else R,(.044*s,-1.194,z+.025),(.161*s,-1.217,z+.184),(.264*s,-.808,z+.226),.067,.065,ref=Z)
  if not deer:
   for j in range(3):leaf(h,I,(s*.128,-1.114-j*.076,z-.084-j*.02),(s*.161,-1.167-j*.076,z-.24),(s*.113,-1.187-j*.076,z-.337+.047*j),.046,.029,ref=Y)
 coin(h,K,(0,-1.096,z+.169),.134,.177)
 ring(h,G,(0,-1.193,z+.169),.123,.017)
 coin(h,F,(0,-1.19,z+.169),.094,.062)
 ring(h,L,(0,-1.218,z+.169),.062,.006)
 gem(h,G,(0,-1.288,z-.005),.055,.095,.02)
 return finish()



def avian(i):
 ray=i==6;begin(i,2.27 if ray else 1.04)
 z=.89 if ray else 1.562
 b=bone('Body',(0,0,z));hd=bone('Head',(0,-.491,z+.078),b)
 jaw=bone('Jaw',(0,-.603,z+.033),hd)
 t=bone('Tail',(0,.334,z),b)
 sweep(b,I if ray else N,[(0,.949,z-.046,.043,.042),(0,.583,z,.189,.122),(0,.26,z,.316,.178),(0,-.18,z,.455 if ray else .25,.253),(0,-.468,z+.045,.318 if ray else .209,.222),(0,-.664,z+.022,.13,.145)],22,3)
 sweep(hd,N,[(0,-.396,z+.091,.156,.145),(0,-.586,z+.127,.242 if ray else .178,.171),(0,-.726,z+.087,.203 if ray else .168,.139),(0,-.823,z+.051,.085,.097)],20,3)
 sweep(hd,G if not ray else R,[(0,-.644,z+.129,.136,.093),(0,-.832,z+.102,.12,.073),(0,-.978,z+.091,.079,.061),(0,-1.113,z+.036,.041,.036),(0,-1.162,z-.03,.006,.006)],14,3,power=.71)
 leaf(jaw,G if ray else D,(0,-.652,z-.004),(0,-.838,z-.052),(0,-1.124,z+.001),.116,.058)
 for j in range(3):
  coin(b,[G,K,F][j],(0,-.282,z-.247-.031*j),.191-.041*j,.053,-Z)
  leaf(b,[R,G,R][j],(0,-.546+.282*j,z+.176),(0,-.191+.282*j,z+.318),(0,.21+.282*j,z+.23-.064*j),.127,.064)
 for s,su in sides:
  # recessed eyes, visible below the brow
  leaf(hd,K,(s*.064,-.884,z+.071),(s*.196,-.831,z+.085),(s*.251,-.576,z+.155),.066,.047,ref=Z)
  leaf(hd,L,(s*.075,-.901,z+.072),(s*.224,-.853,z+.092),(s*.267,-.584,z+.158),.028,.031,ref=Z)
  for j in range(3):
   leaf(hd,[I,R,G][j],(s*(.042+.035*j),-.834+.051*j,z+.117-.043*j),(s*(.189+.058*j),-.725,z+.291-.068*j),(s*(.275+.064*j),-.16+.025*j,z+.474-.136*j),.06,.048,ref=Z)
  a=bone('Wing'+su,(.19*s,-.26,z+.036),b)
  a2=bone('Tip'+su,(.864*s,-.18,z+.178),a)
  if ray:
   tail=bone('Fan'+su,(s*.035,.61,z),t)
   sweep(tail,D,[(s*.038,.535,z,.089,.081),(s*.078,1.028,z-.019,.057,.042),(s*.078,1.474,z+.064,.046,.04),(s*.112,2.101,z+.233,.014,.015)],12,4)
   for j in range(3):
    leaf(tail,[R,G,N][j],(s*.076,1+j*.112,z-.021),(s*(.302-.058*j),1.594,z+.14-.077*j),(s*(.201+.199*j),2.072-.122*j,z+.299-.146*j),.157-.017*j,.046,vein=G)
   # ribbed cambered sails, one continuous surface with blended wrist
   def sail(u,v):
    return (s*(.098+1.945*u),-.585+.349*u+.981*u**3+v*(.059+1.423*(1-u**1.44))+.093*sin(4*pi*u)*v,.018+z+.332*sin(u*1.26*pi)+.283*u**7+.185*sin(v*pi)*(1-u*.68)-.172*v+.053*sin(6*pi*u)*v)
   def bonewing(u,v):return (a,a2,ease(max(0,min((u-.286)/.24,1))))
   def paint(u,v):
    if v<.051 or .882<v<.92 or .17<v<.21:return G
    if v<.17 or v>.92:return R
    if int(u*8)%4==1:return B
    return N
   sheet(bonewing,paint,sail,.029,48,22,G,lambda u,v:I if .21<v<.885 else R,-Z)
   for j in range(9):
    u=j/8
    for sg in [-1,1]:
     edge(bonewing(u,0),G if j%2==0 else D,lambda v:V(sail(u,v))+Z*(.006 if sg>0 else -.032),.013 if j%2==0 else .009,22)
    p=V(sail(u,.53))
    if j in [1,3,5,7]:
     for sg in [-1,1]:
      coin(bonewing(u,0),D,p+Z*sg*.024,.094,.034,Z*sg)
      ring(bonewing(u,0),G,p+Z*sg*.043,.088,.009,Z*sg,24)
      coin(bonewing(u,0),G,p+Z*sg*.048,.042,.019,Z*sg,16,k=1.48)
   for j in range(8):
    u=(j+.53)/8;y=V(sail(u,.795))
    leaf(bonewing(u,0),I if j%3==0 else R,y,y+V((.076*s,.269,-.027)),y+V((.29*s,.53-.031*j,-.049)),.135,.041,vein=G)
   leaf(a2,G,(s*.951,-.081,z+.365),(1.736*s,-.225,z+.38),(2.35*s,.778,z+.273),.096,.062,ref=Y)
   for j in range(2):
    path=[(s*.17,-.569,z-.017),(s*(.412+.073*j),-.815,z-.177),(s*(.609+.096*j),-1.011,z-.098),(s*(.722+.156*j),-1.204,z+.142)]
    cord(hd,G if j else R,path,[.054,.044,.031,.007],12,4)
  else:
   # hooked feet and split train of tail feathers
   ft=bone('Talon'+su,(s*.109,.068,z-.101),b)
   sweep(ft,T,[(s*.109,.068,z-.108,.066),(s*.162,.126,z-.316,.048),(s*.157,-.021,z-.441,.031)],12,3)
   for j in [-1,0,1]:
    x=(.15+.061*j)*s
    cord(ft,G,[(s*.158,-.021,z-.436),(x,-.123,z-.445),(x,-.154,z-.521),(x,-.092,z-.557)],[.024,.026,.018,.003],8,3)
   for j in range(5):
    x=s*(.067+j*.036)
    leaf(t,[R,N,I,B,K][j],(x*.5,.274,z+.016),(x*1.44,.946,z-.165),(x*1.9,1.822-.146*j,z-.566+.067*j),.134,.05,vein=G)
   sweep(a,N,[(s*.138,-.263,z,.162,.112),(s*.442,-.236,z+.165,.202,.142),(s*.896,-.181,z+.194,.211,.105)],14,3,ref=Y)
   for j in range(12):
    x=.187+.084*j;y=-.309+.018*j;long=j>=6
    start=(s*x,y,z+.125+.068*sin(pi*j/11))
    mid=(s*(.453+.119*j),y+.443,z+.035+.031*j)
    end=(s*(.464+.129*j),1.148-.066*j,z-.291+.033*j)
    leaf(a2 if long else a,[N,B,N,I,K,N,B,N,R,N,K,I][j],start,mid,end,.148,.056,vein=G if j%3==0 else None)
    leaf(a2 if long else a,R if j>7 else B,(s*x,y-.034,z+.137),(s*(.371+.108*j),y+.193,z+.327),(s*(.531+.106*j),.49-.023*j,z+.093),.114,.058,vein=G)
   for j in range(6):
    x=s*(.211+.109*j)
    leaf(a,I if j%3==0 else R,(x,-.327,z+.078),(x+s*.102,-.452,z+.212),(x+s*.356,-.144,z+.278),.11,.065,ref=Y)
   ring(a,G,(s*.6,-.393,z+.148),.104,.015)
   coin(a,K,(s*.6,-.398,z+.148),.09,.029)
   gem(a,F,(s*.6,-.418,z+.148),.038,.078,.012)
 return finish()
def model(i):return (avian if i in [1,6] else quad if i in [3,5] else human)(i)


# Performance: 30fps, all cues in place. Actor motion from game root.
moves=[['Scissors'],['Sonic'],['Shoulder','Slam'],['Pounce'],['Sweep','Ring'],['Stomp','Charge','ReturnCharge'],['Wing','Dive','WindLanes','ShiftedLanes'],['Baton','Turn','Leap','Seal']]
def kin(b,c,d,shift,turn=0,step=0,lift=0,foot=0,rev=False):
 a,m,q=(bones[n][0] for n in [b,c,d])
 tar=q+V((0,step,lift))
 piv=bones['Body' if beast else 'Hips'][0]
 u=M.Rotation(rad(turn),3,'X')@(a-piv)+piv+V(shift)
 def angle(v):return atan2(v.y,-v.z)
 f=m-a;g=q-m;h=tar-u
 aa=V((f.y,f.z)).length;bb=V((g.y,g.z)).length
 k=math.acos(min(1,max(-1,(h.y*h.y+h.z*h.z-aa*aa-bb*bb)/(2*aa*bb))))*(-1 if rev else 1)
 s=angle(h)-atan2(bb*sin(k),aa+bb*cos(k))
 r=math.degrees(s-angle(f))-turn
 l=math.degrees(k-angle(g)+angle(f))
 return {b:(r,0,0),c:(l,0,0),d:(foot-r-l-turn,0,0)}
def H(ch=(0,0,0),head=(0,0,0),r=(0,-6,0),l=(0,6,0),er=(-3,0,0),el=(-3,0,0),drop=.015,reach=0,side=0,skirt=4,twist=0,step=0,lift=0,air=0,stage=0,cloth=0,dial=0):
 shift=(side,reach,-drop)
 p={'Hips':(0,0,0,*shift),'Chest':ch,'Head':head,'ArmR':r,'ArmL':l,'ElbowR':er,'ElbowL':el,'Dial':(0,dial,0),'Bob':(skirt-4,twist*.8,0)}
 for s,su in sides:
  p.update(kin('Thigh'+su,'Shin'+su,'Foot'+su,shift,0,step*s,max(0,lift*s)))
  p['Hem'+su]=(skirt+2*s,(-4-.35*abs(skirt))*s,twist)
  p['Mantle'+su]=(skirt*.53+cloth+max(0,-ch[0]*1.24),(-53*stage-abs(skirt)*.33-3)*s,twist*.53)
  p['Lapel'+su]=(0,0,s*stage*47)
  p['Hand'+su]=(-2,-twist*.32,4*s)
 p['Hips']=(0,0,0,side,reach,air-drop)
 return p
def Q(body=0,neck=0,head=0,lean=0,yaw=0,tail=0,drop=.017,reach=0,air=0,step=0,lift=0,rear=0,paw=0,stage=0,bite=0,look=0,roll=0):
 shift=(0,reach,-drop)
 p={'Body':(body,lean,yaw,0,reach,air-drop),'Neck':(neck,roll,-yaw*.45),'Head':(head,0,look),'Jaw':(bite,0,0),'Tail':(tail,0,-yaw*1.6),'Plume':(tail*.72,0,look)}
 for s,su in sides:
  p['Beacon'+su]=(0,0,0,0,0,0,.009+.991*stage)
  p['Antler'+su]=(0,s*stage*6,0)
  for k in ('Fore','Rear'):
   x=k+su;u=s if k=='Fore' else -s
   st=step*u;up=max(0,lift*u)
   if k=='Fore':up+=paw*(1 if s>0 else .67);st-=paw*.52
   else:up+=rear;st+=rear*.39
   p.update(kin(x,'Knee'+x,'Hoof'+x,shift,body,st,up,up*65,k=='Fore'))
 return p
def A(body=0,bank=0,yaw=0,wing=0,tip=0,extend=0,head=0,glance=0,jaw=0,tail=0,bob=0,reach=0,stage=0,asym=0):
 p={'Body':(body,bank,yaw,0,reach,bob),'Head':(head,-bank*.42,glance),'Tail':(tail,0,-yaw*.56),'Jaw':(jaw,0,0)}
 for s,su in sides:
  p['Wing'+su]=(tip*.22,-wing*s+asym,extend*s)
  p['Tip'+su]=(0,-tip*s+asym*.38,extend*s*.72)
  p['Fan'+su]=(stage*5,-s*stage*29,-s*(3+stage*38))
  p['Talon'+su]=(body*.7+tip*.4+5,-s*4,0)
 return p
def mix(a,b,t):
 return {k:tuple(x+(y-x)*t for x,y in zip(v,b.get(k,v))) for k,v in a.items()}
def rest(t=0,p2=0,move=False):
 a=2*pi*t;u=sin(a);v=cos(a);beat=sin(a*2);lag=sin(a-.71)
 if bird:
  ray=idn==6;w=a*(1 if move else 2 if ray else 4)
  return A((8 if move else 0)+3*u,4*lag,3*u,(16 if ray else 32)*sin(w)+(2 if move else 9),(10 if ray else 14)*sin(w-1.08)+6,8*lag+(11 if move else 4),-3*u-3-4*v,9*lag,3+3*u,9*lag,.066*sin(w-.9)+.03*u,0,p2)
 if beast:
  return Q(3+4*beat if move else .7*u,(8 if move else 1)+2*beat,(-7 if move else -2)+3*u,1.1*u,(2 if move else .7)*lag,9*lag,.052+.024*beat if move else .026+.008*u,0,.028*(1+cos(2*a)) if move else 0,.29*u if move else 0,.165*v if move else 0,0,0,p2,3+2*u,4*u if move else 13*lag,2*beat)
 g=idn==2;d=idn==0
 w=32*u if move else 3*lag
 return H(((15 if move else 4 if d else 1)+1.65*beat,1.8*lag,(-11*u if move else 3.2*lag)+(-6 if idn in (4,7) else 0)),(-7 if move else -2*beat,2.1*v,8*lag if move else 13*sin(a-.65)+3*beat),(w+(-14 if g else -6),(-17 if g else -8)-3*u,-7 if d else -2),(-w+(-15 if g else 0),(17 if g else 7)-2*u,8 if d else 4),(-22 if move else -9 if g else -3+2*u,0,-8),(-17 if move else -5,0,9),(.054+.026*cos(2*a) if move else .022+.006*beat),.006*u,.018*u,(22+5*beat if move else 5+3*lag),6*v,.315*u if move else 0,.137*v if move else 0,0,p2,4*sin(a-.94),3*u)
def animate(rig):
 global bird,beast
 bird=idn in (1,6);beast=idn in (3,5)
 rig.animation_data_create()
 act=bpy.data.actions.new(tag+' • Performance')
 rig.animation_data.action=act
 for bn in rig.pose.bones:bn.rotation_mode='XYZ'
 clips=[];start=0
 def clip(name,ks,loop=False):
  nonlocal start
  for f,p in ks:
   for bn in rig.pose.bones:
    tr=p.get(bn.name,(0,0,0))
    bn.rotation_euler=[rad(j) for j in tr[:3]]
    if len(tr)>=6:
     bn.location=V(tr[3:6])*S
     bn.keyframe_insert(data_path='location',frame=start+f,group=bn.name)
    if len(tr)>6:
     bn.scale=(tr[6],)*3
     bn.keyframe_insert(data_path='scale',frame=start+f,group=bn.name)
    if bn.name!='Root':bn.keyframe_insert(data_path='rotation_euler',frame=start+f,group=bn.name)
  sc.timeline_markers.new(name,frame=start)
  clips.append(dict(name=name,start=start,end=start+ks[-1][0],loop=loop))
  start+=ks[-1][0]+3
 for phase in range(2 if idn>=5 else 1):
  pre='P2' if phase else ''
  idle=rest(0,phase);run=rest(0,phase,True)
  def go(n,ks):clip(pre+n,ks)
  if phase:
   if beast:poses=[Q(4,28,15,drop=.11),Q(-14,-12,-11,tail=17,paw=.48,stage=.4),Q(-17,-16,-4,paw=.62,stage=1,bite=18),Q(6,11,17,drop=.109,stage=1)]
   elif bird:poses=[A(7,0,0,48,31,34,bob=-.16),A(-18,0,0,28,42,6,bob=.28,stage=.52),A(-16,0,0,-15,-9,-12,tail=19,bob=.33,stage=1),A(8,0,0,14,28,6,bob=.04,stage=1)]
   else:poses=[H((18,0,0),(22,0,0),(-35,0,-42),(-35,0,42),(-53,0,-42),(-53,0,42),.127),H((-13,0,-6),(-17,0,0),(-12,-71,-2),(-18,71,2),stage=.32,skirt=22),H((-20,0,0),(-21,0,0),(-31,-99,-9),(-31,99,9),stage=1,skirt=26,dial=47),H((-3,0,5),(-7,0,0),(-16,-55,2),(-16,55,-2),stage=1,skirt=13,dial=18)]
   clip('Transition',[(0,rest()),*zip((13,23,31,41),poses),(51,idle)])
  clip(pre+'Idle',[(k*4,rest(k/32,phase)) for k in range(33)],True)
  clip(pre+'Move',[(k*2,rest(k/12,phase,True)) for k in range(13)],True)
  reactions(go,idle,phase)
  attacks(go,idle,phase)
 sc.frame_start=0;sc.frame_end=start-3;sc.frame_set(0)
 data={'actor':tag,'clips':clips,'palette':[dict(name='NX_'+n,color=c,metallic=m,roughness=r) for n,c,m,r in colors]}
 (out/(tag+'.json')).write_text(json.dumps(data,indent=2),encoding='utf8')
 return clips


def reactions(go,idle,phase):
 if bird:
  def f(*args,**kw):return A(*args,stage=phase,**kw)
  fl=f(-14,-18,13,31,16,19,23,-17,19,-8,.1)
  snap=f(-26,46,31,6,-19,22,-23,-24,31,-21,.07,.124,asym=32)
  arch=f(-33,53,41,-9,-18,28,-22,-12,24,-23,-.114,.152,asym=22)
  step=f(14,-21,-29,35,26,15,24,11,16,18,-.265,.02,asym=-19)
  settle=f(8,8,7,17,18,12,13,0,0,-8,-.13)
  fall=f(6,4,9,24,29,34,17,0,9,-3,-.47 if idn==6 else -.925)
  down=f(3,-5,-9,12,1,28,15,0,3,4,-.526 if idn==6 else -.96)
  death=f(-2,3,4,1,6,21,14,0,12,3,-.556 if idn==6 else -1.011)
  air=f(-27,22,21,19,46,32,34,12,26,-10,.024,asym=-22)
  if idn==6:
   snap=f(-15,28,20,18,13,21,-19,-13,28,23,.19,.1,asym=6)
   arch=f(-18,32,35,23,7,18,-21,-12,24,29,.17,.13,asym=7)
   step=f(11,-17,-21,26,24,14,15,12,16,21,-.116,.022,asym=-11)
   air=f(-14,23,21,19,41,32,31,12,26,22,.06,asym=-12)
 elif beast:
  def f(*args,**kw):return Q(*args,stage=phase,**kw)
  fl=f(-4,-17,8,5,6,24,.043,bite=14,look=-14)
  snap=f(-12,-19,-15,12,22,31,.023,.05,paw=.41,look=-35,roll=18,bite=23)
  arch=f(-16,-21,-4,7,26,11,.035,.126,paw=.57,look=-41,bite=24)
  step=f(6,23,9,-8,-9,-12,.122,.081,step=.18,lift=-.134,bite=12)
  settle=f(4,13,-8,3,6,-8,.087,.015,step=-.148,lift=.114)
  fall=f(7,12,4,-5,8,-14,.351,paw=.023,look=-18)
  down=f(5,14,-6,4,-3,-18,.455,look=14,bite=8)
  death=f(0,17,-2,8,-5,-22,.486,look=23,bite=7,roll=-28)
  air=f(-21,-12,-9,12,-10,16,.006,paw=.34,rear=.224,bite=19)
 else:
  def f(*args,**kw):return H(*args,stage=phase,**kw)
  fl=f((-17,7,-12),(-12,0,6),(19,-29,1),(-19,12,21),drop=.057,reach=.069,skirt=-7)
  snap=f((-23,-12,21),(-27,14,-17),(-14,-92,-26),(-19,31,34),(-17,-11,26),(-21,0,18),.068,.082,-.028,-13,-21,.072,-.079,cloth=-8,dial=-24)
  arch=f((-32,-11,26),(-18,11,-21),(-9,-115,-23),(-38,56,17),(2,-17,11),(-28,0,11),.128,.177,-.059,-24,-33,.211,.079,cloth=3,dial=-41)
  step=f((22,14,-21),(12,-9,19),(-6,-46,-7),(32,37,-13),(-33,0,-18),(-12,0,3),.204,.138,.057,26,23,.258,-.121,cloth=14,dial=19)
  settle=f((16,-6,7),(8,4,-6),(-17,-21,2),(-9,21,0),drop=.106,reach=.045,step=.089,lift=.047,skirt=11)
  fall=f((51,12,19),(31,-6,-16),(-11,-36,7),(-73,19,-3),drop=.282,reach=-.103,step=-.195,skirt=22)
  down=f((48,8,7),(24,0,-5),(-54,-19,2),(-48,16,12),drop=.367,reach=-.126,step=-.231,skirt=27)
  death=f((89,0,-8),(12,6,-7),(-137,-28,-7),(-134,27,6),drop=.678,reach=-.134,step=.102,skirt=44,cloth=-41)
  death['Bob']=(78,2,0)
  for s,su in sides:
   death['Thigh'+su]=(-63,-s*7,0);death['Shin'+su]=(132,0,0);death['Foot'+su]=(-65,0,0)
   death['Elbow'+su]=(-18,0,0)
  air=f((-29,-13,22),(-22,0,0),(12,-67,-12),(42,47,17),drop=.125,lift=.216,step=-.132,air=.164,skirt=8)
 go('Stagger',[(0,idle),(3,fl),(6,mix(fl,settle,.34)),(11,idle)])
 go('Airborne',[(0,idle),(4,air),(10,mix(air,arch,.3)),(18,step),(22,settle),(26,idle)])
 go('Parried',[(0,idle),(2,snap),(5,arch),(9,mix(arch,snap,.24)),(15,step),(21,settle),(25,mix(fl,idle,.8)),(30,idle)])
 go('Broken',[(0,idle),(6,fall),(12,down),(23,mix(down,fall,.16)),(36,down),(48,mix(fall,down,.63)),(54,settle),(61,idle)])
 go('Dead',[(0,idle),(4,fl),(12,fall),(18,down),(25,death),(28,mix(death,down,.12)),(35,death),(44,death)])
 if idn==2:go('Guard',[(0,idle),(2,f((9,0,0),(14,0,0),(-39,9,-4),(-39,-9,4),(-38,0,-34),(-38,0,34),drop=.068)),(6,settle),(10,idle)])
def attacks(go,idle,p):
 def split(move,ready,hit,end,mid=None,anticipation=None,recoil=None,duration=20,follow=None):
  first=anticipation or mix(idle,ready,.49)
  ks=[(0,idle),(round(duration*.32),first),(round(duration*.67),mid or mix(first,ready,.73)),(duration,ready)]
  go(move+'Windup',ks)
  go(move+'Active',[(0,ready),(3,hit),(7,follow or mix(hit,end,.56)),(11,end)])
  go(move+'Recovery',[(0,end),(5,recoil or mix(end,idle,.23)),(10,mix(end,idle,.63)),(16,idle)])
 if bird:
  def f(*args,**kw):return A(*args,stage=p,**kw)
  if idn==1:
   split('Sonic',f(-13,0,0,52,31,29,8,0,14,-12,.14,.09),f(7,0,0,2,-26,-11,-5,0,39,14,.071,-.223),f(6,0,0,-8,-13,-19,2,0,32,9,.035,-.155),f(-19,-8,6,61,25,27,14,0,3,-11,.081,.114))
  else:
   for move,s in [('Wing',1),('SecondWing',-1)]:
    split(move,f(-6,21*s,47*s,24,13,12,11,-31*s,bob=.18,asym=-23*s),f(8,-11*s,-6*s,1,4,-11,-5,7*s,15,11,-.067,-.12,asym=13*s),f(8,-28*s,-59*s,17,9,16,-3,31*s,2,-9,.017,-.094,asym=7*s),duration=22)
   split('Dive',f(18,0,0,34,39,31,-9,0,5,29,.365,.094),f(15,0,0,8,12,34,-17,0,21,14,-.35,-.186),f(-13,1,0,4,-3,5,8,0,5,-9,-.121,-.09),mid=f(-12,2,0,19,42,14,19,0,6,-22,.591,.13),follow=f(0,0,0,2,9,21,-6,0,14,-5,-.462,-.213))
   for name,s in [('WindLanes',0),('ShiftedLanes',1)]:
    split(name,f(-11,-9*s,9*s,54,22,-16,3,0,15,-18,.17),f(8,1,-4*s,-9,-2,-6,-7,0,27,14,.04,-.15),f(8,0,0,7,3,0,-6,0,14,12,.08,-.09),mid=f(-17,-22*s,25*s,41,21,-21,8,-13*s,14,-18,.186),duration=26)
  return
 if beast:
  def f(*args,**kw):return Q(*args,stage=p,**kw)
  if idn==3:
   split('Pounce',f(13,0,-11,0,0,29,.164,.177,bite=9),f(-9,1,0,0,0,5,.023,-.239,.202,paw=.346,rear=.22,bite=27),f(8,6,-11,0,0,21,.122,-.117,paw=.03,bite=6),follow=f(4,7,-6,0,0,-19,.022,-.27,.148,paw=.223,rear=.227,bite=23))
  else:
   split('Stomp',f(-19,-11,3,0,0,-14,.06,.141,.162,paw=.55,bite=11),f(9,17,13,0,0,22,.167,-.127),f(7,11,6,0,0,14,.125,-.108),mid=f(-17,-9,0,1,0,-17,.069,.08,.151,paw=.51),anticipation=f(7,14,4,drop=.117),duration=28)
   for name,s in [('Charge',0),('ReturnCharge',1)]:
    split(name,f(5,31,13,4*s,-6*s,17,.123,.16,step=.219,bite=7),f(2,34,11,1,0,0,.051,-.182,.063,step=-.285,lift=.178,bite=13),f(4,26,9,0,0,7,.09,-.13,step=-.182,lift=-.133),mid=f(4,23,6,8*s,-22*s,11,.088,.081,step=.102,paw=.127),anticipation=f(-4,12,4,7*s,-39*s,12,.069,.124,step=.119,paw=.146),follow=f(-5,38,8,0,0,9,.059,-.137,.11,step=.293,lift=-.197),duration=15 if s else 24)
  return
 def f(*args,**kw):return H(*args,stage=p,**kw)
 if idn==0:
  split('Scissors',f((-11,0,0),(-6,0,0),(-17,-74,4),(-17,74,-4),(-18,0,7),(-18,0,-7),.097,.086,skirt=8),f((27,0,0),(-13,0,0),(-78,2,-36),(-62,-1,36),(-13,0,-17),(-11,0,17),.116,-.182,step=-.232,skirt=27),f((31,0,-7),(-9,0,0),(-61,3,-61),(-45,-1,59),(-12,0,-24),(-8,0,21),.145,-.197,step=-.248,skirt=28))
 if idn==2:
  split('Shoulder',f((14,8,38),(2,-5,-32),(-35,-33,15),(-32,0,19),(-37,0,0),(-45,0,0),.177,.13,step=.19),f((33,-14,-48),(-12,0,33),(-14,-35,-22),(31,36,0),(-59,0,-17),(-29,0,0),.15,-.19,step=-.31,skirt=19),f((24,-8,-42),(-8,0,25),(-26,-27,-21),(18,21,0),(-49,0,-13),(-9,0,0),.141,-.134,step=.226,skirt=25))
 if idn in (2,4,7):
  if idn!=7:name='Slam' if idn==2 else 'Ring'
  else:name='Leap'
  jump=idn==7
  raiseup=f((-17,0,9),(8,0,-3),(-146,-27,1),(-142 if not jump else -22,31,1),(-13,0,0),(-12,0,0),.054,skirt=13,air=.026)
  split(name,f((32,5,0),(-8,0,0),(-112,-29,-9),(-44,52,0),drop=.076,skirt=38,air=.55,step=-.19,lift=.19) if jump else raiseup,f((61,4,-11),(3,0,11),(-46,2,-14),(-48,-3,11),drop=.302,reach=-.15,step=-.156,skirt=35),f((51,2,-7),(11,0,11),(-49,0,-7),(-54,0,8),drop=.24,reach=-.123,skirt=32),mid=f((-15,0,21),(21,0,-11),(-159,-28,0),(27,56,7),drop=.095,air=.894,step=.251,lift=-.265,skirt=41) if jump else mix(idle,raiseup,.94),anticipation=f((23,0,12),(-3,0,-8),(-19,-22,0),(-21,22,0),drop=.211),duration=27)
 if idn in (4,7):
  sweep='Sweep' if idn==4 else 'Baton'
  ready=f((-9,12,58),(6,-7,-44),(-23,-78,9),(-27,4,28),(-12,0,21),(-27,0,5),.076,.082,skirt=9,twist=32,dial=12)
  strike=f((16,-7,-18),(-9,3,14),(-89,-18,-6),(23,24,-12),(-4,0,-12),(-8,1,0),.107,-.139,skirt=21,twist=-19,step=-.188)
  end=f((24,-14,-67),(-13,4,51),(-52,-7,-33),(34,33,-13),(-16,2,-22),(-11,0,0),.122,-.153,skirt=24,twist=-41,step=-.204,dial=-20)
  split(sweep,ready,strike,end,mid=mix(ready,idle,.035),duration=32 if idn==4 else 18)
  if idn==7:
   turn=f((2,8,132),(7,-12,-46),(-24,-91,31),(-43,0,15),(-24,0,0),(-21,0,0),.095,.064,skirt=25,twist=63,dial=22)
   split('Turn',turn,strike,end,mid=mix(turn,idle,.028),anticipation=mix(idle,turn,.83),duration=33)
   split('Seal',f((2,0,24),(-3,0,-25),(-147,-11,-4),(-16,29,12),(-14,0,-13),drop=.065),f((19,0,-6),(-9,0,7),(-87,0,-13),(7,46,0),(-16,0,-7),drop=.111,reach=-.099,skirt=19),f((25,-3,-23),(3,0,12),(-52,3,-21),(17,52,13),(-6,0,-9),drop=.163,reach=-.166,skirt=22,step=-.18))



def draft(i,checks=[],render=True):
 clear();rig,obj=model(i);clips=animate(rig);contact(rig,obj,clips);scene_setup()
 rig.show_in_front=False
 for ui in ctx.screen.areas:
  if ui.type=='VIEW_3D':
   space=ui.spaces.active;space.shading.color_type='MATERIAL';space.overlay.show_extras=False;space.overlay.show_bones=False
   space.region_3d.view_location=V((0,0,(2.6 if i==5 else 1.91 if i==6 else 1.23)));space.region_3d.view_distance=9 if i in [5,6] else 4
   space.region_3d.view_rotation=Euler((1.345,0,.277)).to_quaternion()
 sc.frame_set(0)
 if render:
  look(tag,840,.45 if i!=3 else .82,.24 if i not in [1,6] else .57,1.52 if i in [1,3,6] else 1)
 for name,frac,ang,tilt in checks:
  c=next(j for j in clips if j['name']==name);sc.frame_set(round(c['start']+frac*(c['end']-c['start'])))
  look(tag+name,545,ang,tilt,1.28)
 sc.frame_set(0)
 return rig,obj
def save(i,checks=[],render=True):
 rig,obj=draft(i,checks,render)
 bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);obj.select_set(True);ctx.view_layer.objects.active=rig
 bpy.ops.wm.save_as_mainfile(filepath=str(out/(tag+'.blend')),copy=True,compress=True,check_existing=False)
 bpy.ops.export_scene.fbx(filepath=str(out/(tag+'.fbx')),object_types={'MESH','ARMATURE'},use_selection=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',use_triangles=True,add_leaf_bones=False,bake_anim=True,bake_anim_use_all_bones=True,bake_anim_use_nla_strips=False,bake_anim_use_all_actions=False,bake_anim_simplify_factor=0.0,bake_anim_step=1.0,axis_forward='-Z',axis_up='Y',use_mesh_modifiers=False)
 print(tag,'fbx',sc.frame_end)



# Analyse actual skinned contact against the floor, before baking
import numpy as np
def mincheck(i):
 clear();r,m=model(i);clips=animate(r)
 labels=np.zeros((len(vs),),int)
 for b,info in ws.items():
  for w,idx in info.items():
   if w>=.5:labels[idx]=list(bones).index(b)
 v=np.empty((len(vs),3),np.float32);low={}
 for c in clips:
  if c['name'].startswith('P2') and not i==7:continue
  for n in range(c['start'],c['end']+1,2):
   sc.frame_set(n)
   em=m.evaluated_get(ctx.evaluated_depsgraph_get())
   em.data.vertices.foreach_get('co',v.ravel())
   j=np.argmin(v[:,2]);z=v[j,2]
   if z<-.045:
    key=(c['name'],list(bones)[labels[j]])
    if key not in low or low[key][0]>z:low[key]=(round(float(z),2),n-c['start'])
 print(tag,low)



def contact(rig,obj,clips):
 # bake local rig correction, never move the actor
 coords=np.empty((len(vs),3),np.float32)
 lift=[]
 for c in clips:
  heights=[]
  for fr in range(c['start'],c['end']+1):
   sc.frame_set(fr);o=obj.evaluated_get(ctx.evaluated_depsgraph_get())
   o.data.vertices.foreach_get('co',coords.ravel())
   heights.append(float(np.min(coords[:,2])))
  base=np.array(heights)
  corr=np.maximum(0,.003-base)
  smoothed=np.convolve(np.pad(corr,1,mode='edge'),[.23,.54,.23],mode='valid')
  corr[1:-1]=np.maximum(smoothed,corr)[1:-1]
  if max(corr)>.2:print(tag,c['name'],'max trim',round(max(corr),3))
  lift.extend([(c['start']+i,z) for i,z in enumerate(corr)])
 j=rig.pose.bones['Contact']
 for fr,z in lift:
  j.location=(0,0,z);j.keyframe_insert(data_path='location',index=2,frame=fr,group='Contact')
 sc.frame_set(0)


