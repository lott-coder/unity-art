from clay import *
from io import BytesIO
def library():
 buf=bytearray();asset={"asset":{"version":"2.0","generator":"Spring Valley / source export"},"scene":0,"scenes":[{"name":"Carpentry","nodes":[]}],"nodes":[],"meshes":[],"buffers":[],"bufferViews":[],"accessors":[],"images":[],"textures":[],"materials":[]}
 def append(ch,v):
  a=asset[ch];a.append(v);return len(a)-1
 def push(b):
  o=len(buf);buf.extend(b);buf.extend(b'\0'*(-len(buf)%4))
  return append('bufferViews',{'buffer':0,'byteOffset':o,'byteLength':len(b)})
 def acc(data,typ,kind=5126):
  d={'componentType':kind,'type':typ,'count':len(data),'bufferView':push(data.tobytes())}
  if typ=='VEC3':d.update(min=data.min(axis=0).tolist(),max=data.max(axis=0).tolist())
  return append('accessors',d)
 for n in ['Gouache','Toolmarks','Finish']:
  im=Image.open(temp/(n+'.png'))
  if n=='Finish':
   im=im.resize((1024,1024));r,g,b,a=im.split()
   im=Image.merge('RGB',(Image.new('L',r.size,255),ImageChops.invert(a),r))
  else:im=im.resize((2048,2048),Image.Resampling.LANCZOS)
  f=BytesIO();im.save(f,'PNG')
  append('textures',{'source':append('images',{'name':n,'bufferView':push(f.getvalue()),'mimeType':'image/png'})})
 for c in [1,.25]:
  m={'name':'Gouache' if c==1 else 'Ice','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':2},'baseColorFactor':[1,1,1,c]},'normalTexture':{'index':1,'scale':.69}}
  if c<1:m['alphaMode']='BLEND'
  append('materials',m)
 for fno,n in enumerate(['Watermill','PaperHouse','StarPool','Teahouse','KeepsakeStand','DryRoot','ReturnBell','SpringFont','Bloom7','Bloom8']):
  raw=(temp/(n+'.dat')).read_bytes();desc=json.loads((temp/(n+'.json')).read_text('utf8'))
  x=(fno%4)*14;z=(fno//4)*16
  ix=append('nodes',{'name':n,'translation':[x,0,z]})
  asset['scenes'][0]['nodes'].append(ix);idx={'':ix}
  for key,(p,a,active,mode,nest) in desc['nodes'].items():
   if mode=='collider':continue
   node={'name':key.split('/')[-1],'translation':[-p[0],p[1],p[2]],'rotation':[0,-sin(a*.5),0,cos(a*.5)],'extras':{'winterVisible':active}}
   if key in desc['meshes']:
    o,nv,nt=desc['meshes'][key];v=np.frombuffer(raw,np.float32,nv*8,o).reshape(-1,8).copy();f=np.frombuffer(raw,np.uint32,nt,o+nv*32)
    v[:,[0,3]]*=-1;v[:,7]=1-v[:,7]
    d={'POSITION':acc(v[:,:3],'VEC3'),'NORMAL':acc(unit(v[:,3:6]).astype('f'),'VEC3'),'TEXCOORD_0':acc(v[:,6:],'VEC2')}
    node['mesh']=append('meshes',{'name':key,'primitives':[{'attributes':d,'indices':acc(f,'SCALAR',5125),'material':int(key.endswith('Crystal'))}]})
   idx[key]=append('nodes',node);asset['nodes'][idx[key.rpartition('/')[0]]].setdefault('children',[]).append(idx[key])
 asset['buffers']=[{'byteLength':len(buf)}]
 meta=json.dumps(asset,separators=(',',':')).encode();meta+=b' '*(-len(meta)%4)
 with open('三谷构件.glb','wb') as f:
  f.write(struct.pack('<4sIIII4s',b'glTF',2,28+len(meta)+len(buf),len(meta),0x4e4f534a,b'')[:-4]);f.write(meta);f.write(struct.pack('<I4s',len(buf),b'BIN\0'));f.write(buf)
 b=Path('三谷构件.glb').read_bytes()
 assert len(b)==int.from_bytes(b[8:12],'little')
 data=json.loads(b[20:20+int.from_bytes(b[12:16],'little')])
 assert all(s['byteOffset']+s['byteLength']<=len(buf) for s in data['bufferViews'])
 print(len(data['nodes']),len(data['meshes']),len(b))
if __name__=='__main__':library()
