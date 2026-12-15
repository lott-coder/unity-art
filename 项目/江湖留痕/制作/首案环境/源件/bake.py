"""Offline directional visibility, contact shade, lantern irradiance and reflected banks. Use 'uv run --with pillow --with numpy --with moderngl --with scipy python bake.py'."""
from world import *
import moderngl as gl,struct
from PIL import Image
from scipy.ndimage import gaussian_filter
import os
run()
pack=Path(os.environ.get('JD_BAKE','Output'));pack.mkdir(exist_ok=True)
ctx=gl.create_standalone_context();ctx.enable(gl.DEPTH_TEST);size=1536
atlas=Image.open(data/'Wuzhen.png')
tex=ctx.texture(atlas.size,4,atlas.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes());tex.use(0);tex.filter=(gl.NEAREST,gl.NEAREST)
V=[];I=[];parts={}
for name,(v,ix) in layers.items():
 n=sum(len(a) for a in V);V.append(np.array(v,'f4'));parts[name]=slice(n,n+len(v))
 if name not in ['Water','DayMarket','Ferry','KeptSkiffs','Reunion'] and 'Guide' not in name:I.extend(np.array(ix)+n)
v=np.vstack(V);pos=v[:,:3];N=len(pos)
print(N,'vertices',flush=True)
geom=ctx.buffer(v[:,:5].tobytes());idx=ctx.buffer(np.asarray(I,'i4').tobytes())
frame=ctx.simple_framebuffer((size,size),components=4,dtype='f4')
shadow=ctx.program(vertex_shader="""#version 330
in vec3 p;in vec2 uv;out vec2 st;uniform vec2 slope;
void main(){st=uv;gl_Position=vec4((p.xz+vec2(0,10)-slope*p.y)/46.,-p.y/30.,1.);}
""",fragment_shader="""#version 330
in vec2 st;out vec4 frag;uniform sampler2D mat;
void main(){if(texture(mat,st).a<.45)discard;frag=vec4(.5-gl_FragCoord.z);}
""")
vao=ctx.vertex_array(shadow,[(geom,'3f 2f','p','uv')],idx)
def visible(x,z):
 frame.use();frame.clear(0,0,0,0);shadow['slope'].value=x,z;vao.render()
 depth=np.frombuffer(frame.read(components=1,dtype='f4'),np.float32).reshape((size,size))*60
 xx=np.int32((pos[:,0]-pos[:,1]*x+46)*(size/92)).clip(1,size-2)
 yy=np.int32((pos[:,2]-pos[:,1]*z+56)*(size/92)).clip(1,size-2)
 out=0.
 for k,l in [(0,0),(1,1),(-1,-1),(-1,1),(1,-1)]:
  delta=depth[yy+k,xx+l]-pos[:,1]
  out+=np.clip(1.8-delta*7,0,1)*.2
 return out[:,None]
sun=np.mean([visible(-.76+u(-.093,.093),.41+u(-.06,.06)) for j in range(3)],0)
sky=np.mean([visible(cos(j*2.4)*(.44+.13*j),sin(j*2.4)*(.44+.13*j)) for j in range(8)],0)
axis=np.array([-.59,.75,.32])
norm=np.zeros((N,3))
for name,(_,ix) in layers.items():
 s=parts[name];inds=np.array(ix).reshape(-1,3)+s.start
 a,b,c=pos[inds.T];n=np.cross(b-a,c-a);n=n/np.maximum(1e-6,np.linalg.norm(n,axis=1)[:,None])
 n[np.where(np.abs(n[:,1])>.47,n[:,1],-n[:,2])<0]*=-1
 for h in range(3):norm[inds[:,h]]=n
d=np.clip((norm@axis)[:,None],0,1)
base=v[:,5:8]/255
em=v[:,8:9]
facing=np.clip(norm[:,1:2],0,1)
# warm sunlight, moss bounce from the canal, cool floor in moon shadow
day=base*((.66+facing*.163)*(.51+.49*sky)*[.84,.97,1.09]+(sun*d)*[.71,.55,.35])+np.array([.023,.028,.041])
wet=np.clip((.63-pos[:,1:2])*2.5,0,1)
night=base*((.54+.46*sky)*(.72+.23*facing+d*sun*.65)*[.312,.466,.658])+np.array([.021,.039,.071])
day*=1-.19*wet;night*=1-.27*wet
for x,y,z,L,P,R,G,B in lamps:
 ids=np.flatnonzero((abs(pos[:,0]-x)<L*1.5)&(abs(pos[:,2]-z)<L*1.5))
 a=pos[ids]-[x,y,z];m=(a*a).sum(1)[:,None]
 bright=(1/(1+m*3.1/L**2)-.109).clip(0,1)
 night[ids]+=P*bright*(base[ids]*[1.49,.633,.16]+[.425,.102,.019])
for name in ['Guide1Gold','Guide2Gold','Guide3Gold','Guide1Jade','Guide2Jade','Guide3Jade','NameLamp','RiverLight','Ferry','KeptSkiffs']:
 s=parts[name];day[s]=base[s]*.91+.035;night[s]=base[s]*.58+.04
day=day*(1-em*.61)+base*em*.6
night=night*(1-em*.9)+base*[1.36,1.27,1.13]*em
for nm in ('Street','Hull','Arena'):
 s=parts[nm];x,y,z=pos[s].T
 # warm central moon path and contact patches
 damp=np.cos(.773*x+.34*z)+.54*np.sin(1.36*z-.4*x)+.411*np.sin(1.92*x+z*.37)
 dry=np.clip(1+damp*.13,.73,1.22)
 day[s]*=dry[:,None]
 night[s]*=dry[:,None]
 if nm=='Hull':
  night[s]+=np.exp(-((x-3)**2/34+(z+27)**2/12))[:,None]*[.054,.094,.12]
  for a,b in [(-5.04,-29),(7.38,-23.56),(10,-32)]:
   night[s]+=np.exp(-((x-a)**2/12+(z-b)**2/4.9))[:,None]*[.31,.106,.021]
 if nm=='Arena':
  night[s]+=np.exp(-((x-15)**2/15+z**2/11))[:,None]*[.185,.092,.023]
  for xx in [10.8,19.2]:
   night[s]+=np.exp(-((x-xx)**2/5+(z-3.7)**2/7))[:,None]*[.34,.098,.026]
 if nm=='Street':
  for xx,zz,rx,rz in [(-7.2,-.4,2.64,.83),(-7.8,4.8,3.16,.74),(8.5,4,2,.8),(-18,3,4,2),(15,4.5,14,2),(2.4,-4.3,.12,.11),(-10,6,3,2)]:
   f=(1-.49*np.exp(-((x-xx)**2/rx+(z-zz)**2/rz)))[:,None]
   day[s]*=f;night[s]*=f
  val=np.clip(np.sin(4*x+1.11)+np.cos(x*9.12),-.1,.98)
  night[s]+=np.exp(-((z-3.72)**2/6))[:,None]*(val*.077+.098)[:,None]*[1,.477,.117]
  for xx,zz in [(-7.1,-1.6),(6.3,3.5),(-5.19,3.31),(-13,3.5),(12.7,5.7)]:
   night[s]+=np.exp(-((x-xx)**2/4+(z-zz)**2/3.2))[:,None]*[.271,.089,.012]
  for xx,zz in [(2,-7),(5,-7),(-6,-7)]:
   night[s]+=np.exp(-((x-xx)**2/2+(z-zz)**2/1.1))[:,None]*[.096,.053,.023]
for nm in ['Hillside','NorthWard']:
 s=parts[nm];mask=(pos[s][:,2:3]>9.8)
 night[s]=np.where(mask,night[s]*[.66,.76,.8]+[.047,.083,.102],night[s])
 day[s]=np.where(mask,day[s]*.73+[.146,.19,.213],day[s])
mist=np.maximum(np.clip((pos[:,2:3]-9.3)*.069,0,.93),np.clip((np.abs(pos[:,0:1])-22)*.068,0,.83))
day=day*(1-mist)+mist*[.72,.88,.86];night=night*(1-mist)+mist*[.106,.237,.31]
day=day.clip(.012,1.7);night=night.clip(.012,1.75)
def reflect(rgb):
 m=ctx.program(vertex_shader="""#version 330
 in vec3 p;in vec2 uv;in vec3 col;out vec3 c;out vec2 st;out float h;
 void main(){st=uv;c=col;h=p.y;gl_Position=vec4(vec2(p.x,p.z+16.-1.39683*p.y)/42.,p.y/25.,1.);}
 """,fragment_shader="""#version 330
 in vec3 c;in vec2 st;in float h;out vec4 f;uniform sampler2D mm;
 void main(){vec4 t=texture(mm,st);if(t.a<.5||h<0.)discard;f=vec4(t.rgb*c,1.);}
 """)
 buf=ctx.buffer(np.float32(rgb).tobytes())
 q=ctx.vertex_array(m,[(geom,'3f 2f','p','uv'),(buf,'3f','col')],idx)
 frame.use();frame.clear(0,0,0,0);q.render()
 return np.frombuffer(frame.read(components=4,dtype='f4'),np.float32).reshape((size,size,4))
hue=np.random.default_rng(323)
def noise(q):
 t=gaussian_filter(hue.normal(size=(size,size)).astype('f4'),q,mode='wrap');return t/t.std()
Y,X=np.mgrid[:size,:size].astype('f4')*84/size-42;Y-=16
a=noise((1.1,8));b=noise((.66,3));c=noise((13,44));d=noise((44,39))
wave=np.asarray(a*.4+b*.42+c*.33+d*.68)
rr=(np.arange(size)[None,:]+np.rint((a+2*b)*.71)).astype(int)%size
cc=(np.arange(size)[:,None]+np.rint((b*.73+c)*1.63)).astype(int)%size
for label,rgb0 in [('Dawn',day),('Dusk',night)]:
 dr=label=='Dawn';mir=reflect(rgb0)
 deep=np.clip((-Y-6)*.081,0,1)
 col=np.zeros((size,size,3),np.float32)
 col[:]=[.242,.583,.599] if dr else [.034,.18,.256]
 col-=deep[:,:,None]*([.064,.14,.071] if dr else [.008,.057,.044])
 col+=wave[:,:,None]*([.047,.06,.056] if dr else [.012,.027,.039])
 col+=np.maximum(0,(a*.73+b*.34-1.42))[:,:,None]*([.29,.34,.26] if dr else [.082,.19,.216])
 sparkle=np.clip((.52*np.sin(X*.57+Y*.214)+.37+wave*.29)*np.exp(-((X-1.7)/13)**2),0,1)
 col+=sparkle[:,:,None]*[.041,.062,.071]
 if label=='Dusk':Image.fromarray(np.uint8(col.clip(0,1)*255)[::-1]).save('../预览/WaterOnly.png')
 # Thin fragmented bands over a softer silhouette
 ref=mir[cc,rr];mask=ref[:,:,3:4]
 col=col*(1-mask*.69)+ref[:,:,:3]*[.51,.53,.56]
 if not dr:
  for x,y,z,L,P,R,G,B in lamps:
   if z>-3:continue
   f=np.exp(-((X-x-.11*a)**2/.142+((Y-z+y*1.41)/1.64)**2))
   col+=((f*(.75+b*.54+a*.52)).clip(0,1.2)*P)[:,:,None]*[.92,.41,.106]
 for x,z in [(-15,-10.7),(20,-12.54),(9.65,-16.4),(3,-14.45)]:
  k=np.hypot((X-x)*.87,(Y-z))
  col+=(np.exp(-((k-1.08-.021*a)**2)/.0038)*np.maximum(.2,a*.5+.41))[:,:,None]*[.1,.17,.183]
 Image.fromarray(np.uint8(col.clip(.0,1)*255)[::-1]).save(data/('Canal'+label+'.png'))
# Raw interleaved mesh package. No importer / script ships in the game.
def write(name,v,idx,pivot=(0,0,0)):
 with open(pack/(name+'.meshdata'),'wb') as f:
  f.write(struct.pack('<ii3f',len(v),len(idx),*pivot));f.write(np.asarray(v,dtype='<f4').tobytes());f.write(np.asarray(idx,dtype='<i4').tobytes())
for name,(_,ix) in layers.items():
 s=parts[name];write(name,np.c_[pos[s]-pivots[name],v[s,3:5],day[s],night[s]],ix,pivots[name])
def glow(name,ls,pivot=(0,0,0)):
 vv=[];ii=[]
 for x,y,z,r,p,R,G,B in ls:
  s=len(vv);size=min(2.73,r*.693);c=np.array([R,G*.85,B*.72])*p/255
  for k,q in [(0,0),(1,0),(1,1),(0,1)]:
   x1=x+(k-.5)*size;y1=y+.581*.531+(q-.5)*size*.813;z1=z-.813*.531+(q-.5)*size*.582
   vv.append([*np.subtract((x1,y1,z1),pivot),k,q,*(c*.065),*(c*.61)])
  ii.extend([s,s+1,s+2,s,s+2,s+3])
 write(name,vv,ii,pivot)
for name in ['NameLamp','RiverLight']:
 cp=pivots[name];glow(name+'Halo',[q for q in lamps if abs(q[0]-cp[0])<.02 and abs(q[2]-cp[2])<.1],cp)
glow('TownHalo',[l for l in lamps if l[2]>-14 and abs(l[2]+4.3)>.01])
glow('DeckHalo',[l for l in lamps if l[2]<-18])
for j in range(3):
 p=pivots['Guide'+str(j+1)+'Gold'];glow('Guide'+str(j+1)+'Halo',[(*p,4.2,1.06,255,205,80)],p)
print('Lamps',len(lamps),'files',len(list(pack.glob('*.meshdata'))))
