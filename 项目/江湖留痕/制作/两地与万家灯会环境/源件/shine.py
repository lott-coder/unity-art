"""Offline directional visibility, contact shade, lantern irradiance and reflected banks. Use 'uv run --with pillow --with numpy --with moderngl --with scipy python bake.py'."""
from regions import *
import moderngl as gl,struct
from PIL import Image
from scipy.ndimage import gaussian_filter
import os
import sys
area=sys.argv[1]
run(area)
pack=Path(os.environ.get('JD_BAKE','Output'))/area;pack.mkdir(exist_ok=True)
ctx=gl.create_standalone_context();ctx.enable(gl.DEPTH_TEST);size=1536
atlas=Image.open(data/'Wuzhen.png')
tex=ctx.texture(atlas.size,4,atlas.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes());tex.use(0);tex.filter=(gl.NEAREST,gl.NEAREST)
V=[];I=[];parts={}
for name,(v,ix) in layers.items():
 n=sum(len(a) for a in V);V.append(np.array(v,'f4'));parts[name]=slice(n,n+len(v))
 if name not in ['Water','Creek','Tide','MailReply','LetterEnding','AnswerEnding','OldLampTurn','LateBoat','DayMatch'] and 'Guide' not in name:I.extend(np.array(ix)+n)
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
day=day*(1-em*.65)+base*em*.63
night=night*(1-em*.91)+base*[1.26,1.21,1.09]*em
for name,s in parts.items():
 x,y,z=pos[s].T
 if name in ['OldTrail','BellTiers','TwinRafts','OperaBarge','Arrival']:
  factor=(1+.077*np.sin(x*1.6+z*.3)+.076*np.cos(x*.7-z*1.2)+.031*np.cos(x*4.1+z*1.9))
  day[s]*=factor[:,None];night[s]*=factor[:,None]
 if name=='OldTrail':
  day[s]*=[1.007,1.028,.96]
  edge=np.clip((np.abs(x+6.43+np.maximum(0,-z-1)*.504)-1.67)*.7,0,1)*np.clip((8-z)*.79,0,1)
  edge*=np.clip(.6+.24*np.cos(x*.51+z*.93)+.22*np.sin(x*1.38-z*.93),0,1)
  edge*=np.where(x<0,1,np.minimum(1,np.abs(x-10+z*.31)*.31))
  day[s]*=1-edge[:,None]*[.276,.138,.33]
  mask=np.exp(-((x+6.45+np.maximum(0,-z-1)*.504)**2/4))*.24+np.exp(-((z-12)**2/7))*.19
  night[s]+=mask[:,None]*[.39,.44,.52]
 if name in ['TwinRafts','OperaBarge','MastLoft']:
  night[s]+=np.exp(-((abs(x)-10)**2/36+z**2/11))[:,None]*[.174,.108,.057]
  night[s]+=np.exp(-((x-11)**2/23+(z-11)**2/3.7))[:,None]*[.31,.076,.028]
 if name in ['FestivalPier','FestivalStreet','FestivalRoof','OldLampTurn','LetterEnding','AnswerEnding']:
  day[s]=base[s]*[.98,.96,.89];night[s]=base[s]*(.71+em[s]*.64)+[.045,.024,.019]
 if name in ['RidgeSides','SeaLane']:
  fog=np.clip(np.maximum((z-10)*.066,(abs(x)-19)*.096),0,.91)[:,None]
  day[s]=day[s]*(1-fog)+[.671,.811,.804]*fog
  night[s]=night[s]*(1-fog)+[.081,.18,.265]*fog
 if name=='BellTiers':
  night[s]+=np.clip(.68+.36*np.cos(x*1.53+1),0,1)[:,None]*[.055,.092,.113]
 if name=='MastLoft':
  night[s]+=np.exp(-((x+7)**2/17+(z-10)**2/11))[:,None]*[.095,.122,.162]
  night[s]+=np.maximum(0,(y-3.7)/9)[:,None]*[.24,.104,.051]
 if name=='TwinRafts':
  night[s]+=np.exp(-((abs(x)-8.9)**2/32+(z-3)**2/6.9))[:,None]*[.154,.071,.027]
 if name=='OperaHall':
  night[s]+=base[s]*[.155,.061,.022]
day=day.clip(.014,1.72);night=night.clip(.012,1.67)

def reflect(rgb):
 m=ctx.program(vertex_shader="""#version 330
 in vec3 p;in vec2 uv;in vec3 col;out vec3 c;out vec2 st;out float h;
 void main(){st=uv;c=col;h=p.y;gl_Position=vec4(vec2(p.x,p.z+16.-1.39683*p.y)/42.,p.y/25.,1.);}
 """,fragment_shader="""#version 330
 in vec3 c;in vec2 st;in float h;out vec4 f;uniform sampler2D mm;
 void main(){vec4 t=texture(mm,st);if(t.a<.5||h<.001)discard;f=vec4(t.rgb*c,1.);}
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
for label,rgb0 in ([] if area=='LanternFinale' else [('Dawn',day),('Dusk',night)]):
 dr=label=='Dawn';mir=reflect(rgb0)
 deep=np.clip((-Y-6)*.081,0,1)
 col=np.zeros((size,size,3),np.float32)
 col[:]=[.242,.583,.599] if dr else [.034,.18,.256]
 col-=deep[:,:,None]*([.064,.14,.071] if dr else [.008,.057,.044])
 col+=wave[:,:,None]*([.047,.06,.056] if dr else [.012,.027,.039])
 col+=np.maximum(0,(a*.73+b*.34-1.42))[:,:,None]*([.29,.34,.26] if dr else [.082,.19,.216])
 sparkle=np.clip((.52*np.sin(X*.57+Y*.214)+.37+wave*.29)*np.exp(-((X-1.7)/13)**2),0,1)
 col+=sparkle[:,:,None]*[.041,.062,.071]
 if area=='YanHuiRidge':
  col+=np.array([.007,.072,.008] if dr else [.004,.037,.013])
  col+=np.exp(-(X*X*.17+(Y+1.72)**2*.016))[:,:,None]*([.043,.059,.055] if dr else [.094,.155,.088])
 else:
  col+=np.array([.018,.011,.081] if dr else [.024,.015,.056])
  col+=np.exp(-((X-7.32)**2/143+(Y+6.97)**2/4.81))[:,:,None]*([.046,.156,.058] if dr else [.014,.121,.016])
 # Thin fragmented bands over a softer silhouette
 ref=mir[cc,rr];mask=ref[:,:,3:4]
 col=col*(1-mask*.69)+ref[:,:,:3]*[.51,.53,.56]
 if not dr:
  for x,y,z,L,P,R,G,B in lamps:
   if z>17 or area=='YanHuiRidge' and abs(x)>6:continue
   f=np.exp(-((X-x-.11*a)**2/.142+((Y-z+y*1.41)/1.64)**2))
   col+=((f*(.75+b*.54+a*.52)).clip(0,1.2)*P)[:,:,None]*[.92,.41,.106]
 for x,z in [(-2.16,-6.4),(2,-2),(-22,-5.1),(11,-9.2)]:
  k=np.hypot((X-x)*.87,(Y-z))
  col+=(np.exp(-((k-1.08-.021*a)**2)/.0038)*np.maximum(.2,a*.5+.41))[:,:,None]*[.1,.17,.183]
 Image.fromarray(np.uint8(col.clip(.0,1)*255)[::-1]).save(data/(area+label+'.png'))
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
if lamps:glow('LanternHalo',lamps)
if answers:glow('AnswerHalo',answers)
print(area,len(layers),len(lamps),len(answers))
