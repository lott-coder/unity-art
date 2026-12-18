from weight_motion import *
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
from impact_atlas import pagepack
from math import ceil
import hashlib,os,resvg_py,sys,io,zipfile
def cell(task):
    k,name,p,tmp=task
    zoom=72/pixel[k]
    data=svg(draw(k,p),800,640,400,432)
    h=hashlib.sha256(data.encode('utf8')).hexdigest()
    f=tmp/'cells'/('72_'+h+'.png')
    if not f.is_file():f.write_bytes(resvg_py.svg_to_bytes(svg_string=data,zoom=zoom,skip_system_fonts=True))
    with Image.open(f) as raw:
        a,b,c,d=raw.getbbox()
        assert min(a,b,raw.width-c,raw.height-d)>3,(name,a,b,c,d)
        ox,oy=round(400*zoom),round(432*zoom)
        bounds=tuple(round(n*72/72,2) for n in (ox-a,c-ox,oy-b,d-oy))
        a,b,c,d=min(ox,a)-3,min(oy,b)-3,max(ox,c)+3,max(oy,d)+3
        raw.crop((a,b,c,d)).save(tmp/'loose'/(name+'.png'),compress_level=1)
    return name,c-a,d-b,ox-a,d-oy,bounds,data
def bake(tmp,game):
    configure(game)
    for folder in ['cells','Art','loose']:(tmp/folder).mkdir(exist_ok=True)
    data=json.loads((src/'master_manifest.json').read_text(encoding='utf8'))
    tracks={c['name']:c for c in data['clips']}
    for c in data['clips']:c.pop('update',None)
    keys={c['name']:{v['tick']:v['sprite'] for v in c['keys']} for c in data['clips']}
    jobs=[];stats=[]
    for k in dict.fromkeys(c['role'] for c in data['clips']):
        d,z=build(k);seen={}
        def entry(n):
            name=k+'_'+n
            if name in tracks:
                length,loop,_=d[n]
                items=keys[name].copy()
                if n in ('Hurt','HurtJab','HurtElbow','HurtKick','HurtHeavy'):items.pop(3,None)
            else:
                srcN={'HurtBlade':'HurtElbow','HurtBat':'HurtHeavy','OutHeavy':'Out'}[n]
                length,loop,_=d[srcN];items=keys[k+'_'+srcN].copy()
                items={t:cell for t,cell in items.items()if t>=(4 if n=='OutHeavy' else 7)}
            for t,p in z[n].items():
                if p not in seen:
                    alias=f'{k}_Weight_{n}_{t:02}'
                    seen[p]=alias
                    jobs.append((k,alias,p,tmp))
                items[t]=seen[p]
            assert max(items)<length and min(items)==0
            tracks[name]=dict(name=name,role=k,length=length,loop=loop,keys=[dict(tick=t,sprite=s)for t,s in sorted(items.items())],update=True)
        for n in z:entry(n)
        stats.append((k,len(z),len(seen)))
    data['clips']=list(tracks.values())
    print('baking',len(jobs),'drawings',flush=True)
    with ProcessPoolExecutor(max_workers=5) as ex:art=list(ex.map(cell,jobs,chunksize=4))
    with zipfile.ZipFile(tmp/'承力分层.svg.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name,w,h,ox,oy,ext,p in art:z.writestr(name.split('_')[0]+'/'+name+'.svg',p)
    rows=['name\tleft\tright\theight\tbelow']+['\t'.join(map(str,[r[0],*r[-2]]))for r in art]
    (tmp/'bounds.tsv').write_text('\n'.join(rows),encoding='utf8')
    (tmp/'stats.tsv').write_text('\n'.join('\t'.join(map(str,row))for row in stats),encoding='utf8')
    total=0
    # Per-role pages keep unspawned cast unloaded. One fixed target PPU for all new drawings.
    for k,_,_ in stats:
        for j,page in enumerate(pagepack([item for item in art if item[0].startswith(k+'_')])):
            w=ceil(max(row[0] for row in page)/4)*4
            h=ceil((page[-1][1]+page[-1][2]+1)/4)*4
            pagefile=f'Weight_{k}_{j:02}.png'
            img=Image.new('RGBA',(w,h));sprites=[]
            for row in page:
                for name,x,y,tw,th,ox,oy,ext in row[3]:
                    with Image.open(tmp/'loose'/(name+'.png'))as pic:img.paste(pic,(x,y))
                    sprites.append(dict(name=name,x=x,y=h-y-th,w=tw,h=th,px=ox,py=oy))
            img.save(tmp/'Art'/pagefile,compress_level=4)
            data['sheets'].append(dict(name=pagefile,width=w,height=h,ppu=72,sprites=sprites))
            total+=w*h*4
    (tmp/'weight_manifest.json').write_text(json.dumps(data,indent=1),encoding='utf8')
    print('done',len(data['clips']),len(data['sheets']),len(jobs),round(total/2**20,2),'MiB',flush=True)
if __name__=='__main__':bake(*map(Path,sys.argv[1:3]))

