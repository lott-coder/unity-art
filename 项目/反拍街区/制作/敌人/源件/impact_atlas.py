"""Offline SVG -> transparent atlas pages and an import manifest. No runtime generator."""
from impact import *
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys,hashlib,zipfile,json,os,io
from PIL import Image
import resvg_py
base=Path(__file__).resolve().parents[1]
unit=1.00
density={SK:88,BA:90,TR:100,DJ:92}
W0,H0=460,400
u0,v0=230,320
def bake(task):
    k,name,p,dir=task
    data=svg(ink(k,p),W0,H0,u0,v0)
    png=resvg_py.svg_to_bytes(svg_string=data,zoom=unit,skip_system_fonts=True)
    pic=Image.open(io.BytesIO(png))
    a,b,c,d=pic.getbbox()
    assert a>=4 and b>=4 and c<=pic.width-4 and d<=pic.height-4,(k,name,a,b,c,d)
    px=int(unit*u0);py=int(unit*v0)
    a,b,c,d=min(a-3,px-3),min(b-3,py-3),max(c+3,px+3),max(d+3,py+3)
    piece=pic.crop((a,b,c,d))
    piece.save(dir/(name+'.png'),compress_level=1)
    return (name,c-a,d-b,px-a,d-py,round((d-py-3)/unit,1),data)
def pagepack(arts):
    limit=2048
    pages=[]
    for name,w,h,px,py,foot,_ in sorted(arts,key=lambda r:(-r[2],-r[1])):
        pack=None
        for page in pages:
            for row in page:
                if row[0]+w+2<=limit and h<=row[2]:
                    pack=row;break
            if pack:break
            if page[-1][1]+page[-1][2]+h+4<=limit:
                pack=[1,page[-1][1]+page[-1][2]+2,h,[]]
                page.append(pack);break
        if not pack:
            pack=[1,1,h,[]];pages.append([pack])
        pack[3].append((name,pack[0],pack[1],w,h,px,py,foot))
        pack[0]+=w+2
    return pages
def build(root):
    root.mkdir(parents=True,exist_ok=True);temp=root/'cells';temp.mkdir(exist_ok=True)
    dst=root/'Art';dst.mkdir(exist_ok=True)
    records=json.loads((base/'源件'/'atlas.json').read_text(encoding='utf8'))
    tracks={c['name']:c for c in records['clips']}
    with ProcessPoolExecutor(max_workers=min(5,os.cpu_count() or 2)) as work,zipfile.ZipFile(base/'源件'/'命中分层.svg.zip','w',zipfile.ZIP_DEFLATED) as z:
        for k in roles:
            tasks=[];seen={}
            for name,(length,loop,frames) in create(k).items():
                for (tick,pose),item in zip(frames.items(),tracks[f'{k}_{name}']['keys'],strict=True):
                    assert tick==item['tick']
                    seen[pose]=item['sprite']
            for name,(length,loop,frames) in r(k).items():
                keys=[]
                for tick,pose in frames.items():
                    if pose not in seen:
                        alias=f'{k}_RX_{name}_{tick:02}'
                        tasks.append((k,alias,pose,temp))
                        seen[pose]=alias
                    keys.append(dict(tick=tick,sprite=seen[pose]))
                tracks[f'{k}_{name}']=dict(name=f'{k}_{name}',role=k,length=length,loop=loop,keys=keys,update=True)
            art=list(work.map(bake,tasks,chunksize=3))
            for name,w,h,px,py,foot,src in art:
                z.writestr(f'{k}/{name}.svg',src)
                if name.endswith('HurtHeavy_00'):(base/'源件'/f'{k}_Impact.svg').write_text(src,encoding='utf8')
                if foot>7:print('below',name,foot,flush=True)
            total=0
            for number,rows in enumerate(pagepack(art)):
                width=ceil(max(row[0] for row in rows)/4)*4
                height=ceil((rows[-1][1]+rows[-1][2]+1)/4)*4
                page=Image.new('RGBA',(width,height))
                sprites=[]
                for row in rows:
                    for name,x,y,w,h,px,py,foot in row[-1]:
                        with Image.open(temp/(name+'.png')) as tile:
                            page.paste(tile,(x,y))
                        sprites.append(dict(name=name,x=x,y=height-y-h,w=w,h=h,px=px,py=py))
                filename=f'Impact_{k}_{number:02}.png'
                page.save(dst/filename)
                total+=width*height*4
                records['sheets'].append(dict(name=filename,ppu=density[k]*unit,width=width,height=height,sprites=sprites))
            print(k,len(art),'unique;',round(total/2**20,1),'MiB',flush=True)
    records['clips']=list(tracks.values())
    (root/'atlas.json').write_text(json.dumps(records,indent=1),encoding='utf-8')
if __name__=='__main__':build(Path(sys.argv[1]))


