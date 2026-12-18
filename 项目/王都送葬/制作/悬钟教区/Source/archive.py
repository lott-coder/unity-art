# Run only in the assigned isolated Blender workspace, with BASE set to the workbench directory.
import bpy,math,json
from pathlib import Path
import numpy as np
from mathutils import Vector,Quaternion
from math import radians,sqrt,acos,hypot,atan2
B=Path(BASE);db=bpy.data;sc=bpy.context.scene
for obj in list(sc.objects):db.objects.remove(obj,do_unlink=True)
for blocks in (db.meshes,db.materials,db.collections):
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
 slots={'Glow':(1,.67,.27),'Window':(.94,.35,.09),'Cold':(.26,.55,.67),'Shade':(.012,.012,.02)}
 if name in slots:
  b.inputs['Base Color'].default_value=(*slots[name],1);b.inputs['Emission Color'].default_value=(*slots[name],1)
  b.inputs['Emission Strength'].default_value=2.5 if name!='Shade' else 0
  return m
 fn={'Robe':'Red','Dark':'Pale','Roof':'Pale','Mask':'Gold','Silver':'Gold','Wax':'Pale'}.get(name,name)
 def png(stem,dx,dy):
  im=db.images.load(str(B/'Paint'/(stem+'.png')),check_existing=True);im.alpha_mode='CHANNEL_PACKED'
  node=nt.nodes.new('ShaderNodeTexImage');node.image=im;node.location=(dx,dy)
  if stem.endswith('_N'):im.colorspace_settings.name='Non-Color'
  if not im.packed_file:im.pack()
  return node
 a=png(fn,-870,270);norm=png(fn+'_N',-870,-130)
 tint=nt.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.location=(-470,290);tint.inputs[0].default_value=1.
 tint.inputs[2].default_value=(*{'Robe':(.12,1.5,1.7),'Dark':(.12,.14,.18),'Roof':(.105,.13,.24),'Wax':(1.7,1.4,1.1),'Silver':(.47,1.35,3.41)}.get(name,(1,1,1)),1)
 nt.links.new(a.outputs[0],tint.inputs[1]);nt.links.new(tint.outputs[0],b.inputs['Base Color'])
 rough=nt.nodes.new('ShaderNodeMath');rough.operation='SUBTRACT';rough.inputs[0].default_value=1;rough.location=(-425,-5)
 nt.links.new(a.outputs[1],rough.inputs[1]);nt.links.new(rough.outputs[0],b.inputs['Roughness'])
 b.inputs['Metallic'].default_value=.52 if name in ('Gold','Mask','Iron','Bell','Silver') else 0.
 n=nt.nodes.new('ShaderNodeNormalMap');n.location=(-457,-318);n.inputs[0].default_value=.84
 nt.links.new(norm.outputs[0],n.inputs['Color']);nt.links.new(n.outputs[0],b.inputs['Normal'])
 return m
meta=json.loads((B/'Source/Cathedral.json').read_text())
with (B/'Source/Cathedral.meshdata').open('rb') as stream:
 for part in meta['parts']:
  path=part['path'];parent=path.rpartition('/')[0]
  cat=('04 | Pallbearers' if path.startswith(('Bearer','Pall')) else '05 | Sea & horizon' if path.startswith(('Littoral','Horizon','Sea')) else '02 | Tower and bell' if path.startswith(('Tower','Belfry','Approach')) else '03 | Mechanisms' if path.startswith(('Crank','Shortcut','Shackle','Vigil','Coffin','Curtain','Warning')) else '01 | Processional way')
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
  if path=='Bearer':ob.scale=(1.3,)*3
  if not part['active']:ob.hide_viewport=True;ob.hide_render=True
 assert stream.read()==b''
for i,l in enumerate(meta['lights']):
 data=db.lights.new('Votive',type='POINT');data.energy=l['strength']*65;data.color=l['c'];data.shadow_soft_size=.69
 ob=add('Candle.%02d'%i,data,'06 | Lighting');ob.parent=objects[l['group']];ob.location=xyz(l['p'])
sun=db.lights.new('Rim',type='SUN');sun.energy=4.1;sun.color=(1,.81,.64);sun.angle=.055
ob=add('Dusk',sun,'06 | Lighting');ob.rotation_euler=Vector((-.47,-.83,-.74)).to_track_quat('-Z','Y').to_euler()
sc.world.use_nodes=True;nt=sc.world.node_tree
e=nt.nodes.new('ShaderNodeTexEnvironment');e.location=(-570,0);e.image=db.images.load(str(B/'Paint/Eclipse.png'));e.image.pack()
nt.links.new(e.outputs[0],next(n for n in nt.nodes if n.type=='BACKGROUND').inputs[0])
sc.frame_start=1;sc.frame_end=180;sc.render.fps=30
def key(path,frame,prop,value):
 obj=objects[path];setattr(obj,prop,value);obj.keyframe_insert(data_path=prop,frame=frame)
for i in range(106):
 f=31+i;t=i/105;t=t*t*(3-2*t)
 key('Tower',f,'rotation_euler',(-math.pi*.5*t,0,0))
 key('Bearer',f,'location',(47,24,12.35-18.2*t))
 key('Bearer/Head',f,'rotation_euler',(radians(22)*t,0,0))
 for side,z in [('Stay',-5),('Vow',7.25+5.55*t)]:
  h=28.5-14*t;a=acos(hypot(h,z)/30.5)
  key('Bearer/'+side,f,'rotation_euler',(atan2(z,h)-a,0,0))
  key('Bearer/'+side+'/Shin',f,'rotation_euler',(2*a,0,0))
for path,frame,hide in [('Shackle/Released',30,False),('Shackle/Bound',30,True),('Approach',118,False)]:
 for attr in ['hide_render','hide_viewport']:
  key(path,frame-1,attr,not hide);key(path,frame,attr,hide)
for p,at,tar in [('Vigil',(-15,2.52,-33),(-14.7,3.4,-16)),('Tower',(-25,20,-8),(3,21,15)),('Bridge',(-22,15,4),(3,10,26)),('Bell',(-6,10.6,8.12),(-1.8,11,10.56))]:
 c=db.cameras.new(p);c.lens=15 if p in ['Tower','Bridge'] else 18;c.clip_end=240
 node=add('Cam.'+p,c,'07 | Studies');node.location=xyz(at);node.rotation_euler=(xyz(tar)-node.location).to_track_quat('-Z','Y').to_euler()
 if p=='Bridge':sc.camera=node
for f,name in [(1,'Standing'),(31,'Release'),(83,'Kneeling'),(136,'Landed')]:sc.timeline_markers.new(name,frame=f)
sc.frame_set(136)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.overlay.show_overlays=False;v.clip_end=400;v.shading.color_type='TEXTURE';v.region_3d.view_perspective='CAMERA'
print(len(objects),sum(len(o.data.polygons) for o in objects.values() if o.type=='MESH'),len(materials),len([i for i in db.images if i.packed_file]),list(objects['Tower'].matrix_world@Vector((0,0,36))))
