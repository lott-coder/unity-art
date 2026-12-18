from weight_motion import *
from PIL import Image,ImageDraw,ImageFont
import io,resvg_py,sys
def tile(k,p):
    s=svg(draw(k,p),750,620,375,425)
    return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s,zoom=72/pixel[k],skip_system_fonts=True)))
def plate(file,lines,wd=216,ht=198):
    pic=Image.new('RGB',(len(lines[0])*wd,len(lines)*ht),'#132033'); w=ImageDraw.Draw(pic)
    f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',14)
    for i,line in enumerate(lines):
        for j,(k,p,title) in enumerate(line):
            cell=tile(k,p); y=ht*i+ht-28; x=wd*j+wd//2
            if (i+j)%2:w.rectangle((x-wd//2,ht*i,x+wd//2,y+28),fill='#1c2941')
            w.line((x-wd//2,y,x+wd//2,y),'#496177')
            pic.paste(cell,(x-round(375*72/pixel[k]),y-round(425*72/pixel[k])),cell)
            w.text((x,y+13),title,font=f,fill=('#ffad72' if title.startswith('RC4') else '#ffeabe'),anchor='mm')
    pic.save(file)
def proof(o):
    lines=[]
    for k in ['Skater','Bass']:
        d,z=build(k)
        for old in [True,False]:
            names=['HurtJab','HurtElbow','HurtKick','HurtHeavy','Launch','Flung']
            lines.append([(k,(d[n][2]if old else z[n])[0],('RC4 ' if old else 'NEW ')+n)for n in names])
        names=['HurtBat','HurtBlade','HurtRush','AirHit','Smash','OutHeavy']
        lines.append([(k,z[n][0],n)for n in names])
    plate(o/'受力校样.png',lines)
    lines=[]
    for k,lst in [('Skater',[('RushWindup',27),('RushWindup',30),('RushActive',0),('RushActive',2),('RushActive',5),('Recovery',9)]),('Bass',[('Guard',6),('Block',0),('HammerWindup',40),('HammerWindupArmor',40),('HammerActive',0),('Break',0)])]:
        d,z=build(k)
        for old in [True,False]:
            lines.append([(k,(d[n][2]if old else z[n])[t],('RC4 ' if old else '')+n+' '+str(t)) for n,t in lst])
    plate(o/'出手校样.png',lines,228,240)
if __name__=='__main__':
    configure(Path(sys.argv[1]))
    proof(Path(sys.argv[2]))

