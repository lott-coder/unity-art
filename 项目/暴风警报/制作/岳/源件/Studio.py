# Run in the thread's dedicated Blender. Both inputs and editable file are in //exports/.
from pathlib import Path
import bpy, numpy as np
from mathutils import Vector,Matrix
path=Path(bpy.path.abspath('//exports'))
d=np.load(path/'Edit.npz')
def enum(owner,prop,key):
 return next(x.identifier for x in owner.bl_rna.properties[prop].enum_items if x.identifier==key)
def link(ob):bpy.context.scene.collection.objects.link(ob);return ob
sc=bpy.context.scene
if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
for ob in list(sc.objects):bpy.data.objects.remove(ob,do_unlink=True)
for ac in list(bpy.data.actions):bpy.data.actions.remove(ac)
for me in list(bpy.data.meshes):
 if not me.users:bpy.data.meshes.remove(me)
sc.render.fps=60;sc.frame_start=0;sc.frame_end=64;sc.frame_set(0)
arm=bpy.data.armatures.new('Yue | Controls')
rig=link(bpy.data.objects.new('Yue',arm));rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
names=d['names'].tolist();parents=d['parents'].tolist();basis=d['bind'];rest=basis.copy()
for j,name in enumerate(names):
 b=arm.edit_bones.new(name);b.head=basis[j,[0,2,1]];b.tail=b.head+Vector((0,0,.036));b.roll=0
 if parents[j]:
  b.parent=arm.edit_bones[parents[j]]
  rest[j]-=basis[names.index(parents[j])]
bpy.ops.object.mode_set(mode='OBJECT')
arm.display_type=enum(arm,'display_type','STICK')
rig.show_in_front=False
mesh=bpy.data.meshes.new('Breakwater | ink')
mesh.from_pydata(d['v'][:,[0,2,1]].tolist(),[],d['f'][:,::-1].tolist());mesh.update()
ob=link(bpy.data.objects.new('Yue • work suit and rams',mesh))
ob.parent=rig
groups=[ob.vertex_groups.new(name=n) for n in names]
for i,(a,b,w) in enumerate(d['w']):
 if w<1:groups[int(a)].add([i],1-float(w),'REPLACE')
 if w>0:groups[int(b)].add([i],float(w),'REPLACE')
for id,begin,count,_ in d['sections']:
 g=ob.vertex_groups.new(name='Edit.'+id)
 g.add(list(range(int(begin),int(begin)+int(count))),1,'REPLACE')
mod=ob.modifiers.new('Yue | weights','ARMATURE');mod.object=rig
for f in mesh.polygons:f.use_smooth=True
colour=mesh.color_attributes.new(name='Ink',type='FLOAT_COLOR',domain='POINT')
rgb=d['c'].astype(float)/255;rgb[:,:3]**=2.2;rgb[:,3]=1
colour.data.foreach_set('color',rgb.astype('f4').ravel())
shader=bpy.data.materials.new('Yue | Fire orange');shader.use_nodes=True
node=shader.node_tree.nodes;node.clear();add=node.new
attr=add('ShaderNodeVertexColor');attr.layer_name=colour.name;attr.location=(-450,80)
emit=add('ShaderNodeEmission');emit.location=(50,20)
output=add('ShaderNodeOutputMaterial');output.location=(280,20)
shader.node_tree.links.new(attr.outputs[0],emit.inputs[0]);shader.node_tree.links.new(emit.outputs[0],output.inputs[0])
mesh.materials.append(shader)
ad=rig.animation_data_create()
for label in d['actions']:
 key=str(label);frames=d[key].copy()
 ac=bpy.data.actions.new(key);ac.use_fake_user=True
 slot=ac.slots.new(id_type=enum(bpy.types.ActionSlot,'target_id_type','OBJECT'), name='Yue')
 layer=ac.layers.new('Yue');strip=layer.strips.new(type='KEYFRAME');bag=strip.channelbag(slot,ensure=True)
 frames[:,:,:3]-=rest[None,:,:];frames[:,:,[2,3,4]]*=-1
 for j,name in enumerate(names):
  for prop,components in [('location',[0,1,2]),('rotation_quaternion',[6,3,4,5]),('scale',[7,8,9])]:
   for axis,k in enumerate(components):
    curve=bag.fcurves.new('pose.bones["'+name+'"].'+prop,index=axis)
    ys=frames[:,j,k]
    pts=np.arange(len(ys)) if np.ptp(ys)>1e-6 else np.array([0,len(ys)-1])
    curve.keyframe_points.add(len(pts))
    curve.keyframe_points.foreach_set('co',np.stack((pts,ys[pts]),1).astype('f4').ravel())
    for pt in curve.keyframe_points:pt.interpolation=enum(pt,'interpolation','LINEAR')
    curve.update()
 if key=='Idle':ad.action=ac;ad.action_slot=slot
cam=link(bpy.data.objects.new('Orthographic • side',bpy.data.cameras.new('Side')))
cam.location=(.15,-4,.64);cam.rotation_euler=(np.pi*.5,0,0);cam.data.type=enum(cam.data,'type','ORTHO');cam.data.ortho_scale=2.56;sc.camera=cam
ref=link(bpy.data.objects.new('Design • 3 views',None));ref.empty_display_type=enum(ref,'empty_display_type','IMAGE')
ref.data=bpy.data.images.load(str(path/'Design.png'));ref.data.pack();ref.location=(1.85,.34,.53);ref.rotation_euler=(np.pi*.5,0,0);ref.empty_display_size=1.81
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active
  sp.shading.color_type='VERTEX';sp.shading.light='FLAT'
  sp.overlay.show_overlays=False
  rv=sp.region_3d;rv.view_rotation=cam.rotation_euler.to_quaternion();rv.view_distance=1.35;rv.view_location=(.11,0,.56);rv.view_perspective='ORTHO'
sc.frame_set(0);bpy.context.view_layer.update()
print('Action slots',len(bpy.data.actions),len(mesh.vertices),len(mesh.polygons),rig.pose.bones['Head'].head)
bpy.ops.wm.save_as_mainfile(filepath=str(path/'Yue.blend'),copy=True,compress=True)

