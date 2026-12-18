"""Assemble Unity camera captures into a labelled proof sheet without repainting effects."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,csv
d=Path(sys.argv[1])
names='链紧 钟偏 承重石面 落足 借步 持有 用出 消散 挥空 甲胄 身体 盾挡 精准格挡 破势 处决 压棺蓄势 压棺落地 穿丧错身 穿丧追击 挽星留火 悬星 迟发引爆 提前引爆 灵烛 用药 拾回遗烬 主链解开 巨人跪地 塔身倾落 桥面落定'.split()
rows=list(csv.DictReader(open(d/'validation.csv',encoding='utf-8-sig')))
def font(k,b=False):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',k)
def plate():
    w=1564;h=65+6*225;im=Image.new('RGB',(w,h),'#101419');dr=ImageDraw.Draw(im)
    dr.text((22,13),'王都送葬    /    悬钟教区',fill='#f0d4a2',font=font(23,1))
    dr.text((w-22,21),'Unity 单件实拍   ·   按主体裁切   /   非同一比例',fill='#bfc7ce',font=font(16),anchor='ra')
    for j,r in enumerate(rows):
        name=r['name'];pic=Image.open(d/'Stills'/(name+'.png'))
        x0,y0,x1,y1=map(int,[r['xmin'],r['ymin'],r['xmax'],r['ymax']])
        x=(x0+x1)//2;y=(y0+y1)//2
        width=min(pic.width, max(300,int((x1-x0+12)*1.15), int((y1-y0+13)*1.89)))
        height=int(width*.56);left=max(0,min(pic.width-width,x-width//2));top=max(0,min(pic.height-height,y-height//2))
        pos=(16+(j%5)*308,65+(j//5)*225)
        im.paste(pic.crop((left,top,left+width,top+height)).resize((300,168),Image.Resampling.LANCZOS),pos)
        dx,dy=pos;dr.text((dx+4,dy+177),names[j],font=font(17,1),fill='#e7e6dd')
        dr.text((dx+297,dy+181),name+'   '+str(round(1000*float(r['time'])))+' ms',fill='#c4ab7c',font=font(13),anchor='ra')
    im.save(d/'Sheet.jpg',quality=95,subsampling=0)
if __name__=='__main__':plate()
