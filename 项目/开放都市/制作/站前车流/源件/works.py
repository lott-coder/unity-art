import bpy, json, numpy as np, math
from pathlib import Path
base=Path(r'D:/DevelopTools/Unity资深美术/项目/开放都市/制作/站前车流')
fleet=json.loads((base/'核验/fleet.json').read_text())
sc=bpy.context.scene
for ob in list(sc.objects):bpy.data.objects.remove(ob,do_unlink=True)
for db in [bpy.data.collections,bpy.data.meshes,bpy.data.materials,bpy.data.images]:
 for m in list(db):
  if m.users==0:db.remove(m)
def imload(path):
 im=bpy.data.images.load(str(base/path));im.pack();im.filepath='//'+Path(path).name;return im
im=imload('源件/YunagiPrint.png')
def paintmat(t):
 m=bpy.data.materials.new(t);m.use_nodes=True
 nodes=m.node_tree.nodes;links=m.node_tree.links
 bs=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
 if t=='Glazing':
  bs.inputs['Base Color'].default_value=(.074,.184,.272,1);bs.inputs['Alpha'].default_value=.42
  bs.inputs['Roughness'].default_value=.15;m.diffuse_color=(.16,.31,.48,.42);return m
 vc=nodes.new('ShaderNodeVertexColor');vc.layer_name='Gallery';vc.location=(-680,-120)
 img=nodes.new('ShaderNodeTexImage');img.image=im;img.location=(-680,200)
 mul=nodes.new('ShaderNodeMixRGB');mul.blend_type='MULTIPLY';mul.inputs[0].default_value=1;mul.location=(-305,150)
 links.new(img.outputs[0],mul.inputs[1]);links.new(vc.outputs[0],mul.inputs[2]);links.new(mul.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.58;return m
show=paintmat('Livery 01');glass=paintmat('Glazing')
def co(x,y,z):return (-x,-z,y)
def rgb(s):return [x/255 for x in bytes.fromhex(s)]
for i,(name,data) in enumerate(fleet.items()):
 collection=bpy.data.collections.new(name);sc.collection.children.link(collection)
 paints=['df594d','e9ae41','4eada7'];tops=['fff1d4','fff1cc','ffefd4']
 objects=[]
 for k,fs in data['parts'].items():
  key=name+'_'+k
  verts={};faces=[];uv=[];colors=[];gallery=[]
  for ps,c,st in fs:
   cols=rgb(c[:6]);a0=int(c[6:] or 'ff',16)
   display=[x*y for x,y in zip(cols,rgb({20:paints[i],40:tops[i],60:'214653'}.get(a0,'ffffff')))]
   if a0==200:display=[1.,1.,1.]
   f=[]
   for v,tx in zip(ps[::-1],st[::-1]):
    idx=verts.setdefault(co(*v),len(verts))
    if idx not in f:f.append(idx);uv.extend([tx[0]/1024,1-tx[1]/1024]);colors.extend(cols+[a0/255]);gallery.extend(display+[1])
   assert len(f)>2
   faces.append(f)
  me=bpy.data.meshes.new(key);me.from_pydata(list(verts.keys()),[],faces);me.update()
  assert not me.validate(),key
  ob=bpy.data.objects.new(key,me);collection.objects.link(ob);objects.append((ob,k,gallery))
  ob.location=co(*data['origins'].get(k,[0,0,0]))
  uv0=me.uv_layers.new(name='Signage');uv0.data.foreach_set('uv',np.array(uv,'f'))
  attr=me.color_attributes.new(name='Paint',type='BYTE_COLOR',domain='CORNER')
  attr.data.foreach_set('color_srgb',np.array(colors,'f'))
  me.update()
  ob.select_set(True)
  if k=='Body':bpy.context.view_layer.objects.active=ob
 print(name,bpy.ops.export_scene.fbx(filepath=bpy.path.abspath('//exports/Yunagi'+name+'Mesh.fbx'),use_selection=True,apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,object_types={'MESH'},mesh_smooth_type='OFF',colors_type='SRGB',prioritize_active_color=True,use_triangles=True,bake_anim=False,axis_forward='-Z',axis_up='Y',path_mode='STRIP'))
 root=bpy.data.objects.new('Yunagi'+name,None);collection.objects.link(root);root.location=(3.5*(i-1),0,0);root['Unity layout']='Export on original pivot with Signage UV and Paint color. Gallery layers preview only.'
 for ob,k,colors in objects:
  ob.parent=root;ob.select_set(False);me=ob.data
  if k=='Body':
   uv=me.uv_layers.new(name='GalleryUV')
   for n,loop in enumerate(me.loops):
    u,v=me.uv_layers[0].data[n].uv
    if round(me.color_attributes['Paint'].data[n].color_srgb[3]*255)==200:
     u+=(4*i%6)*170/1024;v-=(4*i//6)*80/1024
    uv.data[n].uv=(u,v)
   uv.active_render=True;me.uv_layers.active_index=0
  attr=me.color_attributes.new(name='Gallery',type='BYTE_COLOR',domain='CORNER')
  attr.data.foreach_set('color_srgb',np.array(colors,'f'))
  me.color_attributes.active_color_index=0;me.color_attributes.render_color_index=0
  if k=='Footprint':ob.display_type='WIRE';ob.hide_render=True
  else:me.materials.append(glass if k=='Windows' else show)
  me.update()
ref=bpy.data.objects.new('Reference - 172 px per metre',None);sc.collection.objects.link(ref)
ref.empty_display_type='IMAGE';ref.data=imload('核验/车型设定.png');ref.empty_display_size=1800/172
ref.location=(-6,0,2);ref.rotation_euler=(math.pi/2,0,-math.pi/2);ref.hide_render=True;ref.hide_set(True)
sun=bpy.data.lights.new('Apricot','SUN');sun.energy=2.6;light=bpy.data.objects.new('Apricot',sun);sc.collection.objects.link(light);light.rotation_euler=(.55,-.47,.1)
sc.world.color=(.53,.55,.64)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.region_3d.view_distance=12;a.spaces.active.region_3d.view_location=(0,0,.94)
  a.spaces.active.shading.color_type='VERTEX'
print('objects',len(sc.objects))

import bpy,mathutils
for c in list(bpy.context.scene.collection.children):
 if len(c.objects)==0 and len(c.children)==0:bpy.data.collections.remove(c)
for c in bpy.context.scene.collection.children:
 c.name=c.name.split('.')[0]
 for ob in c.objects:
  if ob.type=='MESH':
   ob.data.color_attributes.active_color_index=1
   ob.data.color_attributes.render_color_index=0
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  reg=ar.spaces.active.region_3d
  reg.view_rotation=mathutils.Vector((.46,-1,.45)).to_track_quat('Z','Y')
  reg.view_distance=12;reg.view_location=(0,0,.95)
  ar.spaces.active.overlay.show_overlays=False
print([(c.name,len(c.objects)) for c in bpy.context.scene.collection.children])
