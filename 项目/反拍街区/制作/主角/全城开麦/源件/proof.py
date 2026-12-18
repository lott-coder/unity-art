from encore import *
from PIL import ImageDraw,ImageFont
def sheet(cells,name,count=6,w=264,h=230,z=.6,baseline=196):
 out=Image.new('RGB',(w*count,h*((len(cells)+count-1)//count)),'#312B49')
 d=ImageDraw.Draw(out);font=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',15)
 for i,(label,source,po) in enumerate(cells):
  x=(i%count)*w;y=i//count*h
  who='Mio' if source else 'Apai'
  k,t=label.split(' ');t=int(t)
  if k in ('Ultimate','BatCharge','UltimateEcho') or k[-2:] in ('O1','O2','O3'):
   z0,po=arcpose(who,k,t,po)
   im=raster(compose(who,po,z0));fl=840 if source else 680
  else:im=raster(imageof(po)) if source else ap.render(po);fl=480 if source else 320
  d.line((x,y+baseline,x+w-3,y+baseline),'#736382',1)
  r=im.getbbox()
  px=round(x+w/2+(r[0]-r[2])*.5*z)
  im=im.crop(r);im=im.resize(tuple(round(t*z) for t in im.size),Image.Resampling.LANCZOS)
  out.paste(im,(px,round(y+baseline+(r[1]-fl)*z)),im)
  d.text((x+9,y+h-21),label,font=font,fill='#FFF596')
 out.save(rev/'预览'/(name+'.png'))
if __name__=='__main__':
 cells=[(f'{k} {t}',book==mio,current(book[k][2],t)) for book in (mio,apai) for k,(t,_,__) in contacts.items() if k in book]
 sheet(cells,'接触',5,265,295,.46,214)
 sheet([(f'{k} {t}',True,po) for k in ('Idle','Select','BatCharge','BatBeat') for t,po in mio[k][2][::(5 if k in ['Idle','Select'] else 2)]],'预备',5,248,232,.52,205)
