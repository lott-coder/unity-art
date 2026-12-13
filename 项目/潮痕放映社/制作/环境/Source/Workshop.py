"""Blender 5.1 re-editable multi-scene study. Set data_dir and art_dir before running in a clean private file."""
import bpy,json,math,numpy as np
from pathlib import Path
from mathutils import Vector
data_dir=Path(data_dir);art_dir=Path(art_dir)
def xyz(p):return Vector((p[0],p[2],p[1]))
def switch(p):return np.ascontiguousarray(p[:,[0,2,1]],dtype='f')
def paint(key):
 if key in mats:return mats[key]
 mat=bpy.data.materials.new(key);mat.use_nodes=True
 nt=mat.node_tree;nt.nodes.clear()
 def node(t,x,y=0):
  n=nt.nodes.new('ShaderNode'+t);n.location=x,y;return n
 attr=node('VertexColor',-500);attr.layer_name='Enamel'
 emit=node('Emission',-80);out=node('OutputMaterial',380)
 source=attr.outputs['Color']
 if key in ('Dawn','Dusk','Deep'):
  tex=node('TexImage',-480,300);im=bpy.data.images.load(str(art_dir/(key+'.png')),check_existing=True);im.pack();tex.image=im;tex.extension='EXTEND'
  source=tex.outputs[0]
 nt.links.new(source,emit.inputs[0]);shader=emit.outputs[0]
 if key in ('Mist','Glass','Pool','Light'):
  trans=node('BsdfTransparent',-80,-180);mix=node('MixShader',150)
  nt.links.new(attr.outputs['Alpha'],mix.inputs[0]);nt.links.new(trans.outputs[0],mix.inputs[1]);nt.links.new(shader,mix.inputs[2]);shader=mix.outputs[0]
 nt.links.new(shader,out.inputs[0]);mats[key]=mat;return mat
def load_scene(path):
 d=json.loads(path.read_text());name=d['name']
 sc=bpy.data.scenes.new(name);sc.frame_start=1;sc.frame_end=288;sc.render.fps=24
 sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.view_settings.view_transform='Standard'
 sc.world=bpy.data.worlds.new(name+'_Night');sc.world.color=(.02,.03,.08)
 sets={}
 def add(ob,grp):
  if grp not in sets:
   sets[grp]=bpy.data.collections.new(name+' | '+grp);sc.collection.children.link(sets[grp])
  sets[grp].objects.link(ob)
 with open(path.with_suffix('.bin'),'rb') as stream:
  for part in d['meshes']:
   n=part['nv'];data=np.fromfile(stream,'<f4',9*n).reshape(-1,9)
   v=switch(data[:,:3]);tri=np.fromfile(stream,'<i4',part['nt']).reshape(-1,3)[:,::-1].copy()
   me=bpy.data.meshes.new(part['name']);me.from_pydata(v.tolist(),[],tri.tolist());me.update()
   assert not me.validate(verbose=False),part['name']
   uvs=me.uv_layers.new(name='Harbour')
   uvs.data.foreach_set('uv',data[tri.flatten(),7:9].copy().ravel())
   colors=me.color_attributes.new(name='Enamel',type='BYTE_COLOR',domain='POINT')
   colors.data.foreach_set('color_srgb',(data[:,3:7]/255).copy().ravel())
   ob=bpy.data.objects.new(part['name'],me);add(ob,part['name'].split('/')[0]);ob.location=xyz(part['pivot']);ob.rotation_mode='QUATERNION'
   me.materials.append(paint(part['mat']))
   if part['shapes']:ob.shape_key_add(name='Basis')
   for k in part['shapes']:
    shape=ob.shape_key_add(name=k);delta=switch(np.fromfile(stream,'<f4',n*3).reshape(-1,3))
    shape.data.foreach_set('co',(v+delta).ravel())
   for c in part['curves']:
    prop,channel=c['key'].split('.');vs=c['values']
    for i,value in enumerate(vs):
     frame=1+288*i/(len(vs)-1)
     if prop=='blendShape':
      shape=me.shape_keys.key_blocks[channel];shape.value=value*.01;shape.keyframe_insert(data_path='value',frame=frame)
     else:
      loc=prop=='localPosition';field='location' if loc else 'rotation_quaternion';axis=('xzy' if loc else 'wxzy').index(channel)
      getattr(ob,field)[axis]=value if loc or axis==0 else -value
      ob.keyframe_insert(data_path=field,index=axis,frame=frame)
  assert not stream.read()
 for c in d['cams']:
  cam=bpy.data.cameras.new(name+'_'+c['name']);cam.sensor_fit='VERTICAL';cam.sensor_height=24;cam.lens=12/math.tan(math.radians(c['fov']/2));cam.clip_end=160
  ob=bpy.data.objects.new(cam.name,cam);add(ob,'Cameras');ob.location=xyz(c['pos']);ob.rotation_euler=(xyz(c['look'])-ob.location).to_track_quat('-Z','Y').to_euler()
  if c['name'] in ('Main','Title'):sc.camera=ob
 for lamp in d['lights']:
  item=bpy.data.lights.new(lamp['name'],'POINT' if lamp['reach'] else 'SUN');item.color=lamp['c'];item.energy=lamp['power']*(115 if lamp['reach'] else 1)
  ob=bpy.data.objects.new(item.name,item);add(ob,'Unity lights');ob.location=xyz(lamp['xyz'])
  if not lamp['reach']:ob.rotation_euler=(-ob.location).to_track_quat('-Z','Y').to_euler()
 sc.frame_set(1)
 print(sc.name,len(sc.objects),sum(len(o.data.polygons) for o in sc.objects if o.type=='MESH'))
 return sc
mats={}
old=list(bpy.data.scenes)
assert all(sc.name in ['Scene','ProjectionRoom','FloodedBoxOffice','MoonGallery','DawnScreen'] for sc in old)
scenes=[load_scene(data_dir/(name+'.json')) for name in ['ProjectionRoom','FloodedBoxOffice','MoonGallery','DawnScreen']]
bpy.context.window.scene=scenes[0]
for s in old:bpy.data.scenes.remove(s)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='VERTEX'
for f in ['LightBoard.png','Elevations.png','Sections.png']:
 im=bpy.data.images.load(str(art_dir.parent/'Design'/f));im.pack();im.use_fake_user=True
print('packed',len([i for i in bpy.data.images if i.packed_file]))

