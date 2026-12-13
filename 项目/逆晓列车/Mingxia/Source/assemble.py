data=bpy.data.armatures.new('MX_Patrol');rig=bpy.data.objects.new('Mingxia',data);sc.collection.objects.link(rig)
bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for k,(p,par,end) in bones.items():
 b=data.edit_bones.new(k);b.head=p*.01;b.tail=end*.01
 if par:b.parent=data.edit_bones[par]
bpy.ops.object.mode_set(mode='OBJECT');rig.show_in_front=False;data.display_type='STICK'
for k,(v,f,m,g) in meshes.items():
 me=bpy.data.meshes.new(k);ob=bpy.data.objects.new(k,me);sc.collection.objects.link(ob);ob.parent=rig
 me.from_pydata(v,[],f)
 unique=list(dict.fromkeys(m))
 for key in unique:me.materials.append(mats[key])
 for poly,mat in zip(me.polygons,m):
  poly.material_index=unique.index(mat);poly.use_smooth=len(poly.vertices)<=4
 groups=defaultdict(lambda:defaultdict(list))
 for i,w in enumerate(g):
  for name,a in w.items():
   if a>.0001:groups[name][round(a,5)].append(i)
 for name,gg in groups.items():
  assert name in bones,name
  vg=ob.vertex_groups.new(name=name)
  for a,idx in gg.items():vg.add(idx,a,'REPLACE')
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 # Back side for single-sided fabric and eye whites after normal cleanup.
 seen=set()
 for start in list(bm.faces):
  if start in seen:continue
  stack=[start];section=[];boundary=False
  while stack:
   surf=stack.pop()
   if surf in seen:continue
   seen.add(surf);section.append(surf)
   for ed in surf.edges:
    if ed.is_boundary:boundary=True
    else:stack.extend(f0 for f0 in ed.link_faces if f0 not in seen)
  if boundary:
   if k=='Signal' or k=='Inspector' or k=='Portrait':
    dup=bmesh.ops.duplicate(bm,geom=section)
    bmesh.ops.reverse_faces(bm,faces=[f for f in dup['geom'] if isinstance(f,bmesh.types.BMFace)])
 bm.to_mesh(me);bm.free()
 me.update()
 mod=ob.modifiers.new('Mingxia','ARMATURE');mod.object=rig
print('vertices',sum(len(v) for v,*_ in meshes.values()),'faces',sum(len(f) for v,f,*_ in meshes.values()))
bpy.context.view_layer.update()

