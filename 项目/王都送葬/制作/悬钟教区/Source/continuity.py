import bpy,os,math,time
from mathutils import Vector
sc=bpy.context.scene
def xyz(a):return Vector((a[0],a[2],a[1]))
sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100
sc.render.image_settings.file_format="JPEG";sc.render.image_settings.quality=96
sc.eevee.taa_render_samples=5;sc.render.use_file_extension=True
cam=bpy.data.objects.get("Kneeling study")
if not cam:
 cam=bpy.data.objects.new("Kneeling study",bpy.data.cameras.new("Transition"));bpy.data.collections['07 | Studies'].objects.link(cam)
cam.data.lens=15;cam.data.clip_end=240
for i in range(0,181,5):
 t=max(0,min(1,(i-26)/117));t=t*t*(3-2*t)
 eye=(-25+3*t,20-5*t,-8+t*12)
 target=(3,19.4-8.55*t,15+11*t)
 cam.location=xyz(eye);cam.rotation_euler=(xyz(target)-cam.location).to_track_quat('-Z','Y').to_euler()
 for k in ['location','rotation_euler']:cam.keyframe_insert(data_path=k,frame=i)
sc.camera=cam
for path,rx in [('Coffin.Lid',-108),('Shortcut',38.65981)]:
 ob=bpy.data.objects[path]
 if 'Lid' in path:ob.rotation_euler.y=math.radians(rx)
 else:ob.rotation_euler.x=math.radians(rx)
sc.frame_set(1)
out=bpy.path.abspath('//exports/ProcessionParish/')
os.makedirs(out,exist_ok=True)
sc.render.filepath='//exports/ProcessionParish/'

import bpy,math
sc=bpy.context.scene;nt=sc.world.node_tree
e=next(n for n in nt.nodes if n.type=='TEX_ENVIRONMENT')
t=nt.nodes.new('ShaderNodeTexCoord');t.location=(-1220,0)
v=nt.nodes.new('ShaderNodeMapping');v.location=(-931,0)
v.inputs['Rotation'].default_value[2]=-math.pi*.5
nt.links.new(t.outputs['Generated'],v.inputs['Vector']);nt.links.new(v.outputs[0],e.inputs[0])

sc.camera.data.lens=13.65
sc.render.filepath='//exports/ProcessionParish/Parish_'
sc.frame_start=12;sc.frame_end=166
sc.eevee.taa_render_samples=4
sc.render.use_persistent_data=True
sc.frame_set(136)

