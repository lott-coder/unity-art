"""Only crop actual camera captures at the selected battle ticks for side-by-side inspection."""
from collections import defaultdict
import sys,csv
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
t,o=map(Path,sys.argv[1:3]);d=defaultdict(list)
for row in csv.DictReader((o/'drive.tsv').open(encoding='utf8'),delimiter='\t'):d[row['test']].append(row)
def chart(rows,head,fn):
    w=410;h=324
    im=Image.new('RGB',(3*w+40,2*h+89),'#171324');dr=ImageDraw.Draw(im)
    font=lambda size:ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size=size)
    dr.text((24,16),head,font=font(29),fill='#ffcf63')
    for j,(name,at,cap)in enumerate(rows):
        row=d[name][at];x=640+round(float(row['x'])*72);px=min(1280-w+8,max(0,x-w//2+{'InkCast':37,'AxleEvade':25,'BaffleEvade':-34}.get(name,0)))
        y=484-round(float(row['z'])*72);py=max(0,y-253)
        shot=t/'Native'/row['shot'];pic=Image.open(shot).crop((px,py,px+w-8,py+276))
        a=24+(j%3)*w;b=75+(j//3)*h;im.paste(pic,(a,b))
        dr.text((a,b+284),cap+'     '+str(at)+' F    '+row['key'],font=font(16),fill='#f9ecd3')
    im.save(o/fn)
chart([(k+'Break',fr,label) for k,label in [('Lyra','鲸弦'),('Volt','霆翼')]for fr in (47,48,75)],'一次轻拳破势后的取帧    /    期间没有再次命中','破势中间帧.png')
chart([(k+'Back',24 if k in ['Lyra','Volt']else 26,label)for k,label in zip(['Ink','Axle','Baffle','Kite','Lyra','Volt'],['喷漆手','滚轴客','贝斯盾','风筝客','鲸弦','霆翼'])],'背击后的实墙接触    /    右侧为相机边缘','背击实墙.png')
chart([(k+'Double',fr,label)for k,label,frames in [('Lyra','鲸弦',(32,123,151)),('Volt','霆翼',(27,131,144))]for fr in frames],'半血追拍    /    第一招预告、第二招预告与第二次出手','两场追拍.png')
chart([(k+s,fr,label)for k,label,frames in [('Lyra','鲸弦',(64,24,44)),('Volt','霆翼',(66,24,44))]for s,fr in zip(['Live','Break','KO'],frames)],'同一招式期间的三种结果    /    承力、破势、落败','承力破势落败.png')
chart([(s,fr,label)for s,fr,label in [('InkCast',42,'喷漆手'),('AxleEvade',41,'滚轴客'),('BaffleEvade',32,'贝斯盾'),('KiteCast',20,'风筝客'),('LyraOne',48,'鲸弦'),('VoltThree',28,'霆翼')]],'母带进阶    /    夜城与海岸六人交手','六人合景.png')
