from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,json
def grid(t,filename,cols,roles=None,scale=.72):
    data=json.loads((t/'weight_manifest.json').read_text(encoding='utf8'))
    roles=roles or list(dict.fromkeys(c['role']for c in data['clips']))
    cells={c['name']:c for s in data['sheets']for c in s['sprites']}
    wd=round(324*scale);ht=round(268*scale)
    pic=Image.new('RGB',(wd*len(cols),ht*len(roles)),'#182436')
    txt=ImageDraw.Draw(pic)
    font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',12)
    for i,k in enumerate(roles):
        for j,n in enumerate(cols):
            name=k+'_Weight_'+n
            if name not in cells:continue
            c=cells[name];x=j*wd+wd//2;y=(i+1)*ht-21
            txt.line((j*wd,y,j*wd+wd,y),fill='#677188')
            a=Image.open(t/'loose'/(name+'.png'));a=a.resize((round(a.width*scale),round(a.height*scale)),Image.Resampling.LANCZOS)
            pic.paste(a,(x-round(c['px']*scale),y-round((c['h']-c['py'])*scale)),a)
            txt.text((x,y+10),k+' / '+n,font=font,anchor='mm',fill='#f7ead3')
    pic.save(filename)
if __name__=='__main__':
    t,o=map(Path,sys.argv[1:])
    grid(t,o/'横飞校样.png',['Flung_00','Flung_02','HurtHeavy_00','HurtBlade_02','HurtBat_05','HurtKick_00'],scale=.49)

