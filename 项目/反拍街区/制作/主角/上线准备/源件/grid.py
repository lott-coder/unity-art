import sys
from duet import *
from PIL import ImageDraw,ImageFont
def grid(records,name,cols=5,scale=.51,width=300,height=218):
 im=Image.new('RGB',(cols*width,(len(records)+cols-1)//cols*height),'#322c49')
 pen=ImageDraw.Draw(im);font=ImageFont.truetype('consolab.ttf',15)
 for i,(key,pic,ox,oy) in enumerate(records):
  l,t,x,y=pic.getbbox();ox-=l;oy-=t
  top=i//cols*height;left=i%cols*width
  pic=pic.crop((l,t,x,y));s=min(scale,(width-12)/pic.width,(height-35)/pic.height)
  pic=pic.resize((round(s*pic.width),round(s*pic.height)),Image.Resampling.LANCZOS)
  line=top+height-28;xx=left+(width-pic.width)//2;yy=min(line-round(s*oy),line-pic.height+3)
  pen.line((left,yy+s*oy,left+width-4,yy+s*oy),'#696087')
  im.paste(pic,(xx,yy),pic)
  pen.text((left+8,line+5),key,font=font,fill=H)
 im.save(home/'预览'/name)
if __name__=='__main__':
 cells=[]
 for (who,k),ts in strikes.items():
  for t in ts:cells.append((k+' '+str(t),raster(draw(get(who,k,t))),416,512))
 grid(cells,'Rin-Hit.png')
 for name,keys in [('Swap',['ToGun','AirToGun','ToBlade','AirToBlade']),('Form',['Idle','GunIdle','Select','Run','In','Out','Win','Lose'])]:
  rows=[]
  for k in keys:
   items=list(book[Rin,k][2].items())
   for t,q in items[::(max(1,len(items)//4) if name=='Form' else 1)]:rows.append((k+' '+str(t),raster(draw(q)),416,512))
  grid(rows,'Rin-'+name+'.png',6,.43,255,185)

