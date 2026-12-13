import bpy,os
from mathutils import Vector as V
sc=bpy.context.scene;out=bpy.path.abspath('//exports/')
def aim(ob,target):ob.rotation_euler=(V(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def studio():
 sc.world.color=(.046,.06,.103)
 sc.world.use_nodes=True;next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.055,.072,.132,1)
 for i,(pos,size,col,power) in enumerate([((-2,-3,3.4),3,(1,.87,.8),135),((1.5,-2,2),2.5,(.71,.86,1),79),((1,1.35,2.5),2,(.55,.84,1),180),((-1.4,.7,1.3),1.5,(1,.46,.23),84)]):
  b=bpy.data.lights.new('Studio'+str(i),'AREA');b.energy=power;b.size=size;b.color=col
  o=bpy.data.objects.new(b.name,b);sc.collection.objects.link(o);o.location=pos;aim(o,(0,0,1.18))
 c=bpy.data.cameras.new('PortraitCamera');o=bpy.data.objects.new(c.name,c);sc.collection.objects.link(o);sc.camera=o
if not sc.camera:studio()
def snap(name,cam=(.55,-3,1.65),at=(0,0,1.55),span=.52,x=760,y=760,frame=None,samples=4,fast=False):
 if frame!=None:sc.frame_set(frame)
 c=sc.camera;c.location=cam;aim(c,at);c.data.type='ORTHO';c.data.ortho_scale=span
 sc.render.engine='BLENDER_WORKBENCH' if fast else 'CYCLES'
 if fast:
  sh=sc.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='WORLD';sh.curvature_ridge_factor=.32;sh.show_specular_highlight=False
 sc.cycles.samples=samples;sc.cycles.use_denoising=False;sc.cycles.max_bounces=1;sc.cycles.use_adaptive_sampling=False
 sc.render.resolution_percentage=100;sc.render.resolution_x=x;sc.render.resolution_y=y;sc.render.image_settings.file_format='PNG'
 sc.render.filepath=os.path.join(out,name+'.png')
 bpy.ops.render.render(write_still=True)
