"""Offline registration diagram only. Pass RailImpact, review directory."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,json
import numpy as np
a,v=map(Path,sys.argv[1:])
sheet=Image.new('RGB',(1536,1110),'#131528')
draw=ImageDraw.Draw(sheet)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
draw.text((40,26),'汐   /   太刀接点     ·     刀尖与刀身',fill='#e8fbff',font=font(30))
draw.text((1494,35),'225 PX     /     8 SEG     /     0.76 ×',anchor='ra',font=font(19),fill='#70e5ff')
for x,label in [(36,'向右  ·  刀尖'),(548,'向左  ·  刀尖'),(1060,'向右  ·  刀身')]:
    draw.text((x,93),label,font=font(19),fill='#b6bfd9')
result={}
for j,(k,title,grip,span) in enumerate([('Light','快斩',(49,110),(151,42)),('Heavy','横斩',(109,134),(225,0)),('Air','下斩',(60,156),(163,-151))]):
    x,y=span
    pts=[np.array(grip)+t*np.array(span)-np.array([-y,x])*.18*t*(1-t) for t in [.065]+[i/8 for i in range(1,9)]]
    for n,(direction,seg) in enumerate([(1,8),(-1,8),(1,4)]):
        pos=np.array([n*512+256+direction*(60 if seg==8 else 0),j*300+289+(38 if j==2 and seg==8 else 0)])
        def screen(p):
            return tuple(np.round(pos+(p-pts[seg])*np.array([direction,-1])).astype(int))
        draw.rectangle((n*512+12,j*300+136,n*512+500,j*300+429),fill='#212639')
        draw.text((n*512+32,j*300+152),title,font=font(18),fill='#ebedfe')
        draw.line([screen(p) for p in pts],fill='#ffad49',width=3)
        for p in pts:
            xx,yy=screen(p)
            draw.ellipse((xx-2,yy-2,xx+2,yy+2),fill='#ffecb2')
        im=Image.open(a/'Frames'/('RailXi'+k+'_1.png')).convert('RGBA')
        z=round(im.width*.76/2)*2
        im=im.resize((z,z),Image.Resampling.BILINEAR)
        if direction<0:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        ix,iy=pos
        sheet.paste(im,(ix-z//2,iy-z//2),im)
        assert np.min(np.array(im)[z//2-1:z//2+1,z//2-1:z//2+1,3])==255
        draw.ellipse((ix-5,iy-5,ix+5,iy+5),outline='#ff275b',width=2)
        result[k+str(n)]={'local':pts[seg].tolist(),'display':pos.tolist(),'center_offset':(pos-np.array(screen(pts[seg]))).tolist()}
draw.text((36,1058),'橙线为程序刀刃曲线，红圈为取样接点。局部示意按画布原像素显示，未模拟人物姿势。',fill='#b6bfd9',font=font(20))
sheet.save(v/'太刀定位.png')
(v/'太刀取样.json').write_text(json.dumps(result,indent=2))
