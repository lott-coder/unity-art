from ink import *
def materials(dep,write,guid,name,out,header):
 sh=out/'StationInk.shader'
 dep(sh,'ShaderImporter','  defaultTextures: []\n  nonModifiableTextures: []\n  preprocessorOverride: 0\n')
 write(sh,Path('StationInk.shader').read_text(encoding='utf8'))
 mat=out/'StationPrint.mat'
 dep(mat,'NativeFormatImporter','  mainObjectFileID: 2100000\n')
 body=header+'''--- !u!21 &2100000
Material:
  serializedVersion: 8
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {fileID: 0}
  m_PrefabInstance: {fileID: 0}
  m_PrefabAsset: {fileID: 0}
  m_Name: StationPrint
  m_Shader: {fileID: 4800000, guid: '''+guid('Menu/StationInk.shader')+''', type: 3}
  m_ValidKeywords: []
  m_InvalidKeywords: []
  m_LightmapFlags: 4
  m_EnableInstancingVariants: 0
  m_DoubleSidedGI: 0
  m_CustomRenderQueue: -1
  stringTagMap: {}
  disabledShaderPasses: []
  m_SavedProperties:
    serializedVersion: 3
    m_TexEnvs: []
    m_Ints: []
    m_Floats: []
    m_Colors:
    - _Ink: {r: 0.095, g: 0.08, b: 0.235, a: 1}
    - _Paper: {r: 1, g: 0.987, b: 0.972, a: 1}
    - _Fire: {r: 1, g: 0.26, b: 0.118, a: 1}
  m_BuildTextureStacks: []
'''
 write(mat,body)
