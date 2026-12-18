from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import json,sys,numpy as np
home=Path(__file__).resolve().parents[1]
dest=home/'预览'
bake=Path(sys.argv[1])
ledger={m['key']:m for m in json.loads((home/'源件/Cels.json').read_text())['items']}
def font(n):return ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',n)
def cell(key,i):
    row=ledger[key]
    w,h,c=row['w'],row['h'],row['cols']
    x=2+(i%c)*(w+4);y=2+(i//c)*(h+4)
    return Image.open(bake/(key+'.png')).convert('RGBA').crop((x,y,x+w,y+h))
def grid(names,title,cols=4,ww=320,hh=211):
    sheet=Image.new('RGBA',(cols*ww,((len(names)+cols-1)//cols)*hh+62),'#0b0b1b')
    draw=ImageDraw.Draw(sheet);draw.text((17,12),'BACKBEAT    /    '+title,fill='#cefb31',font=font(28))
    for j,key in enumerate(names):
        x=j%cols*ww+3;y=j//cols*hh+62
        draw.rectangle((x,y,x+ww-5,y+hh-6),fill='#211e36')
        row=ledger[key];n=len(row['steps'])
        i=min(n-1,4 if key in list(ledger)[25:] else 1)
        img=cell(key,i)
        sc=min(1,(ww-10)/img.width,(hh+2)/img.height)
        img=img.resize((round(img.width*sc),round(img.height*sc)),Image.Resampling.LANCZOS)
        sheet.alpha_composite(img,(x+ww//2-img.width//2,y+hh//2-img.height//2+5))
        draw.text((x+12,y+9),key,font=font(16),fill='#eff2ff')
        draw.text((x+ww-58,y+9),str(sum(row['steps']))+' f',font=font(14),fill='#afacd4')
    sheet.convert('RGB').save(dest/(title+'.png'))
if __name__=='__main__':
    grid(list(ledger)[:25],'Hits',5,264,201)
    grid(list(ledger)[25:],'Vinyl',3,395,210)
    for k,r in ledger.items():
        for i in range(len(r['steps'])):
            im=cell(k,i)
            a=np.array(im)[:,:,3]
            if a.max()<28 or any(x.max()>40 for x in (a[0],a[-1],a[:,0],a[:,-1])):print('inspect',k,i,a.max())
    print('MiB',sum(4*Image.open(bake/(k+'.png')).width*Image.open(bake/(k+'.png')).height for k in ledger)/1048576)
