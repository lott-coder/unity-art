"""Publish the portrait rig after the original print pass. Never writes runtime code."""
from publish import *
from stride import tmp,work,seat,curve
import re,zipfile,hashlib
src0=here.parent/'历史/04站前缓行/StationPause.zip'
old=zipfile.ZipFile(src0)
def original(rel):
 filename=next(t for t in old.namelist() if t.replace('\\','/')=='Menu/'+rel)
 return old.read(filename).decode('utf8')
def sprite(name,field=False):
 f=game/'Print'/('SP_'+name+'.png')
 source=(tmp if name=='Crossing' else work)/(name+'.png')
 if not f.exists() or f.read_bytes()!=source.read_bytes():shutil.copyfile(source,f)
 meta=original('Print/SP_Dive.png.meta').replace(guid('Menu/Print/SP_Dive.png'),guid('Menu/Print/'+f.name))
 if field:
  for k in ['sRGBTexture','spriteMode','alphaIsTransparency','textureType']:
   meta=re.sub(k+': .+',k+': 0',meta)
 if name=='Crossing':meta=meta.replace('2048','4096')
 write(Path(str(f)+'.meta'),meta)
def fabric():
 base=original('StationInk.shader')
 sh=game/'StationBreeze.shader'
 dep(sh,'ShaderImporter','  defaultTextures: []\n  nonModifiableTextures: []\n  preprocessorOverride: 0\n')
 shader=base.replace('Menu/Print','Menu/Breeze').replace('Properties {','''Properties {
  _AB ("Bind A + B", 2D) = "gray" {}
  _C ("Bind C", 2D) = "gray" {}
  _Columns ("Sheet columns",Float) = 0
  _Rows ("Sheet rows",Float) = 1''').replace('sampler2D _MainTex;','''sampler2D _MainTex, _AB, _C;
  float4 _MainTex_TexelSize;
  float _Columns, _Rows;''').replace('fixed4 src=tex2D(_MainTex,input.uv);','''float2 uv=input.uv;
    if (_Columns>0.5) {
      float2 tiles=float2(_Columns,_Rows);
      float n=_Rows>1 ? fmod(floor(input.color.r*63.75+0.5),64.0) : min(floor(input.color.r*4),3.0);
      float2 border=_MainTex_TexelSize.xy*tiles*.5;
      uv=(clamp(uv,border,1-border)+float2(fmod(n,_Columns),_Rows-1-floor(n/_Columns)))/tiles;
    } else {
      float4 ab=tex2D(_AB,uv)*127.5-64;
      float2 c=tex2D(_C,uv).rg*127.5-64;
      float3 w=input.color.rgb*2-1;
      uv+=(ab.xy*w.r+ab.zw*w.g+c*w.b)*_MainTex_TexelSize.xy*float2(-1,1);
    }
    float2 x=ddx(uv),y=ddy(uv);
    float footprint=max(length(x*_MainTex_TexelSize.zw),length(y*_MainTex_TexelSize.zw));
    float aa=saturate((footprint-1.4)*0.85)*.245;
    float2 d0=(x+y)*aa, d1=(x-y)*aa;
    fixed4 src=(tex2D(_MainTex,uv+d0)+tex2D(_MainTex,uv-d0)+tex2D(_MainTex,uv+d1)+tex2D(_MainTex,uv-d1))*.25;''').replace('paint*input.color.rgb','paint').replace('  #pragma vertex','  #pragma target 3.0\n  #pragma vertex')
 write(sh,shader)
 for name in ('Current','Jacket','Sway','RestAir','Swing','Reach','Crossing','Blink'):
  mat=game/('Station'+name+'.mat')
  dep(mat,'NativeFormatImporter','  mainObjectFileID: 2100000\n')
  s=original('StationPrint.mat').replace('StationPrint','Station'+name).replace(guid('Menu/StationInk.shader'),guid('Menu/'+sh.name))
  if name in ['Crossing','Blink']:
   s=s.replace('m_Floats: []','m_Floats:\n    - _Columns: %d\n    - _Rows: %d'%((8,8) if name=='Crossing' else (4,1)))
  else:
   env='m_TexEnvs:'
   for id in ('AB','C'):
    sprite(name+id,True)
    env+=f'''
    - _{id}:
        m_Texture: {{fileID: 2800000, guid: {guid('Menu/Print/SP_'+name+id+'.png')}, type: 3}}
        m_Scale: {{x: 1, y: 1}}
        m_Offset: {{x: 0, y: 0}}'''
   s=s.replace('m_TexEnvs: []',env)
  write(mat,s)
 for key in ('Blink','Crossing','Torso','Tag','Lanyard','Pillow','Shins','FarShin'):sprite(key)
base='Stage/CenYe/'
dive='Dive/PortraitDive'
walk='Stroll/PortraitStroll'
rest='Rest/PortraitRest'
def pathof(n):
 if n.startswith('Swim'):return base+dive+'/'+n
 if n in ('Pillow','Shins','FarShin'):return base+rest+'/'+n
 return base+walk+'/'+n
motions=[]
def channel(name,duration):
 tracks={'Position':[],'Euler':[],'Float':[]}
 motions.append((name,duration,tracks))
 def add(node,attr,ts,vs,linear=False):
  kind=attr if attr in tracks else 'Float'
  scalar=kind=='Float'
  vs=np.asarray(vs)
  if not linear and len(ts)>3 and node!='Swim/Lids':
   from scipy.interpolate import CubicSpline
   vs[-1]=vs[0]
   slope=CubicSpline(ts,vs,bc_type='periodic')(ts,1)
  else:slope=np.zeros_like(vs)
  if linear:slope[:]=(vs[-1]-vs[0])/duration
  tan='0.33333334' if scalar else '{x: 0.33333334, y: 0.33333334, z: 0.33333334}'
  body='  - curve:\n      serializedVersion: 2\n      m_Curve:\n'
  for t,v0,sl in zip(ts,vs,slope):
   body+=f'''      - serializedVersion: 3
        time: {val(t)}
        value: {val(v0)}
        inSlope: {val(sl)}
        outSlope: {val(sl)}
        tangentMode: 0
        weightedMode: 0
        inWeight: {tan}
        outWeight: {tan}
'''
  body+='      m_PreInfinity: 2\n      m_PostInfinity: 2\n      m_RotationOrder: 4\n'
  if scalar:body+='    attribute: m_Color.'+attr+'\n'
  body+='    path: '+pathof(node)+'\n'
  if scalar:body+='    classID: 114\n    script: {fileID: 11500000, guid: fe87c0e1cc204ed48ad3b37840f39efc, type: 3}\n'
  tracks[kind].append(body)
 def key(node,attr,fn,freq=8):
  ts=np.linspace(0,duration,round(duration*freq)+1)
  values=np.asarray([fn(t) for t in ts])
  if attr=='Position':values=np.stack([values[:,0],-values[:,1],ts*0],axis=1)
  elif attr=='Euler':values=np.stack([ts*0,ts*0,-values],axis=1)
  else:values=.5+.5*np.clip(values,-1,1)
  add(node,attr,ts,values)
 return key,add
def animation():
 # One board, free-running layers. The title, page sampler and entrance
 # never address these tracks. Loop periods intentionally differ.
 k,add=channel('Footfall',4/3)
 add('Crossing','r',[0,4/3],[0.,1.],True)
 def upper(t):
  x,y=seat(t*.75)
  a=t*tau*.75
  return ((x-539)*.4375+1.6*sin(a-.45), (y-817)*.4375+2.0*sin(2*a-.8))
 k('Torso','Position',upper,30)
 k('Torso','Euler',lambda t:.66*sin(t*tau*.75+.9)+.18*sin(1.5*t*tau),24)
 k('Torso','g',lambda t:.93*cos(t*tau*.75-.5),16)
 for n in ['Tag','Lanyard']:
  k(n,'Position',lambda t:tuple((seat(t*.75)-[539,817])*.4375),30)
 k,_=channel('EveningWind',10.25)
 def w(t,a=0):return .52*sin(3*t*tau/10.25+a)+.28*sin(5*t*tau/10.25+1.1+a)+.17*sin(8*t*tau/10.25-1.7+a)
 k('Torso','r',lambda t:w(t-.16))
 k('Torso','b',lambda t:w(t-.46,1.4))
 for n,off in [('Tag',.12),('Lanyard',.48)]:
  k(n,'r',lambda t:w(t-off))
  k(n,'g',lambda t:w(t-off,pi/2))
  k(n,'b',lambda t:sin(2*t*tau/10.25+off*4))
  k(n,'Euler',lambda t:4.4*w(t-off+.44,-.65))
 k,_=channel('Buoyancy',15.6)
 def floatup(t):return .74*sin(3*t*tau/15.6-.95)+.21*sin(5*t*tau/15.6+1.1)+.05*sin(t*tau/15.6)
 def soft(t):return between(t,.86,2.15)*between(t,15.6,14.35)
 k('Swim','Position',lambda t:(soft(t)*(10*sin(2*t*tau/15.6)+3*floatup(t)),soft(t)*16*floatup(t)))
 k('Swim','Euler',lambda t:soft(t)*(1.19*floatup(t-.72)+.43*sin(2*t*tau/15.6)))
 k('Swim','r',lambda t:soft(t)*floatup(t-.45))
 k('Swim','g',lambda t:soft(t)*(.64*floatup(t-1.08)+.35*sin(7*t*tau/15.6)))
 k('Swim','b',lambda t:soft(t)*(.64*sin(4*t*tau/15.6+1)+.3*floatup(t-.67)))
 k,add=channel('Eyelids',17.45)
 ts=[0];vs=[.08]
 for t,r in [(2.36,1),(6.37,1.22),(11.96,.92),(12.32,.72),(15.84,1)]:
  for dt,y in [(0,.08),(.022,.36),(.044,.61),(.065,.91),(.105,.91),(.134,.61),(.166,.36),(.206,.08)]:
   ts.append(t+r*dt);vs.append(y)
 # Explicit zero tangents prevent an atlas overshoot between blinks.
 add('Swim/Lids','r',ts+[17.45],vs+[.08])
 k,_=channel('Siesta',16.8)
 def air(t):return .70*sin(t*tau/16.8*4)+.19*sin(t*tau/16.8*3-.5)-.1*cos(t*tau/16.8*8)
 k('Pillow','r',air)
 k('Pillow','g',lambda t:.47*air(t-.48)+.44*sin(t*tau/16.8*5))
 k('Pillow','b',lambda t:.62*air(t-1.1)+.34*sin(t*tau/16.8*2))
 k,_=channel('Pendulum',13.75)
 def swing(t,pts):
  return curve(*zip(*pts))(t%13.75)
 def near(t):return swing(t,[(0,0),(1.16,0),(1.49,.28),(2.13,-1),(2.86,.67),(3.62,-.39),(4.35,.14),(5.04,0),(7.63,0),(8.29,-.56),(9.15,.27),(9.98,-.09),(10.7,0),(13.75,0)])
 def far(t):return swing(t,[(0,0),(1.83,0),(2.52,.64),(3.17,-.38),(4.06,.13),(4.8,0),(8.42,0),(9.1,-.38),(9.88,.93),(10.57,-.52),(11.32,.23),(12.05,-.1),(12.8,0),(13.75,0)])
 k('Shins','r',near,15);k('FarShin','r',far,15)
 k('Shins','b',lambda t:near(t-.21),15)
def clips():
 template=original('Motion/StationEntrance.controller')
 ctl=template[:template.index('--- !u!1102')]
 states=template[template.index('--- !u!1102'):]
 layer=ctl[ctl.index('  - serializedVersion: 5'):]
 graph=states
 for i,(name,d,tracks) in enumerate(motions,1):
  f=game/'Motion'/(name+'.anim')
  dep(f,'NativeFormatImporter','  mainObjectFileID: 7400000\n')
  s=original('Motion/FirstDive.anim')
  t=s[:s.index('  m_EulerCurves:')].replace('FirstDive',name)
  for typ in ['Euler','Position','Scale','Float']:
   arr=tracks.get(typ,[])
   t+='  m_'+typ+'Curves:'+('\n'+''.join(arr) if arr else ' []\n')
  t+=re.sub('m_StopTime: .*','m_StopTime: '+val(d),s[s.index('  m_PPtrCurves:'):]).replace('m_LoopTime: 0','m_LoopTime: 1').replace('m_WrapMode: 8','m_WrapMode: 2')
  write(f,t)
  def rename(x):
   return x.replace('Base Layer',name).replace('FirstDive',name).replace('110700000',str(110700000+i)).replace('110200000',str(110200000+i)).replace(guid('Menu/Motion/FirstDive.anim'),guid('Menu/Motion/'+name+'.anim'))
  ctl+=rename(layer);graph+=rename(states)
 write(game/'Motion/StationEntrance.controller',ctl+graph)
 # The old 12-pixel rise moved the pillow through the arms' support line.
 s=original('Motion/ControlsIdle.anim')
 def hold(m):return re.sub(r'(value|inSlope|outSlope): \{x: .*?\}',r'\1: {x: 398.5, y: -29, z: 0}',m[0]) if 'value:' in m[0] else m[0]
 a=s.index('    path: Board/Stage/CenYe/Rest\n',s.index('  m_PositionCurves:'))
 start=s.rindex('  - curve:',0,a)
 segment=re.sub(r'(inSlope|outSlope): \{x: .*?\}',r'\1: {x: 0, y: 0, z: 0}',hold([s[start:a]]))
 write(game/'Motion/ControlsIdle.anim',s[:start]+segment+s[a:])

def assemble():
 s=original('StationPause.prefab')
 def find(n):
  index=s.index('  m_Name: '+n+'\n')
  return int(s[s.rindex('--- !u!1 &',0,index)+10:].splitlines()[0])
 def attach(g,ids,new=False):
  nonlocal s
  a=s.index('--- !u!1 &'+str(g)+'\n')
  z=s.index('--- !u!',s.index('--- !u!224 &',a)+8)
  sub=s[a:z].replace('  m_Children: []','  m_Children:'+''.join('\n  - '+idref(c+1) for c in ids))
  if not new:
   sub=sub.replace('  - component: '+idref(g+2)+'\n','').replace('  - component: '+idref(g+3)+'\n','')
   z=s.index('--- !u!',s.index('--- !u!114 &',z)+8)
  s=s[:a]+sub+s[z:]
 def add(id,parent,ix,name,key,mat,wh,pos=(0,0),pivot=(.5,.5)):
  nonlocal s
  x,y=pos;w,h=wh
  c=.5 if mat not in ['Blink','Crossing'] else 0.
  s+=obj(1,id,'GameObject')+'  serializedVersion: 6\n  m_Component:\n'+''.join('  - component: '+idref(id+j)+'\n' for j in [1,2,3])+f'''  m_Layer: 5
  m_Name: {name}
  m_TagString: Untagged
  m_Icon: {{fileID: 0}}
  m_NavMeshLayer: 0
  m_StaticEditorFlags: 0
  m_IsActive: 1
'''+obj(224,id+1,'RectTransform',id)+f'''  m_LocalRotation: {{x: 0, y: 0, z: 0, w: 1}}
  m_LocalPosition: {val([x,-y,0])}
  m_LocalScale: {{x: 1, y: 1, z: 1}}
  m_ConstrainProportionsScale: 0
  m_Children: []
  m_Father: {idref(parent+1)}
  m_RootOrder: {ix}
  m_LocalEulerAnglesHint: {{x: 0, y: 0, z: 0}}
  m_AnchorMin: {{x: 0.5, y: 0.5}}
  m_AnchorMax: {{x: 0.5, y: 0.5}}
  m_AnchoredPosition: {val([x,-y])}
  m_SizeDelta: {val([w,h])}
  m_Pivot: {val(pivot)}
'''+obj(222,id+2,'CanvasRenderer',id)+'  m_CullTransparentMesh: 1\n'+obj(114,id+3,'MonoBehaviour',id)+mono('fe87c0e1cc204ed48ad3b37840f39efc')+f'''  m_Material: {ref(2100000,'Station'+mat+'.mat')}
  m_Color: {{r: {c}, g: {c}, b: {c}, a: 1}}
  m_RaycastTarget: 0
  m_RaycastPadding: {{x: 0, y: 0, z: 0, w: 0}}
  m_Maskable: 1
  m_OnCullStateChanged:
    m_PersistentCalls:
      m_Calls: []
  m_Sprite: {ref(21300000,'Print/SP_'+key+'.png')}
  m_Type: 0
  m_PreserveAspect: 0
  m_FillCenter: 1
  m_FillMethod: 4
  m_FillAmount: 1
  m_FillClockwise: 1
  m_FillOrigin: 0
  m_UseSpriteMesh: 0
  m_PixelsPerUnitMultiplier: 1
'''
 d,w,r=[find('Portrait'+n) for n in ('Dive','Stroll','Rest')]
 attach(d,[2200000]);attach(w,[2200100,2200120,2200140,2200160]);attach(r,[2200240,2200200,2200220])
 sc=1032/1254
 add(2200000,d,0,'Swim','Dive','Current',(1032,1032))
 add(2200020,2200000,0,'Lids','Blink','Blink',(200*sc,160*sc),(-329*sc,123*sc))
 attach(2200000,[2200020],True)
 sc=.4375
 add(2200100,w,0,'Crossing','Crossing','Crossing',(448,800*sc),(0,380*sc))
 add(2200120,w,1,'Torso','Torso','Jacket',(448,840*sc),(0,0),(.5,1-768/840))
 for i,n in enumerate(['Tag','Lanyard']):add(2200140+20*i,w,2+i,n,n,'Sway',(224,384*sc),(0,0),(1,1-118/384))
 sc=939/1536
 add(2200240,r,0,'FarShin','FarShin','Reach',(704*sc,1184*sc),(-496*sc,0))
 add(2200200,r,1,'Shins','Shins','Swing',(704*sc,1184*sc),(-496*sc,0))
 add(2200220,r,2,'Pillow','Pillow','RestAir',(936*sc,1024*sc),(300*sc,0))
 write(game/'StationPause.prefab',s)
if __name__=='__main__':
 fabric();animation();clips();assemble()

