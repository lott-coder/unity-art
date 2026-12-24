# Run inside isolated Blender. Set cache, refs, draft in the calling scope.
import bpy,json,os
from mathutils import Vector,Matrix,Quaternion
from math import *
D=bpy.data; C=bpy.context;sc=C.scene
for o in list(D.objects):D.objects.remove(o,do_unlink=True)
for a in list(D.actions):
 if a.name.startswith(('Shijian_','Xuanzhen_')):D.actions.remove(a)
D.orphans_purge(do_recursive=True)
def add(name,data):
 o=D.objects.new(name,data);sc.collection.objects.link(o);return o
def read(name):return json.load(open(os.path.join(cache,name+'.json')))
def xyz(v):return Vector((-v[0],-v[2],v[1]))
def chunks(v,n):return list(zip(*[iter(v)]*n))
def loadpic(p):
 a=D.images.load(p);a.pack();return a
mat=D.materials.new("Brocade and steel");mat.use_nodes=True
n=mat.node_tree.nodes;bs=next(a for a in n if a.type=="BSDF_PRINCIPLED")
tex=n.new("ShaderNodeTexImage");tex.image=loadpic(cache+'/Lacquer.png');tex.location=(-510,300)
mat.node_tree.links.new(tex.outputs[0],bs.inputs["Base Color"])
met=n.new("ShaderNodeTexImage");met.image=loadpic(cache+'/Temper.png');met.image.colorspace_settings.name="Non-Color";met.location=(-710,-80)
sep=n.new("ShaderNodeSeparateColor");sep.location=(-400,-110)
mat.node_tree.links.new(met.outputs[0],sep.inputs[0]);mat.node_tree.links.new(sep.outputs[0],bs.inputs['Metallic'])
inv=n.new("ShaderNodeMath");inv.operation="SUBTRACT";inv.inputs[0].default_value=1;inv.location=(-210,-180)
mat.node_tree.links.new(met.outputs[1],inv.inputs[1]);mat.node_tree.links.new(inv.outputs[0],bs.inputs["Roughness"])
attr=n.new("ShaderNodeVertexColor");attr.layer_name="Occlusion";attr.location=(-720,650)
shade=n.new("ShaderNodeMixRGB");shade.blend_type="MULTIPLY";shade.inputs[0].default_value=.67;shade.location=(-105,540)
mat.node_tree.links.new(tex.outputs[0],shade.inputs[1]);mat.node_tree.links.new(attr.outputs[0],shade.inputs[2]);mat.node_tree.links.new(shade.outputs[0],bs.inputs['Base Color'])
if "Emission Color" in bs.inputs:
 mat.node_tree.links.new(tex.outputs[0],bs.inputs["Emission Color"]);mat.node_tree.links.new(sep.outputs[2],bs.inputs["Emission Strength"])
def atlasmesh(name,arm,bones,blade=False):
 raw=read(name)
 m=D.meshes.new(name);o=add(name,m);o.parent=arm
 origin=xyz(next(b['rest'] for b in bones if b['name']=='Grip')) if blade else Vector()
 m.from_pydata([xyz(a)+origin for a in chunks(raw['v'],3)],[],[f[::-1] for f in raw['quads']]);m.update()
 uv=m.uv_layers.new();data=chunks(raw['uv'],2)
 for l in m.loops:uv.data[l.index].uv=data[l.vertex_index]
 m.materials.append(mat)
 oc=m.color_attributes.new(name="Occlusion",type="FLOAT_COLOR",domain="POINT")
 for i,t in enumerate(raw["ao"]):oc.data[i].color=(t,t,t,1.)
 for poly in m.polygons:poly.use_smooth=True
 groups=[o.vertex_groups.new(name=a['name']) for a in bones]
 for i,(a,b,w) in enumerate(chunks(raw['w'],3)):
  groups[int(a)].add([i],1-w,"REPLACE")
  if w>0:groups[int(b)].add([i],w,"REPLACE")
 mod=o.modifiers.new("Articulation","ARMATURE");mod.object=arm
 return o
def character(name,x,i):
 bones=read(name+'Rig')
 arm=add(name+'Rig',D.armatures.new(name+'Rig'));arm.location.x=x
 C.view_layer.objects.active=arm;arm.select_set(True)
 bpy.ops.object.mode_set(mode="EDIT")
 for b in bones:
  eb=arm.data.edit_bones.new(b['name']);eb.head=xyz(b['rest']);eb.tail=eb.head+Vector((0,0,.08))
  if b['parent']:eb.parent=arm.data.edit_bones[b['parent']]
 bpy.ops.object.mode_set(mode="OBJECT");arm.select_set(False)
 mesh=atlasmesh(name,arm,bones)
 if not draft and not globals().get('still',False):
  sword=atlasmesh(name+'Dao',arm,bones,True)
  rest=read(name+'Moves')
  acts={}
  for clip in rest['clips']:
   # Sample contact strips by gap, other actions by seconds.
   sc.frame_set(0);action=D.actions.new(name+'_'+clip['name']);action.use_fake_user=True
   arm.animation_data_create();arm.animation_data.action=action
   times=clip['times'];last={}
   for j,t in enumerate(times):
    for k,b in enumerate(bones):
     pb=arm.pose.bones[b['name']];idx=(j*len(bones)+k)*7
     v=clip['values'][idx:idx+7]
     rel=pb.bone.matrix_local.copy()
     if pb.parent:rel=pb.parent.bone.matrix_local.inverted()@rel
     space=Matrix(((-1,0,0),(0,0,-1),(0,1,0)))
     q=Quaternion((v[6],*v[3:6]))
     bind=pb.bone.matrix_local.to_3x3().to_4x4()
     prior=pb.parent.bone.matrix_local.to_3x3().to_4x4() if pb.parent else Matrix.Identity(4)
     mb=rel.inverted()@prior.inverted()@Matrix.Translation(xyz(v))@(space@q.to_matrix()@space.inverted()).to_4x4()@bind
     pb.location=mb.to_translation()
     qr=mb.to_quaternion()
     if k in last and qr.dot(last[k])<0:qr.negate()
     last[k]=qr;pb.rotation_quaternion=qr
     for a in ['location','rotation_quaternion']:pb.keyframe_insert(data_path=a,frame=t*60,group=pb.name)
   for layer in action.layers:
    for strip in layer.strips:
     for bag in strip.channelbags:
      for fc in bag.fcurves:
       for p in fc.keyframe_points:p.interpolation="LINEAR"
   acts[clip['name']]=action
  arm.animation_data.action=acts['Guard' if i else 'Ready']
  sc.frame_set(0)
 ref=add(name+' study',None);ref.empty_display_type='IMAGE';ref.data=loadpic(refs+'/'+('玄砧' if i else '试剑客')+'三视图.png');ref.rotation_euler.x=pi/2
 h=2.23 if i else 1.83;ref.empty_display_size=h*1536/817;ref.location=(x+(.291 if i else .266)*ref.empty_display_size,.5,h*.39);ref.color[3]=.3;ref.hide_set(True)
 return arm
sc.render.fps=60
arms=[character(name,x,i) for i,(name,x) in enumerate([('Shijian',-.9),('Xuanzhen',.9)])]
sc.frame_start=0;sc.frame_end=135;sc.frame_set(0)
cam=add('Orthographic',D.cameras.new('Orthographic'));cam.data.type='ORTHO';sc.camera=cam
sc.render.engine="BLENDER_WORKBENCH";w=sc.display.shading;w.light='STUDIO';w.color_type='TEXTURE';w.show_cavity=True;w.cavity_type='WORLD';w.show_object_outline=False;w.background_type='WORLD'
sc.world.color=(.57,.57,.57);sc.render.image_settings.file_format='PNG'
sc.render.resolution_percentage=100;sc.render.resolution_x=456;sc.render.resolution_y=840;sc.view_settings.view_transform='Standard'
def shoot(key,x,y,z,h):
 cam.data.ortho_scale=h
 cam.location=(x,y,z)
 cam.rotation_euler=(Vector((x,0,z))-cam.location).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=bpy.path.abspath('//exports/'+key+'.png')
 bpy.ops.render.render(write_still=True)
if draft or globals().get('still',False):
 for i,arm in enumerate(arms):
  h=(2.34 if i else 1.92);x=arm.location.x
  for j in range(3):
   arm.rotation_euler.z=-j*pi/2
   shoot(('Block' if draft else 'Model')+str(i)+str(j),x,-6,h*.495,h)
  arm.rotation_euler.z=0
else:
 cam.data.ortho_scale=4.51;cam.location=(0,-6,1.19);cam.rotation_euler=(pi/2,0,0)
 sc.render.resolution_x=1600;sc.render.resolution_y=1000
if not draft and not globals().get("still",False):
 for i,(pos,color,strength,radius) in enumerate([((-2,-3,5),(.79,.89,1),470,3),((1.7,1.5,3.9),(1,.64,.39),620,2),((4,-4,2.5),(.91,.97,1),250,3)]):
  ob=add('Atelier '+str(i),D.lights.new('Atelier '+str(i),'AREA'));ob.location=pos;ob.data.energy=strength;ob.data.color=color;ob.data.size=radius
  ob.rotation_euler=(Vector((0,0,1.2))-ob.location).to_track_quat('-Z','Y').to_euler()

