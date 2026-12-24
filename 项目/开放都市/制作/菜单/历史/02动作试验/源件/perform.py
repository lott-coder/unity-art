"""Baked perspective passes using the existing 27 bone mesh. All units cm, degrees."""
import os,json,sys,zipfile,subprocess
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator as Key
from PIL import Image,ImageDraw
import moderngl as gl
here=Path(__file__).resolve().parent
temp=Path(os.environ['TEMP'])/'cy-pause-art-1224'/'actor'
temp.mkdir(parents=True,exist_ok=True)
if not (temp/'cut.json').exists():
 with zipfile.ZipFile(here.parents[1]/'角色与动作/源件/离线制作.zip') as z:z.extractall(temp)
 for file in ['face.py','cut.py']:subprocess.run([sys.executable,'-B',file],cwd=temp,check=True)
os.chdir(temp);sys.path.insert(0,str(temp))
import stride as st
from cut import X,Y,Z
out=here/'动作帧';out.mkdir(exist_ok=True)
stats=here.parent/'核验/倒影'
vs=np.float32(st.vs)
weights=np.zeros((len(vs),27),'f')
for k,ws in enumerate(st.ws):
 for name,w in ws.items():weights[k,list(st.bones).index(name)]=w
indices=[];tex=[];inks=[]
for face,uv,tag in zip(st.fs,st.uv,st.tags):
 for i in range(1,len(face)-1):
  for j in [0,i,i+1]:
   idx=face[j];x,y=uv[j];cl='face' if x<.75 else st.palette[round((x*1024-800)/64)+4*int((1-y)*8)]
   ink=1 if cl in ['sun','sun2','sun3','ivory','skin','skin2','skin3','sock','bone','face'] else 0
   if tag=='Sleeves' and cl=='ivory' or tag=='Hood' and cl in ('sun3','sun2') or cl in ('red','red2'):ink=2
   if tag=='Tail':ink=0
   if tag=='Finish' and cl=='sun3':ink=2
   if cl=='face':ink=3
   indices.append(idx);tex.append((x,y));inks.append(ink)
ix=np.array(indices)
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
in vec3 p; in vec2 u; in float tone;
out vec2 uv;out float f;
void main(){gl_Position=vec4(p.xy,p.z*.002,1.);uv=u;f=tone;}
""",fragment_shader="""#version 330
in vec2 uv;in float f;
out vec4 color;uniform sampler2D dye;
void main(){
 vec3 ink=vec3(27,23,64)/255.;vec3 red=vec3(255,69,30)/255.;vec3 paper=vec3(255,252,248)/255.;
 vec3 c=f<.5?ink:f<1.5?paper:red;
 if(f>2.5){vec3 d=texture(dye,uv).rgb; c=d.r<.54?ink:(d.g<.56?red:paper);}
 color=vec4(c,1);
}""")
img=Image.open('CenYe_Dye.png').convert('RGB').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
texture=ctx.texture(img.size,3,img.tobytes());texture.use(0)
buf=ctx.buffer(reserve=len(ix)*24);attrs=np.float32(np.c_[tex,inks])
vao=ctx.vertex_array(prog,[(buf,'3f 2f 1f','p','u','tone')])
ctx.enable(gl.DEPTH_TEST)
size=608; target=ctx.simple_framebuffer((size*2,size*2),components=4)
# pitch of the legs and the camera counter-rotate. The twisted arms use different local timing.
plunge=[0,0,92,10,36,-19,7,18,27,68,-9,14,-24,15,19,-94,-144,59,11,31,20,47,-104,-149,26]
vault=[0,1,96,2,39,18,4,24,12,82,6,11,59,35,75,79,67,52,13,-39,67,13,-83,-137,31]
brace=[0,0,60,-10,61,-4,4,25,-3,56,12,12,60,3,48,117,102,28,18,-22,3,0,-21,-39,17]
curl=[0,0,74,-14,51,-15,7,4,25,77,4,12,-26,58,49,-51,-125,29,18,23,44,56,-36,-116,27]
reach=[0,0,97,0,3,15,0,8,-12,39,13,15,-48,26,18,-94,-141,68,12,59,32,74,72,61,46]
snap=[0,1,76,7,39,-28,12,-7,17,55,-13,16,28,42,72,-37,-90,32,12,-33,2,15,83,-17,29]
step=st.gait(6,True)
# Pose, view yaw, elevation, screen roll, camera distance
A=[*plunge,-35,18,-98,169]
B=[*vault,-70,9,-23,193]
C=[*brace,-46,13,-5,174]
T=[*st.idlepose(0),-54,0,0,440]
def k(p,yaw,pitch,roll,dist):return [*p,yaw,pitch,roll,dist]
paths={
 'RD':[A,k(curl,-85,-22,-68,265),k(st.high,-128,18,-31,300),k(reach,-81,2,-26,244),B],
 'DR':[B,k(snap,-105,-10,-19,246),k(curl,-216,31,-58,268),k(st.runPeak,-315,5,-107,215),[*plunge,-395,18,-98,169]],
 'DC':[B,k(st.high,-116,7,-9,221),k(reach,-241,34,21,310),k(curl,-330,2,7,268),[*brace,-406,13,-5,174]],
 'CD':[C,k(snap,-60,7,-12,243),k(st.high,-88,16,-36,197),k(st.runPeak,-104,3,-19,270),B],
 'RC':[A,k(st.high,-45,-16,-90,281),k(curl,-104,26,-64,248),k(reach,-66,0,-14,202),C],
 'CR':[C,k(st.launch,-103,-6,-16,195),k(reach,-217,23,-46,305),k(st.high,-299,7,-82,267),[*plunge,-395,18,-98,169]],
 'DT':[B,k(st.high,-76,-9,-7,250),k(st.runPeak,-90,-2,1,275),k(st.sink,-65,0,0,362),T],
 'TD':[T,k(st.crouch,-55,0,0,380),k(st.launch,-80,3,-8,337),k(st.high,-102,-7,-11,280),B],
 'In':[k(st.idlepose(0),153,10,4,340),k(st.launch,115,-4,-20,256),k(curl,71,-14,-43,236),k(reach,25,-15,-85,223),A]
}
def render(route,t):
 q=Key([0,.22,.47,.78,1],np.array(paths[route]))(t)
 v=q[:-4]
 m=st.getpose(v)
 # During the arc extend the grip; don't let the crouch clench the fingers.
 for side in ('.L','.R'):
  j=list(st.bones).index('Grip'+side);h=list(st.bones).index('Hand'+side)
  Q=m[h,:,:3];m[j,:,:3]=Q;m[j,:,3]=m[h,:,3]
 a=weights@np.float32(m.reshape(27,12))
 pos=np.einsum('ijk,ik->ij',a.reshape(-1,3,4),np.c_[vs,np.ones(len(vs),'f')])
 yaw,pitch,roll,d=q[-4:]
 turn=Y(roll)@X(pitch)@Z(yaw)
 xyz=(pos-v[:3])@turn.T
 jj=np.array([m[j,:,:3]@st.head[n]+m[j,:,3] for j,n in enumerate(st.bones)])
 joints=(jj-v[:3])@turn.T
 def project(v):return v[:,[0,2]]*d/(d+v[:,1:2])
 pp=project(xyz);jk=project(joints)
 center=(pp.max(0)+pp.min(0))*.5
 radius=max(abs(pp-center).max(),62)*1.055
 buf.write(np.float32(np.c_[((pp-center)/radius)[ix],xyz[ix,1],attrs]).tobytes())
 target.use();target.clear(0,0,0,0);vao.render()
 im=Image.frombytes('RGBA',target.size,target.read(components=4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 im=im.resize((size,size),Image.Resampling.LANCZOS)
 j={n:[round(x,3),round(-y,3)] for n,(x,y) in zip(st.bones,jk)}
 return im,dict(center=[float(center[0]),float(-center[1])],r=float(radius),bones=j)
def bake():
 info={};cover=Image.new('RGB',(1400,180*len(paths)),'#685dc0')
 for q,route in enumerate(paths):
  for i in range(15):
   f=f'{route}{i:02d}';im,meta=render(route,i/14)
   if i%2==0:
    small=im.resize((175,175));cover.paste(small,(175*(i//2),q*180),small)
   im.save(out/(f+'.png'));info[f]=meta
 (out/'Projection.json').write_text(json.dumps(info),encoding='utf8')
 cover.save(stats/'flight.png')
if __name__=='__main__':bake()

