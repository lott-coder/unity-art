import json,sys,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
out=root/'预览'
data={r['key']:r for r in json.loads((root/'源件/Cels.json').read_text())['items']}
dest=Path(sys.argv[1])
def cell(key,i):
    row=data[key];w,h,c=row['w'],row['h'],row['cols'];x=3+(i%c)*(w+6);y=3+(i//c)*(h+6)
    return Image.open(dest/(key+'.png')).convert('RGBA').crop((x,y,x+w,y+h))
def font(px):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',px)
def grid(items,name,cn,columns=5,w=244,h=181):
    main=Image.new('RGBA',(w*columns,math.ceil(len(items)/columns)*h+64),'#0f0d1e')
    draw=ImageDraw.Draw(main);draw.text((14,10),'BACKBEAT    /    '+cn,fill='#daff30',font=font(27))
    for j,spec in enumerate(items):
        k,idx=spec if isinstance(spec,tuple) else (spec,1)
        x=j%columns*w+2;y=j//columns*h+64
        draw.rectangle((x,y,x+w-5,y+h-5),fill='#25203e')
        im=cell(k,idx);m=min((w-16)/im.width,(h-35)/im.height,1.34)
        im=im.resize((round(im.width*m),round(im.height*m)),Image.Resampling.LANCZOS)
        main.alpha_composite(im,(x+w//2-im.width//2,y+8+(h+5)//2-im.height//2))
        draw.text((x+10,y+6),k+('   /   '+str(idx) if isinstance(spec,tuple) else ''),font=font(14),fill='#efedff')
    main.convert('RGB').save(out/(name+'.png'))
if __name__=='__main__':
    keys=list(data)
    grid(keys[:10]+keys[38:42]+keys[44:47],'Notes','节拍  ·  蓄力  ·  余痕  ·  撞飞',5,216,168)
    grid(keys[10:38],'Contact','双主角  /  重音接触',6,225,177)
    grid([(k,i) for k in keys[42:44] for i in [3,8,14]],'Panels','终场底片   /   08    24    44',3,420,238)
    if len(keys)>47:
        grid([(k,3) for k in keys[47:59]],'Vinyl','新唱片  /  独立触发',4,270,193)
        grid([(k,5) for k in keys[59:79]],'Threat','警戒  /  生效',4,354,154)
        grid([(k,2) for k in keys[79:]],'ThreatExtra','钩索  ·  落柱  ·  掉拍',4,281,255)

