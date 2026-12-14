import form as f
from form import V,np,sys,cos,sin,radians,names
import moderngl as gl
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter,maximum_filter
sys.argv.append('ink')
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
in vec3 pt; in vec2 uv; in vec3 n;
uniform mat3 rot; uniform vec3 focus; uniform float w,aspect,pers;
out vec2 v; out vec3 N;
void main(){vec3 p=rot*(pt-focus)/w; gl_Position=vec4(p.x*2,p.y*2*aspect,-p.z*.26,1.-pers*p.z);v=uv;N=rot*n;}""",fragment_shader="""#version 330
in vec2 v;in vec3 N;out vec4 o;uniform sampler2D col;
void main(){vec3 n=normalize(N);float l=dot(n,normalize(vec3(-.52,.81,.55)));
vec3 c=texture(col,v).rgb;
float b=smoothstep(-.32,.42,l);c*=mix(vec3(.61,.62,.74),vec3(1.1,1.04,.96),b);
c+=vec3(.13,.075,.052)*pow(max(l,0.),4.)+vec3(.21,.24,.22)*pow(1.-abs(n.z),3.);
o=vec4(c,1);}""")
tex=ctx.texture((2048,2048),3,Image.open('源件/Hearth.png').transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes());tex.build_mipmaps();tex.use()
def compileArt(i):
 global sets
 f.run(i);sets={}
 for name,P in f.parts.items():
  arr=[]
  for b,v,ix,uv in P:
   tri=v[ix];nn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);N=np.zeros_like(v)
   for l in range(3):np.add.at(N,ix[:,l],nn)
   arr.append(np.hstack((v,uv,f.unit(N)))[ix.ravel()])
  buf=ctx.buffer(np.concatenate(arr).astype('f').tobytes());sets[name]=ctx.vertex_array(prog,[(buf,'3f 2f 3f','pt','uv','n')])
def draw(a,e,focus,w,size,mode=0,pers=0,ss=1.45):
 x,y=[int(q*ss) for q in size];a=radians(a);e=radians(e)
 rot=V([[cos(a),-sin(a),0],[-sin(e)*sin(a),-sin(e)*cos(a),cos(e)],[cos(e)*sin(a),cos(e)*cos(a),sin(e)]])
 prog['rot'].write(rot.T.astype('f').tobytes());prog['w'].value=w;prog['focus'].value=focus;prog['aspect'].value=x/y;prog['pers'].value=pers
 frame=ctx.simple_framebuffer((x,y));frame.use();frame.clear(.96,.934,.876,1);ctx.enable(gl.DEPTH_TEST)
 for name,obj in sets.items():
  if name=='BodyArt' or (mode==1 and name=='Spring') or (mode!=1 and (name.startswith('Shell') or name==['AntlerFrost','','Cracked'][mode])):obj.render()
 rgb=np.frombuffer(frame.read(components=3),dtype='u1').reshape(y,x,3)[::-1].astype('f')
 z=np.frombuffer(frame.read(attachment=-1,components=1,dtype='f4'),dtype='f').reshape(y,x)[::-1].copy();frame.release()
 mask=z<.99;z[~mask]=.675
 # ink line and pigment pooling
 rng=np.random.default_rng(4)
 shade=np.zeros_like(z)
 for rad in (2,6,16,33):
  d=gaussian_filter(np.minimum(z,.58),rad)
  shade+=np.clip((z-d)*x/(rad*.259),0,.8)*.112
 edge=np.maximum(0,maximum_filter(z,3)-z);line=np.clip(edge*x*1.8-.47,0,1)
 sharp=np.clip((maximum_filter(z,5)-z)*x*.41-.54,0,1)
 rgb*=1-(shade+.25*line+.15*sharp)[:,:,None];rgb+=rng.normal(0,3,z.shape)[:,:,None]
 rgb[~mask]=[245,238,223]
 return Image.fromarray(rgb.clip(0,255).astype('uint8')).resize(size,Image.Resampling.LANCZOS)
def label(d,pos,t,size=31,c='#263c49',bold=False):
 d.text(pos,t,font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size),fill=c)
def sheet(i):
 compileArt(i);W=[1.56,2.29,2.64,4.18,6.34,4.2][i];z=[.55,.781,.609,1.122,1.1,1.716][i];focus=(0,-.37 if i==4 else 0,z)
 hero=(32,34 if i==4 else 17); title=['寒团','雪雀','壳獾','石背狛','断线鸢','霜冠鹿'][i]
 detail=[[(.17,.4,.524,.754),(-.215,.1,.859,.69)],[(.143,.347,.802,.597),(.53,-.174,.87,1.04)],[(.21,.682,.74,.88),(.32,-.21,.76,1.08)],[(.32,1.107,1.125,1.62),(.42,-.43,1.42,1.8)],[(.13,.793,1.29,1.75),(-1.56,-.19,1.46,1.67)],[(.19,.687,2.32,1.48),(.243,.48,.242,1.04)]][i]
 notes=[['眼睑与鼻褶  /  腮红压绒','耳心与杏花  /  后披三层绒'],['眉羽与喙缝  /  颊斑','覆羽压住飞羽  /  露出羽轴'],['贯眼深纹  /  乳白短吻','鳞片叠搭  /  霜下留金缝'],['卷鬃与长须  /  杏花额心','石入鞍褥  /  三股绳压毛'],['纸燕脸谱  /  燕喙下系绣结','竹肋托纸  /  缺口留线脚'],['枝角起根  /  内耳短绒与白颈','腕骨收细  /  悬蹄与分趾负重']][i]
 out=Image.new('RGB',(2760,2230),'#f5eedf');d=ImageDraw.Draw(out)
 label(d,(61,39),'驮春记    /    山野异灵志      '+str(i+1).zfill(2),35,'#91553c',True)
 label(d,(65,126),title,79,bold=True);label(d,(238,152) if i!=3 and i!=4 and i!=5 else (348,152),[' ·  雪下团绒',' ·  衔霜羽',' ·  叠甲',' ·  杏溪埠',' ·  风筝垭',' ·  冻星台'][i],39)
 for j,c in enumerate(['#223447','#3c8490','#96cace','#f4cb83','#cf4e3d','#723b3a']):d.ellipse((2272+j*68,73,2320+j*68,121),c)
 d.line((62,242,2696,242),'#ab8f70',3)
 for j in range(2):
  out.paste(draw(*((-39,35) if j and i<2 else hero),focus,W*1.092,(940,842),j,.193),(j*924,278))
  label(d,(66+924*j,261),(['警觉姿态','无壳本体','覆壳','覆壳','覆壳','覆壳'][i] if not j else ('净化' if i>=3 else '本体细节')),32,'#994e39',True)
 for j,(x,y,h,w) in enumerate(detail):
  crop=draw(39 if not j else (-27 if i==0 else 107 if i!=4 else -28),(-58 if i==4 and j else 14),(x,y,h),w,(782,390),1 if j else 0)
  out.paste(crop,(1904,268+j*447));label(d,(1907,660+j*447),notes[j],26)
 for j,a in enumerate((0,90,180)):
  img=draw(a,0,focus,W,(897,814),0);out.paste(img,(29+902*j,1227));img.save('设定/'+names[i]+str(j)+'.png')
  label(d,(63+902*j,1194),['正面','侧面','背面'][j],30,'#97543d',True)
 d.line((62,1165,2696,1165),'#ab8f70',2);d.line((62,2064,2696,2064),'#ab8f70',2)
 label(d,(68,2102),['耳根后折，四肢收进披绒，短暂停住才起扑。','提翼时两侧飞羽打开，尖喙先向下压。','甲棱由前片压后片，前掌摊开贴地，背线指向冲路。','河卵石下压鞍褥，边毛被挤出。前冲压眉，震圈抬掌。','竹骨从燕喉下方向两侧分力。尾绸打结，左翼下缘留破口。','角内生木，外覆薄冰。霜线裂开时保留完整枝心，低头能看见分杈。'][i],32)
 out.save('设定/'+names[i]+'.jpg',quality=96);out.resize((1035,836)).save('设定/'+names[i]+'_proof.jpg',quality=91)
if __name__=='__main__':
 for i in [5,4,3,2,1,0]:sheet(i)

