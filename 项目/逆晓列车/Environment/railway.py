"""Reverse Dawn. Independent Blender 5 workspace. X = right, Y = travel, Z = up.
Run using exec(compile(...)) with BASE set to the directory containing Paint/."""
import bpy, math, os, random, json
from math import sin,cos,atan2,sqrt,pi,radians as D
from mathutils import Vector as V, Matrix,Euler
from pathlib import Path
base=Path(BASE)
export=Path(bpy.path.abspath('//exports'))
models=export/'Models';models.mkdir(exist_ok=True,parents=True)
scene=bpy.context.scene
for obj in list(bpy.data.objects):bpy.data.objects.remove(obj,do_unlink=True)
for col in list(bpy.data.collections):bpy.data.collections.remove(col)
for db in [bpy.data.meshes,bpy.data.materials,bpy.data.images]:
    for item in list(db):
        if item.users==0:db.remove(item)
scene.unit_settings.system='METRIC'
def material(name,sky=False):
    mat=bpy.data.materials.new(name);mat.use_nodes=True
    nt=mat.node_tree
    bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    def tex(key,name,y):
        n=nt.nodes.new('ShaderNodeTexImage');n.location=(-570,y)
        n.image=bpy.data.images.load(str(base/'Paint'/('NX_'+name+'.png')),check_existing=True);n.image.pack()
        nt.links.new(n.outputs[0],bs.inputs[key])
    if not sky:tex('Base Color',name,460)
    tex('Emission Color',name if sky else 'Incandescence',-40)
    bs.inputs['Emission Strength'].default_value=1.0 if sky else .85
    bs.inputs['Roughness'].default_value=.53
    if sky:bs.inputs['Base Color'].default_value=(0,0,0,1)
    return mat
paint=material('Enamel')
I,B,S,P,E,T,C,G,R,F,W,U,DW,WD,A,H,SE,J,M,IC,VIO,MV,CR,DP,L,Q,YL,HOT,FR,GL,FG,BR,CREST,CLOCK,TICKET,COMPASS,WAVE,MAP,FAN,DAWN=range(40)
LR=(-1,1)
zero=V((0,0,0))
I3=Matrix.Identity(3)
def rot(x=0,y=0,z=0):return Euler([D(v) for v in (x,y,z)]).to_matrix()
def uv(ch,u,v):
    if ch==-1:return (u,v)
    if ch>=32:
        a=ch-32
        return ((a%4+(10+492*u)/512)/4,1-(2+a//4+(502-492*v)/512)/4)
    return ((ch%8+.068+.864*u)/8,1-(ch//8+.932-.864*v)/8)
class Mesh:
    def __init__(self,n,p=(0,0,0),mat=None):
        self.name=n;self.p=V(p);self.mat=mat or paint;self.v=[];self.f=[];self.uv=[]
    def add(self,vs,fs,ch,center=None,uvs=None):
        k=len(self.v);vs=list(map(V,vs));self.v.extend(vs)
        for j,f in enumerate(fs):
            c=ch if isinstance(ch,int) else ch[j]
            corners=[vs[i] for i in f]
            if uvs:coords=uvs[j]
            elif len(f)==4:coords=[(0,0),(1,0),(1,1),(0,1)]
            elif len(f)==3:coords=[(0,0),(1,0),(.5,1)]
            else:coords=[(.5+.5*cos(a*2*pi/len(f)),.5+.5*sin(a*2*pi/len(f))) for a in range(len(f))]
            if center!=None and (corners[1]-corners[0]).cross(corners[2]-corners[0]).dot(corners[0]-V(center))<0:
                f=f[::-1];coords=coords[::-1]
            self.f.append(tuple(i+k for i in f));self.uv.extend(uv(c,*p) for p in coords)
    def make(self):
        fullname=asset+'__'+self.name
        me=bpy.data.meshes.new(fullname)
        me.from_pydata([v-self.p for v in self.v],[],self.f)
        me.uv_layers.new(name='Paint')
        me.uv_layers.active.data.foreach_set('uv',[k for q in self.uv for k in q])
        me.materials.append(self.mat)
        if me.validate(verbose=True):print('Check geometry:',fullname)
        me.update()
        ob=bpy.data.objects.new(fullname,me)
        collection.objects.link(ob);ob.location=self.p
        return ob
catalog={};items={};groups={}
def begin(n,group='Line'):
    global asset,parts,collection,rec
    asset=n;parts=[]
    if group not in groups:
        groups[group]=bpy.data.collections.new(group);scene.collection.children.link(groups[group])
    collection=bpy.data.collections.new(n);groups[group].children.link(collection)
    rec={'name':n,'group':group,'parts':[],'boxes':[]}
    catalog[n]=rec
    part('Body')
def part(n,p=(0,0,0),mat=None):
    global g
    g=Mesh(n,p,mat);parts.append(g)
def xyz(p):return [round(p[i],5) for i in (0,2,1)]
def hit(p,size,n='Floor',parent=''):
    rec['boxes'].append(dict(name=n,parent=parent,p=xyz(p),s=xyz(size)))
def end():
    objects=[]
    for mesh in parts:
        if not mesh.f:continue
        ob=mesh.make();objects.append(ob)
        rec['parts'].append(dict(name=mesh.name,p=xyz(mesh.p),mat=mesh.mat.name,
            lo=xyz(ob.bound_box[0]),hi=xyz(ob.bound_box[6]),tris=sum(len(f)-2 for f in mesh.f)))
    items[asset]=objects
def rect(w,l,b=0):
    x=w/2;y=l/2;b=min(b,x*.98,y*.98)
    return [(-x+b,-y),(x-b,-y),(x,-y+b),(x,y-b),(x-b,y),(-x+b,y),(-x,y-b),(-x,-y+b)] if b else [(-x,-y),(x,-y),(x,y),(-x,y)]
def prism(p,points,h,c,m=I3,rim=0,trim=None):
    n=len(points);p=V(p)
    if rim:
        r=min(.4*h,rim);rx=max(abs(x) for x,y in points);ry=max(abs(y) for x,y in points)
        rings=[(-h*.5,r),(-h*.5+r,0),(h*.5-r,0),(h*.5,r)]
    else:rings=[(-h*.5,0),(h*.5,0)];rx=ry=1
    vs=[p+m@V((x*(1-r/rx),y*(1-r/ry),z)) for z,r in rings for x,y in points]
    t=len(vs)-n;faces=[list(reversed(range(n))),list(range(t,t+n))];chs=[c,c]
    for j in range(len(rings)-1):
        for a in range(n):
            b=(a+1)%n;h0=n*j
            faces.append([a+h0,b+h0,b+h0+n,a+h0+n]);chs.append(trim if trim!=None and rim and j!=1 else c)
    g.add(vs,faces,chs)
def box(p,s,c,b=0,m=I3,r=0,t=None):prism(p,rect(s[0],s[1],b),s[2],c,m,r,t)
def beam(p,q,w,c,h=None,b=0):
    v=V(q)-V(p)
    if v.length<.0001:return
    box((V(p)+V(q))*.5,(w,h or w,v.length),c,b,v.to_track_quat('Z','Y').to_matrix())
def lathe(p,profile,c,n=16,m=I3,dx=1,dy=1,caps=True,phase=0):
    p=V(p);vs=[]
    for z,rad in profile:
        for i in range(n):
            a=phase+i*2*pi/n;vs.append(p+m@V((dx*rad*cos(a),dy*rad*sin(a),z)))
    fs=[];ch=[]
    for j in range(len(profile)-1):
        for i in range(n):
            a=i+j*n;b=(i+1)%n+j*n
            fs.append([a,b,b+n,a+n]);ch.append(c if isinstance(c,int) else c[j])
    if caps:
        fs.extend([list(reversed(range(n))),list(range(len(vs)-n,len(vs)))])
        ch.extend([ch[0],ch[-1]])
    g.add(vs,fs,ch)
def cyl(p,r,h,c,n=16,m=I3,top=None):
    lathe(p,[(-h/2,r),(h/2,top if top!=None else r)],c,n,m)
def orb(p,s,c,n=12,bands=8,m=I3):
    x,y,z=s;lathe(p,[(z*sin(pi*(i/bands-.5)),max(.018,cos(pi*(i/bands-.5)))) for i in range(bands+1)],c,n,m,x,y)
def ring(p,outer,w,h,c,n=48,m=I3,start=0,stop=360,dy=1):
    p=V(p);vs=[];fs=[];full=abs(stop-start-360)<.001
    for i in range(n+int(not full)):
        a=D(start+(stop-start)*i/n)
        for r,z in [(outer-w,-h/2),(outer,-h/2),(outer,h/2),(outer-w,h/2)]:vs.append(p+m@V((r*cos(a),dy*r*sin(a),z)))
    for i in range(n):
        a=4*i;b=(a+4)%len(vs)
        for j in range(4):
            k=(j+1)%4;fs.append([a+j,b+j,b+k,a+k])
    if not full:fs.extend([[0,1,2,3],list(reversed(range(4*n,4*n+4)))])
    g.add(vs,fs,c)
def panel(p,w,h,c,m=I3):
    g.add([V(p)+m@V((x,y,0)) for x,y in rect(w,h)],[[0,1,2,3]],c)
def disk(p,r,c,m=I3,n=48):
    vs=[V(p)];coords=[(.5,.5)]
    for i in range(n):
        a=i*pi*2/n;vs.append(V(p)+m@V((r*cos(a),r*sin(a),0)));coords.append((.5+.5*cos(a),.5+.5*sin(a)))
    fs=[[0,i+1,(i+1)%n+1] for i in range(n)]
    g.add(vs,fs,c,uvs=[[coords[j] for j in f] for f in fs])
def chevron(x,y,z,w,d,c,turn=0):
    pts=[(-w,0),(-w,-d), (0,.57*w-d),(w,-d),(w,0),(0,.57*w)]
    prism((x,y,z),pts,.012,c,rot(z=turn))
def bolt(p,r=.06,c=G,m=I3):cyl(p,r,.04,c,8,m)
def rag(p,q,h,c,segments=10,sag=.4):
    prev=p
    for i in range(1,segments+1):
        t=i/segments;cur=V(p).lerp(V(q),t)+V((0,0,-sin(t*pi)*sag))
        beam(prev,cur,h,c);prev=cur
front=rot(90);side=rot(0,90)
def land(name,w,d,ch=0):
    begin(name);hit((0,0,-.21),(w,d,.42))
    box((0,0,-.52),(w-.3,d-.1,.54),I,.45,r=.09,t=C)
    box((0,0,-.26),(w,d,.38),B,.24,r=.055,t=S)
    box((0,0,-.103),(w-.06,d-.02,.15),ch or S,.2)
def lantern(p,s=1,c=YL):
    lathe(p,[(-.64,.19),(-.56,.24),(-.52,.2),(-.44,.29),(-.30,.40),(0,.44),(.31,.4),(.47,.27),(.52,.23),(.59,.28),(.66,.19)], [C,I,c,c,c,c,c,c,I,G],12,Matrix.Diagonal((s,s,s)))
    for h,r in [(-.32,.407),(.32,.407),(0,.449)]:cyl((p[0],p[1],p[2]+s*h),r*s,.024*s,C,12)
    cyl((p[0],p[1],p[2]-.82*s),.047*s,.44*s,F,6)
def export_set():
    bpy.ops.object.select_all(action='DESELECT')
    for i,(name,obs) in enumerate(items.items()):
        for ob in obs:ob.select_set(True)
        bpy.context.view_layer.objects.active=obs[0]
        if locals().get('do_export',True):
            bpy.ops.export_scene.fbx(filepath=str(models/(name+'.fbx')),use_selection=True,object_types={'MESH'},use_mesh_modifiers=True,apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,axis_forward='Z',axis_up='Y',mesh_smooth_type='OFF',bake_anim=False,add_leaf_bones=False,path_mode='STRIP',use_triangles=True)
        for ob in obs:
            ob.select_set(False)
            ob.location+=V(((i%6)*42,(i//6)*44,0))
            if name.startswith('Sky') and name[3:] in ['Harbor','Cloud','Corona','Sunrise']:
                ob.hide_set(True);ob.hide_render=True
    (export/'catalog.json').write_text(json.dumps({'entries':list(catalog.values())},indent=2),encoding='utf8')
    print('Count',len(items),'tris',sum(p['tris'] for a in catalog.values() for p in a['parts']))


