from form import *
import pickle,moderngl as mg
ctx=mg.create_standalone_context()
vs="""#version 330
in vec3 p; in vec3 normal; in vec2 uv; in float em;
uniform mat4 view; uniform mat3 rot; out vec2 coord; out vec3 nor; out float emission;
void main(){gl_Position=view*vec4(p,1);coord=uv;nor=rot*normal;emission=em;}
"""
fs="""#version 330
in vec2 coord; in vec3 nor; in float emission; uniform sampler2D color;
out vec4 fragColor;
void main(){
vec3 n=normalize(nor);
float l=dot(n,normalize(vec3(-.52,-.75,.81)));
float side=dot(n,normalize(vec3(.8,.35,.56)));
vec3 base=texture(color,coord).rgb;
vec3 lum=mix(vec3(.72,.75,.85),vec3(1.,.99,.993),smoothstep(.115,.19,l)*.76+.24*max(l,0));
vec3 rim=vec3(.18,.28,.31)*smoothstep(.68,.95,side)*(.2+.8*smoothstep(-.6,0.,n.y));
fragColor=vec4(base*lum+rim+base*.26*emission,1.);
}
"""
prog=ctx.program(vertex_shader=vs,fragment_shader=fs);im=Image.open(out/'CC_Colors.png').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
tex=ctx.texture(im.size,3,im.tobytes());tex.use(0);tex.build_mipmaps()
ctx.enable(mg.DEPTH_TEST|mg.CULL_FACE)
class Studio:
 def __init__(self,key='studio'):
  self.bones,parts=pickle.load(open(out/(key+'.pkl'),'rb'));b=list(self.bones)
  length=sum(len(v[0]) for v in parts.values())
  self.weights=np.zeros((length,4),np.float32);self.index=np.zeros((length,4),np.int32)
  data=np.zeros((length,9),np.float32);indices=[];i=0
  for nm,(p,f,uv,w,mat) in parts.items():
   j=i+len(p);P=A(p);F=A(f);fn=cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
   N=np.zeros_like(P)
   for h in range(3):np.add.at(N,F[:,h],unit(fn))
   data[i:j,:3]=P;data[i:j,3:6]=unit(N);data[i:j,6:8]=uv;data[F[:,0]+i,8]=mat
   indices.append(F+i)
   for ii,row in enumerate(w):
    for jj,(key,t) in enumerate(row.items()):self.weights[ii+i,jj]=t;self.index[ii+i,jj]=b.index(key)
   i=j
  ibo=ctx.buffer(np.vstack(indices).astype('i4').tobytes());self.data=data
  self.buf=ctx.buffer(data.tobytes());self.vao=ctx.vertex_array(prog,[(self.buf,'3f 3f 2f 1f','p','normal','uv','em')],ibo)
  self.fb={}
 def pose(self,m):
  blend=np.zeros((len(self.data),3,4),np.float32)
  for j in range(4):blend+=m[self.index[:,j],:3]*self.weights[:,j,None,None]
  d=self.data.copy()
  d[:,:3]=np.einsum('nij,nj->ni',blend[:,:,:3],d[:,:3])+blend[:,:,3]
  d[:,3:6]=np.einsum('nij,nj->ni',blend[:,:,:3],d[:,3:6]);self.buf.write(d.tobytes())
 def snap(self,angle=0,z=85,h=184,w=112,size=920,tilt=0,x=0,y=0,ss=2):
  dims=(int(size*w/h),size);big=tuple(ss*i for i in dims)
  if big not in self.fb:self.fb[big]=ctx.simple_framebuffer(big)
  f=self.fb[big];f.use();ctx.clear(.79,.85,.89,1,depth=1)
  rot=R(tilt)@R(z=-angle)
  view=np.eye(4);view[:3,:3]=np.diag([2/w,2/h,.001])@rot[[0,2,1]];view[:3,3]=-view[:3,:3]@[x,y,z]
  prog['view'].write(view.T.astype('f4').tobytes());prog['rot'].write(rot.T.astype('f4').tobytes())
  self.vao.render();a=Image.frombytes('RGB',big,f.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  return a.resize(dims,Image.Resampling.LANCZOS) if ss>1 else a
def join(images,n):
 w,h=images[0].size;im=Image.new('RGB',(w*n,h*((len(images)+n-1)//n)),(201,217,227))
 for i,a in enumerate(images):im.paste(a,(w*(i%n),h*(i//n)))
 return im
if __name__=='__main__':
 st=Studio()
 if 'face' in sys.argv:join([st.snap(ang,157,35,31,540) for ang in (0,34,83,-31,128,180)],3).save('FaceCheck.png')
 else:join([st.snap(ang,85,184,112,750) for ang in (0,48,90,180)],4).save('TurnCheck.png')
