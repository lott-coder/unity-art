"""供 atlas.py --draw 调用。Windows 使用微软雅黑，其他环境可设 ATLAS_FONT 为中文字体路径。"""

import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont


@lru_cache(None)
def font(size, bold):
    default = "msyhbd.ttc" if bold else "msyh.ttc"
    return ImageFont.truetype(os.getenv("ATLAS_FONT", default), size)


def draw(folder, pads, readings, measure, sample):
    image = Image.new("RGB", (1440, 1010), "#F2F4EF")
    d = ImageDraw.Draw(image)
    ink, mute, accent = "#15343E", "#4E676D", "#007867"
    a, b = (19, 188, 171), (254, 81, 52)

    def label(x, y, text, size=21, color=ink, bold=False, center=False):
        d.text((x,y), text, color, font(size,bold), anchor="mm" if center else "lm")

    def display(u, v):
        # 先计算两种信号的权重。色条仅作图例，用相同权重插值显示色。
        return tuple(round(u*c + v*f) for c,f in zip(a,b))

    label(54,60,"图集缩小后，接缝为什么变色？",46,bold=True)
    label(54,122,"原图每侧留 4 px，白点标出左块最后一个有效像素的中心。下条为 Mip 3 采样放大，竖线间隔对应原图 8 px。",22,mute)
    cases = [("留空，间隔填黑",0,True), ("扩色，分界对齐",0,False), ("扩色，分界偏移 4 px",4,False)]
    for i,(title,shift,blank) in enumerate(cases):
        x, edge = 54+i*454, 128+shift
        d.rounded_rectangle((x,164,x+424,483),18,"white")
        label(x+28,201,title,25,bold=True)
        left = [int(k < edge-(4 if blank else 0)) for k in range(256)]
        right = [int(k >= edge+(4 if blank else 0)) for k in range(256)]
        # 展示 [112,144) 区间，颜色及取样点均由脚本计算。
        start = x+36
        end = start+352
        for j in range(32):
            k = 112+j
            d.rectangle((start+11*j,233,start+11*j+10,277), display(left[k],right[k]))
            d.rectangle((start+11*j,296,start+11*j+10,350),
                        display(sample(left,k+.5,3),sample(right,k+.5,3)))
        for q in range(start,end+1,88):
            d.line((q,225,q,285),fill=ink,width=1)
        s = start+round((edge-4.5-112)*11)
        for y in (255,323):
            d.ellipse((s-7,y-7,s+7,y+7),fill="white",outline=ink,width=2)
        neighbor, empty = measure(4,3,shift,blank)
        label(x+28,395,("混入黑色" if blank else "混入邻色"),20,mute)
        label(x+28,445,f"{100*(empty if blank else neighbor):g}%",38,accent if neighbor+empty==0 else "#AE4229",True)
        d.rounded_rectangle((x+298,380,x+388,459),8,display(1-neighbor-empty,neighbor))

    label(54,538,"逐像素移动分界，比较最差位置",29,bold=True)
    label(54,585,"表内为左侧采样混入的邻色权重。右列单独估算 128 × 128 方格四边扩色后的可用面积。",21,mute)
    cols = (156, 366, 560, 754, 948, 1210)
    d.rounded_rectangle((54,619,1386,945),16,"white")
    for x,title in zip(cols,("每侧扩色","Mip 1","Mip 2","Mip 3","Mip 4","方格可用面积")):
        label(x,646,title,21,mute,True,True)
    for r,p in enumerate(pads):
        y = 690+44*r
        d.line((70,y-22,1368,y-22),"#E6ECE9",1)
        label(cols[0],y,f"{p} px",21,ink,True,True)
        for m in range(1,5):
            x = cols[m]
            err = readings[p,m]
            color = "#E4F5EF" if err==0 else (255,round(245-135*err),round(238-142*err))
            d.rounded_rectangle((x-92,y-19,x+92,y+19),5,color)
            label(x,y,f"{err:.2%}" if err else "0%",20,ink,False,True)
        fraction = ((128-2*p)/128)**2
        d.rounded_rectangle((1105,y-7,1193,y+7),6,"#E5EDEB")
        d.rounded_rectangle((1105,y-7,1105+round(88*fraction),y+7),6,accent)
        label(1210,y,f"{fraction:.2%}",20)
    label(54,979,"离线对照   /   不透明竖条，盒式缩小、双线性读取，表格保留两位小数。斜边、压缩和实际相机需另测。",20,mute)
    image.save(folder/"扩色与串色.png")
