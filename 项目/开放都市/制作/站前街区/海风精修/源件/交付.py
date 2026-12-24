from pathlib import Path
import hashlib,shutil,re
P=Path(r'D:/やりたい放題/开放都市/Assets/Game/Content/Environment')
A=Path('源件');dest=Path('导出');base=Path('旧版/Environment')
targets=[]
def deploy(path):
 targets.append(path)
def content(src):
 return Path(src).read_text(encoding='utf-8-sig')
def emit(name,t):
 (dest/name).write_text(t,encoding='utf8',newline='\n')
 deploy(name)
def copy(p):
 shutil.copy2(p,dest/p.name);deploy(p.name)
def uid(key):return hashlib.md5(('YunagiSea2412/'+key).encode()).hexdigest()
sets={}
for key in ['StoneShade','Breakwater','Ginkgo','GlassArc','Workshop']:
 meta=content(base/'InteriorField.png.meta')
 tile='0' if key=='Breakwater' else '1'
 meta=re.sub('guid: [a-z0-9]+','guid: '+uid(key),meta)
 meta=meta.replace('maxTextureSize: 2048','maxTextureSize: '+('4096' if key=='GlassArc' else '2048'))
 meta=meta.replace('filterMode: 1','filterMode: 2').replace('aniso: 1','aniso: 4')
 meta=meta.replace('wrapU: 1','wrapU: '+tile).replace('wrapV: 1','wrapV: '+tile)
 if key=='Ginkgo':meta=meta.replace('mipMapsPreserveCoverage: 0','mipMapsPreserveCoverage: 1').replace('alphaTestReferenceValue: 0.5','alphaTestReferenceValue: 0.38')
 if key=='Workshop':meta=meta.replace('sRGBTexture: 0','sRGBTexture: 1')
 emit(key+'.png.meta',meta);copy(A/(key+'.png'))
 sets[key]='    - _'+key+':\n        m_Texture: {fileID: 2800000, guid: '+uid(key)+', type: 3}\n        m_Scale: {x: 1, y: 1}\n        m_Offset: {x: 0, y: 0}\n'
for m in ['CoveredRooms','DuskSurface','PortalShade']:
 s=content(base/(m+'.mat')).replace('m_TexEnvs: []','m_TexEnvs:')
 t=sets['GlassArc'] if m=='PortalShade' else ''.join(v for k,v in sets.items() if k!='GlassArc')
 emit(m+'.mat',s.replace('    m_TexEnvs:\n','    m_TexEnvs:\n'+t))
for m in ['YunagiEvening.shader','TunnelShade.shader','EveningDepth.png']:copy(A/m)
deploy('Yunagi.fbx')
for k in targets:
 if not (dest/k).exists():raise FileNotFoundError(k)
for k in targets:
 if not (P/k).exists() or (P/k).read_bytes()!=(dest/k).read_bytes():
  shutil.copyfile(dest/k,P/k)
  print('applied',k)

