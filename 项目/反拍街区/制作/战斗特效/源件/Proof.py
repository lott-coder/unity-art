from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import json, sys, hashlib, numpy as np
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
review=root/'预览'
data=Path(sys.argv[1])
items={m['key']:m for m in json.loads((root/'源件'/'Cels.json').read_text())['items']}
font='C:/Windows/Fonts/arialbd.ttf'
def lab(d,x,y,txt,s,col='#ced5fc'):
    d.text((x,y),txt,font=ImageFont.truetype(font,s),fill=col)
@lru_cache(maxsize=None)
def sprite(k,i):
    m=items[k]; w,h,c=m['w'],m['h'],m['cols']
    x=i%c*(w+4)+2;y=i//c*(h+4)+2
    return Image.open(data/(k+'.png')).convert('RGBA').crop((x,y,x+w,y+h))
def paste(I,x,y,im,s=1,flip=False):
    if s!=1:im=im.resize((int(im.width*s),int(im.height*s)),Image.Resampling.LANCZOS)
    if flip:im=ImageOps.mirror(im)
    I.alpha_composite(im,(int(x-im.width/2),int(y-im.height/2)))
def card():
    plate=Image.new('RGBA',(1440,1254),'#100d22');d=ImageDraw.Draw(plate)
    lab(d,25,17,'BACKBEAT   /   CONTACT SHEET     +     60 HZ',30,'#cffb25')
    for j,k in enumerate(list(items)[:25]+['Double','FireWave']):
        x=7+357*(j%4);y=72+169*(j//4)
        d.rectangle((x,y,x+352,y+164),fill='#211d39')
        lab(d,x+10,y+6,k,15)
        i=min(1,len(items[k]['steps'])-1) if k not in ('Win','Windmill') else 3
        im=sprite(k,i)
        paste(plate,x+175,y+91,im,min(1,341/im.width,198/im.height))
    plate.convert('RGB').save(review/'Hits.png')
    plate=Image.new('RGBA',(1440,926),'#17122a');d=ImageDraw.Draw(plate)
    lab(d,27,16,'BACKBEAT   /   LOCK   >   READY    /    LIVE',30,'#ff6738')
    for i,k in enumerate(['Rush','Hammer','Wave','Track','Quake','Second']):
        y=73+i*141
        lab(d,16,y+54,k,18)
        for j,(c,f) in enumerate([('Warn',0),('Warn',6),('Fire',2)]):
            x=144+431*j
            im=sprite(c+k,f)
            paste(plate,x+206,y+60,im,min(1,410/im.width,120/im.height))
    plate.convert('RGB').save(review/'Lanes.png')
def check():
    for k,m in items.items():
        hits=[]
        for i in range(len(m['steps'])):
            arr=np.asarray(sprite(k,i))[:,:,3]
            if arr.max()<20: print('LOW',k,i,arr.max())
            outer=max(arr[:,0].max(),arr[:,-1].max(),arr[0,:].max(),arr[-1,:].max())
            if outer>45:hits.append((i,int(outer)))
        if hits and not m['controlled']:print(k,'CUT',hits)
    print(sum(Image.open(p).width*Image.open(p).height*4 for p in data.glob('*.png'))/2**20,'MiB')
if __name__=='__main__':
    card()
    check()
