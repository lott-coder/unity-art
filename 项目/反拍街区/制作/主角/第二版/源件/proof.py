from heavy import *
from PIL import ImageDraw,ImageFont
def proof(path):
 names=['Hammer','RushPunch','Scoop','AirHammer']
 targets=[14,6,7,9]
 cel=[(n,t,p,t==f) for n,f in zip(names,targets) for t,p in book[n][2]]
 W=320;H=226
 im=Image.new('RGB',(6*W,(len(cel)+5)//6*H),'#231f33')
 pen=ImageDraw.Draw(im)
 font=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',16)
 for k,(n,t,p,contact) in enumerate(cel):
  x=(k%6)*W;y=k//6*H
  if contact:pen.rectangle([x,y,x+W-1,y+H-1],fill='#393044')
  pen.line((x+8,y+193,x+W-8,y+193),fill='#53475e')
  c=render(p); l,u,r,b=c.getbbox()
  assert min(l,u,512-r,384-b)>2,(n,t,c.getbbox())
  if b>324:print(n,t,b-320)
  c=c.resize((307,230),Image.Resampling.LANCZOS)
  im.paste(c,(x+7,y+1),c)
  pen.text((x+9,y+6),n+'  %02d'%t,font=font,fill='#d4ff38' if contact else '#8ad7e5')
 im.save(path/'分镜.png')
if __name__=='__main__':proof(REV/'预览')
