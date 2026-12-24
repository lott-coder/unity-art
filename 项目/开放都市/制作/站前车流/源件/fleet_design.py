from math import *
from pathlib import Path
# half length, half shell width, radius, axle locations, sill, glazing foot/roof, glazing crown longitudinal limits
types=['Compact','Taxi','Van']
spec=[(1.93,.836,.30,-1.21,1.19,.89,-1.77,1.,1.44,-1.34,.32),
      (2.30,.875,.32,-1.39,1.31,.91,-1.56,1.03,1.47,-.95,.41),
      (2.20,.899,.32,-1.42,1.38,1.07,.53,2.08,1.96,.53,1.73)]
paints=[['df594d','76c9bc','f3cc6c','738eb9'],['e9ae41','305769','538b7a','843f51'],['4eada7','416994','d56449','947cad']]
tops=[['fff1d4','32455d','fff2db','e0e8ef'],['fff1cc','ffe4ac','fff8e0','fff2d3'],['ffefd4','e1ecf4','fff1cf','f9ead8']]
ink='233047';rim='c8d8db';rub='262639';glass='425c76';red='dd3b49';lamp='fff0bf';accent='f89441'
if __name__=='__main__':
 from PIL import Image, ImageDraw, ImageFont
 scale=2
 im=Image.new('RGB',(1800*scale,1570*scale),'#fcf4e4');d=ImageDraw.Draw(im)
 def txt(x,y,word,size=22,c=ink):
  d.text((x*scale,y*scale),word,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size*scale),fill='#'+c)
 def line(x,y,w,c='e3ccb3'):d.line((x*scale,y*scale,(x+w)*scale,y*scale),'#'+c,2)
 txt(50,22,'夕凪駅     /     STATION FLEET       +Z →',41)
 txt(1190,41,'北口通り       •       01    形状与涂装     /     m',22)
 for t,(L,W,r,a,b,h,j,k,H,J,K) in enumerate(spec):
  c=paints[t][0];e=tops[t][0];y=515+487*t;X=465;f=172
  def v(x,z):return (scale*(X+f*x),scale*(y-f*z))
  def P(p,col,o=None):d.polygon([v(*i) for i in p],fill='#'+col,outline='#'+o if o else None,width=4)
  def R(x,z,w,g,col,o=None,rad=.015):
   d.rounded_rectangle((v(x-w/2,z+g/2),v(x+w/2,z-g/2)),radius=rad*f*scale,fill='#'+col,outline='#'+o if o else None,width=4)
  def C(x,z,w,col):d.ellipse((v(x-w,z+w),v(x+w,z-w)),fill='#'+col)
  line(52,y,1680);line(52,y-h*f,1680,'e8d7c6')
  txt(48,y-448,['01   潮  /  SHIO','02   凪  /  NAGI TAXI','03   翼  /  TSUBASA'][t],22)
  txt(1520,y-448,'%.2f × %.2f m'%(L*2,2*W))
  for z in range(4):R((z-1.5)*.33,2.52,.29,.09,paints[t][z])
  R(0,.28,2*L-.14,.22,ink)
  P([(-L,.28),(-L+.045,h-.05),(j,h),(J,H),(K,H),(k,h),(L-.07,h-.13),(L,.51),(L-.04,.26)],c,ink)
  P([(j+.12,h+.01),(J+.045,H-.05),(K-.04,H-.05),(k-.09,h+.01)],glass,ink)
  P([(k-.22,h+.03),(K-.112,H-.06),(J+.08,H-.06),(j+.24,h+.15),(K-.18,H-.16)],'82aaba')
  if t==2:
   R(-.843,1.48,2.68,1.53,e,ink,.085);R(-.84,.56,2.67,.54,c);R(-.84,.89,2.67,.048,accent)
   txt(190,y-278,'つばさ便',47,'31616b');txt(206,y-214,'TSUBASA    •    24',16,'31616b')
  else:
   R((J+K)/2,H+.017,K-J+.19,.124,e,ink,.06)
   R(-.27,(h+H)/2,.087,H-h,ink)
  R(0 if t!=2 else 1.32,h,2*L-.12 if t!=2 else 1.56,.038,ink)
  if t==1:
   R(-.12,1.638,.42,.21,lamp,ink,.06);R(0,h-.122,2*L-.05,.12,'214653');R(0,h-.225,2*L-.05,.04,e)
   txt(400,y-145,'夕凪',18,e)
  for x in ([.59] if t==2 else [-1.12,-.27,k-.04]):
   R(x,.59,.014,.56,ink)
   if x<.67:R(x+.1,h-.08,.15,.035,rim,ink)
  R(-L+.04,.67,.08,.18,red);R(L-.095,.64,.136,.146,lamp)
  for x in [a,b]:
   for n,g in [(r+.055,ink),(r+.032,'151726'),(r,rub),(r*.69,rim),(r*.55,ink),(r*.26,rim)]:C(x,r,n,g)
   for q in range(6):C(x+r*.43*cos(q*pi/3),r+r*.43*sin(q*pi/3),.028,rim)
  for rear in range(2):
   X=1070+398*rear
   for s in [-1,1]:
    R(.702*s,.29,.21,.58,rub,None,.052)
    R(s*(W+.042),h+.095,.182,.114,c,ink,.04)
   R(0,(h+.21)/2,W*2,h-.21,c,ink,.101)
   P([(-W+.024,h-.03),(-W+.127,H),(W-.127,H),(W-.024,h-.03)],c,ink)
   P([(-W+.082,h+.035),(-W+.168,H-.043),(W-.168,H-.043),(W-.082,h+.035)],glass,ink)
   if not rear:C(-.385,h+(.471 if t==2 else .289),.112,ink);R(-.385,h+(.18 if t==2 else .09),.359,.35 if t==2 else .184,ink)
   R(0,H+.014,W*2-.194,.122,e,ink,.06)
   if t==1:
    R(0,1.648,.644,.205,lamp,ink,.05);txt(X-35,y-306,'TAXI',26)
   if rear and t==2:
    R(0,1.426,1.78,1.622,e,ink,.06);R(0,1.41,.024,1.49,ink)
    txt(X-96,y-286,'つばさ便',45,'31616b')
   R(0,.325,1.58,.134,ink)
   if not rear:
    R(0,.619,1.44,.165,ink)
    for g in [.57,.62,.67]:R(0,g,.719,.015,rim)
   for s in [-1,1]:
    if t==0:
     C(.572*s,.658,.163,ink);C(.572*s,.658,.139,red if rear else lamp);C(.572*s,.658,.081,'ff994a' if rear else 'd1e5eb')
    else:
     R(.606*s,.69 if t==1 or not rear else .46,.416,.187,red if rear else lamp,ink)
     R(.762*s,.69 if t==1 or not rear else .46,.062,.155,accent)
   R(0,.418,.369,.18,e,ink)
   if rear:R(0,H-.066,.409,.034,red)
 im.resize((1800,1570),Image.Resampling.LANCZOS).save('核验/车型设定.png')


