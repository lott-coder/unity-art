"""Contact and release lanes. Drawn at 0.6 px per source pixel for the orthographic 720p camera."""
from ground import *
from PIL import ImageDraw,ImageFont
txt=ImageFont.truetype('msyhbd.ttc',20)
mono=ImageFont.truetype('consolab.ttf',16)
marks=[24,28,30,32,34,36,39,44]
def build():
 for who in [A,M]:
  out=Image.new('RGB',(4*334,4*368+80),'#171326');pen=ImageDraw.Draw(out)
  for idx,kind in enumerate(['Rise','Land']):
   y=idx*736+35
   pen.text((18,y-21),('阿拍' if who==A else '弥音')+'   /   '+('落地出招后上追' if idx==0 else '空中追身后落地')+'   ·   Ultimate'+kind+'   /   单人原画，固定脚点',font=txt,fill='#f4f3ed')
   for i,t in enumerate(marks):
    x=334*(i%4)+152;j=y+368*(i//4)+329
    pose=at(book[who,'Ultimate'+kind],t)
    svg,(ox,oy)=source(who,pose);im=e.raster(svg)
    l,b,r,g=im.getbbox()
    pen.line((x-151,j,x+174,j),'#6b6189',1)
    pen.line((x,j-4,x,j+4),'#ecdfac',2)
    im=im.crop((l,b,r,g)).resize((round((r-l)*.6),round((g-b)*.6)),Image.Resampling.LANCZOS)
    out.paste(im,(round(x+(l-ox)*.6),round(j+(b-oy)*.6)),im)
    pen.text((x-144,j+6),'%02d F'%t,font=mono,fill='#5defff' if t in (24,39,44) else '#c1b9e5')
  out.save(home/'预览'/(who+'Seams.png'))
if __name__=='__main__':build()
