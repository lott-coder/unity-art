from design import *
import numpy as np
from PIL import ImageFilter
rng=np.random.default_rng(23)
D=256
y,x=np.mgrid[0:D,0:D]/D
out=Image.new('RGB',(D*8,D*8))
def ink(n,k):
 a=rng.random((n,k),dtype='f')-.5
 return np.array(Image.fromarray(a).resize((D,D),Image.Resampling.BICUBIC))
for i,p in enumerate(book):
 rgb=np.array(bytes.fromhex(p).hex() and list(bytes.fromhex(p)))
 r=ink(9,8)*.09+ink(23,24)*.046+ink(256,256)*.05
 # broad bounced color near the lower quarter, high-key edge
 q=.81+.23*np.sin((1-y)*2.05)+.072*np.cos((x-.47)*6)+r
 if i<8 or i in (60,61,62):
  q+=.13*ink(2,38)+.1*ink(6,77)+.16*np.exp(-((y-.33+.025*np.sin(x*16))/.11)**2)
 elif i in [8,9,10,11]:
  q=1.055-.125*y+r*.33
 elif 45<=i<=55:
  v=x+.039*np.sin(6*y+np.sin(6*x)*4)+.07*ink(5,4)
  q+=.064*np.sin(59*v)+.05*np.sin(146*v)+.17*ink(5,80)
  if i in [49,50,51]:q+=.17*np.cos(13*x+1.5*y)
 else:
  q+=.027*np.cos(x*350+y*200)+.024*np.cos(y*313-x*192)+.095*ink(83,22)
  if i in [15,44,43,63]:q+=ink(96,100)*.11
 f=np.clip(rgb[None,None,:]*q[:,:,None]+[5,1,4],0,255)
 if i==9:
  for u in (.407,.593):
   blush=np.exp(-((x-u)/.044)**2-((y-.56)/.095)**2)[:,:,None]
   f=f*(1-blush*.47)+[244,97,86]*blush*.47
 tile=Image.fromarray(f.astype('uint8'))
 # fine threads and two repeats of the embroidered apricot hem
 d=ImageDraw.Draw(tile,'RGBA')
 if i in [16,17,20,25,27,32,33,37,56,19,58]:
  for vv,b in [(214,2),(223,1),(243,4)]:
   d.line((0,vv,256,vv),fill=(255,204,128,200),width=b)
  for u in range(0,265,16):
   d.line((u-7,236,u,226,u+7,236),fill=(255,234,168,229),width=2)
  for u in range(0,265,32):
   d.ellipse((u-2,215,u+2,219),fill=(255,220,143,255))
   d.line((u-5,202,u,193,u+5,202,u,206,u-5,202),fill=(255,232,164,203),width=2)
 for k in range(78):
  a,b=rng.integers(0,255,2)
  c=(252,243,204,32 if i not in [8,9,10] else 7)
  d.line((a,b,a+2,b+rng.integers(2,13)),fill=c,width=1)
 out.paste(tile,(i%8*D,i//8*D))
out.save('MountainDyes.png')
