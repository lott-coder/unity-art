"""Build two GPU capacity probes and a new polar dial in a disposable Unity 2021.3.53f1 URP lab.
Node serialization defaults come from the installed Shader Graph package. No sample scene is copied."""
from pathlib import Path
import sys, json, re, uuid, math, copy
root, packages=map(Path,sys.argv[1:3])
out=root/'Assets'/'Star'
out.mkdir(exist_ok=True)
def save(path,s): path.write_text(s, encoding='utf8')
def ident(s): return uuid.uuid5(uuid.NAMESPACE_URL,'StarTide/'+s).hex
def ref(i): return {'m_Id':i}
nodes=packages/'com.unity.shadergraph/Samples~/NodeReference'
def load(n):
    p=next(nodes.rglob(n+'.shadergraph'))
    a=[json.loads(x) for x in re.findall(r'^{.*?^}',p.read_text(encoding='utf-8-sig'),re.S|re.M)]
    return {o['m_ObjectId']:o for o in a}
base=load('Truncate')
g=next(iter(base.values()))
g.update(m_ObjectId=ident('root'),m_Path='Star',m_Nodes=[],m_Edges=[],m_StickyNoteDatas=[],m_CategoryData=[],m_PreviewMode=0)
items=[g]
def find(db,typ):return next(t for t in db.values() if t['m_Type'].endswith('.'+typ))
target=find(base,'UniversalTarget')
target.update(m_SurfaceType=1,m_AlphaMode=2,m_RenderFace=0,m_CastShadows=False,m_ReceiveShadows=False)
items.extend([target,find(base,'UniversalUnlitSubTarget')])
g['m_ActiveTargets']=[ref(target['m_ObjectId'])]
def add(name,o,db,values,xy):
    t=copy.deepcopy(o)
    t['m_ObjectId']=ident(name)
    t['m_Group']=ref('')
    t['m_PreviewExpanded']=False
    if xy:t['m_DrawState']['m_Position'].update(x=xy[0],y=xy[1])
    for s in t['m_Slots']:
        v=copy.deepcopy(db[s['m_Id']])
        v['m_ObjectId']=s['m_Id']=ident(name+str(v['m_Id']))
        if v['m_Id'] in values:
            q=values[v['m_Id']]
            if isinstance(q,(list,tuple)):v['m_Value'].update(dict(zip('xyzw',q)))
            elif isinstance(v['m_Value'],dict):v['m_Value']={k:q for k in v['m_Value']}
            else:v['m_Value']=q
        items.append(v)
    items.append(t)
    g['m_Nodes'].append(ref(t['m_ObjectId']))
    return name
for c in ['m_VertexContext','m_FragmentContext']:
    g[c]['m_Blocks']=[]
    g[c]['m_Position']['x']=520
for o in base.values():
    desc=o.get('m_SerializedDescriptor','')
    if desc.startswith(('VertexDescription.','SurfaceDescription.')) and not desc.endswith('Emission'):
        name=desc.split('.')[-1]
        add(name,o,base,{0:(.16,1.65,1.45)} if name=='BaseColor' else {},None)
        g['m_VertexContext' if 'Vertex' in desc else 'm_FragmentContext']['m_Blocks'].append(ref(ident(name)))
def new(name,typ,x,y,**values):
    db=load(typ)
    return add(name,find(db,typ+'Node'),db,{int(k[1:]):v for k,v in values.items()},(x,y))
def link(a,i,b,j):
    def end(n,k):return {'m_Node':ref(ident(n)),'m_SlotId':k}
    g['m_Edges'].append({'m_OutputSlot':end(a,i),'m_InputSlot':end(b,j)})
new('polar','PolarCoordinates',-1630,180,v2=1,v3=1)
new('split','Split',-1360,180)
new('radius','Subtract',-1130,40,v1=.87)
new('width','Absolute',-888,40)
new('soft','Smoothstep',-650,40,v0=.003,v1=.021)
new('ring','OneMinus',-375,40)
new('scale','Multiply',-1130,410,v1=math.tau*16)
new('wave','Sine',-890,410)
new('gap','Smoothstep',-650,410,v0=-.72,v1=-.43)
new('dial','Multiply',-84,180)
new('fade','VertexColor',-800,760)
new('channel','Split',-510,760)
new('gain','Multiply',204,382)
for e in [('polar',4,'split',0),('split',1,'radius',0),('radius',2,'width',0),('width',1,'soft',2),
          ('soft',3,'ring',0),('split',2,'scale',0),('scale',2,'wave',0),('wave',1,'gap',2),
          ('ring',1,'dial',0),('gap',3,'dial',1),('fade',0,'channel',0),('channel',4,'gain',1),('dial',2,'gain',0),('gain',2,'Alpha',0)]:link(*e)
save(out/'Dial.shadergraph','\n\n'.join(json.dumps(o,indent=4) for o in items)+'\n')
# Same velocity ranges, rate and lifetime in both graphs. Only capacity changes.
template=packages/'com.unity.visualeffectgraph/Editor/Templates/SimpleParticleSystem.vfx'
src=template.read_text(encoding='utf8')
for cap in [512,32768]:
    title='Mist'+str(cap)
    t=src.replace('SimpleParticleSystem',title).replace('capacity: 32\n',f'capacity: {cap}\n')
    t=t.replace('m_SerializableObject: 16\n','m_SerializableObject: 24000\n')
    t=t.replace('m_SerializableObject: 1\n','m_SerializableObject: 0.8\n').replace('m_SerializableObject: 3\n','m_SerializableObject: 0.8\n')
    def adjust(m):
        z=json.loads(m[1])
        if 'center' in z:z={'center':dict(x=0,y=.6,z=0),'size':dict(x=8,y=5,z=3)}
        if 'vector' in z:
            z['vector']=dict(x=-4,y=-1,z=-1) if z['vector']['x']<0 else dict(x=4,y=2.8,z=1)
        if 'frames' in z:
            for a,b in zip(z['frames'],[.007,.021]): a.update(value=b,inTangent=.014,outTangent=.014)
        if 'colorKeys' in z:
            for a,col in zip(z['colorKeys'],[(.015,.36,.65),(.85,.35,.03)]):
                a['color']=dict(zip('rgba',[*col,1]))
            for a in z['alphaKeys']:a['alpha']*=.8
        return "m_SerializableObject: '"+json.dumps(z,separators=(',',':'))+"'"
    t=re.sub(r"m_SerializableObject: '(\{[^\n]+\})'",adjust,t)
    assert 'capacity: '+str(cap)+'\n' in t and '24000\n' in t
    save(out/(title+'.vfx'),t)