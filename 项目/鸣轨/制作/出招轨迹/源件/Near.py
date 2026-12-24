"""Static near-range occlusion proof. Same arguments as Study.py."""
from Study import *
from PIL import ImageOps
out=Image.new('RGB',(1350,840))
for row,i in enumerate((1,5)):
    for col,tick in enumerate([0,3,6]):
        b=bg.crop((575,308,1025,728)).convert('RGBA')
        ax,ay=(109,378) if not row else (352,235)
        left=row==1
        tx=ax+122 if not left else ax-172
        defender='XC3' if not left else 'JR0'
        dc=Image.open(role/f'RailCel{defender}.png').convert('RGBA')
        c=transform(dc,(496,784) if not left else (436,666),(450-tx if not left else tx,378),1/2.4,0,(450,420))
        b.alpha_composite(ImageOps.mirror(c) if not left else c)
        ac=Image.open(role/f'RailCel{cels[i]}.png').convert('RGBA')
        c=transform(ac,(436,666) if not left else (496,784),(450-ax if left else ax,ay),1/2.4,0,(450,420))
        b.alpha_composite(ImageOps.mirror(c) if left else c)
        point,scale,theta=pos(i)
        orig=add((point[0]-anchors[i][0],point[1]-anchors[i][1]),(450-ax if left else ax,ay))
        f=max(z for z,t in enumerate(exposure(keys[i])) if t<=tick+3)
        l,top,w,h=bounds[keys[i]]
        for layer,gain in [('Wake',.29),('Edge',.66)]:
            img=Image.open(a/f'Ink{keys[i]}{layer}_{f}.png').convert('RGBA')
            stamp=transform(img,(-1.5*l,-1.5*top),orig,scale/1.5,theta,(450,420))
            stamp.putalpha(stamp.getchannel('A').point(lambda n:round(n*gain)))
            b.alpha_composite(ImageOps.mirror(stamp) if left else stamp)
        ticks=[0,1,2,3,4,5,6] if left else [0,1,3,5,7,9,11]
        hf=max(z for z,t in enumerate(ticks) if t<=tick)
        if hf<6:
            name='Guard' if left else keys[i]
            p=Image.open(imp/'Frames'/f'Rail{name}_{hf}.png')
            n=round(p.width*.76)
            p=p.resize((n,n),Image.Resampling.LANCZOS)
            x,y=(ax+176,ay-178) if not left else (ax-151,ay-22)
            b.alpha_composite(ImageOps.mirror(p) if left else p,(x-n//2,y-n//2))
        out.paste(b,(450*col,420*row))
out.save(v/'近身停顿.png')

