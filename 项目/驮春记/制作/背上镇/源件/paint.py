from PIL import Image,ImageDraw,ImageFilter
from carve import *
color='202035 344059 222e47 47607a 729399 fdefcf c26464 79404b 5d3530 804436 ab6040 d48b55 62403c 402932 955435 30232b c54434 8d2d37 e8794e f8be58 a66639 ffe7b1 2b9594 155264 e5f2ff a9c9e4 fafaff 759bbb 34435a 355b63 6e3754 bcc7e0 f1758b ffab9d ffe5dc b63758 779448 9abb49 256657 65a661 180f21 be6024 482939 fff7cc d68471 985964 99c5d7 e69a39 6987a1 476482 97b2c9 d4e6fa 82b567 45a3ac 8f4b41 e2af70 fbf3dc c09053 b77144 812e40 48b4b7 294963 ffffff dcd6d0'.split()
rng=np.random.default_rng(13)
n=512
def noise(w,h):return np.array(Image.fromarray(rng.standard_normal((h,w)).astype('f')).resize((n,n),3))
j,i=np.mgrid[0:n,0:n]/n
atlas=Image.new('RGB',(4096,4096));normal=atlas.copy()
for k,value in enumerate(color):
 rgb=V(list(bytes.fromhex(value)))
 v=noise(7,7)*.026+noise(22,22)*.017+noise(66,66)*.01+noise(384,384)*.009
 dh=v*.16
 grain=Image.new('L',(n,n),128);d=ImageDraw.Draw(grain)
 wood=k in [8,9,10,11,12,13,14,15,57,58,54];fur=k in [1,2,3,4,5,6,7,44,45]
 if wood:
  y=j+.015*noise(4,4)+.006*noise(7,11)
  for l in range(3):
   a,b=R(.15,.85),R(.15,.85)
   r=np.hypot((i-a)*2,(j-b)*7)
   y+=(y-b)*.72*np.exp(-r*r*5)
   v-=np.maximum(0,1-r*3)*.4
  ring=np.sin(130*y+np.sin(34*y)*2)
  v+=.042*ring+.023*noise(8,180)-.09*(ring<-.88)
  dh+=.015*ring
 if fur:v+=.026*noise(102,10)+.013*noise(180,32)
 for l in range(1300 if wood or fur else 430):
  x,y=R(-50,552),R(-60,541);l=R(8,120);a=R(0,6)
  if wood:g=[(x+l*t,y+sin(t*3+a)*1.5) for t in [0,.35,.7,1]]
  elif fur:g=[(x+sin(y*.015+a+t*2)*5,y+t*l) for t in [0,.3,.6,1]]
  else:g=[(x,y),(x+l*.23,y-l*.15)]
  d.line(g,int(R(70,182)),int(R(1,4)))
 marks=(np.array(grain.filter(ImageFilter.GaussianBlur(.65))).astype(float)-128)/255
 v+=marks*(.68 if wood or fur else .26);dh+=marks*.23
 if k in [16,17,21,22,23,59,60,61]:
  v+=.032*np.sin(2*pi*(i+j)*76)+.023*np.cos(2*pi*(i-j)*90)
 if k in [29,28,27,30,31,55,58,10,14]:v+=.145*(j-.55)
 if fur:v+=.145*(.4-j)
 if k in [24,25,26]:v*=.49
 r=np.clip(rgb*(1+v[:,:,None]),0,255).astype('uint8')
 y,x=np.gradient(dh);a=np.stack([-x*15,y*15,1+0*y],axis=2)
 b=np.uint8(127.5*(1+a/np.linalg.norm(a,axis=2,keepdims=True)))
 for target,pix in [(atlas,r),(normal,b)]:target.paste(Image.fromarray(pix),(k%8*n,k//8*n))
atlas.save('Pigments.png');normal.save('Relief.png')
