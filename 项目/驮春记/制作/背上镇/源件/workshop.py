import bpy,struct,json,numpy as np
from pathlib import Path
from mathutils import Vector
src=Path(SRC);tmp=Path(STAGE)
S=bpy.context.scene
for item in list(S.objects):bpy.data.objects.remove(item,do_unlink=True)
S.name='满满 • 归春';S.render.fps=30;S.frame_start=1;S.frame_end=541
doc=json.loads((src/'Curves.json').read_text(encoding='utf8'))
mat=bpy.data.materials.new('山野织色');mat.use_nodes=True;nt=mat.node_tree
bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
for j,(name,slot) in enumerate([('Pigments','Base Color'),('Relief','Normal'),('Lantern','Emission Color')]):
 n=nt.nodes.new('ShaderNodeTexImage');n.location=(-700,330-370*j)
 img=bpy.data.images.load(str(src/(name+'.png')));n.image=img
 if j==1:
  img.colorspace_settings.name='Non-Color';a=nt.nodes.new('ShaderNodeNormalMap');a.location=(-348,-123);a.inputs['Strength'].default_value=.43;nt.links.new(n.outputs[0],a.inputs['Color']);n=a
 nt.links.new(n.outputs[0],bs.inputs[slot]);img.pack()
bs.inputs['Roughness'].default_value=.73;bs.inputs['Emission Strength'].default_value=.83
groups={}
for label in ['01 背上镇','02 满满','03 三谷与云','04 镜位','05 设定']:
 g=bpy.data.collections.new(label);S.collection.children.link(g);groups[label[:2]]=g
def cv(a):return np.array(a)[...,[0,2,1]].copy()
objects={}
for row in doc['nodes']:
 path=row['name'];parent,_,name=path.rpartition('/');mesh=None
 if row.get('file'):
  with open(tmp/row['file'],'rb') as fh:
   count,total,keys=struct.unpack('<iii',fh.read(12));ar=np.fromfile(fh,'<f',count*8).reshape(-1,8)
   idx=np.fromfile(fh,'<i',total).reshape(-1,3)[:,::-1].copy().reshape(-1)
   morph=[]
   for j in range(keys):
    val=struct.unpack('<f',fh.read(4))[0];morph.append(cv(ar[:,:3]+np.fromfile(fh,'<f',count*6).reshape(-1,6)[:,:3]))
  mesh=bpy.data.meshes.new(name);mesh.vertices.add(count);mesh.vertices.foreach_set('co',cv(ar[:,:3]).ravel())
  mesh.loops.add(total);mesh.loops.foreach_set('vertex_index',idx);mesh.polygons.add(total//3);mesh.polygons.foreach_set('loop_start',np.arange(0,total,3,dtype=np.int32))
  mesh.update(calc_edges=True);mesh.polygons.foreach_set('use_smooth',np.ones(total//3,dtype=bool))
  layer=mesh.uv_layers.new(name='染色图');layer.data.foreach_set('uv',ar[idx,6:].copy().reshape(-1))
  mesh.normals_split_custom_set_from_vertices(cv(ar[:,3:6]).tolist());mesh.materials.append(mat)
 o=bpy.data.objects.new(name,mesh);o['UnityPath']=path
 group='03' if path.startswith('Horizon') else '01' if '/Town' in path else '04' if path.startswith('Cues') else '02'
 groups[group].objects.link(o);objects[path]=o
 if parent:o.parent=objects[parent]
 if mesh and morph:
  o.shape_key_add(name='Basis')
  for j,shape in enumerate(morph):
   key=o.shape_key_add(name='Flex%03d'%((j+1)*25));key.data.foreach_set('co',shape.ravel())
 if not mesh:o.empty_display_size=.22
 o.location=cv(row['pos'])-cv(next(v['pos'] for v in doc['nodes'] if v['name']==parent) if parent else [0,0,0])
 o.rotation_mode='XZY'
 if '/Hoar' in path:o.hide_viewport=True;o.hide_render=True
for t in next(c for c in doc['clips'] if c['name']=='EndingTravel')['tracks']:
 o=objects[t['path']];k=t['k']
 for entry in t['points']:
  fr=1+30*entry['t'];value=np.asarray(entry['v'])
  if k=='F':
   for j,block in enumerate(list(o.data.shape_keys.key_blocks)[1:]):
    block.value=max(0,1-abs(value[0]/25-j-1));block.keyframe_insert(data_path='value',frame=fr)
  else:
   field={'R':'rotation_euler','P':'location','S':'scale'}[k];setattr(o,field,cv(value)*(-np.pi/180 if k=='R' else 1));o.keyframe_insert(data_path=field,frame=fr)
for j,f in enumerate(['01_初醒','02_三视与背鞍','03_镇心']):
 a=bpy.data.objects.new(f,None);groups['05'].objects.link(a);a.empty_display_type='IMAGE';a.data=bpy.data.images.load(str(src.parent/'预览'/(f+'.jpg')));a.data.pack();a.empty_display_size=34;a.location=(40*(j-1),-37,0);a.rotation_euler[0]=1.57079633
groups['05'].hide_viewport=True;groups['03'].hide_viewport=True
for n,fr in [('归种',1),('睁眼',85),('抖霜',115),('站定',228),('迈步',314)]:S.timeline_markers.new(n,frame=fr)
S.frame_set(281)
def aim(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
camera=bpy.data.cameras.new('满满');o=bpy.data.objects.new('预览',camera);groups['04'].objects.link(o);o.location=(43,59,11);aim(o,(0,5,0));camera.lens=39;S.camera=o
sun=bpy.data.lights.new('春日','SUN');sun.energy=2.5;li=bpy.data.objects.new('春日',sun);li.location=(19,24,32);aim(li,(0,0,0));groups['04'].objects.link(li)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='TEXTURE';sp.region_3d.view_location=(0,4,0);sp.region_3d.view_distance=52;sp.region_3d.view_rotation=o.rotation_euler.to_quaternion()
print(len(objects),sum(len(o.data.polygons) for o in objects.values() if o.type=='MESH'))
