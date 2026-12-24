import moderngl as gl, numpy as np,sys,pickle
from PIL import Image
from math import *
ctx=gl.create_standalone_context()
ctx.enable(gl.DEPTH_TEST)
gray='gray' in sys.argv
data=pickle.load(open('核验/data.bin','rb'))
def unit(v):return np.array(v)/np.linalg.norm(v)
def view(pos,d,up=(0,1,0)):
 v=unit(d);s=unit(np.cross(up,v));b=np.cross(v,s)
 mat=np.eye(4);mat[:3,:3]=[s,b,-v];mat[:3,3]=-mat[:3,:3]@pos;return mat
def cam(pos,d,angle=54):
 h=1/tan(angle*pi/360);return np.array([[h*9/16,0,0,0],[0,h,0,0],[0,0,-1.0003,-.13],[0,0,-1,0]])@view(pos,d)
sun=unit([-.775,.38,-.54]);center=np.array([0,6,20])
M=np.diag([1/59,1/45,-1/117,1])@view(center,-sun)
def convert(g):
 n,p,uv,c=g;start=np.cumsum(n)-n
 I=np.concatenate([start[:,None]+[0,1,2],start[n==4,None]+[0,2,3]])
 pc=p[start];norm=np.cross(p[start+1]-pc,p[start+2]-pc)
 norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-10)
 return np.column_stack((p,np.repeat(norm,n,axis=0),uv,np.repeat(c/255,n,axis=0)))[I].astype('f').reshape(-1,12)
arr=np.concatenate([convert(g) for k,g in data.items() if 'Sky' not in k])
vbo=ctx.buffer(arr)
masks=pickle.load(open('核验/category.bin','rb'))
def signal(k,g):
 n=g[0];start=np.cumsum(n)-n
 I=np.concatenate([start[:,None]+[0,1,2],start[n==4,None]+[0,2,3]])
 return np.repeat((masks[k]==8).astype('f'),n)[I].ravel()
mask=ctx.buffer(np.concatenate([signal(k,g) for k,g in data.items() if 'Sky' not in k]))
leaves=ctx.texture((1024,1024),4,Image.open('源件/Ginkgo.png').transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
leaves.use(location=0)
prog=ctx.program(vertex_shader="""#version 330
in vec3 p;in vec2 st;in float mask;out vec3 coord;uniform mat4 m; void main(){gl_Position=m*vec4(p,1);coord=vec3(st,mask);}
""",fragment_shader="""#version 330
in vec3 coord;uniform sampler2D birds;out vec4 o;void main(){if(coord.z>.5 && texture(birds,coord.xy).a<.47)discard;o=vec4(1);}
""")
def mat(prog,key,m):prog[key].write(m.T.astype('f').tobytes())
mat(prog,'m',M)
N=4096
depth=ctx.depth_texture((N,N));depth.compare_func='';depth.filter=(gl.NEAREST,gl.NEAREST)
fb=ctx.framebuffer(depth_attachment=depth);fb.use();fb.clear()
ctx.vertex_array(prog,[(vbo,'3f 12x 2f 16x','p','st'),(mask,'1f','mask')]).render()
if not gray:
 dd=np.frombuffer(depth.read(),np.float32).reshape(N,N)
 sp=np.rint(dd*65535).astype('uint16')
 Image.fromarray(np.stack([sp>>8,sp%256,sp*0],2).astype('uint8')[::-1]).save('源件/EveningDepth.png',compress_level=2)
prog=ctx.program(vertex_shader="""#version 330
in vec3 p,n;in vec2 uv;in vec4 c;uniform mat4 m;
out vec3 v,N;out vec4 color;out vec2 st;
void main(){v=p;N=n;color=c;st=uv;gl_Position=m*vec4(p,1);}
""",fragment_shader="""#version 330
in vec3 v,N;in vec4 color;in vec2 st;uniform mat4 sm;uniform vec3 eye,sun;
uniform sampler2D shadow,atlas,sky,paving,book;uniform int mono;
out vec4 o;
void main(){
vec3 ray=normalize(v-eye);float dist=length(v-eye);
float glint=max(0.,dot(ray,sun));vec3 mist=mix(vec3(.98,.69,.63),vec3(1.,.86,.57),pow(glint,5.));
if(color.a>.99&&mono==0){o=texture(sky,st);return;}
float nl=dot(N,sun);
vec3 q=(sm*vec4(v+N*.037,1.)).xyz*.5+.5;
float lit=step(.04,nl)*step(q.z-.00021,texture(shadow,q.xy).r);
vec3 al=texture(atlas,st).rgb*color.rgb;
if(st.x>1.5)al=texture(book,st).rgb*color.rgb; if(st.x>4.5)al=texture(paving,st).rgb*color.rgb;
if(mono>0)al=vec3(.72);
vec3 c=al*(vec3(.46,.51,.7)+.093*N.y)+vec3(.064,.043,.096);
c=mix(c,al*vec3(1.15,.96,.74)*(.89+.23*nl)+vec3(.075,.032,.026),lit);
c=mix(c,al*1.075,color.a);
float fog=1.-exp(-.0087*max(0.,dist-8.));
c=mix(c,mist,fog)+vec3(.31,.139,.056)*pow(glint,14.)+vec3(.34,.25,.11)*pow(glint,86.);
o=vec4(c,1);}
""")
vao=ctx.vertex_array(prog,[(vbo,'3f 3f 2f 4f','p','n','uv','c')])
if not gray:
 vs=ctx.buffer(convert(data['Sky']));skyvao=ctx.vertex_array(prog,[(vs,'3f 3f 2f 4f','p','n','uv','c')])
depth.use(0);tex=[]
for i,(nm,fn) in enumerate([('atlas','Shopprint'),('sky','Apricot'),('paving','Pavers'),('book','InteriorPrint')],1):
 im=Image.new('RGB',(2,2),'white') if gray else Image.open('源件/'+fn+'.png').convert('RGB').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 if not gray and nm=='sky':im=im.crop((0,0,2048,1024))
 t=ctx.texture(im.size,3,im.tobytes());tex.append(t);t.build_mipmaps();t.anisotropy=4;t.use(i);prog[nm]=i
prog['mono']=int(gray);mat(prog,'sm',M);prog['sun']=tuple(sun)
size=(1280,720) if gray else (1920,1080)
fb=ctx.simple_framebuffer(size);fb.use()
def render(pos,d):
 fb.clear(.96,.81,.74,1);mat(prog,'m',cam(pos,d));prog['eye']=tuple(pos)
 if not gray:skyvao.render()
 vao.render()
 return Image.frombytes('RGB',size,fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def follow(x,y,z,yaw,pitch=12):
 a,b=radians(yaw),radians(pitch);d=np.array([sin(a)*cos(b),-sin(b),cos(a)*cos(b)])
 return render(np.array([x,y+1.38,z])-4.25*d,d)
shots=[(0,2.3,-6,180,5),(0,2.3,-11,180,1),(-3,2.26,-17,-90,5),(-12,2.2,-18,180,0),(-12,2.15,-24,90,-13),(11,9.8,-23,0,3),(12,9.8,-17,-75,4),(-8.3,2.18,-.3,0,4),(-4,2.1,38.85,270,4),(-10,2.2,30.6,180,3),(-16.4,2.26,15,0,2),(0,2.26,12,0,3)]
sheet=Image.new('RGB',(1320,992))
for j,(x,y,z,yaw,pit) in enumerate(shots):
 a,b=radians(yaw),radians(pit);d=np.array([sin(a)*cos(b),-sin(b),cos(a)*cos(b)])
 pic=render(np.array([x,y,z]),d);sheet.paste(pic.resize((440,248)),(j%3*440,j//3*248))
sheet.save('核验/'+('灰模' if gray else '环视')+'.jpg',quality=94)
