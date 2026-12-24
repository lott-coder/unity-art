import bpy,numpy as np,pickle,math
from pathlib import Path
base=Path(r'D:/DevelopTools/Unity资深美术/项目/开放都市/制作/站前街区/海风精修')
data=pickle.load(open(base/'核验/data.bin','rb'))
fields=pickle.load(open(base/'核验/风与受光.bin','rb'))
sc=bpy.context.scene
for ob in list(sc.objects):bpy.data.objects.remove(ob,do_unlink=True)
for db in [bpy.data.collections,bpy.data.meshes,bpy.data.materials,bpy.data.images]:
 for m in list(db):
  if m.users==0:db.remove(m)
source={}
for name in ['Shopprint','Apricot','Pavers','InteriorPrint','Workshop','Ginkgo']:
 im=bpy.data.images.load(str(base/('源件/'+name+'.png')))
 im.pack()
 m=bpy.data.materials.new(name);m.use_nodes=True
 tree=m.node_tree;nodes=tree.nodes
 tex=nodes.new('ShaderNodeTexImage');tex.image=im;tex.location=(-680,210)
 vc=nodes.new('ShaderNodeVertexColor');vc.layer_name='Paint';vc.location=(-680,-110)
 mul=nodes.new('ShaderNodeMixRGB');mul.blend_type='MULTIPLY';mul.inputs[0].default_value=1;mul.location=(-320,200)
 tree.links.new(tex.outputs[0],mul.inputs[1]);tree.links.new(vc.outputs[0],mul.inputs[2])
 bs=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
 tree.links.new(mul.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.81
 if name=='Apricot':
  tree.links.new(tex.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1
 source[name]=m
assigned={}
for key,(n,p,st,col) in data.items():
 me=bpy.data.meshes.new(key);ob=bpy.data.objects.new(key,me);sc.collection.objects.link(ob)
 n=n.astype(np.int32);idx=np.cumsum(n)-n
 rev=np.repeat(2*idx+n-1,n)-np.arange(len(p))
 co=np.ascontiguousarray(p[:,[0,2,1]]*np.array([-1,-1,1],'f'))
 unique,indices=np.unique(co,axis=0,return_inverse=True)
 me.vertices.add(len(unique));me.vertices.foreach_set('co',unique.ravel())
 me.loops.add(len(p));me.loops.foreach_set('vertex_index',np.ascontiguousarray(indices.ravel()[rev],dtype='i'))
 me.polygons.add(len(n));me.polygons.foreach_set('loop_start',idx.astype('i'));me.update(calc_edges=True)
 uv=me.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',st[rev].ravel())
 uv2=me.uv_layers.new(name='SurfaceAndAO');uv2.data.foreach_set('uv',np.ascontiguousarray(fields[key][rev],dtype='f').ravel())
 me.uv_layers.active_index=0
 me.uv_layers[0].active_render=True
 attr=me.color_attributes.new(name='Paint',type='BYTE_COLOR',domain='CORNER')
 attr.data.foreach_set('color_srgb',np.repeat(col,n,axis=0)[rev].astype('f').ravel()/255)
 if me.validate(verbose=False):print('Repaired',key)
 me.polygons.foreach_set('use_smooth',np.zeros(len(me.polygons),dtype=bool))
 assigned[key]=(st[idx,0]>4.25).astype('i')+2*((st[idx,0]>1.5)&(st[idx,0]<4.25)).astype('i')
 me.update()
print('Built',len(data))
opts=dict(filepath=bpy.path.abspath('//exports/Yunagi.fbx'),use_selection=False,apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,object_types={'MESH'},mesh_smooth_type='OFF',colors_type='SRGB',prioritize_active_color=True,use_triangles=True,bake_anim=False,axis_forward='-Z',axis_up='Y',path_mode='STRIP')
print(bpy.ops.export_scene.fbx(**opts))
for name,g in assigned.items():
 me=bpy.data.objects[name].data
 kinds=fields[name][np.cumsum(data[name][0])-data[name][0],0]
 g[kinds==6]=3;g[kinds==8]=4
 me.materials.append(source['Apricot' if name=='Sky' else 'Shopprint'])
 if g.any():
  me.materials.append(source['Pavers']);me.materials.append(source['InteriorPrint']);me.materials.append(source['Workshop']);me.materials.append(source['Ginkgo']);me.polygons.foreach_set('material_index',g.astype('i'))
 me.update()
from mathutils import Vector
def pose(name,loc,forward,dat):
 ob=bpy.data.objects.new(name,dat);sc.collection.objects.link(ob)
 ob.location=loc;ob.rotation_euler=Vector(forward).to_track_quat('-Z','Y').to_euler()
 return ob
light=bpy.data.lights.new('Late afternoon','SUN');light.energy=3.8;light.color=(1,.74,.53)
pose('Late afternoon',(-2,0,14),(-.775,-.54,-.38),light)
cam=bpy.data.cameras.new('Crossing');cam.lens=26.1
sc.camera=pose('Crossing',(-3.35,-25.1,1.1),(.324,.942,.105),cam)
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Standard'
print('Ready',len(sc.objects))

