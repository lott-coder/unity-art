from coach import *
from PIL import Image,ImageDraw
import moderngl as gl
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
uniform mat4 vp;
in vec3 pos;in vec3 n;in vec4 c;in vec2 uv;out vec2 tex;out vec4 paint;
void main(){
 gl_Position=vp*vec4(pos,1);
 float l=dot(normalize(n),normalize(vec3(.48,.73,.45)));
 paint=vec4(c.rgb*(l>.03?vec3(.88+.13*l):vec3(.56,.62,.80))+.032,c.a);
 tex=uv;
}
""",fragment_shader="""#version 330
in vec4 paint;in vec2 tex;uniform sampler2D stamp;out vec4 res;
void main(){res=paint*texture(stamp,tex);}""")
atlas=Path("源件/YunagiPrint.png")
im=Image.open(atlas).convert("RGB") if atlas.exists() else Image.new("RGB",(16,16),"white")
tex=ctx.texture(im.size,3,im.tobytes());tex.use()
def draw(t,data,angle,pitch,w,height,f):
 fr=ctx.simple_framebuffer((w*2,height*2),components=4,samples=4)
 fr.use();fr.clear(.98,.94,.85,1,depth=1)
 ctx.enable(gl.DEPTH_TEST|gl.BLEND);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
 eye=A([sin(angle)*cos(pitch),sin(pitch),cos(angle)*cos(pitch)])
 right=unit(np.cross(eye,Y));up=unit(np.cross(right,eye))
 vp=np.eye(4);vp[:3,:3]=[right*2*f/w,up*2*f/height,-eye*.08];vp[:3,3]=-vp[:3,:3]@(Y*1.08)
 prog['vp'].write(vp.T.astype('f').tobytes())
 arr=[]
 for part in sorted(data['parts'],key=lambda i:i=='Windows'):
  if part=='Footprint':continue
  for vs,c,uv in data['parts'][part]:
   vs=A(vs)+A(data['origins'].get(part,[0,0,0]))
   N=unit(np.cross(vs[1]-vs[0],vs[2]-vs[0]));alpha=1.
   q=int(c[6:] or '00',16)
   col=A(list(bytes.fromhex(c[:6])))/255
   if q in (20,40,60):col*=A(list(bytes.fromhex([paints[t][0],tops[t][0],'225369'][q//20-1])))/255
   if q==10:col[:]=1;uv=A(uv)+A([(4*t%6)*170,(4*t//6)*80])
   if part=='Windows':
    if N@eye<0:continue
    alpha=.4
   for i in range(1,len(vs)-1):
    for l in (0,i,i+1):arr.append([*vs[l],*N,*col,alpha,0])
    for jj,k0 in enumerate([0,i,i+1]):arr[jj-3][-1:]=list(A(uv[k0])/1024) if part!='Windows' else [.97,.97]
 buf=ctx.buffer(A(arr,'f').tobytes());vao=ctx.vertex_array(prog,[(buf,'3f 3f 4f 2f','pos','n','c','uv')]);vao.render()
 texf=ctx.simple_framebuffer(fr.size);ctx.copy_framebuffer(texf,fr)
 pic=Image.frombytes('RGB',fr.size,texf.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((w,height),Image.Resampling.LANCZOS)
 for o in [buf,vao,fr,texf]:o.release()
 return pic
outp='轮廓' if draft else '细化'
page=Image.new('RGB',(1610,1200));models={}
for t in range(3):
 data=fleet(t);models[types[t]]=data
 print(types[t],{i:sum(len(f[0])-2 for f in g) for i,g in data['parts'].items()})
 for x,an,pii,w in [(0,pi/2,0,750),(750,.86,.30,545),(1295,pi,0,315)]:
  page.paste(draw(t,data,an,pii,w,400,153 if x!=750 else 112),(x,t*400))
page.save('核验/'+outp+'.jpg',quality=94)
Path('核验/fleet.json').write_text(json.dumps(models,separators=(',',':')))

