from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys
r=Path(sys.argv[1])
ev=r/'Evidence'
def label(im,pos,text):
    ImageDraw.Draw(im).text(pos,text,fill='#dfc89c',font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',18))
def compare():
    chart=Image.new('RGB',(1296,455),'#121920')
    label(chart,(17,14),'挽星   /   提前引爆后 125 ms      ·      1920 × 1080 同一锁定机位，局部按原像素并排')
    for i,(path,tag) in enumerate([(r/'Original/Camera/Ignite.png','初版'),(r/'arc.png','仅削弱两道弧'),(ev/'Camera/Ignite.png','再压低星核、横闪的亮度')]):
        chart.paste(Image.open(path).crop((769,414,1185,756)),(9+i*430,56))
        label(chart,(17+i*430,410),tag)
    chart.save(ev/'Ignite-AB.png')
    snapshots=[('Crowd','叠放'),('Incline','上坡'),('T456','落桥 0.31 s'),('T498','落桥 0.73 s'),('T538','切回'),('T589','恢复探索前'),('Wall181c26','低明度'),('Wallbfcad5','高明度')]
    im=Image.new('RGB',(1440,4*442),'#121920')
    for i,(n,tag) in enumerate(snapshots):
        x=i%2*720;y=i//2*442;label(im,(x+8,y+3),tag)
        im.paste(Image.open(ev/'Camera'/(n+'.png')).resize((720,405),Image.Resampling.LANCZOS),(x,y+35))
    im.save(ev/'Scale.jpg',quality=96)
compare()
