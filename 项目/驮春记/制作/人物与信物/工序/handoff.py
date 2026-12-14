import bpy,os,json
from mathutils import Vector as V
O=bpy.path.abspath('//exports/');scene=bpy.context.scene
acts=json.load(open(O+'Acting.json'))['actors']
cs=['Qinghe','Lipo','Aling','Shuo','ChippedBowl','SwallowKite','BrassAstrolabe']
def deliver(ix):
 for i in ix:
  nm=cs[i];col=bpy.data.collections[nm];col.hide_render=False
  bpy.ops.object.select_all(action='DESELECT')
  temp=[]
  for ob in col.objects:
   if ob.type=='MESH' and ob.animation_data:
    temp.append((ob,ob.animation_data.action));ob.animation_data.action=None;ob.hide_viewport=False;ob.hide_render=False
   if not ob.parent:root=ob
  loc=root.location.copy();root.location=(0,0,0)
  bpy.context.view_layer.update()
  for ob in col.objects:ob.select_set(True)
  bpy.context.view_layer.objects.active=root
  scene.frame_start=1;scene.frame_end=acts[i]['clips'][-1]['end'] if i<4 else 2
  scene.frame_set(1)
  print('Export',nm,len(bpy.context.selected_objects))
  bpy.ops.export_scene.fbx(filepath=O+nm+'.fbx',use_selection=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_ALL',object_types={'MESH','ARMATURE'},mesh_smooth_type='OFF',add_leaf_bones=False,bake_anim=i<4,bake_anim_use_nla_strips=False,bake_anim_use_all_actions=False,bake_anim_simplify_factor=0.05,path_mode='STRIP')
  root.location=loc
  for ob,ac in temp:ob.animation_data.action=ac
 scene.frame_end=acts[0]['clips'][-1]['end'];scene.frame_set(1)
 bpy.ops.object.select_all(action='DESELECT')
deliver(range(7))

