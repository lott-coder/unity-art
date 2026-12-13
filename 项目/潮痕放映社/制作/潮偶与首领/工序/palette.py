from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,json,math
cols=dict(ink='101729',navy='20385c',slate='305881',ivory='f4dfb7',milk='fff3da',rust='b52f22',red='f65a30',foam='8bd5ce',brass='ba7437',gold='ffbc51',sun='ffe198',teal='158e93',sea='32dfd2',amber='ff9423',shine='fff6ae',glass='27bebc',film='25304a',canvas='ffedca',window='ffb33d')
for i in range(6):cols['t'+str(i)]='fcebc7'
rects={};A=Image.new('RGB',(2048,2048),'#14223b')
rng=np.random.default_rng(442)
def noise(n,m,x,y):return cv2.resize(rng.normal(size=(n,m)).astype('float32'),(x,y),interpolation=cv2.INTER_CUBIC)
for i,(name,c) in enumerate(cols.items()):
 x=(i%4)*512;y=(i//4)*256;w=496;h=240
 if i>=16:x=(i-16)%4*512;y=1024+(i-16)//4*512;h=496
 if i>=24:x=1536;y=512;h=240
 if name=='teal': continue
 rects[name]=[x+8,y+8,w,h]
 im=Image.new('RGB',(w,496 if name=='t5' else h),'#'+c)
 dr=ImageDraw.Draw(im)
 if name.startswith('t') and name[1:].isdigit():
  dr.rectangle([12,8,w-13,h-11],outline='#af552b',width=7);dr.rectangle([0,0,w,102],fill='#e84928')
  dr.line([(0,123),(w,123)],'#a13425',5)
  for j in range(15):dr.ellipse((j*35,105,j*35+12,112),'#853d25')
  dr.ellipse((206,18,290,92),'#f0d396');dr.ellipse((219,24,277,84),'#342332')
  dr.ellipse((128,403,368,614),'#d43c1e')
  for j in range(-4,5):dr.line([(248,501),(248+159*math.sin(.39*j),501-151*math.cos(.39*j))],'#ffefc2',9)
  font=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',171)
  digits=Image.new('RGBA',(520,154))
  ImageDraw.Draw(digits).text((260,75),str(317+i-19),anchor='mm',fill='#163359',font=font,stroke_width=4)
  dgt=digits.crop((100,0,420,154)).resize((216,267)).transpose(Image.Transpose.ROTATE_90 if i<6 else Image.Transpose.ROTATE_270)
  im.paste(dgt,(128,137),dgt)
  dr.line((86,352,408,352),'#ca4a2e',6)
  for j in range(4):dr.line((58+j*6,149,58+j*6,302),'#b74623',2)
 if name=='film':
  for j in range(18):
   for k in [26,419]:dr.rectangle((k,5+j*27,k+51,16+j*27),'#f9ddac')
  for j in range(6):
   dr.rectangle((88,4+j*82,409,79+j*82),fill='#475267' if j%3 else '#5a5c67',outline='#0e1d37',width=7)
 if name=='window':
  dr.ellipse((85,36,408,483),'#ffdf72');dr.ellipse((157,116,341,383),'#fff7b3')
  for v in [162,336]:dr.line((0,v,496,v),'#923e21',24)
 if name=='canvas':
  dr.rectangle((16,24,480,474),outline='#ab6041',width=7);dr.rectangle((25,32,471,464),outline='#dcaa64',width=4)
  for j in range(4):
   x0=[43,451][j%2];y0=[53,444][j//2]
   dr.polygon([(x0-23,y0),(x0,y0+22),(x0+23,y0),(x0,y0-22)],'#b9793a')
  for j in range(11):
   xx=np.arange(496);yy=(420+j*12+19*np.sin(xx/51+j/3)+noise(2,19,496,1)[0]*6).astype(int)
   dr.polygon([(0,496),*zip(xx.tolist(),yy.tolist()),(496,496)],['#94c4b8','#62a4a4','#428391'][min(j//2,2)])
 if name=='t5':im=im.resize((w,h))
 q=np.asarray(im).astype(float);grain=noise(121,268,w,h);s,t=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
 wear=noise(7,14,w,h)*.64+noise(21,56,w,h)*.46+grain*.31+noise(75,69,w,h)*.31
 q=q*(1+.024*grain[:,:,None]+.056*wear[:,:,None])
 if name not in ['shine','sun','amber','ink','window']:
  mask=wear+(.45*np.cos(2*math.pi*t) if name!='glass' else .77*np.sin(t*3+1))
  q[mask>2.35]=[233,177,109] if i<9 else [212,248,219]
  q[mask>2.61]=[58,139,140] if i<9 else [33,113,127]
  if name=='glass':
   q+=np.maximum(0,noise(9,23,w,h)-.91)[:,:,None]*np.array([98,64,58])
   q+=np.maximum(0,.55-abs(t-.33))[:,:,None]*np.array([76,55,41])
   q[(t>.75+.04*noise(4,23,w,h))]*=[.59,.62,.7]
 if name in ['gold','brass']:q*=np.where((t>.27)&(t<.39),1.22,np.where(t>.73,.88,1))[:,:,None]
 q=np.clip(q,0,255).astype('uint8')
 A.paste(Image.fromarray(np.pad(q,((8,8),(8,8),(0,0)),mode='edge')),(x,y))
root=Path(__file__).parent.parent
A.save(root/'源件/Patina.png')
(root/'工序/uv.json').write_text(json.dumps(dict(rects,teal=rects['sea'])))



