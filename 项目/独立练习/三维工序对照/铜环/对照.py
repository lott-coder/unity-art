"""读取同目录的原始 PNG 和 Blender 计时，重算显示值差异并绘制接触表。"""
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat
from pathlib import Path
import json, os, csv, statistics
D=Path(__file__).resolve().parent
data=json.loads((D/'测量.json').read_text(encoding='utf8'))['results']
names={'0':'不倒角','1':'全件一段','mix':'主边两段，细边一段','2':'全件两段','5':'全件五段'}
images={}
with (D/'画面对照.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['light','bevel_segments','width','height','rgb_mae_8bit','triangles','update_ms'])
    for light in ('base','low','clay'):
        for key,row in data.items():
            assert abs(statistics.median(row['eval_ms'])-row['median_ms'])<=.00051
            if light=='clay' and key not in ['0','mix','5']:
                continue
            for k in (key,'5'):
                images[light,k]=Image.open(D/(light+k+'.png')).convert('RGB')
            for size in [(560,448),(140,112)]:
                a,b=[images[light,k].resize(size,Image.Resampling.LANCZOS) for k in (key,'5')]
                err=statistics.mean(ImageStat.Stat(ImageChops.difference(a,b)).mean)
                w.writerow([light,key,*size,round(err,4),row['tris'],row['median_ms']])

canvas=Image.new('RGB',(1512,1112),'#f3f3ee')
draw=ImageDraw.Draw(canvas)
ink,grey,green='#162f3e','#455964','#00746b'
def text(x,y,body,sz,col=ink,bold=False):
    font=ImageFont.truetype(os.getenv('RING_FONT','msyhbd.ttc' if bold else 'msyh.ttc'),sz)
    draw.text((x,y),body,font=font,fill=col,anchor='lt')
def paste(im,x,y,width):
    canvas.paste(im.resize((width,round(width*im.height/im.width)),Image.Resampling.LANCZOS),(x,y))
text(42,34,'铜环   /   细边值得多分几段？',38,ink,True)
text(42,101,'同一机位与造型，仅调整倒角段数。下排先看灰材，再换回金属并降低主光位置。',23,grey)
for x,k in zip((42,526,1010),('0','mix','5')):
    info=data[k]
    text(x,162,names[k],26,green,True)
    text(x,208,f"{info['tris']:,} 三角面    ·    更新 {info['median_ms']:.3f} ms",21,grey)
    paste(images['base',k],x,245,460)
    text(x,641,'灰材    /    主光原位',19,grey)
    text(x+236,641,'金属    /    主光降低',19,grey)
    for i,light in enumerate(('clay','low')):
        crop=images[light,k].crop((173,97,335,239))
        paste(crop,x+236*i,681,224)
    paste(images['base',k].resize((140,112),Image.Resampling.LANCZOS),x,907,140)
    text(x+159,932,'缩小到 140 × 112',20)
    text(x+159,971,'看内沿和菱形饰件',18,grey)
draw.line((42,1049,1470,1049),fill='#b8c5be',width=2)
text(42,1071,'Blender 5.2.5 LTS   /   Cycles   /   更新为本机修改器设置与视图层求值的十次中位数，游戏帧时另测。',19,grey)
canvas.save(D/'倒角与换光.jpg',quality=95,subsampling=0)
