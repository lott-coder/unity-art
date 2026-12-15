# Blender 5.2, private working copy only. bake_dir = produced Mesh root, art_dir = source directory
import bpy,struct,os
import numpy as np
from mathutils import Vector
from pathlib import Path
def material(tex,uv=0):
 m=bpy.data.materials.new(tex);m.use_nodes=True
 nodes=m.node_tree.nodes;wire=m.node_tree.links.new;nodes.clear()
 def node(name,x,y):
  n=nodes.new(name);n.location=(x,y);return n
 a=node('ShaderNodeTexImage',-800,200);a.image=bpy.data.images.load(str(Path(art_dir)/'Paint'/(tex+'.png')));a.image.pack();a.interpolation='Closest'
 e=node('ShaderNodeEmission',-80,100)
 if not uv:
  b=node('ShaderNodeAttribute',-800,-120);b.attribute_name='Moon'
  c=node('ShaderNodeMixRGB',-380,80);c.blend_type='MULTIPLY';c.inputs[0].default_value=1.
  wire(a.outputs[0],c.inputs[1]);wire(b.outputs[0],c.inputs[2]);wire(c.outputs[0],e.inputs[0])
 else:wire(a.outputs[0],e.inputs[0])
 q=node('ShaderNodeMixShader',180,190);t=node('ShaderNodeBsdfTransparent',-40,310)
 wire(a.outputs[1],q.inputs[0]);wire(t.outputs[0],q.inputs[1]);wire(e.outputs[0],q.inputs[2])
 out=node('ShaderNodeOutputMaterial',450,190);wire(q.outputs[0],out.inputs[0]);return m
cloth=material('Wuzhen')
scenes=[]
for area in ['YanHuiRidge','TingChaoPort','LanternFinale']:
 s=bpy.data.scenes.new(area);scenes.append(s)
 optional=bpy.data.collections.new(area+'_Optional')
 s.collection.children.link(optional)
 water=material(area+'Dusk',1) if area!='LanternFinale' else None
 for path in sorted((Path(bake_dir)/area).glob('*.meshdata')):
  n=path.stem
  if n.endswith('Halo'):continue
  with path.open('rb') as f:
   count,ilen,x,y,z=struct.unpack('<ii3f',f.read(20));vs=np.fromfile(f,'<f4',count=count*11).reshape(-1,11);ix=np.fromfile(f,'<i4',count=ilen).reshape(-1,3)
  mesh=bpy.data.meshes.new(n)
  mesh.from_pydata(vs[:,[0,2,1]].tolist(),[],ix[:,::-1].tolist())
  mesh.update()
  uv=mesh.uv_layers.new(name='Pigment')
  if n in ['Creek','Tide']:
   mesh.materials.append(water);uvs=((vs[:,[0,2]]+[42,58])/84).clip(0,1)
  else:mesh.materials.append(cloth);uvs=vs[:,3:5]
  uv.data.foreach_set('uv',np.asarray(uvs[ix[:,::-1].reshape(-1)].flatten(),dtype='f4'))
  for label,start in [('Sun',5),('Moon',8)]:
   c=mesh.color_attributes.new(name=label,type='FLOAT_COLOR',domain='POINT')
   c.data.foreach_set('color',np.asarray(np.c_[vs[:,start:start+3]**2.2,np.ones(count)],dtype='f4').ravel())
  obj=bpy.data.objects.new(n,mesh);obj.location=(x,z,y)
 
  if n in ['RidgeDay','DayMatch','MailReply','OldLampTurn','LetterEnding','AnswerEnding','LateBoat']:
   c=bpy.data.collections.new(n+'_Toggle');optional.children.link(c)
   c.objects.link(obj);c.hide_viewport=True;c.hide_render=True
  else:s.collection.objects.link(obj)
  if n=='OldLampTurn':
   s.render.fps=20;s.frame_start=0;s.frame_end=36
   for k in range(13):
    t=max(0,min(1,(k-3)/6));obj.rotation_euler.z=-3.14159265*t*t*(3-2*t)
    obj.keyframe_insert('rotation_euler',index=2,frame=3*k)
   s.frame_set(0)
 cam=bpy.data.objects.new('Slope_'+area,bpy.data.cameras.new('Lens_'+area));s.collection.objects.link(cam)
 s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=56
 aim=Vector((0,4,3) if area=='YanHuiRidge' else (0,3,2) if area=='TingChaoPort' else (0,-5,1))
 cam.location=aim+Vector((0,-44,31.5));cam.rotation_euler=(aim-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.engine='CYCLES';s.cycles.samples=4;s.view_settings.view_transform='Standard'
 s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
 print(area,len(s.objects),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
bpy.data.libraries.write(bpy.path.abspath('//exports/RiverBeyond.blend'),set(scenes),fake_user=True,compress=True)
