from layout import *
from PIL import ImageColor
def plate(j=0):
 a=Image.open('../环境/Design/LightBoard.png').convert('RGB')
 w,h=a.width//2,a.height//2
 x=j%2*w;y=j//2*h
 return a.crop((x,y,x+w,y+h)).resize((1920,1080)).convert('RGBA')
def draw(sheet,bg,alt=False,selected=''):
 pos={'':(0,0,True)}
 for i in sheets[sheet].values():
  q=i['q'];par=q.rpartition('/')[0]
  x,y,on=pos[par]
  x+=i['x'];y+=i['y']
  vis=i['on']
  if 'Film' in q and q.endswith('Loaded'):vis=True
  if 'Film' in q and q.endswith('Empty'):vis=False
  if q=='Commands/Film1/Loaded/Yellow':vis=True
  if q=='Commands/Film1/Loaded/Red':vis=False
  if sheet=='BattleHUD' and alt:
   if q=='Defence':vis=True
   if q=='Commands':vis=False
  if q=='NewGame' and alt:x+=700
  pos[q]=(x,y,on and vis)
  if not on or not vis:continue
  w,h,s,c,f=[i[k] for k in ['w','h','s','c','f']]
  w,h=round(w),round(h)
  if q==selected:s=i['skin']+'Focus'
  if s:
   im=Image.open('Print/'+s+'.png').convert('RGBA').resize((w,h),Image.Resampling.LANCZOS)
   im=ImageChops.multiply(im,Image.new('RGBA',(w,h),(*ImageColor.getrgb(c),int(255*i['op']))))
  elif f:
   im=Image.new('RGBA',(w,h))
   dr=ImageDraw.Draw(im)
   fo=ImageFont.truetype('Print/Pier.ttf' if i['style']=='n' else 'C:/Windows/Fonts/msyhbd.ttc',f)
   dr.text(({'m':w/2,'l':0,'r':w}[i['a']],h/2),i['t'],font=fo,fill=c,anchor=i['a']+'m')
  else:continue
  if i['r']:
   im=im.rotate(i['r'],Image.Resampling.BICUBIC,expand=True)
   x-=round((im.width-w)/2);y-=round((im.height-h)/2)
  bg.alpha_composite(im,(round(x),round(y)))
 return bg
def proof():
 title();room();growth();battle()
 for q,sel,bg in [('Title','NewGame',0),('Room','Stage1',0),('BattleHUD','Commands/Draw',1),('Defence','',2)]:
  img=draw(q if q!='Defence' else 'BattleHUD',plate(bg),q=='Defence',sel)
  img.convert('RGB').resize((1152,648)).save('Proof/Study_'+q+'.jpg',quality=95)
  if q=='Title':
   strip=Image.new('RGB',(1152,324))
   for j in range(2):
    other=plate(0)
    if j==1:
     for i in sheets[q].values():
      if not '/' in i['q'] and i['at']=='lc':i['x']+=870
    strip.paste(draw(q,other,False,sel).resize((576,324)),(j*576,0))
   strip.save('Proof/Options.jpg',quality=94)
if __name__=='__main__':proof()
