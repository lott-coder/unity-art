"""在空白 Blender 独立副本执行。只写 //exports/ring，重复运行复用本练习场景。
第一次执行建模、测量，随后可在 Blender Python 控制台依次调用 render_case。
"""
import bpy as b
import math, time, json, statistics
from math import sin, cos, tau
from mathutils import Vector
from pathlib import Path

dest = Path(b.path.abspath('//exports/ring'))
dest.mkdir(parents=True, exist_ok=True)
tag = 'SunDial.'
s = b.data.scenes.get(tag+'Study') or b.data.scenes.new(tag+'Study')
b.context.window.scene = s
r = s.render

def mat(name, color, metal, rough):
    m = b.data.materials.get(tag+name) or b.data.materials.new(tag+name)
    if not m.use_nodes:
        m.use_nodes = True
    node = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    node.inputs['Base Color'].default_value = (*color, 1)
    node.inputs['Metallic'].default_value = metal
    node.inputs['Roughness'].default_value = rough
    m.diffuse_color = (*color,1)
    return m

def new(name, data, loc=(0,0,0)):
    o = b.data.objects.new(tag+name, data)
    s.collection.objects.link(o)
    o.location = loc
    return o

def solid(name, pts, faces, m, width):
    mesh = b.data.meshes.new(tag+name)
    mesh.from_pydata(pts,[],faces)
    mesh.update()
    mesh.materials.append(m)
    for f in mesh.polygons:
        f.use_smooth = True
    o = new(name,mesh)
    if width:
        mod = o.modifiers.new('Edge radius','BEVEL')
        mod.width, mod.segments, mod.limit_method = width, 2, 'ANGLE'
        mod.angle_limit = 0.34
        mod.harden_normals = True
        normal = o.modifiers.new('Broad faces','WEIGHTED_NORMAL')
        normal.keep_sharp = True
        normal.weight = 45
    return o

def band(name, a, c, lo, hi, material, radius, n=112):
    pts, faces = [], []
    for j in range(n):
        u = tau*j/n
        pts.extend((x*cos(u), x*sin(u), z) for x,z in [(a,lo),(c,lo),(c,hi),(a,hi)])
        for k in range(4):
            p, q = j*4, ((j+1)%n)*4
            faces.append((p+k,q+k,q+(k+1)%4,p+(k+1)%4))
    return solid(name,pts,faces,material,radius)

def repeat(name, profile, angles, z, height, material, radius):
    pts, faces, n = [], [], len(profile)
    for u in angles:
        start = len(pts)
        for level in (z,z+height):
            pts.extend((x*cos(u)-y*sin(u), x*sin(u)+y*cos(u),level) for x,y in profile)
        faces.extend([tuple(range(start+n-1,start-1,-1)),tuple(range(start+n,start+2*n))])
        for k in range(n):
            i,j = start+k,start+(k+1)%n
            faces.append((i,j,j+n,i+n))
    return solid(name,pts,faces,material,radius)

def setup():
    if len(s.objects):
        if s.get('built') != 1:
            raise ValueError('请在新副本中建立练习场景')
        return
    r.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.samples = 24
    s.cycles.use_adaptive_sampling = False
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 4
    s.cycles.seed = 31
    r.threads_mode, r.threads = 'FIXED', 10
    r.resolution_x, r.resolution_y, r.resolution_percentage = 560,448,100
    r.image_settings.file_format, r.image_settings.color_mode = 'PNG','RGB'
    s.world = b.data.worlds.new(tag+'World')
    s.world.use_nodes = True
    bg = next(n for n in s.world.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (.21,.245,.34,1)
    bg.inputs[1].default_value = .55
    cam = new('Camera',b.data.cameras.new(tag+'Camera'),(2.6,-4.5,5.7))
    cam.data.type, cam.data.ortho_scale = 'ORTHO', 2.56
    cam.rotation_euler = (Vector((0,0,.075))-cam.location).to_track_quat('-Z','Y').to_euler()
    s.camera = cam
    for name,loc,power,size in [('Key',(-2,-2,3),240,2.55),('Fill',(2.7,1.8,2.1),170,1.5),('Rim',(-2.2,2,1.3),92,1.2)]:
        lamp = new(name,b.data.lights.new(tag+name,'AREA'),loc)
        lamp.data.energy, lamp.data.size = power, size
        lamp.rotation_euler = (-lamp.location).to_track_quat('-Z','Y').to_euler()
    gold = mat('Gold',(.85,.435,.116),.83,.27)
    amber = mat('Brass',(.42,.141,.045),.74,.34)
    jade = mat('Jade',(.014,.146,.149),.26,.25)
    gem = mat('Gem',(.71,.116,.043),.20,.23)
    stone = mat('Ground',(.022,.035,.051),.02,.65)
    mat('Clay',(.35,.35,.35),0,.58)
    solid('Ground',[(-6,-6,-.001),(6,-6,-.001),(6,6,-.001),(-6,6,-.001)],[(0,1,2,3)],stone,0)
    band('Body',.374,1.0,0,.145,amber,.028)
    band('Mirror',.396,.972,.142,.172,jade,.008)
    band('Outer',.932,.982,.136,.201,gold,.011)
    band('Inner',.363,.442,.013,.216,gold,.022)
    band('Hairline',.487,.5,.169,.181,gold,.004)
    band('Guide',.85,.862,.169,.182,gold,.004)
    ticks = [i*tau/72 for i in range(72) if i%3]
    repeat('Ticks',[(.876,-.007),(.914,-.007),(.914,.007),(.876,.007)],ticks,.17,.014,gold,.003)
    repeat('Hour',[(.811,0),(.89,-.019),(.93,0),(.89,.019)], [i*tau/24 for i in range(24)],.17,.022,gold,.005)
    repeat('Sun',[(.501,0),(.699,-.083),(.837,0),(.699,.083)],[i*tau/12 for i in range(12)],.168,.041,gold,.009)
    repeat('Heart',[(.556,0),(.695,-.052),(.789,0),(.695,.052)],[i*tau/12 for i in range(12)],.203,.014,gem,.004)
    repeat('Dew',[(.583,0),(.642,-.041),(.728,0),(.642,.041)],[(i+.5)*tau/12 for i in range(12)],.168,.024,gold,.006)
    s['built'] = 1
    b.context.view_layer.update()

def surfaces():
    return [o for o in s.objects if o.type=='MESH' and o.name!=tag+'Ground']

def update(segments):
    for o in surfaces():
        mod=o.modifiers[0]
        n = segments
        if n == 'mix':
            n = 2 if o.name in [tag+'Body', tag+'Inner', tag+'Outer'] else 1
        mod.segments = max(1,n)
        mod.show_viewport = mod.show_render = n>0
    b.context.view_layer.update()

def measure():
    choices = [0,1,2,5,'mix']
    timings = {str(n): [] for n in choices}
    results = {}
    for i in range(11):
        order = choices[i%5:] + choices[:i%5]
        for n in order:
            start = time.perf_counter()
            update(n)
            dt = (time.perf_counter()-start)*1000
            if i: timings[str(n)].append(round(dt,3))
            dg = b.context.evaluated_depsgraph_get()
            meshes = [o.evaluated_get(dg).data for o in surfaces()]
            results[str(n)] = dict(verts=sum(len(m.vertices) for m in meshes),
                                   tris=sum(len(m.loop_triangles) for m in meshes))
    for k,row in results.items():
        row['median_ms'] = round(statistics.median(timings[k]),3)
        row['eval_ms'] = timings[k]
    info = dict(version=b.app.version_string, resolution=[r.resolution_x,r.resolution_y], samples=s.cycles.samples,
                change='segment settings and view layer update, incl. Python', results=results)
    (dest/'测量.json').write_text(json.dumps(info,indent=2),encoding='utf8')
    update(2)
    print(results)

def render_case(n, look='base'):
    update(n)
    for o in surfaces():
        slot = o.material_slots[0]
        slot.link = 'OBJECT' if look=='clay' else 'DATA'
        if look=='clay': slot.material=b.data.materials[tag+'Clay']
    light = s.objects[tag+'Key']
    light.location = (-3,-2,1.1) if look=='low' else (-2,-2,3)
    light.rotation_euler = (-light.location).to_track_quat('-Z','Y').to_euler()
    r.filepath = '//exports/ring/'+look+str(n)+'.png'
    b.ops.render.render(scene=s.name,write_still=True)
    print(r.filepath)

setup()
if __name__=='__main__':
    measure()
