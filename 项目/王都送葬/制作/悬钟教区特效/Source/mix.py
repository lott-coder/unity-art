from PIL import Image,ImageDraw,ImageFont
import sys
from pathlib import Path
d=Path(sys.argv[1])/'Evidence/Parish'
def plate(items,name):
    im=Image.new('RGB',(1458,((len(items)+1)//2)*452+10),'#13171c')
    for i,(k,n) in enumerate(items):
        x=i%2*726+6;y=i//2*452
        ImageDraw.Draw(im).text((x+8,y+11),n,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',18),fill='#eed49c')
        im.paste(Image.open(d/(k+'.png')).resize((720,405),Image.Resampling.LANCZOS),(x,y+42))
    im.save(d/(name+'.jpg'),quality=96,subsampling=0)
plate([('AtPlayer','石拱下    /    按玩家坐标播预警'),('Shelter','同一机位    /    只标露天承重面'),('Loaded','走出拱门    /    预兆 1.96 s'),('Footfall','同一机位    /    落足 163 ms'),('StarLow','按地表坐标引爆    /    地面亮边没入路面'),('StarRaised','同一机位    /    星心抬至 0.86 m')],'Surface')
plate([('T456','4.56 s    /    桥沿初尘'),('T498','4.98 s    /    两侧尘浪'),('T538','5.38 s    /    切回骑士'),('T589','5.89 s    /    望向王陵')],'Bridge')
if (d/'Duel.png').exists():
    plate([('Base','上庭    /    攻击姿态基准'),('Duel','未打断    /    甲面擦火'),('Parry','精准格挡    /    金拱'),('Block','普通盾挡    /    冷月形'),('Stagger','落足    /    脚边石屑'),('Catch','借步    /    倒拱上提')],'Combat')
