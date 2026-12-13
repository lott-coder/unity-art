from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
import sys,json
root=Path(__file__).resolve().parent.parent
p=Path(sys.argv[1]);base=p/'Dailies'
shots=json.loads((p/'edit.json').read_text(encoding='utf-8'))
ink='#152842';red='#c84928';paper='#fff2d7';aqua='#81d9cd'
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
eng=lambda n:ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',n)
def choose(i,f):
 img=Image.open(base/(f'{i}_{f:04}.jpg'))
 bg=Image.new('RGB',img.size,img.getpixel((0,0)))
 mask=ImageChops.difference(img,bg).convert('L').point(lambda k:255 if k>26 else 0)
 x,y,u,v=mask.getbbox()
 return img.crop((max(0,x-9),max(0,y-9),min(u+9,1000),min(v+9,800)))
names=['票鸥','卷壳蟹','灯水母','检票长','白幕鲸']
pic=Image.new('RGB',(1728,1152),Image.open(base/'0_0000.jpg').getpixel((0,0)))
d=ImageDraw.Draw(pic);d.rectangle((0,0,1728,85),ink)
d.text((54,41),'潮 痕 放 映 社     /     潮 偶 与 首 领',font=font(27),anchor='lm',fill=paper)
d.text((1666,42),'UNITY     2021.3     /     05   PUPPETS      +      73   CLIPS',font=eng(24),anchor='rm',fill=aqua)
for i,(x,y,w,h,fr) in enumerate([(299,293,490,370,1),(863,293,486,355,17),(1420,293,482,361,24),(489,818,674,484,10),(1214,818,772,485,0)]):
 if i==4:fr=next(j for j,row in enumerate(shots[4]) if row[0]=='IdleP2')
 im=choose(i,fr)
 im.thumbnail((w,h),Image.Resampling.LANCZOS);pic.paste(im,(x-im.width//2,y-im.height//2))
 label=511 if i<=2 else 1096
 d.text((x-75,label),f'0{i+1}',font=eng(25),fill=red,anchor='lm')
 d.text((x+23,label),names[i],font=font(30),fill=ink,anchor='mm')
d.line((54,552,1670,552),fill='#629a9c',width=1)
pic.save(root/'预览/Cast.png')

