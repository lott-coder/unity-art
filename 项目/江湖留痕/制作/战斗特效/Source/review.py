from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
import numpy as np,sys,shutil,hashlib
root=Path(sys.argv[1]); src=root/'Proof'; dst=Path('Preview')
font=lambda k:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',k)
bold=lambda k:ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',k)
at=lambda k:ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',k)
for f in src.glob('*.png'):
    if f.stem not in ('CodaLow','LargeBreak','Hold','Released'):
        shutil.copyfile(f,dst/f.name)
def frame(id,n,plate):
    return Image.open(src/(f'Plates/{id}_{n:02}.png' if plate else f'Film/{id}_{n:02}.jpg')).convert('RGB')
for shot,n,fn in [(1,5,'Arena'),(4,11,'Swallow'),(2,14,'Threats')]:
    frame(shot,n,True).save(dst/(fn+'.png'))
names=['踏檐折向','追月接横澜','小满聚敌','一苇渡江','回风卷江']
labels=['足下起风，折向时在原处留钩','普通触点保留起招标记，破势才撤去','三处预警与聚敌、刀光同时出现','芦叶随潮展开，燕影从头顶掠过','收招时，封七仍在准备出手']
w=ff.write_frames(str(dst/'栖灯渡.mp4'),(1280,720),fps=30,quality=9,codec='libx264',pix_fmt_out='yuv420p',macro_block_size=1,output_params=['-movflags','+faststart'])
w.send(None)
for speed in (1,2):
    for id in (1,0,2,3,4):
        bg=speed==2 and id in (1,2,4)
        for i in range(32):
            im=frame(id,i,bg);d=ImageDraw.Draw(im,'RGBA')
            d.rectangle((0,0,1280,56),fill=(6,18,23,192))
            d.text((32,9),'江湖留痕',font=at(33),fill='#f5dfb3')
            d.text((204,13),names[id],font=bold(22),fill='#eff8ef')
            d.text((1240,12),('环境初验图合成' if bg else '三维样场')+'    /    '+('原速' if speed==1 else '半速')+'    /    预设时序',font=font(19),fill='#b4d9d7',anchor='ra')
            d.rectangle((0,665,1280,720),fill=(6,18,23,199))
            d.text((32,676),labels[id],font=font(22),fill='#f3eee2')
            d.rectangle((0,716,1280*(i+1)/32,720),fill='#79dfcc')
            for _ in range(speed):w.send(im.tobytes())
w.close()
# 画面表。取 Unity 原始帧中央区域，保持像素比例。
canvas=Image.new('RGB',(1520,1112),'#0c1c24')
d=ImageDraw.Draw(canvas)
d.text((42,22),'江湖留痕',font=at(55),fill='#ffe7b5')
d.text((308,35),'栖灯渡    /    战斗与轻功',font=font(26),fill='#ddede7')
d.text((1477,36),'Unity 2021.3     35.6°     局部采样',font=font(21),fill='#94babc',anchor='ra')
for i,(key,name,label) in enumerate([('Market','追月','普通命中，起招标记仍在'),('Roof','踏檐','折向留风，前方玉柳标出落点'),('Deck','横澜','三道预警跨过刀光，左下方一人破势'),('Coda','回风卷江','燕影掠过，封七仍有威胁')]):
    x=40+i%2*730;y=103+i//2*501
    a=Image.open(dst/(key+'.png')); yy=498 if i==3 else (493 if i==2 else 522)
    a=a.crop((605,yy-210,1315,yy+210));canvas.paste(a,(x,y))
    d.text((x,y+432),name,font=at(32),fill='#ffe1a4')
    d.text((x+168,y+437),label,font=font(20),fill='#e1e9ea')
canvas.save(dst/'对照.png')
def diff(a,b):
    def fetch(f):return np.int16(Image.open(src/(f+'.png')).convert('RGB'))
    d=abs(fetch(a)-fetch(b)).max(2)
    return f'{a},{b},{np.sum(d>24)},{d.max()}'
(dst/'Compare.csv').write_text('A,B,pixelsAbove24,maxChannelDiff\n'+'\n'.join(diff(a,b) for a,b in [('Deck','DeckEarly'),('Deck','DeckNoLight'),('Deck','DeckNoWarn'),('Coda','CodaMatched'),('Market','MarketOff')])+'\n')
print((dst/'Compare.csv').read_text())
