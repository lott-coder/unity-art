import bpy, numpy as np, math
from math import sin,cos,pi
sc=bpy.context.scene
for ob in list(sc.objects):
 ob.select_set(False)
 if ob.name.startswith('Movement') or ob.name.startswith('MinuteHand') or ob.name.startswith('HourHand'):
  bpy.data.objects.remove(ob,do_unlink=True)
parts=[]
def part(key,points,z,thick,col):
 n=len(points);v=[(-x,-q,y) for q in (z,z+thick) for x,y in points]
 p=[list(range(n)),list(range(n,n*2))[::-1]]
 for i in range(n):
  j=(i+1)%n;p.append([j,i,i+n,j+n])
 me=bpy.data.meshes.new(key)
 me.from_pydata(v,[],p);me.update()
 ob=bpy.data.objects.new(key,me);sc.collection.objects.link(ob)
 uv=me.uv_layers.new(name='UVMap')
 for u in uv.data:u.uv=(.966,.05)
 attr=me.color_attributes.new(name='Paint',type='BYTE_COLOR',domain='CORNER')
 attr.data.foreach_set('color_srgb',np.tile(np.array(col,'f')/255,(len(me.loops),1)).ravel())
 ob.select_set(True);parts.append(ob)
part('Movement',[(cos(i*pi/12)*.088,sin(i*pi/12)*.088) for i in range(24)],.075,.032,(243,62,34,201))
part('HourHand',[(-.052,-.104),(.052,-.104),(.062,.423),(0,.565),(-.062,.423)],.009,.024,(20,23,53,209))
part('MinuteHand',[(-.029,-.155),(.029,-.155),(.03,.608),(0,.731),(-.03,.608)],.043,.022,(16,42,75,216))
print(bpy.ops.export_scene.fbx(filepath=bpy.path.abspath('//exports/NorthDial.fbx'),use_selection=True,apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,object_types={'MESH'},colors_type='SRGB',prioritize_active_color=True,use_triangles=True,bake_anim=False,axis_forward='-Z',axis_up='Y',path_mode='STRIP'))
src=bpy.data.objects['02_SunsetClock'].data.materials[0]
for j in range(4):
 a=j*pi/2
 for i,ob in enumerate(parts):
  du=ob if j==0 else ob.copy()
  if j:sc.collection.objects.link(du)
  else:du.data.materials.append(src)
  du.location=(6-1.324*sin(a),-4+1.324*cos(a),9)
  du.rotation_euler.z=a
  du.scale=(1,-1,1)
# Blended sky options, select morning-day cell for authoring preview.
sky=bpy.data.objects['Sky'].data
for v in sky.uv_layers.active.data:
 v.uv=(.5+.5*v.uv.x,.5+.5*v.uv.y)
print('Clock faces ready')
