import bpy,bmesh,math,os,random,json,sys
from math import sin,cos,pi,sqrt,exp,atan2,radians
from mathutils import Vector as V, Matrix as M, Quaternion as Q
from collections import defaultdict
S=bpy.context.scene
out=bpy.path.abspath('//exports/')
tau=2*pi
def clean():
 if bpy.context.object and bpy.context.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 for o in list(S.objects):bpy.data.objects.remove(o,do_unlink=True)
 for dat in [bpy.data.actions,bpy.data.armatures,bpy.data.meshes,bpy.data.materials,bpy.data.cameras,bpy.data.lights,bpy.data.images]:
  for x in list(dat):
   if not x.users or dat==bpy.data.actions:dat.remove(x)
def make_mat():
 global mat
 mat=bpy.data.materials.new('Processional');mat.use_nodes=True
 tree=mat.node_tree;shader=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
 for j,key in enumerate(['Livery','MetalGloss','Chisel']):
  node=tree.nodes.new('ShaderNodeTexImage');im=bpy.data.images.load(out+key+'.png',check_existing=True);node.image=im
  if j:im.colorspace_settings.name='Non-Color'
  node.location=(-1050,300-340*j)
  if not j:tree.links.new(node.outputs[0],shader.inputs['Base Color'])
  if j==1:
   m=tree.nodes.new('ShaderNodeSeparateColor');m.location=(-620,-60);tree.links.new(node.outputs[0],m.inputs[0]);tree.links.new(m.outputs[0],shader.inputs['Metallic'])
   r=tree.nodes.new('ShaderNodeInvert');r.location=(-420,-170);tree.links.new(node.outputs[1],r.inputs['Color']);tree.links.new(r.outputs[0],shader.inputs['Roughness'])
  if j==2:
   n=tree.nodes.new('ShaderNodeNormalMap');n.location=(-680,-450);n.inputs[0].default_value=.65;tree.links.new(node.outputs[0],n.inputs['Color']);tree.links.new(n.outputs[0],shader.inputs['Normal'])
def tocol(o):
 bpy.context.collection.objects.link(o);return o
def norm(v):
 return V(v).normalized()
def mix(a,b,t):return a*(1-t)+b*t
def both(a,b,v):return {a:1-v,b:v}
def bone(n,x,y,z,p=None):bones[n]=(V((x,y,z))*size,p)
def rig():
 global arm
 bone('Hips',0,0,.924)
 bone('Spine',0,0,1.045,'Hips');bone('Chest',0,0,1.234,'Spine');bone('Head',0,-.01,1.531,'Chest')
 for a,s in enumerate((-1,1)):
  k='RL'[a]; j=s*wide
  bone('Arm'+k,j*.218,0,1.432,'Chest');bone('Fore'+k,j*.296,-.012,1.132,'Arm'+k);bone('Hand'+k,j*.373,-.044,.815,'Fore'+k)
  bone('Thigh'+k,.099*j,0,.924,'Hips');bone('Shin'+k,.116*j,-.026,.513,'Thigh'+k);bone('Boot'+k,.136*j,0,.098,'Shin'+k)
  bone('Tail'+k,j*.105,.124,1.033,'Hips');bone('Hem'+k,j*.124,.194,.702,'Tail'+k)
  bone('Lappet'+k,j*.102,-.095,1.02,'Hips')
  bone('Pauldron'+k,j*.218,0,1.432,'Chest')
 bone('Grip',-.373*wide,-.044,.815,'HandR')
 bone('Cup',.373*wide,-.044,.815,'HandL')
 data=bpy.data.armatures.new('Procession');arm=tocol(bpy.data.objects.new('Rig',data));bpy.context.view_layer.objects.active=arm;arm.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for n,(v,p) in bones.items():
  b=data.edit_bones.new(n); b.head=v;b.tail=v+V((0,.054,0))*size
  if p:b.parent=data.edit_bones[p]
 bpy.ops.object.mode_set(mode='OBJECT');data.display_type='STICK';arm.show_in_front=False
def begin():
 global verts,faces,ws,uvs,hard,xf
 verts=[];faces=[];ws=[];uvs=[];hard=[];xf=M.Identity(4)
def finish(name):
 data=bpy.data.meshes.new(name)
 data.from_pydata(verts,[],faces);data.update()
 if data.validate(verbose=False):print('invalid',name)
 data.materials.append(mat)
 uv=data.uv_layers.new(name='Woven')
 uv.data.foreach_set('uv',[x for f in uvs for p in f for x in p])
 for i,poly in enumerate(data.polygons):poly.use_smooth=not hard[i]
 obj=tocol(bpy.data.objects.new(name,data));obj.parent=arm
 sub=defaultdict(list)
 for i,w in enumerate(ws):
  if isinstance(w,str):sub[w,1].append(i)
  else:
   for bn,z in w.items():
    if z>.0001:sub[bn,round(z,4)].append(i)
 groups={n:obj.vertex_groups.new(name=n) for n in bones}
 for (n,z),ids in sub.items():groups[n].add(ids,z,'REPLACE')
 m=obj.modifiers.new('Articulation','ARMATURE');m.object=arm
 data.calc_loop_triangles()
 print(name,len(verts),len(data.loop_triangles))
 return obj
def pt(v,w):
 verts.append((xf@V(v))*size);ws.append(w);return len(verts)-1
def face(ids,uv,t,h=False,inv=False):
 if inv:ids=ids[::-1];uv=uv[::-1]
 faces.append(ids);hard.append(h);uvs.append([((t%4+.028+.944*u)*.25,(t//4+.028+.944*v)*.25) for u,v in uv])
def surface(gr,t,w,closed=True,inv=False,h=False,cap=False):
 a=len(gr);b=len(gr[0]);N=b if closed else b-1
 v=[[pt(x,w(i,j) if callable(w) else w) for j,x in enumerate(row)] for i,row in enumerate(gr)]
 for i in range(a-1):
  for j in range(N):
   k=(j+1)%b;s=j/N;l=(j+1)/N;u=i/(a-1);r=(i+1)/(a-1)
   face([v[i][j],v[i][k],v[i+1][k],v[i+1][j]],[(s,u),(l,u),(l,r),(s,r)],t[i] if isinstance(t,list) else t,h,inv)
 if cap and closed:
  for i in [0,a-1]:
   face(v[i],[(.5+.48*cos(tau*j/b),.5+.48*sin(tau*j/b)) for j in range(b)],t[0 if i==0 else -1] if isinstance(t,list) else t,True,(i==0)^inv)
 return gr
def form(profile,t,w,n=20,fn=None,cap=True,h=False):
 # z, x radius, y radius, centre x, centre y
 g=[]
 for i,r in enumerate(profile):
  z,rx,ry,x,y=(*r,*([0]*(5-len(r))))
  row=[]
  for j in range(n):
   a=j*tau/n;u=sin(a);v=-cos(a)
   p=(rx*u+x,ry*v+y,z)
   row.append(fn(a,i,r,p) if fn else p)
  g.append(row)
 return surface(g,t,w,cap=cap,h=h,inv=profile[0][0]>profile[-1][0])
def tube(path,r,t,w,n=6,loop=False,twist=0):
 path=[V(p) for p in path];l=len(path);g=[];u=None
 for i,p in enumerate(path):
  d=norm(path[(i+1)%l if loop else min(i+1,l-1)]-path[(i-1)%l if loop else max(i-1,0)])
  if u is None:u=d.orthogonal().normalized()
  v=d.cross(u).normalized();u=v.cross(d)
  rad=r[i] if type(r) in [tuple,list] else r
  g.append([p+rad*(u*cos(tau*k/n+twist*i)+v*sin(tau*k/n+twist*i)) for k in range(n)])
 if loop:g.append(g[0])
 return surface(g,t,w,cap=not loop)
def ball(p,r,t,w,n=8):
 x,y,z=p
 if type(r) not in [tuple,list]:r=(r,r,r)
 return form([(z+r[2]*sin(a),r[0]*cos(a),r[1]*cos(a),x,y) for a in (-1.44,-.83,0,.83,1.44)],t,w,n)
def rim(g,i,r,w,t=3,n=5):tube(g[i],r,t,w,n,True)
def ring(x,y,z,r,th,t,w,sy=1):
 tube([(x+r*sin(i*tau/32),y,z+sy*r*cos(i*tau/32)) for i in range(32)],th,t,w,7,True)
def sun(x,y,z,r,w,s=1,N=12,flat=False):
 ball((x,y,z),(r*.333,r*.07,r*.333),14,w,20);ring(x,y+s*r*.041,z,r*.336,r*.029,3,w)
 for j in range(N):
  a=tau*j/N;sc=.73 if j%2 else 1
  def dot(l,b=0,d=0):return (x+r*(sin(a)*l+b*cos(a)),y+s*r*(.03+d),z+r*(cos(a)*l-b*sin(a)))
  tube([dot(.33),dot(.48),dot(sc)],(.009*r,.041*r,.002*r),3,w,5)
  if not j%2 and not flat:ball(dot(.84),r*.019,12,w,6)
def fold(a,i,r,p):
 x,y,z=p;f=1+.027*cos(10*a)+.016*cos(20*a)
 return (x*f,y*f,z-.026*cos(2*a))
def phase(k,step):
 global size,wide,kind,bones,metal,cloth,B,K,G,A,quality
 kind=k;quality=step;A=k==0;K=k==1;G=k==2;B=k==3
 size=[1,.964,1.056,1.35][k];wide=[1,.91,1.04,1.23][k];metal=[1,8,2,10][k];cloth=k+4
 bones={};random.seed(878+k);rig()
def chest():
 w='Chest';q=wide;m=metal
 # lower arming doublet and cuirass
 form([(.812,.137*q,.1),(.908,.174*q,.124),(.996,.154*q,.113),(1.10,.131*q,.1),(1.23,.158*q,.113),(1.38,.201*q,.133),(1.46,.19*q,.100),(1.517,.079,.085)],9 if not K else 13,lambda i,j:['Hips']*1 and ['Hips','Hips','Hips','Spine',both('Spine',w,.8),w,w,w][i],32)
 form([(1.43,.085,.083),(1.56,.079,.073),(1.633,.074,.072)],9,'Head',24)
 def cuir(a,i,r,p):
  x,y,z=p;d=abs(cos(a))**6
  f=1+.022*cos(a*16)*d+.061*exp(-10*abs(sin(a)))
  return (x*f,y*f,z-d*[.094,.092,.075,.045,.018,.016,.032,.038][i])
 g=form([(1.205,.161*q,.117),(1.227,.172*q,.125),(1.275,.186*q,.141),(1.35,.213*q,.156),(1.391,.215*q,.148),(1.45,.196*q,.121),(1.494,.133*q,.111),(1.501,.113,.106)],m if not (G or K) else (6 if G else 13),w,48,cuir)
 rim(g,0,.004,w)
 for i in range(4):
  z=1.22-.046*i;d=.166-.008*min(i,2)
  a=form([(z-.047,d*q,.129),(z-.035,(d+.003)*q,.131),(z+.014,(d-.008)*q,.122)],m if not (G or K) else 8,'Spine',36,lambda a,i,r,p:(*p[:2],p[2]-.056*abs(cos(a))**6))
  rim(a,0,.003,'Spine',3 if i%2 else 2)
 if quality:
  for s in [-1,1]:
   for a in [.22,.43,.68,.98]:
    line=[row[round(s*a*48/tau)%48] for row in g]
    tube(line,[.002,.004,.005,.006,.006,.005,.003,.001],12 if A else 3,w,5)
   for j in [0,1,2,3]:
    ball(g[2][s*(2+j*2)],.005,3,w)
  if role==0:sun(0,-.171,1.333,.104 if G else .07,w,-1)
 for j in range(2):
  z=1.014-j*.059;X=(.186+.02*j)*q
  gg=form([(z-.03,X,.149+j*.009),(z-.021,X+.003,.153+j*.009),(z+.026,X,.152+j*.009)],8,'Hips',40,lambda a,i,r,p:(*p[:2],p[2]+.05*j*sin(a)))
  for i in (0,-1):rim(gg,i,.002,'Hips',3 if not j else 10)
  if quality:
   for i,x in enumerate(gg[1]):
    if i%2==1:ball(x,.005,3,'Hips',6)
   x=.007-.08*j;y=-.16+.003*j
   tube([(x+u,y,z+v-.025*j) for u,v in [(-.038,-.028),(.038,-.028),(.038,.028),(-.038,.028)]],.005,3,'Hips',7,True)
   tube([(x-.038,y-.004,z-.025*j),(x+.008,y-.006,z-.025*j)],.004,3,'Hips')
 for s in [-1,1]:
  x=.162*s*q
  form([(.843,.043,.031,x,.064),(.856,.059,.036,x,.064),(.925,.055,.038,x,.064),(.963,.041,.031,x,.064)],8,'Hips',14)
  tube([(x-.04,.096,.929),(x,.109,.885),(x+.04,.096,.929)],.004,3,'Hips')
  ball((x,.107,.897),.009,3,'Hips')
 if B:cordage()
def cordage():
 def rope(p,r,w):
  nn=len(p)
  t=tube(p,r,11,w,8)
  if quality:
   for strand in range(3):
    line=[]
    for i,c in enumerate(t):
     k=(strand*8/3+i*.95)%8;l=int(k)
     line.append(mix(c[l],c[(l+1)%8],k-l))
    tube(line,.54*r,11 if strand!=1 else 8,w,5)
 def curve(points,r,w):
  from mathutils.geometry import interpolate_bezier
  p=[V(a) for a in points];d=[(p[min(len(p)-1,i+1)]-p[max(0,i-1)])/6 for i in range(len(p))]
  a=[]
  for i in range(len(p)-1):a+=interpolate_bezier(p[i],p[i]+d[i],p[i+1]-d[i+1],p[i+1],16)[:-1]
  rope(a+[p[-1]],r,w)
 for s in [-1,1]:
  for i in range(2):
   x=s*(.152+i*.041)
   curve([(s*.155,.126,1.073),(-x,.18,1.349),(-x,.119,1.49),(-x,0,1.539),(-x,-.144,1.466),(-x*.68,-.195,1.304-i*.056),(0,-.199,1.237-i*.056),(x*.73,-.178,1.343-i*.042),(x,0,1.547),(x,.132,1.465),(x,.183,1.357),(-s*.155,.156,1.069)],.014,'Chest')
  curve([(s*.174,-.13,1.33),(s*.196,-.144,1.16),(s*.179,-.145,.929),(s*.211,-.142,.72),(s*.221,-.175,.633)],.017,'Hips')
 for i in range(5):
  tube([(.218*sin(a),.148*cos(a),.971+i*.022+sin(2*a+i)*.016) for a in [tau*j/42 for j in range(42)]],.019,11,'Hips',8,True)
def helm():
 w='Head';t=metal
 if K:
  form([(1.508,.055,.076,0,-.05),(1.57,.091,.092,0,-.055),(1.677,.094,.109,0,-.044),(1.743,.064,.074,0,-.04)],14,w,24)
  for j in range(-3,4):
   x=j*.019
   tube([(x,-.137+x*x*5,1.716),(x,-.159+x*x*5,1.64),(x*.75,-.151+x*x*4,1.556+.012*abs(j))],[.002,.004,.001],3,w)
  g=[]
  for i,(z,x,y,c) in enumerate([(1.47,.156,.17,-.005),(1.55,.14,.15,-.01),(1.637,.129,.134,-.019),(1.727,.113,.128,-.022),(1.774,.084,.108,-.006),(1.8,.052,.079,.035),(1.79,.034,.046,.104),(1.762,.004,.01,.157)]):
   arc=[.92,.91,.92,.64,.009,.001,.001,.001][i]
   g.append([((x+.008*sin(a*9))*sin(a),c-y*cos(a)-.085*max(0,cos(a))**3,z+.009*cos(a*8)) for a in [arc+(tau-2*arc)*j/42 for j in range(43)]])
  surface(g,5,w,False);surface([[V(v)+V((0,.003,-.003)) for v in row] for row in g],13,w,False,True)
  for j in [0,-1]:tube([row[j] for row in g],.005,5,w)
 else:
  z=1.69 if A else 1.68
  g=form([(1.54,.086,.1),(1.596,.102,.115),(1.65,.107,.132),(z,.108,.134),(1.722,.109,.124),(1.77,.093,.098),(1.805,.037,.04),(1.812,.01,.018)] if not B else [(1.522,.096,.111),(1.56,.117,.117),(1.718,.12,.131),(1.787,.118,.129),(1.798,.113,.124)],t,w,48 if not B else 32,lambda a,i,r,p:(p[0]*(1+.021*cos(a*16)),p[1]*(1+.021*cos(a*16)),p[2]))
  if G:
   br=form([(1.651,.205,.213),(1.664,.204,.211),(1.708,.118,.143),(1.716,.112,.137)],[10,2,3],w,40,lambda a,i,r,p:(*p[:2],p[2]-.014*cos(a)))
   rim(br,0,.006,w)
  if B:
   rim(g,-2,.004,w);rim(g,2,.005,w)
  if A:
   for j in range(-4,5):
    path=[(j*.021*sin(a)**.45,.139*cos(a)*(1-.02*j*j),1.655+sin(a)*(.176-.004*j*j)) for a in [.14+i*.142 for i in range(22)]]
    tube(path,[.004+(.009 if j==0 else .0015)*sin(i*pi/21)**4 for i in range(22)],1 if j else 12,w)
   tube([(0,-.108,1.73),(0,-.03,1.845),(0,.073,1.797),(0,.141,1.68)],[.006,.011,.008,.002],12,w)
  def shield(a,i,r,p):
   return (p[0],p[1]-.014-.033*max(0,cos(a))**10,p[2]-.034*max(cos(a),0)**4)
  mask=form([(1.567,.089,.112),(1.607,.098,.126),(1.659,.111,.132),(1.673,.116,.139),(1.69,.113,.133),(1.702,.111,.132)],[t,t,3 if B else 1,14,t],w,48,shield)
  for i in (0,3,4):rim(mask,i,.003,w,3 if B else 12)
  for j in range(-5,6):
   a=j*.176;x=.111*sin(a); y=-.132*cos(a)-.017-.033*cos(a)**10
   if j:tube([(x*.857,y+.012,1.589-.034*cos(a)**4),(x,y,1.645-.034*cos(a)**4)],[.003,.005],14,w,6)
   if B or j==0:
    tube([(x*.846,y+.016,1.57-.034*cos(a)**4),(x,y-.003,1.665-.034*cos(a)**4),(x,y-.005,1.678-.034*cos(a)**4)],(.002,.003,.003),3,w,5)
  for s in [-1,1]:
   ball((s*.112,-.012,1.658),(.015,.028,.028),3,w,12);ball((s*.124,-.012,1.658),.012,10,w)
  if B:
   for s in (-1,1):
    tube([(s*.084,-.101,1.641),(s*.085,-.1,1.79)],[.004,.003],3,w)
 if not B:
  for i in range(4):
   tube([((.168-.011*i)*sin(a),-(.143-.006*i)*cos(a),1.469+i*.023+(.032-.005*i)*sin(2*a+i*.53)-.046*max(cos(a),0)**3) for a in [tau*j/46 for j in range(46)]],(.027 if i==0 else .029),9 if G else cloth,'Chest' if i<3 else w,9,True)
def limbs(s,k):
 m=metal;u=wide*s
 a,f,h,p='Arm'+k,'Fore'+k,'Hand'+k,'Pauldron'+k
 b,d,e='Thigh'+k,'Shin'+k,'Boot'+k
 def ax(z):return u*(.218+(1.432-z)*.244)
 def ay(z):return -.052*(1.435-z)
 def sleeve(profile,t,w,n=20,ridge=0):
  return form([(z,rx,rx*1.08,ax(z),ay(z)) for z,rx in profile],t,w,n,lambda v,i,r,p:(p[0]+ridge*sin(v)*cos(v*8),p[1]-ridge*cos(v)*cos(v*8),p[2]+.227*r[1]*sin(v)*s-.015*cos(2*v)))
 sleeve([(1.49,.056),(1.435,.082),(1.338,.078),(1.21,.067),(1.146,.065),(1.078,.063),(.983,.044),(.872,.033),(.828,.037)],13 if K else 9,lambda i,j:[a,a,a,a,both(a,f,.4),f,f,f,f][i],20)
 width=[.119,.105,.118,.154][kind]
 for j in range(4 if not K else 2):
  z=1.545-j*(.082 if B else .063)
  r=width*(1-.099*j)
  pr=[(z,.032 if not j else .072),(z-.023,r*.65),(z-.068,r*.92),(z-.126,r),(z-.148,r*1.025)]
  if K:pr=[(z-.034,.032),(z-.067,.096),(z-.122,.113),(z-.186,.115),(z-.224,.118)]
  w=p if j<2 else a
  def fl(v,i,R,P):
   z,rx,ry,c,y=R;u=s*sin(v); fac=1+.045*cos(12*v)
   return (c+fac*(P[0]-c)+s*(.007 if not B else .029),y+fac*(P[1]-y),z+.019*u+(.002 if i==0 else .006)*cos(4*v)+(.013*sin(17*v) if K and i==4 else 0))
  g=form([(z,r,r*1.14,ax(z),ay(z)) for z,r in pr],5 if K else m,w,36,fl)
  rim(g,-1,.004 if not B else .007,w,5 if K else (3 if B or j==0 or role else 12))
  if quality and not K:
   for i in range(0,36,3):
    if s*sin(tau*i/36)<-.12:continue
    tube([row[i] for row in g],[.001,.003,.004,.004,.002],3 if B or role else 12,w,5)
    ball(g[-2][i],.006,3,w,6)
 if not K:
  ball((ax(1.133),-.018,1.13),(.081,.082,.087),m,f,14)
  g=sleeve([(1.198,.071),(1.15,.093),(1.131,.092),(1.107,.079)],m,f,24,.002)
  rim(g,1,.004,f)
  ball((ax(1.139)+s*.082,-.025,1.135),(.021,.053,.055),m,f,12)
  g=sleeve([(1.103,.07),(1.083,.077),(1.06,.072),(.957,.052),(.899,.046),(.887,.054)],m,f,32,.003)
  for i in (0,1,-1):rim(g,i,.0035,f,3 if i!=1 else 10)
  if quality:
   for j in (0,4,8,12,16,20,24,28):tube([row[j] for row in g],.0025,12 if A else 3,f,4)
 else:
  for j in range(8):
   z=1.146-.032*j;r=.07-j*.003
   sleeve([(z,r),(z-.024,r+.003),(z-.042,r+.002)],11 if j%3 else 8,f,14)
 # grip in palm at hand origin, fingers along fist circumference
 global xf
 xf=M.Translation(bones[h][0]/size)
 ball((s*.026,0,.014),(.042,.061,.058),8,h,12)
 for j in range(4):
  y=-.04+j*.025;sc=1-.05*abs(j-1)
  path=[(-.008*s,y,.034),(.04*s,y,.035),(.055*s,y,-.006),(.034*s,y,-.04),(-.005*s,y,-.043),(-.031*s,y,-.02)]
  tube(path,.014*sc,0,h,7)
  if quality:
   for o in [1,2,3]:
    p1=V(path[o]);p2=V(path[o+1])
    tube([p1,mix(p1,p2,.2),mix(p1,p2,.88)],[.015*sc,.016*sc,.013*sc],m if not K else 8,h,8)
 ball((s*.055,.002,.027),(.018,.055,.049),m,h,9)
 tube([(s*.045,-.018,.048),(s*.022,-.057,.034),(-s*.021,-.051,.026),(-.04*s,-.035,-.008)],[.022,.021,.019,.014],8 if K else m,h,9)
 xf=M.Identity(4)
 # leg and greave
 def leg(pro,t,w,n=22,fl=0):
  return form([(z,r,r*1.13,u*(.141-.046*z),-.025*sin((z-.1)*3.83)) for z,r in pro],t,w,n,lambda a,i,r,p:(p[0]+fl*sin(a)*cos(8*a),p[1]-fl*cos(a)*cos(8*a),p[2]-.016*cos(2*a)))
 leg([(.952,.082),(.86,.084),(.736,.068),(.6,.062),(.512,.068),(.409,.066),(.326,.047),(.133,.041),(.082,.042)],13 if K else 8,lambda i,j:[b,b,b,b,both(b,d,.47),d,d,d,d][i])
 if not K:
  g=leg([(.824,.089),(.77,.087),(.667,.082),(.564,.076),(.535,.079)],m,b,32,.003);rim(g,-1,.003,b);rim(g,0,.0032,b,10)
  for index in [0,6,10,16,22,26]:tube([row[index]for row in g],[.001,.003,.0025,.002,.001],3 if role else 12,b,5)
  ball((.117*u,-.072,.519),(.081,.075,.088),m,d,16)
  for j in range(2):
   g=leg([(.585-.092*j,.074),(.563-.092*j,.081),(.534-.092*j,.083)],m,b if j==0 else d,24,.004);rim(g,-1,.003,b if not j else d,12)
  g=leg([(.48,.079),(.413,.08),(.365,.078),(.26,.059),(.183,.052),(.138,.055),(.118,.064)],m,d,32,.0035)
  for i in (0,-1):rim(g,i,.004,d)
  if quality:
   for j in (0,4,8,12,16,20,24,28):tube([row[j] for row in g],[.003,.004,.003,.002,.002,.002,.002],12 if A else 3,d,5)
 else:
  for j in range(9):
   z=.519-.041*j;r=.075-.0025*j;leg([(z,r),(z-.026,r+.002),(z-.056,r)],11 if j%3 else 8,d,14)
 # curved foot, heel and overlapping sabatons
 x=.136*u
 form([(.001,.067,.153,x,-.072),(.02,.07,.155,x,-.072),(.037,.068,.152,x,-.072),(.056,.059,.134,x,-.066),(.088,.051,.082,x,-.021),(.138,.047,.047,x,.002)],[0,0,8,8,8],e,24,lambda a,i,r,p:(p[0]-.016*s*cos(a),p[1],p[2]))
 for j in range(4):
  y=-.024-j*.04;z=.127-.013*j
  form([(.034,.068-j*.001,.072,x+.005*j*s,y),(.061,.073-j*.002,.073,x+.005*j*s,y),(z,.047,.045,x+.005*j*s,y+.009),(z+.009,.031,.022,x+.005*j*s,y+.012)],m,e,16)
  if quality:tube([(x+s*.005*j+.066*sin(i*pi/12),y-.04,.051+(z-.055)*cos(i*pi/12)) for i in range(-6,7)],.003,3 if j%3==0 else 10,e,5)
def mantle():
 # panel widths in local x. thickness along longitudinal bias
 def panel(mode,t,top,drop,r1,r2,phase=0):
  g=[];N=56 if quality else 28;L=16
  front=mode=='front';short=mode=='bib';skirt=mode in ['front','skirt']
  holes=[random.random() for j in range(N+1)]
  for i in range(L+1):
   v=1-i/L;row=[]
   for j in range(N+1):
    a=j/N*2-1
    u=(a+1)*.5
    hem=abs(a)*.144 if short else (.049*sin(4*a+phase)+.027*cos(14*a)+.016*sin(32*a)+.072*holes[j]**2+.096*(j%9==0))
    if not short:hem+=.18*exp(-abs(a)*24)
    x=a*mix(r1,r2,v)
    wave=.014*sin(a*17+v*1.75+phase)+.011*sin(a*39+v*2.36)+.004*cos(a*53+v*3)
    if skirt:
     ang=a*(1.6 if front else 1.72)
     x=sin(ang)*(mix(r1,r2,v)+wave)
     y=(.151+.114*v+wave*(.45+v) +(.035 if phase>2.99 else 0))*cos(ang)*(-1 if front else 1)
    else:
     y=(.139+.038*sin(pi*v)+.148*v-.111*a*a+wave*(.62+v*1.27))
     if short:y=.174+.09*v+.032*sin(v*pi)-.048*a*a+.4*wave
     elif K:y+=.034
    if short: y+=.019
    z=top-drop*v+hem*v**4
    row.append((x,y,z))
   g.append(row)
  def weight(i,j):
   d=top-g[i][j][2];a=2*j/N-1;k='R' if a<0 else 'L'
   if short:return 'Chest'
   if skirt:
    if front:return both('Hips','Lappet'+k,min(1,max(0,d*5)))
    return both('Hips','Tail'+k,min(1,max(0,d*4)))
   if d<.22:return 'Chest'
   if d<.44:return both('Chest','Tail'+k,(d-.22)/.22)
   return both('Tail'+k,'Hem'+k,min(1,(d-.44)*2.7))
  inv=not front
  if front:
   for section,k in [(0,'R'),(N//2,'L')]:
    part=[row[section:section+N//2+1] for row in g]
    def fit(i,j):return both('Hips','Lappet'+k,clamp((top-part[i][j][2])*5.6))
    for rear in [0,1]:
     surface([[(x,y+rear*.004,z)for x,y,z in row]for row in part],t,fit,False,rear==1)
    for j in [0,N//2]:tube([row[j]for row in part],.0022,3,lambda i,l:fit(i,j),5)
    tube(part[0],.0027,3,lambda j,l:fit(0,j),5)
   return
  surface(g,t,weight,False,inv)
  surface([[(a,b+(-.003 if inv else .003),c) for a,b,c in row] for row in g],t,weight,False,not inv)
  for j in [0,N]:
   tube([row[j] for row in g],.003,3 if t!=5 else 11,lambda i,l:weight(i,j))
  if short or quality:
   for i in ([0,1] if short else [0]):
    tube(g[i],.0038 if short else .0024,3 if t not in (5,13) else 11,lambda j,l:weight(i,j))
  if short:
   start=len(verts)
   sun(0,.261,top-.222,.146,'Chest')
   for idx in range(start,len(verts)):
    x,y,z=verts[idx]/size;v=(top-z)/drop;a=x/mix(r1,r2,v)
    wave=.014*sin(a*17+v*1.75)+.011*sin(a*39+v*2.36)+.004*cos(a*53+v*3)
    verts[idx].y=size*(y-.261+.174+.09*v+.032*sin(v*pi)-.048*a*a+.4*wave+.021)
   for j in [5,N-5]:
    tube([row[j] for row in g],.003,3,'Chest')
   for s in (-1,1):
    for j in range(6):
     x=s*(.013+j*.029)
     ball((x,.286-.051*(x/.18)**2,top-drop+.024+.144*abs(x)/r2),.0045,3,'Chest')
 if role==0:
  panel('cape',cloth,1.49,1.123 if A else 1.256,.171,.327 if A else .362)
  panel('bib',cloth,1.497,.52 if A else .453,.137,.24)
  if A:
   for s in (-1,1):
    g=[]
    for i in range(11):
     v=i/10
     g.append([(s*(.042+.058*v+.085*j/6+.009*sin(v*5)),(-.132-.054*sin(pi*v)+.039*j/6+.014*cos(j*2+v)),1.493-.366*v+.027*cos(j*.8)*v) for j in range(7)])
    for inv in [0,1]:surface(g,cloth,'Chest',False,inv)
    for j in [0,6]:tube([row[j] for row in g],.003,3,'Chest')
 for front in [True,False]:
  if A and not front:continue
  panel('front' if front else 'skirt',13 if A or K else cloth,.948,[.407 if role==0 else .613,.705,.673,.714][kind]+(.042 if not front else 0),.18*wide,[.272,.318,.319,.363][kind],int(front)*1.72)
 if B or K or G:
  panel('front',13 if K else cloth,.906,[0,.614,.514,.683][kind],.198*wide,.344 if not B else .388,3.2)
  if B:panel('skirt',5,.956,.605,.23,.433,3)
def item(n):
 global xf
 w='Grip' if n not in ['Flask','Pavise'] else 'Cup'
 xf=M.Translation(bones[w][0]/size)@M.Rotation(pi/2,4,'X')
 if n=='Flask':
  form([(-.116,.031,.031),(-.103,.049,.049),(-.048,.052,.052),(-.013,.027,.027),(.039,.019,.019),(.063,.023,.023),(.074,.02,.02)],[3,15,15,3,12,8],w,20)
  for z in [-.094,-.043]:form([(z,.052,.052),(z+.008,.053,.053)],3,w)
 elif n=='Pavise':
  xf=xf@M.Rotation(-pi/2,4,'X')
  g=[]
  for i,(z,r) in enumerate([(-.71,.005),(-.68,.034),(-.35,.192),(-.082,.272),(.25,.299),(.411,.289),(.482,.166),(.508,.021)]):
   g.append([(r*a,-.171+.076*(a*r/.30)**2,z) for a in [j/10-1 for j in range(21)]])
  for j in range(2):surface([[(x,y+.023*j,z)for x,y,z in row] for row in g],2 if j==0 else 8,w,False,j==1)
  edge=[row[0] for row in g]+g[-1][1:-1]+[row[-1] for row in g[::-1]]+g[0][-2:0:-1]
  tube(edge,.016,3,w,9,True)
  for s in [-1,1]:
   tube([(s*.035,-.008,.034),(s*.046,-.116,.038),(s*.055,-.162,.034)],.017,8,w)
   tube([(s*.245,-.125,.33),(s*.192,-.151,.396),(s*.1,-.173,.423),(0,-.18,.46)],.008,3,w)
   tube([(0,-.18,-.594),(s*.102,-.165,-.31),(s*.177,-.152,-.17),(s*.149,-.16,-.131),(s*.101,-.172,-.144)],.007,3,w)
   for j in range(9):
    z=.365-j*.096;x=s*(.242 if j<5 else .237-.036*(j-4))
    ball((x,-.176+.076*(x/.30)**2,z),.01,3,w)
  sun(0,-.186,.112,.232,w,-1);tube([(0,-.18,-.67),(0,-.186,.03)],[.004,.012],3,w)
 else:
  bell=n=='Toll';staff=n=='Staff';knife=n=='Dagger'
  start=-.373 if bell or staff else (-.115 if knife else -.245);end=.783 if bell else (.963 if staff else .11)
  form([(start,.021,.021),(end,.021,.021)],8,w,14)
  for j in range(15):
   z=start+(end-start)*j/15
   r=.025 if j%3 else .027
   form([(z,r,r),(z+.01,r,r)],3 if j%3==0 else 10,w,10)
  ball((0,0,start),(.037,.037,.049),3,w,12)
  if bell:
   g=form([(.638,.061,.061),(.693,.11,.11),(.72,.137,.137),(.851,.151,.151),(.963,.176,.176),(.995,.217,.217),(1.043,.225,.225),(1.053,.19,.19),(.953,.14,.14),(.757,.096,.096)],[3,10,10,10,10,10,3,0,0],w,36)
   for i in (1,2,4,5,6):rim(g,i,.009,w)
   for j in range(12):
    a=j*tau/12
    tube([(r*cos(a),r*sin(a),z)for z,r in [(.714,.132),(.831,.158),(.968,.185)]],[.004,.013,.003],3,w)
   ball((0,0,1.04),.068,3,w,12)
   for j in [-1,1]:sun(0,j*.164,.842,.115,w,j)
  elif staff:
   for j in [-1,1]:
    tube([(0,0,.845),(j*.064,0,.936),(j*.116,0,1.024),(j*.095,0,1.104),(j*.035,0,1.211)],(.03,.019,.011,.019,.003),3,w,9)
   ring(0,0,1.054,.103,.012,3,w);sun(0,0,1.054,.098,w,-1,8);ball((0,0,1.054),.04,15,w,14)
  else:
   L=.45 if knife else (1.092 if n=='Vow' else 1.34);width=.039 if knife else .061
   g=[]
   for z,r in [(.104,.76),(.172,1),(.25,.87),(L*.76,.593),(L*.92,.41),(L,.01)]:
    g.append([(width*r*x,.013*y*(r**.55),z) for x,y in [(1,0),(.72,1),(.18,.89),(0,.69),(-.18,.89),(-.72,1),(-1,0),(-.72,-1),(-.18,-.89),(0,-.69),(.18,-.89),(.72,-1)]])
   surface(g,2 if knife else 1,w,h=True,cap=True)
   for j in [0,6]:tube([row[j]for row in g],[.003,.004,.003,.002,.0015,.0002],12,w,4)
   for s in [-1,1]:
    a=s*(.087 if knife else .196)
    tube([(0,0,.093),(.41*a,0,.105),(.92*a,0,.08),(a,0,.058)],[.026,.016,.018,.007],3,w,8)
    sun(0,s*.023,.106,.049,w,s,8,True)
    tube([(0,s*.014,.117),(0,s*.012,.223),(0,s*.006,L*.62)],[.012,.005,.0006],3,w,6)
 xf=M.Identity(4)
def build(role,detail=True):
 phase(role,detail);begin();chest();helm()
 for s,k in [(-1,'R'),(1,'L')]:limbs(s,k)
 mantle();finish('Regalia')
 for n in [['Greatsword','Dagger','Staff','Flask'],['Dagger'],['Vow','Pavise'],['Toll']][role]:
  begin();item(n);o=finish('Dagger.001' if role==1 and n=='Dagger' else n);o.hide_render=not role and n!='Greatsword'
 return arm
def photo(name,x=0,y=-5,z=1.22,h=2.07,W=640,H=800,cx=0,cz=.93,samples=3):
 for o in list(S.objects):
  if o.type in ('CAMERA','LIGHT'):bpy.data.objects.remove(o,do_unlink=True)
 cam=tocol(bpy.data.objects.new('Studio',bpy.data.cameras.new('Portrait')))
 cam.location=(x,y,z);cam.rotation_euler=(V((cx,0,cz))-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO';cam.data.ortho_scale=h*max(1,W/H);S.camera=cam
 for j,(p,pow,col,rad) in enumerate([((-3,-4,5),590,(1,.87,.74),3),((3,-2,2.9),240,(.72,.83,1),3),((1,3,4),630,(1,.84,.67),2),((-3,2,2),195,(.62,.72,1),2)]):
  l=tocol(bpy.data.objects.new('Panel',bpy.data.lights.new('Panel','AREA')));l.location=V(p)+V((cx,0,0));l.rotation_euler=(V((cx,0,1))-l.location).to_track_quat('-Z','Y').to_euler()
  l.data.energy=pow;l.data.color=col;l.data.shape='DISK';l.data.size=rad
 S.world.use_nodes=True;next(n for n in S.world.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.19,.211,.262,1)
 S.render.engine='CYCLES';S.cycles.samples=samples;S.cycles.use_denoising=True
 S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
 S.render.filepath=out+name+'.png';bpy.ops.render.render(write_still=True)

def refsheet(path,idx,ang):
 cam=S.camera;bg=cam.data.background_images.new();cam.data.show_background_images=True
 bg.image=bpy.data.images.load(path,check_existing=True);bg.alpha=.4;bg.display_depth='FRONT';bg.frame_method='FIT'
 cx,cy,ch=[([174,386,599],236,439),([918,1125,1362],240,433),([167,375,582],737,490),([898,1127,1377],732,499)][idx]
 bg.scale=(1536/ch)*size*1.84/cam.data.ortho_scale*max(1,S.render.resolution_y/S.render.resolution_x)
 bg.offset=((.5-cx[ang]/1536)*bg.scale,(cy/1024-.5)*bg.scale/1.5)
def poseboard(name,detail=True,ang=0):
 clean();make_mat()
 for j in range(4):
  a=build(j,detail)
  for o in a.children:
   if o.name!='Regalia' and 'Regalia' not in o.name:o.hide_render=True
  a.location.x=(j-1.54)*1.056
  a.rotation_euler.z=ang
 photo(name,0,-6,1.25,2.72,1510,889,0,1.25)

