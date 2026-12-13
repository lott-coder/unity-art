import bpy,numpy as np,pickle
from mathutils import Matrix
rig=bpy.data.objects['CC_Rig'];sc=bpy.context.scene
rig.animation_data_clear()
for act in list(bpy.data.actions):bpy.data.actions.remove(act)
rig.animation_data_create()
bones=pickle.load(open(E+'/studio.pkl','rb'))[0]
clips=pickle.load(open(E+'/motion.pkl','rb'))
def curve(key,field,j,vals):
 p=rig.pose.bones[key]
 fc=act.fcurve_ensure_for_datablock(rig,p.path_from_id(field),index=j,group_name=key)
 pts=fc.keyframe_points;pts.add(len(vals));pts.foreach_set('co',np.column_stack([times*.06,vals]).astype(np.float32).ravel())
 for pt in pts:pt.interpolation='LINEAR'
 fc.update()
order=list(bones)
for title,(times,mats) in clips.items():
 act=bpy.data.actions.new(title);act.use_fake_user=True
 act.slots.new('OBJECT',rig.name);rig.animation_data.action=act
 m=np.zeros((*mats.shape[:2],4,4));m[:,:,:3,:]=mats;m[:,:,:,3]*=.01;m[:,:,3,3]=1
 for i,k in enumerate(order):
  parent=bones[k][0];base=np.array(rig.data.bones[k].matrix_local)
  delta=(np.linalg.inv(m[:,order.index(parent)])@m[:,i]) if parent else m[:,i]
  local=np.linalg.inv(base)@delta@base
  qs=np.array([Matrix(q[:3,:3].tolist()).to_quaternion() for q in local])
  for j in range(1,len(qs)):
   if qs[j-1]@qs[j]<0:qs[j]*=-1
  for j in range(4):curve(k,'rotation_quaternion',j,qs[:,j])
  if k.startswith(('Hips','Smile','Gaze','Lid','Brow')) or abs(local[:,:3,3]).max()>1e-6:
   for j in range(3):curve(k,'location',j,local[:,j,3])
 print(title,act.frame_range[:])
rig.animation_data.action=bpy.data.actions['RoomIdle']
sc.frame_start=0;sc.frame_end=480;sc.frame_set(0)
for o in bpy.context.scene.objects:o.select_set(False)
rig.select_set(True);bpy.context.view_layer.objects.active=rig
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='TEXTURE'
  v=a.spaces.active.region_3d;v.view_location=(0,0,.89);v.view_distance=2.9
  v.view_rotation=bpy.data.objects['Lens'].rotation_euler.to_quaternion();v.view_perspective='ORTHO'
for name,t in [('BattleIdle',0),('Parry',10),('Heavy',29),('RoomIdle',147)]:
 rig.animation_data.action=bpy.data.actions[name];sc.frame_set(t);print(name,rig.pose.bones['ReelFace'].head[:])
sc.frame_set(0)

