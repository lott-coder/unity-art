from press import *
import press as u
def title():
 rd.seed(819)
 doc(1040,434)
 spray(L,799,117,180,63,390,6);spray(P,150,256,184,70,128,5)
 brush(INK,75,136,875,190,-.079,.05)
 brush(C,52,283,880,46,-.08,.038)
 brush(L,71,300,862,30,-.085,.06)
 # Individual hand-kerned oblique cut-outs. Keep all type editable in source.
 mask=Image.new('L',u.im.size)
 for i,k in enumerate('反拍街区'):
  s=[231,211,228,213][i]; a=Image.new('L',(2*305,2*330));d=ImageDraw.Draw(a)
  d.text((305,320),k,anchor='mm',font=ImageFont.truetype(str(family),2*s),fill=255,stroke_width=5)
  a=a.transform(a.size,Image.Transform.AFFINE,(1,.205,-70,.03,.94,6),Image.Resampling.BICUBIC)
  a=a.rotate([5,1,7,6][i],Image.Resampling.BICUBIC)
  z=Image.new('L',mask.size);z.paste(a,(int((9+i*208)*2),int((54-i*19)*2)))
  mask=ImageChops.lighter(mask,z)
 def add(c,dx,dy,m=mask):
  layer=Image.new('RGBA',m.size,c);layer.putalpha(m)
  u.im.alpha_composite(layer,(dx*2,dy*2))
 # extrude thin edge by offset copies
 edge=mask.filter(ImageFilter.MaxFilter(21))
 add(INK,0,18,edge);add(C,5,12,edge);add(INK,3,8,edge);add(INK,0,3,edge);add(P,0,0)
 # Registration cuts, cracks, underline and stencil wear
 for j in range(350):
  x=rd.randint(80,916);y=rd.randint(59,301)
  if mask.getpixel((2*x,2*y))>230:el(INK,x,y,rd.uniform(.3,1.8))
 for x,y in [(76,227),(332,222),(623,121),(789,170)]:
  poly(INK,x,y+5,x+75,y-17,x+19,y,x+1,y+13)
 star(L,936,77,4,69,15,7);star(P,959,176,4,26,7)
 brush(INK,220,313,583,98,-.087,.074);brush(L,241,322,539,80,-.082,.038)
 fnt=ImageFont.truetype(str(base/'Anton.ttf'),125)
 a=Image.new('RGBA',(1190,194));d=ImageDraw.Draw(a);d.text((595,95),'B A C K B E A T',anchor='mm',font=fnt,fill=INK)
 a=a.transform(a.size,Image.Transform.AFFINE,(1,.22,-24,0,1,0),Image.Resampling.BICUBIC).rotate(5,Image.Resampling.BICUBIC,expand=True)
 u.im.alpha_composite(a,(425,531))
 check(P,80,355,15,2,8)
 save('Lettering',4)
def spraywall():
 rd.seed(786)
 doc(1260,1080,1)
 for a in range(0,360,10):
  r=rd.randrange(430,880)
  x,y=671,515;u0=radians(a);u1=u0+rd.uniform(.012,.19);d=rd.randrange(220,340)
  poly(rd.choice([C,C,'#1e575d','#245967','#485279']),x+cos(u0)*d,y+sin(u0)*d,x+cos(u1)*d,y+sin(u1)*d,x+cos(u0)*r,y+sin(u0)*r)
 brush('#0cb7be',221,682,1160,327,-.475)
 brush(C,87,857,1180,114,-.495)
 brush(INK,310,804,1002,36,-.44)
 spots('#253756',980,10,17,15,18,29,.39)
 spray(C,364,326,365,292,322,7);spray(L,368,861,560,174,312,8)
 check(P,794,24,42,3,9)
 check(INK,841,755,34,4,13)
 for j in range(28):
  x=rd.randrange(474,1150);y=rd.randrange(637,820);b=rd.randrange(58,204);r=rd.randint(2,9)
  path(INK,r,x,y,x-4,y+b);el(INK,x-4,y+b,r*.8)
 save('Frequency',3)
def badge():
 doc(214,214)
 star(INK,107,107,17,107,92,4);star(L,107,107,17,101,88,4)
 arc(INK,3,107,107,83);arc(INK,1,107,107,78)
 typeat(INK,107,101,51,'97.9');typeat(INK,107,148,16,'F M   /   L I V E')
 for j in range(3):star(INK,86+j*22,55,5,[7,12,7][j],4)
 save('Live')
def side():
 doc(512,160)
 brush(INK,26,30,455,105,-.018,.05);check(C,381,18,13,2,7)
 bar(P,55,56,33,91);typeat(P,255,73,36,'SIDE   A')
 typeat(C,220,111,16,'B A C K B E A T     /     P I R A T E    R A D I O')
 save('Side')
if __name__=='__main__':
 title();spraywall();badge();side()
