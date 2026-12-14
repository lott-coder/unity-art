from clay import *
import moderngl as gl
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
in vec3 p; in vec3 n; in vec2 u;
uniform mat4 view;out vec3 normal;out vec2 uv;
void main(){gl_Position=view*vec4(p,1);normal=n;uv=u;}
""",fragment_shader="""#version 330
in vec3 normal;in vec2 uv;out vec4 col;
void main(){float k=0.58+.34*dot(normalize(normal),normalize(vec3(.37,.8,-.42)));col=vec4(vec3(.92,.99,1)*k,1);}
""")
def check(i,tag='Grey'):
 k=names[i]+tag;desc=json.loads((temp/(k+'.json')).read_text('utf8'));B=(temp/(k+'.dat')).read_bytes()
 vs=[];fs=[];m=0
 for node,(offset,n,t) in desc['meshes'].items():
  if node.startswith(('Winter','Spring')):continue
  v=np.frombuffer(B,np.float32,n*8,offset).reshape(-1,8).copy();f=np.frombuffer(B,np.int32,t,offset+n*32)
  for j in reversed(range(len(node.split('/')))):
   p,a,*_=desc['nodes']['/'.join(node.split('/')[:j+1])]
   v[:,:3]=v[:,:3]@rot(a).T+p;v[:,3:6]=v[:,3:6]@rot(a).T
  vs.append(v);fs.append(f+m);m+=len(v)
 vao=ctx.vertex_array(prog,[(ctx.buffer(np.vstack(vs)),'3f 3f 2f','p','n','u')],ctx.buffer(np.hstack(fs)),skip_errors=True)
 sheet=Image.new('RGB',(1920,1350))
 fbo=ctx.simple_framebuffer((960,540));fbo.use();ctx.enable(gl.DEPTH_TEST|gl.CULL_FACE);ctx.front_face='cw'
 for l,(name,p,target,fov) in enumerate(desc['cameras']):
  ctx.clear(.71,.773,.813,1)
  R=pose(V(target)-p);
  if name=="Plan":R=rot([-1.04,1.36,0][i])@rot(pi*.5,X)
  T=np.eye(4);T[:3,:3]=R.T;T[:3,3]=-R.T@p
  P=np.eye(4);s=-1/fov if fov<0 else 1/tan(radians(fov)*.5);P[0,0]=s*9/16;P[1,1]=s
  if fov>0:P[3]=[0,0,1,0];P[2]=[0,0,1.001,-.12]
  else:P[2]=[0,0,.01,-1]
  prog['view'].write((P@T).astype('f').T.copy());vao.render()
  im=Image.frombytes('RGB',(960,540),fbo.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  if l>=10:im.save('预览/'+k+name+'.jpg')
  sheet.paste(im.resize((480,270)),(480*(l%4),270*(l//4)))
 sheet.resize((1280,900)).save('预览/'+k+'.jpg',quality=92)
if __name__=='__main__':
 for i in range(3):check(i)

