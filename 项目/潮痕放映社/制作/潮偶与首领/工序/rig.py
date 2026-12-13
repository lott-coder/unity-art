import bpy,bmesh,math,json,pickle,numpy as np
from pathlib import Path
from mathutils import Matrix,Vector,Euler
from collections import defaultdict
r=Path(root);xp=Path(xp)
ids=['TicketGull','ReelCrab','LampJelly','TicketMaster','ScreenWhale']
uvs=json.loads((r/'工序/uv.json').read_text())
S=bpy.context.scene
def empty():
 if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
 for t in (bpy.data.meshes,bpy.data.armatures,bpy.data.actions,bpy.data.materials,bpy.data.images):
  for block in list(t):
   if block.users==0 or t==bpy.data.actions:t.remove(block)
 S.render.fps=30;S.frame_start=0;S.frame_end=72
def make(i):
 name=ids[i]
 with open(r/'校验'/(name+'.dat'),'rb') as f:key,h,bones,parts=pickle.load(f)
 arm=bpy.data.armatures.new(key+'Skeleton');rig=bpy.data.objects.new(name,arm);S.collection.objects.link(rig);bpy.context.view_layer.objects.active=rig;rig.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for k,(c,p) in bones.items():
  bone=arm.edit_bones.new(k);bone.head=c;bone.tail=c+np.array([0,.085,0])
  if p:bone.parent=arm.edit_bones[p]
 bpy.ops.object.mode_set(mode='OBJECT');arm.display_type='STICK'
 verts=[];faces=[];maps=[];weights=defaultdict(list)
 for xyz,f,uv,cols,ends,wts in parts:
  start=len(verts);verts.extend(xyz.tolist());faces.extend((f+start).tolist())
  for v,wt in enumerate(wts):
   for bn,w in wt.items():
    if w>.000001:weights[bn,round(float(w),6)].append(start+v)
  d=np.array([uvs[c] for c in cols],dtype=float)[:,None,:]
  maps.append(((d[:,:,:2]+d[:,:,2:]*uv).reshape(-1,2)))
  for j,q in enumerate(ends):
   faces.append([int(l)+start for l in q]);x,y,w,h=uvs[cols[0] if j==0 else cols[-1]]
   tt=np.arange(len(q))*math.tau/len(q)
   maps.append(np.array([x+w*(.5+.45*np.cos(tt)),y+h*(.5+.45*np.sin(tt))]).T)
 mesh=bpy.data.meshes.new(name+'_Cut');mesh.from_pydata(verts,[],faces);mesh.update()
 uv=np.vstack(maps)/2048;uv[:,1]=1-uv[:,1]
 layer=mesh.uv_layers.new(name='Patina')
 layer.data.foreach_set('uv',np.ascontiguousarray(uv,dtype=np.float32).flatten())
 obj=bpy.data.objects.new(name+'_Paint',mesh);S.collection.objects.link(obj);obj.parent=rig
 groups={k:obj.vertex_groups.new(name=k) for k in bones}
 for (bn,w),vs in weights.items():groups[bn].add(vs,w,'REPLACE')
 m=bmesh.new();m.from_mesh(mesh);bmesh.ops.recalc_face_normals(m,faces=list(m.faces))
 for face in m.faces:face.smooth=len(face.verts)==4
 bmesh.ops.dissolve_degenerate(m,edges=list(m.edges),dist=.000003)
 m.to_mesh(mesh);m.free();mesh.update()
 mod=obj.modifiers.new('Motion','ARMATURE');mod.object=rig
 mat=bpy.data.materials.get('SaltPrint')
 if not mat:
  mat=bpy.data.materials.new('SaltPrint');mat.use_nodes=True
  tree=mat.node_tree;tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(r/'源件/Patina.png'));tex.image.pack();tex.location=(-610,160)
  shader=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED');tree.links.new(tex.outputs[0],shader.inputs[0]);shader.inputs['Roughness'].default_value=.59
 mesh.materials.append(mat)
 print(key,len(mesh.vertices),len(mesh.polygons),len(arm.bones))
 return rig,obj,bones
def sheet(tag):
 S.render.engine='BLENDER_WORKBENCH'
 S.display.shading.light='STUDIO';S.display.shading.color_type='TEXTURE';S.display.shading.show_object_outline=True
 S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.display.render_aa='5'
 S.render.resolution_percentage=100;S.render.resolution_x=1900;S.render.resolution_y=490
 S.view_settings.view_transform='Standard'
 cam=bpy.data.objects.new('Elevation',bpy.data.cameras.new('Elevation'));S.collection.objects.link(cam);S.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=15.4
 target=Vector([0,0,1.57]);cam.location=Vector([0,-18,1.57]);cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 rigs=[]
 for i,x in enumerate([-5.95,-3.11,-.59,2.15,5.46]):
  rig,obj,bones=make(i);rig.location.x=x;rigs.append(rig);rig.show_in_front=False
  if i<3:rig.scale=(1.56,)*3
 for angle in [0,-90,180,-34]:
  for rig in rigs:rig.rotation_euler.z=math.radians(angle)
  S.render.filepath=str(xp/(tag+str(angle)+'.png'));bpy.ops.render.render(write_still=True)
 for rig in rigs:rig.rotation_euler.z=0
 img=bpy.data.images.load(str(r/'设定/Turn.png'));img.pack()
 for i,rig in enumerate(rigs):
  for a in [0,-90,180]:
   o=bpy.data.objects.new('Plan_'+rig.name+str(a),None);S.collection.objects.link(o);o.empty_display_type='IMAGE';o.data=img;o.hide_render=True;o.hide_viewport=True
   ix={0:190,-90:507,180:833}[a];iy=[246,509,796,1182,1518][i]
   ht=[220,246,278,365,306][i];scale=[1.46,1.465,1.788,2.91,3.23][i]*rig.scale.x/ht
   o.empty_display_size=1536*scale;o.empty_image_offset=(-ix/1024,iy/1536-1);o.location=rig.location;o.rotation_euler=(math.pi/2,0,-math.radians(a))
if op in ('block','fine'):
 empty();sheet(op)

def animate(rig,i):
 name=ids[i];data=np.load(r/'校验'/(name+'.npz'));cuts=json.loads((r/'源件/Cuts.json').read_text())[name]
 act=bpy.data.actions.new(name+'_Repertory');slot=act.slots.new(id_type='OBJECT',name=rig.name);lay=act.layers.new('Beats')
 bag=lay.strips.new(type='KEYFRAME').channelbag(slot,ensure=True)
 anim=rig.animation_data_create();anim.action=act;anim.action_slot=slot
 S.timeline_markers.clear()
 for cut in cuts:S.timeline_markers.new(cut['name'],frame=cut['start'])
 for bn,arr in data.items():
  bone=rig.pose.bones[bn];bone.rotation_mode='XYZ'
  arr[:,3:6]*=math.pi/180
  for ix,field in enumerate(['location','rotation_euler','scale']):
   for j in range(3):
    v=arr[:,ix*3+j]
    if np.max(abs(v-(1 if ix==2 else 0)))<.0000001:continue
    fc=bag.fcurves.new(bone.path_from_id(field),index=j)
    fc.keyframe_points.add(len(v))
    fc.keyframe_points.foreach_set('co',np.stack([np.arange(len(v)),v],1).astype('f').flatten())
    for k in fc.keyframe_points:k.interpolation='LINEAR'
    fc.update()
 S.frame_start=0;S.frame_end=cuts[-1]['end'];S.frame_set(0)
 return cuts
def export(i):
 empty();rig,obj,bones=make(i);cuts=animate(rig,i)
 bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);obj.select_set(True)
 bpy.context.view_layer.objects.active=rig;bpy.context.view_layer.update()
 name=ids[i]
 bpy.ops.export_scene.fbx(filepath=str(xp/(name+'.fbx')),use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Z',axis_up='Y',add_leaf_bones=False,bake_anim=True,bake_anim_use_all_bones=True,bake_anim_use_nla_strips=False,bake_anim_use_all_actions=False,bake_anim_force_startend_keying=True,bake_anim_simplify_factor=.0,bake_anim_step=1,path_mode='STRIP',embed_textures=False,mesh_smooth_type='OFF')
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   view=area.spaces.active;view.shading.type='SOLID';view.shading.color_type='TEXTURE';view.overlay.show_overlays=False;view.region_3d.view_distance=4.7 if i>=3 else 2.89;view.region_3d.view_location=(0,0,1.42 if i>=3 else .87)
 S.frame_preview_start=0;S.frame_preview_end=96;S.use_preview_range=True
 bpy.ops.wm.save_as_mainfile(filepath=str(xp/(name+'.blend')),copy=True,compress=True)
 print(name,cuts[-1])
if op.startswith('export'):
 for ix in op[6:]:export(int(ix))

