"""精英锚王。独立横飞帧，不改撞人、碰撞或落地的共享帧。"""
from city_export import *
def artwork():
    f=poses(AN)['Flung'][2]
    # Keep the weapon sailing out while locking the leading shoulder against the impact.
    first=strain(setp(f[0],x=13,y=94,body=-43,gaze=-54,l=(47,-22,-33),r=(4,-29,36),a=hand(29,-91,-49),b=hand(102,54,62),swing=19),.12,.95,-5,3,1)
    broad=strain(setp(f[3],x=25,y=83,body=-71,gaze=-80,l=(57,-57,-48),r=(37,-25,-11),a=hand(17,-102,-23),b=hand(78,6,15),swing=-42),.12,.91,-7,3,1)
    hang=strain(setp(f[7],x=23,y=87,body=-60,gaze=-59,l=(61,-79,-64),r=(34,-21,4),a=hand(23,-97,-29),b=hand(88,31,33),swing=-55),.16,.92,-7,5,1)
    return {0:first,3:broad,7:hang}
def compare(tmp,o,tag):
    original=poses(AN)['Flung'][2]
    poses0=[(AN,original[i])for i in (0,3,7)]+[(AN,v)for v in artwork().values()]+[(AN,poses(AN)['Collision'][2][t])for t in (0,2,5)]
    w=345;h=255;layout=f'<rect width="{w*3}" height="{h*3}" fill="#231d37"/>'
    for i,(k,p)in enumerate(poses0):
        x=w*(i%3+.5);y=h*(i//3+1)-12
        layout+=f'<path d="M{x-105} {y}v-230M{x+105} {y}v-230" stroke="#ed7252" stroke-width="2"/><path d="M{x} {y}v-230" stroke="#67bca2" stroke-width="1"/><g transform="translate({x} {y})">{paint(k,p)}</g>'
        name,w0,h0,px,py,below,data=tile((AN,f'Anchor_test_{i}',p,tmp))
        print(i,round((px-3)*72/77.43,2),round((w0-px-3)*72/77.43,2),h0)
    (o/(tag+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=svg(layout,w*3,h*3,0,0),zoom=1.05,skip_system_fonts=True))

def bake(tmp,o):
    from copy import deepcopy
    manifest=json.loads((basepath/'sun_manifest.json').read_text(encoding='utf8'))
    row=next(c for c in manifest['clips'] if c['name']=='Anchor_Flung')
    for c in manifest['clips']:c.pop('update',None)
    row['update']=True
    for key in row['keys']:
        key['sprite']=key['sprite'].replace('_City_','_Wall_')
    data=[tile((AN,f'Anchor_Wall_Flung_{tick:02}',pose,tmp)) for tick,pose in artwork().items()]
    w=ceil((sum(r[1]+4 for r in data)+2)/4)*4
    h=ceil((max(r[2] for r in data)+4)/4)*4
    pic=Image.new('RGBA',(w,h))
    items=[]; x=2;ppu=89*zoom
    with zipfile.ZipFile(tmp/'锚王横飞分层.svg.zip','w',zipfile.ZIP_DEFLATED)as z:
        for name,width,height,px,py,below,art in data:
            z.writestr(name+'.svg',art)
            file=tmp/'loose'/(name+'.png')
            with Image.open(file) as sprite:pic.paste(sprite,(x,2))
            items.append(dict(name=name,x=x,y=h-height-2,w=width,h=height,px=px,py=py))
            for span in (px-3,width-px-3):
                assert 72*span/ppu<81.1
            x+=width+4
    assert {q['name']for q in items}=={q['sprite']for q in row['keys']}
    output='Wall_Anchor_00.png'
    pic.save(tmp/'Art'/output,compress_level=6)
    manifest['sheets'].append(dict(name=output,ppu=ppu,width=w,height=h,sprites=items))
    (tmp/'wall_manifest.json').write_text(json.dumps(manifest,indent=1),encoding='utf8')
    print(output,w,h,items)
    compare(tmp,o,'横飞定稿')
if __name__=='__main__':bake(*map(Path,sys.argv[1:3]))

