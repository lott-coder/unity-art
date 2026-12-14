import bpy,os,pickle,numpy as np,math,mathutils,struct
from mathutils import Vector,Quaternion
from math import pi
D=bpy.data;sc=bpy.context.scene
if bpy.context.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
for o in list(sc.objects):D.objects.remove(o,do_unlink=True)
for c in list(D.collections):D.collections.remove(c)
bpy.ops.outliner.orphans_purge(do_recursive=True)
src=lambda f:os.path.join(root,'源件',f)
out=lambda f:bpy.path.abspath('//exports/'+f)
mat=D.materials.new('Hearth | lacquer silk and fleece');mat.use_nodes=True;nt=mat.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
img=nt.nodes.new('ShaderNodeTexImage');img.location=(-650,180);img.image=D.images.load(src('Hearth.png'));img.image.pack();nt.links.new(img.outputs[0],bs.inputs[0])
names=['Hantuan','Xueque','Keguan','Shibei','Duanxian','Shuangguan']
width=[1.56,2.29,2.64,4.18,6.34,4.2];height=[.55,.781,.609,1.122,1.1,1.716]
rigs=[]
def put(c,n,data):
 o=D.objects.new(n,data);c.objects.link(o);return o
def build(i):
 name=names[i];P,B,L=pickle.load(open(src(name+'.meshdata'),'rb'))
 c=D.collections.new(name);sc.collection.children.link(c)
 ar=D.armatures.new(name+'Skeleton');rig=put(c,name,ar);rigs.append(rig);rig.location.x=(i-2.5)*6;ar.display_type='STICK';bpy.context.view_layer.objects.active=rig
 bpy.ops.object.mode_set(mode='EDIT')
 for n,(par,pos) in B.items():
  ed=ar.edit_bones.new(n);ed.head=pos;ed.tail=pos+[0,.114,0]
  if par:ed.parent=ar.edit_bones[par]
 bpy.ops.object.mode_set(mode='OBJECT')
 if not block:
  file=open(out(name+'.loom'),'wb')
  def nums(*a):file.write(struct.pack('<'+'i'*len(a),*a))
  def word(s):nums(len(s));file.write(s.encode('ascii'))
  nums(len(B))
  for n,(par,pos) in B.items():
   word(n);nums(list(B).index(par) if par else -1);file.write(pos.astype('<f').tobytes())
  nums(len(P))
 for group,parts in P.items():
  verts=[];faces=[];uvs=[];weights=[];base=0
  for b,v,f,uv in parts:
   verts.append(v);faces.append(f+base);base+=len(v);uvs.append(uv);weights.extend([list(B).index(b)]*len(v))
  v=np.concatenate(verts);f=np.concatenate(faces);uv=np.concatenate(uvs);weight=np.asarray(weights,'i')
  m=D.meshes.new(name+'_'+group);ob=put(c,m.name,m);ob.parent=rig
  m.from_pydata(v.tolist(),[],f.tolist());m.update()
  uvlay=m.uv_layers.new(name='Hearth');uvlay.data.foreach_set('uv',uv[f.ravel()].ravel())
  m.polygons.foreach_set('use_smooth',np.ones(len(f),bool));m.materials.append(mat)
  for j,n in enumerate(B.keys()):
   if (weight==j).any():ob.vertex_groups.new(name=n).add(np.where(weight==j)[0].tolist(),1,'REPLACE')
  mod=ob.modifiers.new('Deform','ARMATURE');mod.object=rig
  if group in ['Spring','Cracked']:ob.hide_render=True;ob.hide_set(True)
  if not block:
   word(group);nums(len(v),len(f)*3)
   normals=np.zeros(len(v)*3,'f');m.vertices.foreach_get('normal',normals)
   file.write(np.column_stack([v,normals.reshape(-1,3),uv]).astype('<f').tobytes());file.write(weight.tobytes());file.write(f.astype('<i').tobytes())
 if not block:file.close()
 ref=D.collections.new(name+'_Guides');c.children.link(ref);ref.hide_render=True
 for j in range(3):
  o=put(ref,name+'_Guide'+str(j),None);o.empty_display_type='IMAGE';o.data=D.images.load(os.path.join(root,'设定',name+str(j)+'.png'));o.data.pack()
  o.empty_display_size=width[i];o.color[3]=.41;o.use_empty_image_alpha=True;o.empty_image_depth='BACK';o.location=(rig.location.x,(-.37 if i==4 else 0),height[i])
  o.rotation_euler=(pi/2,0,[pi,pi/2,0][j]);o.scale.x=-1
 ref.hide_viewport=True
for i in range(6):build(i)
cam=put(sc.collection,'Orthographic',D.cameras.new('Ortho'));sc.camera=cam;cam.data.type='ORTHO';sc.render.resolution_percentage=100
sc.render.engine='BLENDER_WORKBENCH';sh=sc.display.shading;sh.light='STUDIO';sh.color_type='TEXTURE';sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_specular_highlight=False
sc.display.render_aa='FXAA';sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
def pose(i,a,e):
 sc.render.resolution_x=448;sc.render.resolution_y=407
 center=Vector((rigs[i].location.x,-.37 if i==4 else 0,height[i]));off=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))
 cam.location=center+off*10;cam.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width[i]
def review():
 for i in range(6):
  for k,n in enumerate(names):D.collections[n].hide_render=k!=i
  for j,(a,e) in enumerate([(0,0),(90,0),(180,0),(36,23)]):
   pose(i,math.radians(a),math.radians(e))
   sc.render.filepath=out(('block' if block else 'final')+str(i)+str(j)+'.png')
   bpy.ops.render.render(write_still=True)
 for n in names:D.collections[n].hide_render=False
pose(5,.6,.34)
print('prepared',len(sc.objects))

