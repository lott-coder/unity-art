import bpy,numpy as np, json
from pathlib import Path
from mathutils import Vector
def en(prop,ident):return next(item.identifier for item in prop.enum_items if item.identifier==ident)
def loadran():
 sc=bpy.context.scene
 if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 for o in list(sc.objects):bpy.data.objects.remove(o,do_unlink=True)
 for a in list(bpy.data.actions):
  if a.name.startswith('Ran.'):bpy.data.actions.remove(a)
 bpy.ops.outliner.orphans_purge(do_recursive=True)
 data=Path(src);d=json.loads((data/'model.json').read_text('utf8'));names=d['bones']
 def read(f,n=3,dtype='f'):return np.fromfile(data/f,dtype=dtype).reshape(-1,n)
 def pos(p):return np.asarray(p)[...,[0,2,1]]*np.array([.001,-.001,.001])
 p=pos(read('p'));c=read('c',4,'B')/255;tri=read('tri',3,'i');groups=read('groups',1,'i').ravel()
 indices=read('b',4,'i');w=read('w',4)
 arm=bpy.data.armatures.new('Ran.Rig');rig=bpy.data.objects.new('Ran',arm);sc.collection.objects.link(rig);bpy.context.view_layer.objects.active=rig
 rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
 for n,t in zip(names,pos(d['rest'])):
  b=arm.edit_bones.new(n);b.head=t;b.tail=t+[0,.046,0]
 bpy.ops.object.mode_set(mode='OBJECT')
 rig.show_in_front=False
 mat=bpy.data.materials.new('Horizon • palette');mat.use_nodes=True;nt=mat.node_tree
 nt.nodes.clear();v=nt.nodes.new('ShaderNodeVertexColor');v.layer_name='Ink';out=nt.nodes.new('ShaderNodeOutputMaterial');em=nt.nodes.new('ShaderNodeEmission')
 v.location=(-420,0);em.location=(-120,0);nt.links.new(v.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],out.inputs[0])
 for j,tag in enumerate(d['parts']):
  mask=groups==j;ix=np.nonzero(mask)[0];faces=tri[mask[tri[:,0]]]-ix[0];me=bpy.data.meshes.new(tag)
  me.from_pydata(p[mask].tolist(),[],faces.tolist());me.update()
  o=bpy.data.objects.new(tag,me);sc.collection.objects.link(o);o.parent=rig
  me.materials.append(mat);co=me.color_attributes.new('Ink','BYTE_COLOR','POINT')
  co.data.foreach_set('color_srgb',c[mask].astype('f').ravel())
  for bn,k in enumerate(names):
   rows,col=np.where((indices[mask]==bn)&(w[mask]>0))
   if not len(rows):continue
   g=o.vertex_groups.new(name=k);weights=w[ix[rows],col]
   for val in np.unique(weights):g.add(rows[weights==val].tolist(),float(val),'REPLACE')
  mod=o.modifiers.new('Ran','ARMATURE');mod.object=rig
  me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
  print(tag,len(me.polygons),len(me.vertices))
 sc.render.fps=60;sc.frame_start=0
 rig.animation_data_create()
 keys=read('keys',10).reshape(-1,len(names),10)
 start=0
 for name,(n,_) in d['info'].items():
  sample=keys[start:start+n+1];start+=n+1
  act=bpy.data.actions.new('Ran.'+name);act.use_fake_user=True
  slot=act.slots.new(id_type=rig.id_type,name=rig.name);layer=act.layers.new('Baked 60fps')
  strip=layer.strips.new(type='KEYFRAME');bag=strip.channelbag(slot,ensure=True)
  for j,key in enumerate(names):
   pb=rig.pose.bones[key]
   rr=sample[:,j];loc=pos(rr[:,:3]-d['rest'][j]);q=rr[:,[6,3,5,4]]*[1,1,-1,1];s=rr[:,[7,9,8]]
   for field,values in [('location',loc),('rotation_quaternion',q),('scale',s)]:
    for axis,line in enumerate(values.T):
     fc=bag.fcurves.new(pb.path_from_id(field),index=axis)
     times=[0,n] if np.ptp(line)<.000001 else np.arange(n+1)
     fc.keyframe_points.add(len(times));fc.keyframe_points.foreach_set('co',np.column_stack((times,line[times])).astype('f').ravel())
     for point in fc.keyframe_points:point.interpolation='LINEAR'
     fc.update()
  if name=='Idle':
   rig.animation_data.action=act;rig.animation_data.action_slot=slot;sc.frame_end=n
 sc.frame_set(0)
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   sp=area.spaces.active;sp.shading.type='SOLID';sp.shading.color_type='VERTEX'
   sp.overlay.show_overlays=False;sp.region_3d.view_distance=1.65;sp.region_3d.view_location=(.09,0,.53);sp.region_3d.view_rotation=(.70710678,.70710678,0,0);sp.region_3d.view_perspective='ORTHO'
 print('actions',len(bpy.data.actions),start)
loadran()

