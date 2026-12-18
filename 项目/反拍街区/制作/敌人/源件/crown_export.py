from crown_motion import *
from impact_atlas import pagepack
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image
import resvg_py,json,io,hashlib,zipfile,sys,os
basepath=Path(__file__).resolve().parent
preview=basepath.parent/'预览/绝响'
zoom=.815
def tile(task):
    k,name,pose,dst=task
    data=svg(make(pose),768,640,384,471)
    h=hashlib.sha256(data.encode('utf8')).hexdigest()
    folder=dst/'cells'
    f=folder/(h+'.png')
    if not f.is_file():
        png=resvg_py.svg_to_bytes(svg_string=data,zoom=zoom,skip_system_fonts=True)
        f.write_bytes(png)
    with Image.open(f) as image:
        a,b,c,d=image.getbbox()
        assert min(a,b,image.width-c,image.height-d)>3,(k,name,a,b,c,d)
        ox,oy=round(384*zoom),round(471*zoom)
        below=round((d-oy)/zoom,1)
        a,b,c,d=min(a-3,ox-3),min(b-3,oy-3),max(c+3,ox+3),max(d+3,oy+3)
        image.crop((a,b,c,d)).save(dst/'loose'/(name+'.png'),compress_level=1)
    return name,c-a,d-b,ox-a,d-oy,below,data
def bake_album(tmp,game):
    configdata=config(game)
    for n in ('cells','loose','Art'):(tmp/n).mkdir(exist_ok=True)
    manifest=json.loads((basepath/'gates_manifest.json').read_text(encoding='utf8'))
    for c in manifest['clips']:c.pop('update',None)
    log=[]
    with ProcessPoolExecutor(max_workers=min(6,os.cpu_count() or 2))as pool,zipfile.ZipFile(tmp/'绝响分层.svg.zip','w',zipfile.ZIP_DEFLATED) as pack:
      for k in ['ZeroCrown']:
        tasks=[]; seen={}
        tracks=build()
        for name,(n,loop,keys) in tracks.items():
            frames=[]
            for t,p in keys.items():
                if p not in seen:
                    alias=f'Zero_Crown_{name}_{t:02}'
                    seen[p]=alias
                    tasks.append((k,alias,p,tmp))
                frames.append(dict(tick=t,sprite=seen[p]))
            role='Zero' if name=='ZeroShift' else k
            manifest['clips'].append(dict(name=f'{role}_{name}',role=role,length=n,loop=loop,keys=frames,update=True))
        art=list(pool.map(tile,tasks,chunksize=4))
        for name,w,h,ox,oy,below,svgdata in art:
            pack.writestr(k+'/'+name+'.svg',svgdata)
            log.append((name,below,w,h))
            if name==next(c['keys'][0]['sprite'] for c in manifest['clips'] if c['name']==k+'_Idle'):(tmp/(k+'.svg')).write_text(svgdata,encoding='utf8')
        total=0
        for i,rows in enumerate(pagepack(art)):
            w=ceil(max(row[0] for row in rows)/4)*4
            h=ceil((rows[-1][1]+rows[-1][2]+1)/4)*4
            img=Image.new('RGBA',(w,h));sprites=[]
            for row in rows:
                for name,x,y,tw,th,ox,oy,below in row[3]:
                    with Image.open(tmp/'loose'/(name+'.png'))as tilepic:
                        img.paste(tilepic,(x,y))
                    sprites.append(dict(name=name,x=x,y=h-y-th,w=tw,h=th,px=ox,py=oy))
            filename=f'Crown_Zero_{i:02}.png'
            img.save(tmp/'Art'/filename,compress_level=4)
            total+=w*h*4
            ppu=94*zoom
            manifest['sheets'].append(dict(name=filename,ppu=ppu,width=w,height=h,sprites=sprites))
        print(k,len(tracks),len(art),round(total/2**20,2),'MiB',flush=True)
    (tmp/'crown_manifest.json').write_text(json.dumps(manifest,indent=1),encoding='utf8')
    (tmp/'timing.json').write_text(json.dumps(configdata,indent=1),encoding='utf8')
    (tmp/'minima.tsv').write_text('\n'.join('\t'.join(map(str,l)) for l in sorted(log,key=lambda r:-r[1])),encoding='utf8')
    print('done',len(manifest['clips']),len(manifest['sheets']),len(log),flush=True)
if __name__=='__main__':bake_album(*map(Path,sys.argv[1:3]))
