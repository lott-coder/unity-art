import bpy
scene=bpy.context.scene
rig=bpy.data.objects['Qinghe_Rig']
scene.frame_set(535)
for p in rig.pose.bones:
 if p.name=='Root': continue
 p.keyframe_insert('rotation_quaternion',frame=536,group=p.name)
 if p.name in ['Hips','Mouth','PalmBud','FinalSeed','Tea','Brow.R','Brow.L']:
  p.keyframe_insert('location',frame=536,group=p.name)
scene.frame_set(1)
exec(open(W+'/工序/handoff.py',encoding='utf8').read().replace('deliver(range(7))','deliver([0])'))
