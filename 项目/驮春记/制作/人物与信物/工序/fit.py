def rigmake():
 data=bpy.data.armatures.new(nm)
 rig=bpy.data.objects.new(nm+'_Rig',data);coll.objects.link(rig);rig.location.x=off
 bpy.context.view_layer.objects.active=rig;rig.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for name,(par,pt) in bones.items():
  e=data.edit_bones.new(name);e.head=V(pt)*sc;e.tail=e.head+V((0,0,.06))
  if par:e.parent=data.edit_bones[par]
 bpy.ops.object.mode_set(mode='OBJECT');rig.select_set(False)
 return rig
def setup():
 global coll,sc,off,parts,w,co,lo,t,h,nm,bones,i
 parts=defaultdict(Mesh);nm=cast[i] if i<4 else ['ChippedBowl','SwallowKite','BrassAstrolabe'][i-4]
 coll=bpy.data.collections.new(nm);scene.collection.children.link(coll)
 off=[-1.95,-.65,.65,1.95,-1.55,0,1.55][i]
 if i<4:
  sc=S[i]/100;w=width[i];co,lo,t,h=pal[i];bones=ske()
 else:sc=.01
assembled=[]
for i in range(4 if rough else 7):
 setup()
 if i<4:
  shape();rig=rigmake()
 else:
  group(nm);token(i-3,None,(0,0,[.15,35,16][i-4]),1);rig=None
 obs=[d.make(k,rig) for k,d in parts.items()]
 print(nm,[(o.name,len(o.data.vertices))for o in obs])
 assembled.append((coll,rig,obs,bones,sc))
 if i>3:
  for o in obs:o.location.y=-2
if not rough and 'animate' in globals():animate()
def stage():
 scene.render.resolution_percentage=100
 try:scene.render.engine='CYCLES'
 except:print('cycles unavailable')
 scene.cycles.samples=3;scene.cycles.max_bounces=2;scene.cycles.use_denoising=True
 scene.world=bpy.data.worlds.new('Paper');scene.world.use_nodes=True
 bg=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
 bg.inputs[0].default_value=(.7,.78,.92,1);bg.inputs[1].default_value=.77
 scene.render.film_transparent=True
 scene.view_settings.view_transform='Standard'
 for j,p in enumerate([(3,-4,5),(-2.5,3,4)]):
  l=bpy.data.lights.new('Studio','AREA');l.energy=320 if not j else 430;l.shape='DISK';l.size=4
  ob=bpy.data.objects.new(l.name,l);scene.collection.objects.link(ob);ob.location=p;ob.rotation_euler=(V((0,0,1))-V(p)).to_track_quat('-Z','Y').to_euler()
 cam=bpy.data.objects.new('Contact',bpy.data.cameras.new('Lens'));scene.collection.objects.link(cam);scene.camera=cam
stage()
def photo(fn,angle=0,tilt=0,width=5.25,size=1460,height=600,target=(0,0,.92)):
 a=radians(angle);e=radians(tilt);v=V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
 cam=scene.camera;cam.location=V(target)+v*9;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO';cam.data.ortho_scale=width
 scene.render.resolution_x=size;scene.render.resolution_y=height;scene.render.filepath=O+fn+'.png'
 bpy.ops.render.render(write_still=True)
def turn(angle):
 for j,(col,rig,obs,bo,s) in enumerate(assembled):
  if j>3:col.hide_render=True;continue
  rig.rotation_euler.z=-radians(angle)
def views(prefix):
 for ang in [0,90,180,38]:
  turn(ang);photo(prefix+str(ang),size=1200 if rough else 2000,height=486 if rough else 810,target=(0,0,.94))
 turn(0)
if rough:views('fit')
