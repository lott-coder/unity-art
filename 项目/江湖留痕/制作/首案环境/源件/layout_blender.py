# Run in a dedicated empty Blender workspace with bake_dir and art_dir set.
import bpy,struct,os
import numpy as np
from pathlib import Path
s=bpy.context.scene
for o in list(s.objects):
 if o.type in ['MESH','EMPTY']:bpy.data.objects.remove(o,do_unlink=True)
col={}
for n in ['QidengDu','SunkenJunk','States','Canal']:
 col[n]=bpy.data.collections.new(n);s.collection.children.link(col[n])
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
cloth=material('Wuzhen');water=material('CanalDusk',1)
for path in sorted(Path(bake_dir).glob('*.meshdata')):
 n=path.stem
 if n.endswith('Halo'):continue
 with path.open('rb') as f:
  count,ilen,x,y,z=struct.unpack('<ii3f',f.read(20));vs=np.fromfile(f,'<f4',count=count*11).reshape(-1,11);ix=np.fromfile(f,'<i4',count=ilen).reshape(-1,3)
 mesh=bpy.data.meshes.new(n)
 mesh.from_pydata(vs[:,[0,2,1]].tolist(),[],ix[:,::-1].tolist())
 mesh.update()
 uv=mesh.uv_layers.new(name='Pigment')
 if n=='Water':
  mesh.materials.append(water);uvs=((vs[:,[0,2]]+[42,58])/84).clip(0,1)
 else:mesh.materials.append(cloth);uvs=vs[:,3:5]
 uv.data.foreach_set('uv',np.asarray(uvs[ix[:,::-1].reshape(-1)].flatten(),dtype='f4'))
 for label,start in [('Sun',5),('Moon',8)]:
  c=mesh.color_attributes.new(name=label,type='FLOAT_COLOR',domain='POINT')
  c.data.foreach_set('color',np.asarray(np.c_[vs[:,start:start+3]**2.2,np.ones(count)],dtype='f4').ravel())
 obj=bpy.data.objects.new(n,mesh);obj.location=(x,z,y)
 k='SunkenJunk' if n in ['Hull','BrokenMast','Shoals','BurntCabin'] else 'Canal' if n=='Water' else 'States' if n in ['KeptSkiffs','DayMarket','Reunion','Ferry','Guide1Jade','Guide2Gold','Guide3Gold'] else 'QidengDu'
 col[k].objects.link(obj)
col['States'].hide_viewport=True;col['States'].hide_render=True
cam=s.camera;cam.data.type='ORTHO';cam.data.ortho_scale=49
from mathutils import Vector
cam.location=(1,-45,32);cam.rotation_euler=(Vector((1,-3,2))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=4;s.view_settings.view_transform='Standard'
s.render.resolution_x=1600;s.render.resolution_y=900;s.render.resolution_percentage=100
bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath('//exports/RiverEnvironment.blend'),copy=True,compress=True)
print(sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
