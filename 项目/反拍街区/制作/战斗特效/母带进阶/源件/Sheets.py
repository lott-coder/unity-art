from PIL import Image,ImageFont,ImageDraw
import sys,json,math
from pathlib import Path
base=Path(__file__).resolve().parent;dest=base.parent/'预览'; src=Path(sys.argv[1])/'Baked'
def book(k):
    return json.loads((base/(k+'.json')).read_text(encoding='utf-8-sig'))['items']
def cel(r,i):
    t=Image.open(src/(r['key']+'.png')); w=r['w'];h=r['h'];c=r['cols'];x=3+i%c*(w+6);y=3+i//c*(h+6)
    return t.crop((x,y,x+w,y+h))
def show(rows,key,cols=4,count=3,w=154,h=115):
    box=w*count
    tab=Image.new('RGB',(cols*(box+8)+8,math.ceil(len(rows)/cols)*(h+31)+8),'#111121');d=ImageDraw.Draw(tab)
    for n,r in enumerate(rows):
        x=8+n%cols*(box+8);y=8+n//cols*(h+31)
        d.text((x+5,y),r['key']+'    '+str(len(r['steps']))+' / '+str(sum(r['steps'])),font=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',17),fill='#baf6ff')
        for j in range(count):
            c=cel(r,round((len(r['steps'])-1)*([.07,.39,.72][j] if count==3 else (.18 if count==1 else j/(count-1)*.9))))
            c.thumbnail((w-1,h),Image.Resampling.LANCZOS)
            d.rectangle((x+w*j,y+23,x+w*j+w-2,y+23+h),fill=['#38354c','#a59e90','#38354c'][j%3])
            tab.paste(c,(x+w*j+(w-c.width)//2,y+23+(h-c.height)//2),c)
    tab.save(dest/(key+'.png'))
    tab.thumbnail((1320,1260));tab.save(src.parent/(key+'.png'))
if __name__=='__main__':
    for k in sys.argv[2:]:
        rows=book(k)
        for i in range(0,len(rows),30):show(rows[i:i+30],k+str(i//30+1),3)
        print(k,round(sum(Image.open(src/(r['key']+'.png')).width*Image.open(src/(r['key']+'.png')).height*4 for r in rows)/1048576,2))

