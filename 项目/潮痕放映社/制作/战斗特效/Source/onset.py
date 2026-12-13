from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
lab=Path(sys.argv[1]); proof=Path(__file__).resolve().parents[1]/'Proof'
font=lambda z:ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',z)
line=lambda z:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',z)
navy='#102035';pearl='#fff0d1';aqua='#61ebd9'
tiles=[(0,556,'白金切线与返冲'),(5,618,'红片灼印'),(1,946,'蓝片回流'),(3,485,'黄片漏光'),(4,485,'重抽破势'),(2,400,'青色宽浪')]
def make(name,tiles):
    p=Image.new('RGB',(1712,1636),navy);d=ImageDraw.Draw(p)
    d.text((36,45),'潮痕放映社    /    战场对位',font=font(31),fill=pearl,anchor='lm')
    d.text((1675,48),'美术样场    /    '+sys.argv[2],font=line(19),fill=aqua,anchor='rm')
    for i,(n,t,s) in enumerate(tiles):
        x=36+i%2*830;y=94+i//2*506
        f=Image.open(lab/'Captures'/f'test{n}_{t}.png')
        p.paste(f.resize((812,457),Image.Resampling.LANCZOS),(x,y))
        d.text((x,y+475),s,font=font(19),fill=pearl,anchor='lm')
        d.text((x+810,y+475),['售票亭','水族回廊','露天银幕','水族回廊','露天银幕','售票亭'][n]+'   /   '+str(t)+' ms',font=line(16),fill=aqua,anchor='rm')
    p.save(proof/(name+'.jpg'),quality=94,subsampling=0)
make('Location',tiles)
p=Image.new('RGB',(1680,810))
for i,t in enumerate((340,400,485,556,618,693,946)):
 for n in range(6):
    im=Image.open(lab/'Captures'/f'test{n}_{t}.png')
    p.paste(im.resize((240,135)),(240*i,n*135))
p.save(lab/'loc.jpg',quality=92)

