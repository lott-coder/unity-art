from arrive import *
from material import materials
import layout
import shutil,uuid
from fontTools import subset
from fontTools.varLib.instancer import instantiateVariableFont
head='%YAML 1.1\n%TAG !u! tag:unity3d.com,2011:\n'
def guid(s):return uuid.uuid5(uuid.NAMESPACE_URL,'station.pause/print/'+s.replace('StationPrint.mat','StationInk.mat')).hex
def write(file,t):
 if not file.exists() or file.read_text(encoding='utf8')!=t:file.write_text(t,encoding='utf8',newline='\n')
def dep(file,kind,data='',folder=False):
 rel=file.relative_to(game.parent).as_posix()
 meta=Path(str(file)+'.meta'); uid=guid(rel)
 if meta.exists():
  assert 'guid: '+uid in meta.read_text(encoding='utf8'),meta
 else:
  write(meta,'fileFormatVersion: 2\nguid: '+uid+'\n'+('folderAsset: yes\n' if folder else '')+kind+':\n  externalObjects: {}\n'+data+'  userData: \n  assetBundleName: \n  assetBundleVariant: \n')
def fonts():
 chars='0123456789: '+''.join(n.label[0] for n in allnodes if n.label)
 dest=game/'Type'/'StationSC.ttf'
 if not dest.exists() or not set(map(ord,chars)).issubset(TTFont(dest).getBestCmap()):
  base=TTFont('NotoSansSC.ttf')
  opts=subset.Options();opts.name_IDs=['*']
  sub=subset.Subsetter(options=opts);sub.populate(text=chars);sub.subset(base)
  f=instantiateVariableFont(base,{'wght':800},inplace=True)
  for nr in f['name'].names:
   if nr.nameID in (1,2,3,4,6,16,17):
    nr.string=('Regular' if nr.nameID in (2,17) else 'StationSC').encode(nr.getEncoding())
  f.save(cache/'station.ttf');shutil.copyfile(cache/'station.ttf',dest)
 dep(dest,'TrueTypeFontImporter','''  serializedVersion: 4
  fontSize: 42
  forceTextureCase: -2
  characterSpacing: 0
  characterPadding: 1
  includeFontData: 1
  fontName: StationSC
  fontNames:
  - StationSC
  fallbackFontReferences: []
  customCharacters:
  fontRenderingMode: 0
  ascentCalculationMode: 1
  useLegacyBoundsCalculation: 0
  shouldRoundAdvanceValue: 1
''')
 license=game/'Type'/'StationSC-OFL.txt';dep(license,'TextScriptImporter')
 write(license,Path('OFL.txt').read_text(encoding='utf8')+'\nStationSC is a renamed weight 800 subset of Noto Sans SC for StationPause.\n')
def artwork():
 for id,info in parts.items():
  if id not in live and not any(n.im==id for n in allnodes):continue
  dest=game/('Cels' if id in keyframes else 'Print')/('SP_'+id+'.png'); source=live.get(id,cache/(id+'.png'))
  dep(dest,'TextureImporter','''  serializedVersion: 12
  internalIDToNameTable: []
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
  isReadable: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 1
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  compressionQuality: 100
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 0
  alignment: 0
  spritePivot: {x: 0.5, y: 0.5}
  spritePixelsToUnits: 100
  spriteBorder: {x: 0, y: 0, z: 0, w: 0}
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteGenerateFallbackPhysicsShape: 0
  textureType: 8
  textureShape: 1
  platformSettings:
  - serializedVersion: 3
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: '''+('1' if id in keyframes else '0')+'''
    compressionQuality: 100
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    physicsShape: []
    bones: []
    spriteID: 5e97eb03825dee720800000000000000
    internalID: 0
    vertices: []
    indices:
    edges: []
    weights: []
    nameFileIdTable: {}
''')
  if not dest.exists() or dest.read_bytes()!=source.read_bytes():shutil.copyfile(source,dest)
def val(x):
 if np.ndim(x)==0:return '0' if abs(x)<.0000001 else '%.8g'%x
 return '{'+', '.join(k+': '+val(r) for k,r in zip('xyzw',x))+'}'
def idref(n):return '{fileID: '+str(n)+'}'
def ref(id,file):return '{fileID: '+str(id)+', guid: '+guid('Menu/'+file)+', type: '+('3' if id in [21300000,12800000] else '2')+'}'
def color(c):return '{r: %.6f, g: %.6f, b: %.6f, a: 1}'%tuple(int(c[j:j+2],16)/255 for j in (1,3,5))
def obj(t,i,name,go=0):
 return f'--- !u!{t} &{i}\n{name}:\n  m_ObjectHideFlags: 0\n  m_CorrespondingSourceObject: {{fileID: 0}}\n  m_PrefabInstance: {{fileID: 0}}\n  m_PrefabAsset: {{fileID: 0}}\n'+('  m_GameObject: '+idref(go)+'\n' if go else '')
def clip(i,j):
 opening=i<0
 name='FirstDive' if opening else clipname(i,j)
 duration=seconds if opening else lengths.get((i,j),5.6)
 frames=96 if i==j and not opening else round(duration*60)
 ts=np.linspace(0,duration,frames+1)
 poses=[plunge(t) if opening else sample(i,j,t) for t in ts]
 out={k:[] for k in ['Euler','Position','Scale','Float']}
 for id in keyframes:
  if id.startswith('In')!=opening:continue
  for pose in poses:pose['Cel_'+id]=(0,0,0,1,1,float(pose['_frame']==id))
 for key in poses[0]:
  if key.startswith('_'):continue
  target=stageNodes[key].path
  if opening:target=target.removeprefix('Board/')
  data=np.array([p[key] for p in poses])
  x,y,z,k,l=data[:,:5].T
  zero=np.zeros_like(x)
  things={'Position':np.stack([x,-y,zero],axis=-1),'Euler':np.stack([zero,zero,-z],axis=-1),'Scale':np.stack([k,l,zero+1],axis=-1)}
  if data.shape[1]==6:things['Float']=data[:,5]
  for kind,values in things.items():
   # All owned channels sampled on every state, including constants
   if key.startswith('Cel_') and kind!='Float':continue
   if kind=='Euler' and key not in ('Dive','Brace','Vault','PortraitDive','Surface','NearCargo','NearSleeve','Glance','Spray','Ripple','Flare','Foam','Break','Pavement','Switchback','Rush','Signal','Air0','Air1','Air2'):continue
   if kind=='Scale' and key not in ('Dive','Brace','Vault','PortraitDive','Nape','Descent','Surface','NearCargo','NearSleeve','Glance','Ripple','Flare','Break','LastSun'):continue
   indices=[0,frames] if np.ptp(values,axis=0).max()<1e-6 else list(range(frames+1))
   slope=PchipInterpolator(ts,values).derivative()(ts)
   binary=kind=='Float' and (key.startswith('Cel_') or key in ('Nape','Dive','Vault','Brace','PortraitDive','Descent'))
   if binary:indices=sorted(set([0]+[q for q in range(1,len(ts)) if values[q]!=values[q-1]]+[frames]))

   tan='0.33333334' if kind=='Float' else '{x: 0.33333334, y: 0.33333334, z: 0.33333334}'
   body='  - curve:\n      serializedVersion: 2\n      m_Curve:\n'
   for q in indices:
    if binary and q>0 and values[q]!=values[q-1]:
     body+=f'''      - serializedVersion: 3
        time: {val(ts[q]-.0003)}
        value: {val(values[q-1])}
        inSlope: 0
        outSlope: 0
        tangentMode: 0
        weightedMode: 0
        inWeight: {tan}
        outWeight: {tan}
'''
    dv='0' if binary else val(slope[q]);body+=f'''      - serializedVersion: 3
        time: {val(ts[q])}
        value: {val(values[q])}
        inSlope: {dv}
        outSlope: {dv}
        tangentMode: 0
        weightedMode: 0
        inWeight: {tan}
        outWeight: {tan}
'''
   body+='      m_PreInfinity: 2\n      m_PostInfinity: 2\n      m_RotationOrder: 4\n'
   if kind=='Float':body+='    attribute: m_Alpha\n'
   body+='    path: '+target+'\n'
   if kind=='Float':body+='    classID: 225\n    script: {fileID: 0}\n'
   out[kind].append(body)
 s=head+obj(74,7400000,'AnimationClip')+f'''  m_Name: {name}
  serializedVersion: 6
  m_Legacy: 1
  m_Compressed: 0
  m_UseHighQualityCurve: 1
  m_RotationCurves: []
  m_CompressedRotationCurves: []
'''
 for kind,rows in out.items():s+='  m_'+kind+'Curves:\n'+''.join(rows)
 s+='''  m_PPtrCurves: []
  m_SampleRate: 60
  m_WrapMode: '''+('2' if i==j and not opening else '8')+'''
  m_Bounds:
    m_Center: {x: 0, y: 0, z: 0}
    m_Extent: {x: 0, y: 0, z: 0}
  m_ClipBindingConstant:
    genericBindings: []
    pptrCurveMapping: []
  m_AnimationClipSettings:
    serializedVersion: 2
    m_AdditiveReferencePoseClip: {fileID: 0}
    m_AdditiveReferencePoseTime: 0
    m_StartTime: 0
    m_StopTime: '''+val(duration)+'''
    m_OrientationOffsetY: 0
    m_Level: 0
    m_CycleOffset: 0
    m_HasAdditiveReferencePose: 0
    m_LoopTime: '''+str(int(i==j and not opening))+'''
    m_LoopBlend: 0
    m_LoopBlendOrientation: 0
    m_LoopBlendPositionY: 0
    m_LoopBlendPositionXZ: 0
    m_KeepOriginalOrientation: 0
    m_KeepOriginalPositionY: 1
    m_KeepOriginalPositionXZ: 0
    m_HeightFromFeet: 0
    m_Mirror: 0
  m_EditorCurves: []
  m_EulerEditorCurves: []
  m_HasGenericRootTransform: 0
  m_HasMotionFloatCurves: 0
  m_Events: []
'''
 f=game/'Motion'/(name+'.anim')
 dep(f,'NativeFormatImporter','  mainObjectFileID: 7400000\n')
 write(f,s);return ref(7400000,'Motion/'+name+'.anim')
def mono(uid):return '  m_Enabled: 1\n  m_EditorHideFlags: 0\n  m_Script: {fileID: 11500000, guid: '+uid+', type: 3}\n  m_Name: \n  m_EditorClassIdentifier: \n'
def publish():
 init()
 # Four opaque gutters outside the stage. Tabs hides them during time-of-day preview.
 tab=layout.board.children[1]
 for id,x,y,w,h in [('West',-8000,-4000,8000,9000),('East',1600,-4000,8000,9000),('North',0,-4000,1600,4000),('South',0,900,1600,4000)]:
  tab.art('Void',x,y,name=id,wh=(w,h))
 for f in [game,game/'Type',game/'Print',game/'Motion',game/'Cels']:
  dep(f,'DefaultImporter',folder=True);f.mkdir(exist_ok=True)
 fonts();artwork();materials(dep,write,guid,ref,game,head)
 entry=clip(-1,0)
 refs=[clip(i,j) for i,j in [(a,a) for a in range(4)]+list(stories)]
 for k,n in enumerate(allnodes):n.g=1000000+k*20
 pose=sample(0,0,0);pose.update(plunge(seconds))
 s=head
 for n in allnodes:
  g=n.g; root=n==layout.root; p=n.parent
  v=pose.get(n.id,n.xy) if n.path.startswith('Board/Stage/') and not n.path.startswith('Board/Stage/Time/') else n.xy
  x,y,r,k,l=v[:5]; alpha=v[5] if len(v)>5 else 1
  if n.id.startswith('Cel_'):alpha=int(n.im in ('RD00','In00'))
  w,h=n.wh; px=py=.5
  if n.im:
   W0,H0,ox,oy,_,_=parts[n.im];px=-ox/W0;py=1+oy/H0
   if not w:w,h=W0,H0
  ax,ay=((.5,.5) if root or n.id=='Board' else (0,1))
  if n.id in ['Clock','Hint']:x-=800;y-=450
  if p==layout.root:ax=ay=.5
  idx=p.children.index(n) if p else 0
  components=[]
  def component(t,name,raw):
   c=g+len(components)+1;components.append(obj(t,c,name,g)+raw);return c
  def ui(uid,body):return component(114,'MonoBehaviour',mono(uid)+body)
  component(224,'RectTransform',f'''  m_LocalRotation: {val([0,0,sin(radians(-r/2)),cos(radians(-r/2))])}
  m_LocalPosition: {val([x,-y,0])}
  m_LocalScale: {val([k,l,1])}
  m_ConstrainProportionsScale: 0
  m_Children:'''+(''.join('\n  - '+idref(z.g+1) for z in n.children) if n.children else ' []')+f'''
  m_Father: {idref(p.g+1 if p else 0)}
  m_RootOrder: {idx}
  m_LocalEulerAnglesHint: {val([0,0,-r])}
  m_AnchorMin: {val([ax,ay])}
  m_AnchorMax: {val([ax,ay])}
  m_AnchoredPosition: {val([x,-y])}
  m_SizeDelta: {val([w,h])}
  m_Pivot: {val([px,py])}
''')
  if root:
   component(223,'Canvas','''  m_Enabled: 1
  serializedVersion: 3
  m_RenderMode: 0
  m_Camera: {fileID: 0}
  m_PlaneDistance: 100
  m_PixelPerfect: 0
  m_ReceivesEvents: 1
  m_OverrideSorting: 0
  m_OverridePixelPerfect: 0
  m_SortingBucketNormalizedSize: 0
  m_AdditionalShaderChannelsFlag: 0
  m_SortingLayerID: 0
  m_SortingOrder: 200
  m_TargetDisplay: 0
''')
   ui('0cd44c1031e13a943bb63640046fad76','''  m_UiScaleMode: 1
  m_ReferencePixelsPerUnit: 100
  m_ScaleFactor: 1
  m_ReferenceResolution: {x: 1600, y: 900}
  m_ScreenMatchMode: 1
  m_MatchWidthOrHeight: 0.5
  m_PhysicalUnit: 3
  m_FallbackScreenDPI: 96
  m_DefaultSpriteDPI: 96
  m_DynamicPixelsPerUnit: 1
  m_PresetInfoIsWorld: 0
''')
   ui('dc42784cf147c0c48a680349fa168899','''  m_IgnoreReversedGraphics: 1
  m_BlockingObjects: 0
  m_BlockingMask:
    serializedVersion: 2
    m_Bits: 4294967295
''')
   component(111,'Animation','''  m_Enabled: 1
  serializedVersion: 3
  m_Animation: '''+refs[0]+'\n  m_Animations:\n'+''.join('  - '+x+'\n' for x in refs)+'''  m_WrapMode: 0
  m_PlayAutomatically: 0
  m_AnimatePhysics: 0
  m_CullingType: 0
''')
  if n.id=='Board':
   component(111,'Animation','''  m_Enabled: 1
  serializedVersion: 3
  m_Animation: '''+entry+'''
  m_Animations:
  - '''+entry+'''
  m_WrapMode: 8
  m_PlayAutomatically: 1
  m_AnimatePhysics: 0
  m_CullingType: 0
''')
  if n.cb:component(225,'CanvasGroup',f'''  m_Enabled: 1
  m_Alpha: {val(alpha)}
  m_Interactable: {int(n.id=='Roam')}
  m_BlocksRaycasts: {int(n.id=='Roam')}
  m_IgnoreParentGroups: 0
''')
  if n.im or n.label:
   component(222,'CanvasRenderer','  m_CullTransparentMesh: 1\n')
   common='  m_Material: {fileID: 0}\n  m_Color: '+color(n.label[2] if n.label else '#ffffff')+'\n  m_RaycastTarget: '+str(int(n.action))+'''
  m_RaycastPadding: {x: 0, y: 0, z: 0, w: 0}
  m_Maskable: 1
  m_OnCullStateChanged:
    m_PersistentCalls:
      m_Calls: []
'''
   if n.im in live:common=common.replace('{fileID: 0}',ref(2100000,'StationPrint.mat'),1)
   if n.im:
    img=ui('fe87c0e1cc204ed48ad3b37840f39efc',common+'  m_Sprite: '+ref(21300000,('Cels/SP_' if n.im in keyframes else 'Print/SP_')+n.im+'.png')+'''
  m_Type: 0
  m_PreserveAspect: 0
  m_FillCenter: 1
  m_FillMethod: 4
  m_FillAmount: 1
  m_FillClockwise: 1
  m_FillOrigin: 0
  m_UseSpriteMesh: 0
  m_PixelsPerUnitMultiplier: 1
''')
   if n.label:
    ui('5f7201a12d95ffc409449d95f23cf332',common+'''  m_FontData:
    m_Font: '''+ref(12800000,'Type/StationSC.ttf')+'''
    m_FontSize: '''+str(n.label[1])+'''
    m_FontStyle: 0
    m_BestFit: 0
    m_MinSize: 12
    m_MaxSize: 96
    m_Alignment: 4
    m_AlignByGeometry: 1
    m_RichText: 0
    m_HorizontalOverflow: 1
    m_VerticalOverflow: 1
    m_LineSpacing: 1
  m_Text: '''+json.dumps(n.label[0])+'\n')
   if n.action:
    ui('4e29b1a8efbd4b44bb3f3716e73f07ff','''  m_Navigation:
    m_Mode: 0
    m_WrapAround: 0
    m_SelectOnUp: {fileID: 0}
    m_SelectOnDown: {fileID: 0}
    m_SelectOnLeft: {fileID: 0}
    m_SelectOnRight: {fileID: 0}
  m_Transition: 1
  m_Colors:
    m_NormalColor: {r: 1, g: 1, b: 1, a: 1}
    m_HighlightedColor: {r: 0.65, g: 1, b: 1, a: 1}
    m_PressedColor: {r: 1, g: 0.54, b: 0.4, a: 1}
    m_SelectedColor: {r: 1, g: 1, b: 1, a: 1}
    m_DisabledColor: {r: 0.94, g: 0.94, b: 0.94, a: 1}
    m_ColorMultiplier: 1
    m_FadeDuration: 0.055
  m_Interactable: 1
  m_TargetGraphic: '''+idref(img)+'''
  m_OnClick:
    m_PersistentCalls:
      m_Calls: []
''')
  s+=obj(1,g,'GameObject')+'  serializedVersion: 6\n  m_Component:\n'+''.join('  - component: '+idref(g+1+q)+'\n' for q in range(len(components)))+f'''  m_Layer: 5
  m_Name: {n.id}
  m_TagString: Untagged
  m_Icon: {{fileID: 0}}
  m_NavMeshLayer: 0
  m_StaticEditorFlags: 0
  m_IsActive: {int(n.active)}
'''+''.join(components)
 f=game/'StationPause.prefab'
 dep(f,'PrefabImporter');write(f,s)
 print('Built',len(allnodes),'nodes',len(refs),'animations')
if __name__=='__main__':publish()

