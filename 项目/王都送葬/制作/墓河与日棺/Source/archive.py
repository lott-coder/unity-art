# Run only in the assigned isolated Blender workspace, with BASE set to the workbench directory.
import bpy,math,json
from pathlib import Path
import numpy as np
from mathutils import Vector,Quaternion
from math import radians,sqrt,acos,hypot,atan2
B=Path(BASE);S=B.parent/'悬钟教区'
assert (S/'HangingParish.blend').stat().st_size>60000000
db=bpy.data;sc=bpy.context.scene
sc.timeline_markers.clear();sc.camera=None
sc.name='Grave River'
for obj in list(sc.objects):db.objects.remove(obj,do_unlink=True)
for blocks in (db.meshes,db.materials,db.collections,db.actions,db.cameras,db.lights):
 for data in list(blocks):
  if data.users==0 or blocks==db.collections:blocks.remove(data)
def xyz(a):return Vector((a[0],a[2],a[1]))
materials={};groups={};objects={}
def group(name):
 if name not in groups:
  c=db.collections.new(name);sc.collection.children.link(c);groups[name]=c
 return groups[name]
def add(name,data,cat):
 node=db.objects.new(name,data);group(cat).objects.link(node);return node
def surface(name):
 if name in materials:return materials[name]
 m=db.materials.new(name);materials[name]=m;m.use_nodes=True;nt=m.node_tree
 b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
 slots={'Foam':(.25,.46,.57),'Glow':(1,.67,.27),'Window':(.94,.35,.09),'Cold':(.26,.55,.67),'Shade':(.012,.012,.02)}
 if name in slots:
  b.inputs['Base Color'].default_value=(*slots[name],1);b.inputs['Emission Color'].default_value=(*slots[name],1)
  b.inputs['Emission Strength'].default_value=2.5 if name!='Shade' else 0
  return m
 fn={'Soaked':'Floor','Robe':'Red','Dark':'Pale','Roof':'Pale','Mask':'Gold','Silver':'Gold','Wax':'Pale'}.get(name,name)
 def png(stem,dx,dy):
  im=db.images.load(str((B if stem in ('Water','Glass','Water_N') else S)/'Paint'/(stem+'.png')),check_existing=True);im.alpha_mode='CHANNEL_PACKED'
  node=nt.nodes.new('ShaderNodeTexImage');node.image=im;node.location=(dx,dy)
  if stem.endswith('_N'):im.colorspace_settings.name='Non-Color'
  if not im.packed_file:im.pack()
  return node
 a=png(fn,-870,270)
 if name=='Glass':
  nt.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.87
  nt.links.new(a.outputs[0],b.inputs['Base Color']);return m
 norm=png(fn+'_N',-870,-130)
 tint=nt.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.location=(-470,290);tint.inputs[0].default_value=1.
 tint.inputs[2].default_value=(*{'Soaked':(.38,.54,.69),'Robe':(.12,1.5,1.7),'Dark':(.12,.14,.18),'Roof':(.105,.13,.24),'Wax':(1.7,1.4,1.1),'Silver':(.47,1.35,3.41)}.get(name,(1,1,1)),1)
 nt.links.new(a.outputs[0],tint.inputs[1]);nt.links.new(tint.outputs[0],b.inputs['Base Color'])
 rough=nt.nodes.new('ShaderNodeMath');rough.operation='SUBTRACT';rough.inputs[0].default_value=1;rough.location=(-425,-5)
 nt.links.new(a.outputs[1],rough.inputs[1]);nt.links.new(rough.outputs[0],b.inputs['Roughness'])
 if name=='Water':
  nt.links.new(a.outputs[1],b.inputs['Alpha'])
  nt.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.21
 b.inputs['Metallic'].default_value=.52 if name in ('Gold','Mask','Iron','Bell','Silver') else 0.
 n=nt.nodes.new('ShaderNodeNormalMap');n.location=(-457,-318);n.inputs[0].default_value=.84
 nt.links.new(norm.outputs[0],n.inputs['Color']);nt.links.new(n.outputs[0],b.inputs['Normal'])
 return m
meta=json.loads((B/'Source/River.json').read_text())
with (B/'Source/River.meshdata').open('rb') as stream:
 for part in meta['parts']:
  path=part['path'];parent=path.rpartition('/')[0]
  cat=('01 | Gates' if path in ['GateL','GateR','Portal','Vestibule','Return'] else '02 | Heights and ford' if path in ['Heights','Ford','Bed','Sills','Choir'] else '03 | Weir' if path in ['Sluice','Wheel','Winch','Pump','Herald'] else '04 | Nave' if path in ['EastWall','WestWall','ChoirAisle','RiverVault'] else '05 | Water and burials' if path in ['Tide','Wake','ThirtySeven','Lanternbank'] else '06 | Sepulchre')
  me=None
  if part['slots']:
   me=db.meshes.new(path.replace('/','.'));vs=[];ix=[];ids=[];offset=0
   for j,s in enumerate(part['slots']):
    arr=np.fromfile(stream,dtype='<f4',count=s['verts']*8).reshape(-1,8)
    tri=np.fromfile(stream,dtype='<i4',count=s['tris']*3).reshape(-1,3)
    ix.append(tri[:,::-1]+offset);offset+=len(arr);vs.append(arr);ids.append(np.full(len(tri),j,'i'))
    me.materials.append(surface(s['mat']))
   v=np.vstack(vs);f=np.vstack(ix).ravel()
   me.vertices.add(len(v));me.vertices.foreach_set('co',v[:,[0,2,1]].copy().ravel())
   me.loops.add(len(f));me.loops.foreach_set('vertex_index',f)
   me.polygons.add(len(f)//3);me.polygons.foreach_set('loop_start',np.arange(0,len(f),3,dtype='i'))
   me.polygons.foreach_set('material_index',np.concatenate(ids));me.update(calc_edges=True)
   me.uv_layers.new(name='Parish').data.foreach_set('uv',v[f,6:].copy().ravel())
   me.polygons.foreach_set('use_smooth',np.ones(len(f)//3,dtype=bool))
   me.normals_split_custom_set_from_vertices(v[:,[3,5,4]].copy())
  ob=add(path.replace('/','.'),me,cat);objects[path]=ob
  if parent:ob.parent=objects[parent]
  ob['Unity']=path;ob.location=xyz(part['p'])
  ob.rotation_euler=-xyz(part['angle'])*radians(1)

  if not part['active']:ob.hide_viewport=True;ob.hide_render=True
 assert stream.read()==b''
for i,l in enumerate(meta['lights']):
 data=db.lights.new('Votive',type='POINT');data.energy=l['strength']*65;data.color=l['c'];data.shadow_soft_size=.69
 ob=add('Candle.%02d'%i,data,'07 | Lighting');ob.parent=objects[l['group']];ob.location=xyz(l['p'])
sun=db.lights.new('Rim',type='SUN');sun.energy=4.1;sun.color=(1,.81,.64);sun.angle=.055
ob=add('Dusk',sun,'07 | Lighting');ob.rotation_euler=Vector((-.47,-.83,-.74)).to_track_quat('-Z','Y').to_euler()
sc.world.use_nodes=True;nt=sc.world.node_tree
for node in list(nt.nodes):
 if node.type=='TEX_ENVIRONMENT':nt.nodes.remove(node)
e=nt.nodes.new('ShaderNodeTexEnvironment');e.location=(-570,0);e.image=db.images.load(str(S/'Paint/Eclipse.png'),check_existing=True);e.image.pack()
nt.links.new(e.outputs[0],next(n for n in nt.nodes if n.type=='BACKGROUND').inputs[0])
sc.frame_start=1;sc.frame_end=270;sc.render.fps=30
def key(path,frame,prop,value):
 obj=objects[path];setattr(obj,prop,value);obj.keyframe_insert(data_path=prop,frame=frame)
for f,t in [(1,0),(12,0),(48,1),(270,1)]:
 for p,d in [('GateL',1),('GateR',-1)]:key(p,f,'rotation_euler',(0,0,d*radians(90)*t))
for f,y in [(1,5.11),(52,5.11),(79,5.61),(88,5.61),(109,5.11),(133,5.11),(180,3.24),(270,3.24)]:
 for p in ['Tide','Wake']:key(p,f,'location',(0,0,y))
for f,a in [(1,0),(47,0),(61,22),(74,-18),(89,13),(104,0),(270,0)]:
 key('Herald',f,'rotation_euler',(0,-radians(a),0))
for f,t in [(1,0),(111,0),(159,1),(270,1)]:
 key('Sluice',f,'location',(0,0,4.8*t))
 key('Wheel',f,'rotation_euler',(0,-radians(502)*t,0))
for p,steps in [('Wake',[(1,1),(58,0),(103,1)]),('City',[(1,1),(201,0),(236,1)]),('Sea',[(1,1),(236,0)]),('Ordinary',[(1,0),(201,1)]),('Ark',[(1,0),(236,1)])]:
 for o in [objects[p],*objects[p].children]:
  for f,v in steps:
   for prop in ['hide_render','hide_viewport']:
    setattr(o,prop,bool(v));o.keyframe_insert(data_path=prop,frame=f)
for p,at,tar,frame in [('Door',(0,10.4,56),(0,11,62),1),('Ford',(.42,10.4,82),(0,8.94,89),49),('Flood',(-1,7.66,96),(8,8.13,99),61),('Sluice',(19,10.4,104),(19,9.47,109),110),('Low route',(-13,10.4,84),(-12,5.7,98),141),('Ark',(0,9.42,140),(0,11.29,154),181)]:
 c=db.cameras.new(p);c.lens=17.69;c.clip_end=240
 ob=add('Cam.'+p,c,'08 | Studies');ob.location=xyz(at);ob.rotation_euler=(xyz(tar)-ob.location).to_track_quat('-Z','Y').to_euler()
 sc.timeline_markers.new(p,frame=frame).camera=ob
for f,p in [(201,'City'),(236,'Sea')]:sc.timeline_markers.new(p,frame=f)
sc.frame_set(204)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.overlay.show_overlays=False;v.clip_end=400;v.shading.color_type='TEXTURE';v.region_3d.view_perspective='CAMERA'
print(len(objects),sum(len(o.data.polygons) for o in objects.values() if o.type=='MESH'),len(materials),len([i for i in db.images if i.packed_file]),sc.camera.name)
