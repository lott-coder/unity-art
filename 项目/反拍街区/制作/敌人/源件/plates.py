"""Contact plates from the same vector keys used in atlas.py."""
from check import *
from atlas import density,base
font=r'C:\Windows\Fonts\msyhbd.ttc'
red='#ff4757';cream='#fff0d3';dust='#bdacc6';dark='#151023'
def label(x,y,s,size,c=cream,align='start',en=False):
    f='Arial' if en else 'Microsoft YaHei'
    return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="900" font-size="{size}" fill="{c}" text-anchor="{align}">{s}</text>'
def at(k,name,index,x,y,sc=1,rim=True):
    poses=lib[k][name][2]
    pose=list(poses.values())[index]
    return f'<g transform="translate({x} {y}) scale({sc*100/density[k]})">{ink(k,pose,rim=rim)}</g>'
def plate():
    w,h=1680,970
    src=f'<rect width="{w}" height="{h}" fill="{dark}"/>'
    src+='<path d="M-45 52L1335 22L1265 47L1627 27L1536 94L457 123L489 111L0 128Z" fill="#281b34"/>'
    src+='<path d="M32 34H98L69 112H16Z M115 34H138L109 112H86Z" fill="#ff4055"/>'
    src+=label(159,95,'反拍街区',59)+label(440,92,'BACKBEAT',53,red,en=True)+label(1620,90,'封台巡查队   /   敌方动作',26,dust,'end')
    data=[(SK,'板仔','SKATER','RushWindup',-3,'反向摆臂，压低冲线','RushActive',1,'Recovery',3),
          (BA,'低音墙','BASS','Guard',-1,'合拢架防，举箱重砸','HammerWindup',-3,'HammerActive',1),
          (TR,'高音头','TREBLE','WaveWindup',5,'指向地面，压低放波','Idle',0,'WaveActive',0),
          (DJ,'总控','DROP','Feint',2,'假停数拍，换手再击','SecondTrackActive',0,'Out',-1)]
    for i,(k,cn,en,state,frame,desc,first,f1,second,f2) in enumerate(data):
        x=i*411+24;mid=x+198
        src+=f'<path d="M{x} 144h390l-21 411h-368Z" fill="{["#30243b","#281f39","#30243b","#441f35"][i]}"/>'
        src+=f'<path d="M{x+22} 484L{x+351} 259L{x+270} 373L{x+356} 337L{x+225} 466L{x+280} 470L{x+92} 533Z" fill="#46243f"/>'
        src+=label(x+19,186,f'0{i+1}',23,red,en=True)
        src+=f'<ellipse cx="{mid}" cy="528" rx="{118+4*i}" ry="11" fill="#120f1f"/>'
        src+=at(k,state,frame,mid-8,527,1.32)
        src+=label(x+21,614,cn,38)+label(x+365,609,en,25,red,'end',True)
        src+=label(x+21,655,desc,23,dust)
        src+=f'<path d="M{x+21} 687h348" stroke="#4f3a53" stroke-width="2"/>'
        src+=at(k,first,f1,x+91,886,.68)
        src+=at(k,second,f2,x+259,886,.68)
    src+='<path d="M44 915H1628" stroke="#4f3a53" stroke-width="2"/>'
    src+=label(45,949,'夜间巡查   /   NIGHT SHIFT',18,red)+label(1626,949,'04  ROLES      /      70  CLIPS      /      60  HZ',17,dust,'end',True)
    (dst/'巡查队.png').write_bytes(resvg_py.svg_to_bytes(svg_string=svg(src,w,h,0,0)))
    src='<rect width="1280" height="536" fill="#161327"/>'
    for row,rim in enumerate((False,True)):
        y=row*268+232
        src+=label(32,y-163,'无暖边' if not rim else '成品',22,red)
        for i,k in enumerate(roles):
            src+=at(k,'Idle',0,231+272*i,y,.72,rim)
            src+=label(231+272*i,y+21,k,15,dust,'middle',True)
    (dst/'720p轮廓对照.png').write_bytes(resvg_py.svg_to_bytes(svg_string=svg(src,1280,536,0,0)))
if __name__=='__main__':plate()
