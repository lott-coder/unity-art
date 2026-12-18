from press import *
from PIL import ImageDraw,ImageFont,ImageOps
def portraits():
 folder=rev/'展示';folder.mkdir(exist_ok=True)
 sheet=Image.new('RGB',(1536,810),'#211a38');d=ImageDraw.Draw(sheet)
 font=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',24)
 for i,(who,book) in enumerate((('Apai',apai),('Mio',mio))):
  for j,key in enumerate(['Select','Win','Lose']):
   d.text((512*j+24,i*404+16),who.upper()+'  /  '+key.upper(),font=font,fill='#F9BC47' if i else '#d6fc21')
   full=book if key in book else ap.book
   end,loop,keys=full[key]
   for t,po in keys:
    im=raster(drawkey(book,po,2));x,y=(768,960) if book is mio else (512,640)
    cx=480 if key=="Select" else 544
    canvas=Image.new("RGBA",(cx*2,784))
    canvas.paste(im,(cx-x,740-y));assert sum(canvas.getchannel(3).histogram()[1:])==sum(im.getchannel(3).histogram()[1:])
    label=f'{who}_{key}_{t:02d}.png'
    if key=='Select' or t==keys[-1][0] or t==keys[len(keys)//2][0]:canvas.save(folder/label)
   t,po=keys[len(keys)//2] if key!='Lose' else keys[-1]
   im=raster(drawkey(book,po,2));im=im.crop(im.getbbox())
   im.thumbnail((462,330),Image.Resampling.LANCZOS)
   sheet.paste(im,(j*512+256-im.width//2,(i+1)*403-16-im.height),im)
 sheet.save(rev/'预览'/'双人展示.png')
if __name__=='__main__':portraits()
