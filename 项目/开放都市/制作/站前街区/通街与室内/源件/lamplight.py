from pathlib import Path
import math,json,numpy as np
base=Path(r'D:/DevelopTools/Unity资深美术/项目/开放都市/制作/站前街区/通街与室内')
if __name__=='__main__' and 'bpy' not in globals():
 from PIL import Image
 t=np.linspace(-1,1,256)
 u,v=np.meshgrid(t,t);r2=u*u+v*v
 b=np.exp(-r2*4.7)*.19+np.exp(-r2*22)*.30+np.exp(-r2*87)*.38+np.exp(-u*u*7-v*v*1245)*.15
 Image.fromarray(np.uint8(np.clip(b,0,1)*255)).save(base/'源件/Lamplight.png')
else:
 import bpy
 for ob in list(bpy.context.scene.objects):
  ob.select_set(False)
  if ob.name=='Opaline':bpy.data.objects.remove(ob,do_unlink=True)
 lamps=[(-3.58,5.41,11,1.68),(-11.71,5.41,25,1.68),(7.57,5.41,25,1.68),(10.11,5.41,11,1.68)]
 lamps+=[(20.9,7.72,z,1.28) for z in [7,13,23,29]]
 lamps+=[(x,3.74,-7.86,1.43) for x in [-6,-2,2,6]]
 lamps+=[(x,5.27,27,1.18) for x in [-4.15,4.15]]
 lamps+=[(-20+i*.5,4.23-.79*math.sin(i*math.pi/14),z,.87) for i in range(1,14,2) for z in [27.55,36.64]]
 lamps+=[(x,8.85,-10.29,1.47) for x in np.arange(-22,21,3.73)]
 lamps+=[(-6,10.36,4,1.49)]
 vertices=[];uv=[];faces=[];colors=[]
 for j,(x,y,z,r) in enumerate(lamps):
  t=len(vertices)
  for u,v in [(-1,-1),(-1,1),(1,1),(1,-1)]:
   vertices.append((-x-u*r,-z,y+v*r));uv.append(((u+1)*.5,(v+1)*.5));colors.append((1,.61,.24,r/2))
  faces.append((t,t+1,t+2,t+3))
 me=bpy.data.meshes.new('Opaline');me.from_pydata(vertices,[],faces);me.update()
 ob=bpy.data.objects.new('Opaline',me);bpy.context.scene.collection.objects.link(ob)
 me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.array(uv,'f').ravel())
 me.color_attributes.new(name='Paint',type='BYTE_COLOR',domain='CORNER').data.foreach_set('color_srgb',np.array(colors,'f').ravel())
 ob.select_set(True)
 print(bpy.ops.export_scene.fbx(filepath=bpy.path.abspath('//exports/Opaline.fbx'),use_selection=True,apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,object_types={'MESH'},colors_type='SRGB',prioritize_active_color=True,use_triangles=True,bake_anim=False,axis_forward='-Z',axis_up='Y',path_mode='STRIP'))
 ob.display_type='WIRE';ob.hide_render=True;ob['Note']='Unity additive pass with Lamplight.png'
 print(len(lamps))
