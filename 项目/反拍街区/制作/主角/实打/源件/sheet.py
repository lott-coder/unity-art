from pin import *
from PIL import ImageDraw,ImageFont
def grid(entries,name,cols=5,width=224,height=165,scale=.49):
 board=Image.new('RGB',(width*cols,height*((len(entries)+cols-1)//cols)),'#221c38');font=ImageFont.truetype('consolab.ttf',14);p=ImageDraw.Draw(board)
 for i,(w,k,t) in enumerate(entries):
  po=revised[w,k][max(u for u in revised[w,k] if u<=t)]
  s,(ox,oy)=source(w,po);im=raster(s)
  l,u,r,b=im.getbbox();im=im.crop((l,u,r,b));sc=min(scale,(width-10)/im.width,(height-22)/im.height)
  im=im.resize((round(im.width*sc),round(im.height*sc)),Image.Resampling.LANCZOS)
  x=i%cols*width;y=i//cols*height;base=y+height-24
  top=max(y+2,min(base-round((oy-u)*sc),base-im.height+3));p.line((x,base,x+width-4,base),'#575079')
  board.paste(im,(x+(width-im.width)//2,top),im)
  p.text((x+6,base+3),k+'  '+str(t),font=font,fill='#ffbc33' if t in hits[w,k] else '#a9e7ff')
 board.save(home/'预览'/(name+'.png'))
