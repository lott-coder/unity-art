from mesh import *
import moderngl as gl
from PIL import Image
context=gl.create_standalone_context()
prog=context.program(vertex_shader="""#version 330
in vec3 p,n; uniform vec3 eye,x,y,z;out float lum;out float dist;
void main(){ vec3 d=p-eye;float a=dot(d,z);gl_Position=vec4(dot(d,x)*1.13,dot(d,y)*2.,a*1.0003-.12,a);lum=.25+.5*max(0.,dot(n,normalize(vec3(.6,.9,.3))))+.13*n.y;dist=a;}
""",fragment_shader="""#version 330
in float lum,dist;out vec4 color;
void main(){color=vec4(mix(vec3(lum*.94,lum*.95,lum),vec3(.63,.69,.75),1.-exp(-dist*.009)),1);}
""")
fb=context.simple_framebuffer((640,360));fb.use();context.enable(gl.DEPTH_TEST)
def shot(eye,target):
 z=U(P(target)-eye);x=U(np.cross(Y,z));y=np.cross(z,x)
 for a,b in zip('xyz',[x,y,z]):prog[a].value=tuple(b)
 prog['eye'].value=eye;fb.clear(.72,.77,.83);vao.render()
 return Image.frombytes('RGB',fb.size,fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
im=Image.new('RGB',(1280,1080))
for fallen in [0,1]:
 mats.clear()
 for i,(l,r,n,f,y,*k) in enumerate([[ -21,20,-34,-22,0],[-20,-10,-22,-8,0],[-20,-10,-8,2,0,4],[-20,-10,2,13,4],[-10,5,6,12,4],[5,13,6,12,4,0,4],[13,19,6,12,8],[11,19,-12,6,8],[9,11,-10,-4,8],[-9,9,-16,5,8],[-11,11,48,62,8]]):
  a,b=(k+[0,0])[:2];block('m',((l+r)/2,y+(a+b)/2-.29,(n+f)/2),(r-l,.58,f-n),(b,a))
  if i in (0,3,6,9,10):block('m',((l+r)/2,y-15.5,(n+f)/2),(r-l-.5,30,f-n-.5))
 for x,y,z in [(-15,0,-21),(-15,0,-10),(-15,4,3.7),(15,8,-2),(-6,8,-6)]:
  for a in [-1,1]:
   block('m',(x+a*2.9,y+2,z),(.8,4,3.3));beam('m',(x+a*2.9,y+4,z),(x,y+7,z),.6,2.5)
 for x in [-10,10]:block('m',(x,21,66),(5,42,8))
 block('m',(0,16,67),(17,30,8));hoop('m',(0,22,62),5,.6)
 if fallen:block('m',(0,7.7,8.5),(8,.6,7))
 with move((0,8,12),X,90*fallen):
  block('m',(0,18,.3),(8,36,.6))
  for x in [-3.8,3.8]:
   for z in [-6.4,0]:block('m',(x,18,z),(.6,36,.6))
  for y in range(0,37,9):block('m',(0,y,-6.4),(8,.5,.5))
  turn('m',(-1.8,1.9,-1.4),[(0,1.17),(.45,.9),(2,.66),(2.2,.01)])
 orb('m',(45,28,61),(8,11,9));hoop('m',(45,29,66),12,.8)
 buf=context.buffer(np.vstack([np.c_[p,n][f.ravel()] for p,n,u,f in mats['']['m']]).astype('f4'));vao=context.simple_vertex_array(prog,buf,'p','n')
 shots=[((-15,2.55,-33),(-12,3.2,-16)),((-15,3,-19),(-15,2,-10)),((-13,6.45,9),(-1,7.2,9))] if not fallen else [((12,11,-7),(0,9,-6)),((0,10.6,1),(0,10,15)),((1,10.8,20),(0,10,50))]
 for j,params in enumerate(shots):
  k=3*fallen+j;im.paste(shot(*params),((k%2)*640,k//2*360))
im.save('Review/Blockout.jpg',quality=94)
