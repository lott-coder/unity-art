# temporary atlas UVs on export meshes, leave editable Blender swatches intact
import numpy as np
swatches=sorted({m.name for ob in rig.children for m in ob.data.materials})
def category(m):
 return 2 if m[3:] in ('aqua','ice','core','light','amber','water') else 1 if m[3:] in ('gold','metal','steel','silver','sun') else 0
def palette_tex():
 colors=[]
 for matname in swatches:
  m=bpy.data.materials[matname]
  colors.append([round(max(0,min(1,x))**(1/2.2)*255) for x in m.diffuse_color[:3]])
 with open(os.path.join(out,'MxSwatches.json'),'w') as f:json.dump(dict(zip(swatches,colors)),f)
 with open(os.path.join(out,'MxClips.json'),'w') as f:json.dump({'clips':[dict(name=a.name,frames=int(a.frame_range[1])-1,loop=bool(a['Loop'])) for a in bpy.data.actions]},f)
def export():
 palette_tex()
 old={};temp=[]
 materials=[bpy.data.materials.new('MX_'+k) for k in ['Fabric','Hardware','Luminous']]
 bpy.ops.object.select_all(action='DESELECT')
 rig.select_set(True);bpy.context.view_layer.objects.active=rig
 try:
  for ob in list(rig.children):
   old[ob]=(ob.data,ob.name)
   me=ob.data.copy();ob.data=me;temp.append(me);ob.name='Skin_'+ob.name;ob.select_set(True)
   count=len(me.loops);uv=np.zeros((count,2),dtype=np.float32)
   keys=[mat.name for mat in me.materials]
   mi=np.array([swatches.index(k) for k in keys],int);cg=np.array([category(k) for k in keys],int)
   ids=np.array([p.material_index for p in me.polygons]);indexes=np.repeat(mi[ids],[p.loop_total for p in me.polygons])
   uv[:,0]=(indexes%8+.5)/8
   uv[:,1]=(indexes//8+.5)/8
   me.uv_layers.new(name='RailPalette').data.foreach_set('uv',uv.flatten())
   me.materials.clear();used=sorted(set(cg))
   for j in used:me.materials.append(materials[j])
   me.polygons.foreach_set('material_index',np.array([used.index(x) for x in cg[ids]],dtype=np.int32))
   me.update()
  bind('ArcIdle')
  ret=bpy.ops.export_scene.fbx(filepath=os.path.join(out,'Mingxia.fbx'),check_existing=False,use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=False,add_leaf_bones=False,axis_forward='-Z',axis_up='Y',global_scale=1,apply_scale_options='FBX_SCALE_UNITS',bake_anim=True,bake_anim_use_all_actions=True,bake_anim_use_nla_strips=False,bake_anim_step=1,bake_anim_simplify_factor=0.0,use_triangles=True)
  print(ret,os.path.getsize(os.path.join(out,'Mingxia.fbx')))
 finally:
  for ob,(data,name) in old.items():ob.data=data;ob.name=name;ob.select_set(False)
  for d in temp:bpy.data.meshes.remove(d)
  for m in materials:bpy.data.materials.remove(m)
  bind('ArcIdle')
export()
