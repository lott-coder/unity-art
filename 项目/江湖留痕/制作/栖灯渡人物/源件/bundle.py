"""直接绘制 ORA，再从 ORA 合成游戏帧。图集与 Unity 导入参数均由原稿生成。"""
from figures import *
from pathlib import Path
from io import BytesIO
import json,zipfile,hashlib,sys,os
from xml.etree import ElementTree as ET
from collections import defaultdict
base=Path(__file__).resolve().parent
art=base/'像素分层'
def png(im):
    buf=BytesIO();im.save(buf,format='PNG',compress_level=3);return buf.getvalue()
def write_ora(c,a,count):
    # 保留每格的绘制顺序，先按层位置分组，相邻格可以独立编辑
    dest=art/c/(a+'.ora');dest.parent.mkdir(exist_ok=True,parents=True)
    sz=(W*count,H*len(views));merged=Image.new('RGBA',sz)
    groups={};tags=defaultdict(set);points={}
    for row,d in enumerate(views):
        for i in range(count):
            obj,layers,anchors=render(c,a,d,i,keep=True)
            key=f'{c}_{a}_{d}_{i:02d}'
            box=obj.getbbox()
            assert box and min(box[0],box[1],W-box[2],H-box[3])>0,(key,box)
            merged.paste(obj,(i*W,row*H))
            for z,(tag,layer) in enumerate(layers):
                tags[z].add(tag)
                if z not in groups:groups[z]=Image.new('RGBA',sz)
                groups[z].paste(layer,(i*W,row*H))
            points[key]=anchors
    root=ET.Element('image',{'w':str(sz[0]),'h':str(sz[1]),'version':'0.0.3','name':names[c]+' '+a})
    stack=ET.SubElement(root,'stack')
    with zipfile.ZipFile(dest,'w') as zf:
        zf.writestr('mimetype','image/openraster')
        for z in reversed(groups):
            box=groups[z].getbbox()
            if not box:continue
            src='data/layer%02d.png'%z
            tag=' / '.join(sorted(tags[z]))
            ET.SubElement(stack,'layer',{'name':'%02d '%z+tag,'src':src,'x':str(box[0]),'y':str(box[1]),'opacity':'1.0','visibility':'visible','composite-op':'svg:src-over'})
            zf.writestr(src,png(groups[z].crop(box)))
        zf.writestr('stack.xml',ET.tostring(root,encoding='utf-8'))
        zf.writestr('mergedimage.png',png(merged))
        merged.thumbnail((256,256),0);zf.writestr('Thumbnails/thumbnail.png',png(merged))
    dest.with_suffix('.json').write_text(json.dumps(points,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
def merged(c,a,count):
    path=art/c/(a+'.ora')
    with zipfile.ZipFile(path) as zf:
        wrapper=ET.fromstring(zf.read('stack.xml'))
        frame=Image.new('RGBA',(W*count,H*len(views)))
        # 支持普通合成像素图层，复杂模式请使用编辑器导出的 mergedimage.png
        for el in reversed(list(wrapper.find('stack'))):
            tag=el.attrib
            if tag.get('visibility')=='hidden':continue
            if el.tag!='layer' or tag.get('composite-op','svg:src-over')!='svg:src-over' or float(tag.get('opacity',1))!=1:
                return Image.open(BytesIO(zf.read('mergedimage.png'))).convert('RGBA')
            part=Image.open(BytesIO(zf.read(tag['src']))).convert('RGBA')
            frame.alpha_composite(part,(int(tag.get('x',0)),int(tag.get('y',0))))
        return frame
def uid(name):return hashlib.md5(('qiduActors.v1/'+name).encode()).hexdigest()
def fileid(n):
    # 按名分配，移动相邻帧不会改变已有引用
    return int(uid(n)[:16],16)&0x7fffffffffffffff
def header(c):
    return f"""fileFormatVersion: 2
guid: {uid(c)}
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {{}}
  serializedVersion: 12
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMasterTextureLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 4096
  textureSettings:
    serializedVersion: 2
    filterMode: 0
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 2
  spriteExtrude: 0
  spriteMeshType: 0
  alignment: 9
  spritePivot: {{x: 0.5, y: 0}}
  spritePixelsToUnits: 28
  spriteBorder: {{x: 0, y: 0, z: 0, w: 0}}
  spriteGenerateFallbackPhysicsShape: 0
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 3
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 4096
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 0
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites:
"""
def sprite_meta(name,rect,pivot):
    x,y,w,h=rect
    return f"""    - serializedVersion: 2
      name: {name}
      rect:
        serializedVersion: 2
        x: {x}
        y: {y}
        width: {w}
        height: {h}
      alignment: 9
      pivot: {{x: {pivot[0]/w:.9f}, y: {pivot[1]/h:.9f}}}
      border: {{x: 0, y: 0, z: 0, w: 0}}
      outline: []
      physicsShape: []
      tessellationDetail: -1
      bones: []
      spriteID: {uid('sprite/'+name)}
      internalID: {fileid(name)}
      vertices: []
      indices:
      edges: []
      weights: []
"""
def footer(frames):
    return """    outline: []
    physicsShape: []
    bones: []
    spriteID: 5e97eb03825dee720800000000000000
    internalID: 0
    vertices: []
    indices:
    edges: []
    weights: []
    secondaryTextures: []
    nameFileIdTable:
"""+''.join(f'      {n}: {fileid(n)}\n' for n in frames)+"""  spritePackingTag:
  pSDRemoveMatte: 0
  pSDShowRemoveMatteOption: 0
  userData:
  assetBundleName:
  assetBundleVariant:
"""
def build(c,out,scratch=False):
    raw={};records={};actions=[]
    for a,(count,seconds,loop,accent) in listcuts(c).items():
        if scratch:write_ora(c,a,count)
        obj=merged(c,a,count)
        points=json.loads((art/c/(a+'.json')).read_text(encoding='utf-8'))
        actions.append(dict(name=a,count=count,seconds=seconds,loop=bool(loop),accent=accent))
        for row,d in enumerate(views):
            for i in range(count):
                key=f'{c}_{a}_{d}_{i:02d}'
                tile=obj.crop((i*W,row*H,(i+1)*W,(row+1)*H))
                if scratch:
                    direct=render(c,a,d,i)[0]
                    assert direct.tobytes()==tile.tobytes(),key
                l,u,r,v=tile.getbbox()
                l=min(l,X)-2;u=min(u,Y)-2;r=max(r,X)+2;v=max(v,Y)+2
                crop=tile.crop((l,u,r,v))
                raw[key]=crop
                records[key]=dict(name=key,pivot=[X-l,v-Y],points=points[key])
    width=1536 if c=='Hero' else 1024 if len(records)>160 else 640
    order=sorted(records,key=lambda x:-raw[x].height)
    x=y=rowH=0
    for name in order:
        obj=raw[name]
        if x+obj.width>width:y+=rowH;x=rowH=0
        records[name]['rect']=[x,y,obj.width,obj.height]
        x+=obj.width;rowH=max(rowH,obj.height)
    height=((y+rowH+3)//4)*4
    atlas=Image.new('RGBA',(width,height));meta=header(c)
    for name,rec in records.items():
        x,y,w,h=rec['rect']
        atlas.paste(raw[name],(x,y))
        meta+=sprite_meta(name,(x,height-y-h,w,h),rec['pivot'])
    meta+=footer(records)
    dest=out/'QiduActors'
    dest.mkdir(exist_ok=True,parents=True)
    (dest/(c+'.png.meta')).write_text(meta,encoding='utf-8')
    atlas.save(dest/(c+'.png'))
    print(c,len(actions),len(records),width,height,flush=True)
    return dict(id=c,label=names[c],actions=actions,frames=list(records.values()),width=width,height=height)
if __name__=='__main__':
    out=Path(sys.argv[1]);regenerate='--draw' in sys.argv
    ids=[c for c in sys.argv[2:] if c in names]
    if not ids:ids=list(names)
    data=[build(c,out,regenerate) for c in ids]
    if len(data)==len(names):
        (out/'QiduActors.meta').write_text('fileFormatVersion: 2\nguid: '+uid('folder')+'\nfolderAsset: yes\nDefaultImporter:\n  externalObjects: {}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n',encoding='utf-8')
        (out/'QiduActors.json').write_text(json.dumps(dict(ppu=28,views=list(views),actors=data),ensure_ascii=False,separators=(',',':')),encoding='utf-8')
