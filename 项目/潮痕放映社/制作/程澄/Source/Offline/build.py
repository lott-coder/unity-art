import bpy,pickle,numpy as np,os,math
from mathutils import Matrix,Vector,Quaternion
from collections import defaultdict
if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
for o in bpy.context.scene.objects:o.hide_set(False)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
for lib in [bpy.data.objects,bpy.data.meshes,bpy.data.armatures,bpy.data.actions,bpy.data.materials,bpy.data.images,bpy.data.cameras,bpy.data.lights]:
 for item in list(lib):
  if item.users==0 or lib==bpy.data.actions:lib.remove(item)
sc=bpy.context.scene
def link(o):sc.collection.objects.link(o);return o
bones,parts=pickle.load(open(E+'/'+stage+'.pkl','rb'))
img=bpy.data.images.load(E+'/CC_Colors.png');img.pack()
mats=[]
for name in ('CC_Porcelain','CC_Lumen'):
 m=bpy.data.materials.new(name);m.use_nodes=True;mats.append(m)
 nd=m.node_tree.nodes;links=m.node_tree.links
 bs=next(n for n in nd if n.type=='BSDF_PRINCIPLED')
 tex=nd.new('ShaderNodeTexImage');tex.image=img;tex.location=(-540,120)
 links.new(tex.outputs[0],bs.inputs['Base Color']);links.new(tex.outputs[0],bs.inputs['Emission Color'])
 bs.inputs['Emission Strength'].default_value=.48 if len(mats)==1 else 1.9
 bs.inputs['Roughness'].default_value=.63;bs.inputs['Specular IOR Level'].default_value=.12
arm=bpy.data.armatures.new('CC_Control');rig=link(bpy.data.objects.new('CC_Rig',arm))
bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for key,(par,head,tail) in bones.items():
 b=arm.edit_bones.new(key);b.head=head*.01;b.tail=tail*.01
 if par:b.parent=arm.edit_bones[par]
 b.use_connect=False
bpy.ops.object.mode_set(mode='OBJECT');arm.display_type='STICK';rig.show_in_front=False
for name,(v,f,uv,w,matslot) in parts.items():
 mesh=bpy.data.meshes.new(name);f=np.array(f);mesh.from_pydata((np.array(v)*.01).tolist(),[],f.tolist())
 mesh.update();obj=link(bpy.data.objects.new(name,mesh));obj.parent=rig
 mesh.materials.append(mats[0])
 if max(matslot)>0:mesh.materials.append(mats[1]);mesh.polygons.foreach_set('material_index',np.array(matslot,np.int32))
 layer=mesh.uv_layers.new(name='ColorMap');layer.data.foreach_set('uv',np.array(uv,np.float32)[f.ravel()].ravel())
 mesh.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
 groups=defaultdict(list)
 for i,row in enumerate(w):
  for b,wt in row.items():
   if wt>.00001:groups[b,round(float(wt),5)].append(i)
 for (b,wt),ids in groups.items():
  assert b in bones,b
  vg=obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b);vg.add(ids,wt,'REPLACE')
 mod=obj.modifiers.new('ChengCheng','ARMATURE');mod.object=rig
 obj.select_set(True)
 print(name,mesh.validate(),len(mesh.polygons))
sc.render.fps=60;sc.render.fps_base=1;sc.frame_start=0
sc.render.resolution_percentage=100;sc.view_settings.view_transform='Standard'
sc.world.color=(.45,.52,.6);sc.world.use_nodes=True
bg=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.7,.84,1,1);bg.inputs[1].default_value=.31
def aim(o,p,target):
 o.location=Vector(p);o.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
cam=link(bpy.data.objects.new('Lens',bpy.data.cameras.new('Frames')))
sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.84
for i,(p,pw,col) in enumerate([((-3,-5,5),240,(1,.86,.75)),((2,2,3),140,(.5,.8,1))]):
 l=bpy.data.lights.new('Studio','AREA');l.energy=pw;l.color=col;l.size=3.;aim(link(bpy.data.objects.new(l.name,l)),p,(0,0,1))
for name,angle in zip(['Front','Side','Back'],[0,90,180]):
 o=link(bpy.data.objects.new('Study_'+name,None));o.empty_display_type='IMAGE';o.data=bpy.data.images.load(P+'/'+name+'.png');o.data.pack();o.empty_display_size=1.84;o.location=(-2*math.sin(math.radians(angle)),2*math.cos(math.radians(angle)),.85);o.rotation_euler=(math.pi/2,0,math.radians(angle));o.color[3]=.35;o.use_empty_image_alpha=True;o.hide_render=True;o.hide_set(True)
aim(cam,(0,-5,.85),(0,0,.85))
sc.render.resolution_x=560;sc.render.resolution_y=920
try:sc.render.engine='CYCLES'
except TypeError:print('cycles unavailable')
sc.cycles.samples=3;sc.cycles.use_denoising=True;sc.render.image_settings.file_format='PNG'
if stage=='block':
 for a,name in [(0,'Front'),(90,'Side'),(180,'Back'),(40,'Angle')]:
  aim(cam,(5*math.sin(math.radians(a)),-5*math.cos(math.radians(a)),.85),(0,0,.85));sc.render.filepath=P+'/Block_'+name+'.png';bpy.ops.render.render(write_still=True)

