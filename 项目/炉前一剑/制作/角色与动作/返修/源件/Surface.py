import numpy as np
from PIL import Image
from math import pi
from embreex import rtcore_scene,mesh_construction
def unit(v):
 return v/np.maximum(.000000001,np.linalg.norm(v,axis=1,keepdims=True))
def shade(v,f,uv,w,bones,name):
 scene=rtcore_scene.EmbreeScene()
 mc=mesh_construction.TriangleMesh(scene,v.astype('f'),f.astype('i'))
 p,q,r=v[f].transpose(1,0,2)
 fn=unit(np.cross(q-p,r-p))
 n=np.zeros(v.shape)
 for j in range(3):np.add.at(n,f[:,j],fn)
 n=unit(n);axis=np.tile([0.,1.,0.],(len(v),1))
 axis[np.abs(n[:,1])>.9]=[1.,0.,0.]
 x=unit(np.cross(n,axis));y=np.cross(n,x)
 raw=np.zeros(len(v));rng=np.random.default_rng(512)
 spin=rng.uniform(0,6.28,size=(len(v),1))
 for j in range(40):
  h=((j+.5)/40)**.5;a=j*2.39996+spin
  d=(np.sqrt(1-h*h)*(x*np.sin(a)+y*np.cos(a))+n*h)
  dist=scene.run((v+n*.0017).astype('f'),d.astype('f'),query='DISTANCE')
  raw+=np.clip(1-dist/.128,0,1)**1.55/40
 for _ in range(2):
  s=np.zeros(len(v));o=np.zeros(len(v));avg=np.mean(raw[f],axis=1)
  for j in range(3):np.add.at(s,f[:,j],avg);np.add.at(o,f[:,j],1)
  raw=raw*.44+s/np.maximum(1,o)*.56
 # seam twins share occlusion, including the upper cap of the conical hat
 idx=np.unique(v.round(5),axis=0,return_inverse=True)[1].ravel()
 raw=(np.bincount(idx,weights=raw)/np.bincount(idx))[idx]
 ao=np.clip(1-raw*.91,.41,1)
 mat=np.floor(uv[:,0]*8)+8*np.floor(uv[:,1]*4)
 ao[np.isin(mat,[4,16,19,23])]=np.maximum(.87,ao[np.isin(mat,[4,16,19,23])])
 if 'Dao' in name:ao=np.maximum(.72,ao)
 print('AO',name,ao.mean())
 return ao
# 8 by 4 material samples. Temper RGBA = metallic, fibre response, emission and smoothness.
pal="""373e5d 21233a 91abcc 2a8985 c9865a 714737 bd8348 ecc484
342f39 9e3429 521d20 e2cdb0 181520 423138 302326 d5a062
ffe8c2 76879e c6d6e8 f2fcff 514149 504450 184f59 ffab35
272635 33334f 165965 984734 7f2622 bb513c 99816b 0d0b11""".split()
def paint(folder):
 rng=np.random.default_rng(26);n=256;x,y=np.meshgrid(np.arange(n),np.arange(n))
 rgba=np.empty((n*4,n*8,4),np.uint8);data=rgba.copy()
 for i,k in enumerate(pal):
  row,column=divmod(i,8)
  rgb=np.array(list(bytes.fromhex(k)),float)
  def noise(N):return np.array(Image.fromarray(rng.standard_normal((N,N)).astype('f')).resize((n,n),3))
  coarse=noise(8);chip=noise(56);grain=noise(n)
  m=0;f=0;gl=.27;em=0
  edge=np.minimum.reduce([x,n-1-x,y,n-1-y])/n
  v=grain*.029+chip*.027+coarse*.018
  if i in (0,1,2,3,8,11,21,22,25,26):
   gl=.165;f=.84
   v+=.065*np.cos(.79*(x-y))+.053*np.cos(1.71*(x+y))+.03*np.sin(.4*x)+.022*grain
   if i in (0,1,25):v+=.033*(np.cos(.225*(x+y))*np.cos(.225*(x-y)))+.031*noise(20)
  if i in (5,13,14,20):v+=.043*noise(83)+.05*noise(22);gl=.345
  if i in (6,7,9,10,12,17,18,19,24,28,29,30):
   m=.68 if i in (6,7,17,18,19,24) else .38;gl=.65 if m>.5 else .46
   v+=.027*noise(10)+.048*np.cos(x*.022+y*.009)
   if i in (9,28,29):
    v+=.082*noise(18)+.042*grain+.032*noise(34)
    v+=np.maximum(0,1-np.abs(edge-.07)/.025)*np.maximum(0,chip+.14)*.205
    v-=np.maximum(0,.118-edge)*1.15
   if i in (17,18,19,24):
    v+=.11*np.cos(.035*y)+.037*np.sin(.55*y)+.025*np.cos(x*.1+y*.38)
   for q in range(29):
    px,py=rng.integers(n,size=2);angle=rng.uniform(-1.27,1.3)
    w,h=rng.uniform(.1,.89),rng.uniform(4,62)
    trunc=abs(x-px)<h
    mark=abs((x-px)*angle+y-py)<w
    v+=mark*trunc*rng.uniform(-.15,.21)
  if i==15:v+=.132*np.sin(x*1.2)+.06*noise(43)+.17*np.sin(y*.31)*np.cos(x*.38)+.066*np.cos(y*.088)
  if i==23:em=.94
  if i==19:em=.15
  if i==16:em=.095
  a=rgba[row*n:row*n+n,column*n:column*n+n];b=data[row*n:row*n+n,column*n:column*n+n]
  a[:,:,:3]=np.clip(rgb*(1+v[:,:,None]),0,255);a[:,:,3]=255
  b[:,:,0]=int(255*m);b[:,:,1]=int(255*f);b[:,:,2]=int(255*em);b[:,:,3]=np.clip(255*(gl+.32*v),0,255)
 for name,img in [('Lacquer',rgba),('Temper',data)]:Image.fromarray(img[::-1]).save(folder/(name+'.png'))
