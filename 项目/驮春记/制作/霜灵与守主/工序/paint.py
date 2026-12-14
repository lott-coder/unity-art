import numpy as np, random,math
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter
# fleece, silk, wood, lacquer, wet stone, frozen glass. Root-to-tip strokes.
inks=['20203a','30506a','3b8896','82c5c3','cedfce','fff1cc','ca6942','f3ab68','813e41','502f3c','372436','b75b39','bd3442','ef6050','ffbb8c','f5bb54','ffdf8b','fffceb','ffabac','ca5262','466178','87849c','bca8a3','636a80','9be1f6','499cc9','c0f4ff','3488ad','275275','fac38e','40afa6','732f38','314353','794848','996755','6ab3ce']
N=340;rng=np.random.default_rng(113);random.seed(122);atlas=Image.new('RGB',(2048,2048),'#354260');gloss=Image.new('RGBA',atlas.size)
v,u=np.meshgrid(np.linspace(1,0,N),np.linspace(0,1,N),indexing='ij')
for i,col in enumerate(inks):
 def noise(s):
  a=gaussian_filter(rng.normal(size=u.shape),s,mode='wrap');return a/a.std()
 grain=noise(.35); wash=noise(13); fibers=noise([5,.8]);waves=np.sin(34*u+6*v+1.5*wash)
 base=np.array(bytes.fromhex(col).hex() and list(bytes.fromhex(col)))
 gl=.19;met=0
 if i in (24,25,26,27,35):
  mask=.64+.49*v+.06*np.floor(2.8*np.sin(14*u+4*v+np.sin(v*10)))+.022*wash+.02*grain;gl=.62
 elif i in (20,21,22,23):
  mask=.76+.30*v+.056*wash+.048*grain+.06*np.sin(28*v+7*u+.65*wash)+.16*(np.sin(14*v+6*u+.5*wash)>.95);gl=.25
 elif i in (9,11,33,34):
  mask=.86+.2*v+.05*wash+.05*fibers+.11*np.sin(112*u+5*waves+.25*wash)+.02*grain;gl=.24
 elif i in (12,13,28,30,31):
  mask=.86+.19*v+.04*wash+.025*grain+.033*np.cos(363*u)+.033*np.cos(372*v);gl=.24
 elif i in (15,16):
  mask=.69+.39*v+.06*wash+.19*np.exp(-250*(v-.64)**2)+.04*grain;met=.48;gl=.52
 else:
  mask=.78+.28*v+.055*wash+.032*grain+.04*fibers
  if i in (0,10,17):gl=.5
 a=mask[:,:,None]*base+[3,3,6]
 im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im,'RGBA')
 if i in [1,2,3,4,5,6,7,8,14,18,19,32]:
  for j in range(3500):
   x=random.randint(-5,N+5);y=random.randint(-10,N+40);l=random.uniform(4,25);w=random.uniform(.4,3);b=math.sin(x*.04+y*.011)*l*.24
   d.polygon([(x,y),(x+w,y-l*.38),(x+b,y-l),(x-w/2,y-l*.35)],random.choice([(255,233,197,52),(58,24,60,45),(255,250,223,37)]))
 if i in (24,25,26,27,35):
  for j in range(64):
   x=random.randint(0,N);y=random.randint(0,N)
   d.polygon([(x,y),(x+random.randint(-18,28),y+34),(x+random.randint(-35,12),y+random.randint(43,135))],random.choice([(225,254,255,65),(27,110,190,47)]))
 if i==28:
  for k,c in enumerate(['#e8ad53','#bd3940','#f28348','#fadd93','#386277','#3aa39e']):
   d.line([(x,247+26*math.cos(x*.062)+k*7) for x in range(N)],c,10)
  for x,y in [(80,103),(169,81),(243,153)]:
   for rad,col in [(39,'#fccc7e'),(34,'#c5373d'),(29,'#d76d48'),(25,'#263950')]:d.ellipse((x-rad,y-rad,x+rad,y+rad),col)
   for j in range(5):
    a=math.tau*j/5; X=x+13*math.cos(a);Y=y+13*math.sin(a);d.ellipse((X-8,Y-8,X+8,Y+8),'#fdd199')
   d.ellipse((x-5,y-5,x+5,y+5),'#cc4842')
  for x in range(8,333,10):d.line((x,16,x+6,16),'#ffe0a1',3)
 off=(i%6*N,i//6*N);atlas.paste(im,off);gloss.paste((int(met*255),0,0,int(gl*255)),(*off,off[0]+N,off[1]+N))
atlas.save('源件/Hearth.png');gloss.save('源件/Finish.png')
