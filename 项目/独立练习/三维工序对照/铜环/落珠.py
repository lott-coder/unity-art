"""在独立副本的新场景内比较碰撞代理。每次执行新建场景，不覆盖已有场景。"""
from pathlib import Path
import bpy as b
import math, csv
from math import sin,cos,tau

out = Path(b.path.abspath('//exports/ring'))
out.mkdir(exist_ok=True,parents=True)
s = b.data.scenes.new('Drop.Study')
b.context.window.scene = s
s.render.fps, s.frame_start, s.frame_end = 60,1,36
b.ops.rigidbody.world_add()
world = s.rigidbody_world
world.substeps_per_frame=12
cache = world.point_cache
cache.frame_start,cache.frame_end = 1,36
assert not cache.use_disk_cache

def physics(o, mode, shape):
    b.ops.object.select_all(action='DESELECT')
    b.context.view_layer.objects.active = o
    o.select_set(True)
    b.ops.rigidbody.object_add(type=mode)
    body=o.rigid_body
    body.collision_shape=shape
    body.use_margin=True
    body.collision_margin=.0001
    body.restitution=0
    body.linear_damping=0

def ring(name,n,shape,x,y):
    vs, fs=[],[]
    for j in range(n):
        t=tau*(j+.5)/n
        vs.extend((r*cos(t),r*sin(t),z) for r,z in [(.363,0),(1,0),(1,.145),(.363,.145)])
        for k in range(4):
            a,c=4*j,4*((j+1)%n)
            fs.append((a+k,c+k,c+(k+1)%4,a+(k+1)%4))
    m=b.data.meshes.new(name)
    m.from_pydata(vs,[],fs)
    m.update()
    o=b.data.objects.new(name,m)
    s.collection.objects.link(o)
    o.location=(x,y,0)
    physics(o,'PASSIVE',shape)
    return len(m.loop_triangles)

balls=[]
for number, (n,shape) in enumerate(((112,'MESH'),(112,'CONVEX_HULL'),(8,'MESH'),(24,'MESH'))):
    name=shape+str(n)
    x=number*2.4
    for row, (label, offset) in enumerate((('center',0),('rim',.252),('solid',.68))):
        # 分排隔离，避免贴边的球碰到中心球。
        y=row*2.4
        tris=ring(name+'_'+label+'_floor',n,shape,x,y)
        b.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=.10,location=(x+offset,y,1.2))
        ball=b.context.active_object
        ball.name=name+'_'+label
        physics(ball,'ACTIVE','SPHERE')
        balls.append(((name,tris,label),ball))

with b.context.temp_override(point_cache=cache):
    b.ops.ptcache.bake(bake=True)
assert cache.is_baked
def playback(frames):
    log={}
    for frame in frames:
        s.frame_set(frame)
        for key,o in balls:
            p=o.matrix_world.translation
            log[frame,*key]=(round(p.x,6),round(p.y,6),round(p.z,6))
    return log

timeline=playback(range(1,37))
scrub=playback([36,1,26,32,7,36])
assert all(timeline[key]==v for key,v in scrub.items())
with (out/'落珠.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['frame','proxy','input_triangles','probe','world_x','world_y','world_z'])
    w.writerows([*key,*v] for key,v in timeline.items())
print('Baked',cache.is_baked,'read back',len(scrub))
for key,o in balls:
    print(key,timeline[36,*key])
s.frame_set(30)
