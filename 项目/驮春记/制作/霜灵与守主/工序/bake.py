import bpy,os,pickle,numpy as np,struct
sc=bpy.context.scene;sc.render.fps=30;sc.frame_start=1;sc.frame_end=1;sc.timeline_markers.clear()
for name in ('Hantuan','Xueque','Keguan','Shibei','Duanxian','Shuangguan'):
 rig=bpy.data.objects[name];rig.animation_data_clear();rig.animation_data_create()
 act=bpy.data.actions.new(name+'_Library');rig.animation_data.action=act
 slot=act.slots.new('OBJECT',name);rig.animation_data.action_slot=slot
 channel=act.layers.new('Motion').strips.new(type='KEYFRAME').channelbag(slot,ensure=True)
 data=pickle.load(open(os.path.join(root,'源件',name+'.motion'),'rb'));keys={};start=1
 with open(bpy.path.abspath('//exports/'+name+'.beats'),'wb') as f:
  def nums(*seq):f.write(struct.pack('<'+'i'*len(seq),*seq))
  def word(s):nums(len(s));f.write(s.encode('ascii'))
  nums(len(data))
  for c,(frames,loop,paths) in data.items():
   nums(frames,loop,len(paths));word(c)
   mark=act.pose_markers.new(c);mark.frame=start
   for n,values in paths.items():
    word(n);f.write(values.astype('<f').tobytes())
    if n not in keys:keys[n]=[]
    keys[n].append(np.column_stack([np.arange(start,start+frames+1),values]))
   start+=frames+4
 sc.frame_end=max(sc.frame_end,start)
 for n,arr in keys.items():
  a=np.concatenate(arr)
  for prop,ix in [('location',[1,2,3]),('rotation_quaternion',[7,4,5,6]),('scale',[8,9,10])]:
   for k,col in enumerate(ix):
    if np.ptp(a[:,col])<1e-6:continue
    curve=channel.fcurves.new(data_path='pose.bones["'+n+'"].'+prop,index=k)
    curve.keyframe_points.add(len(a));curve.keyframe_points.foreach_set('co',a[:,[0,col]].ravel().astype('f'));curve.update()
 print(name,len(channel.fcurves),start)
sc.frame_set(1)
