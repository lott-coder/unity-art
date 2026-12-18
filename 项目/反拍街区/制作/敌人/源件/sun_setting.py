"""以场景源件的四层静景做轮廓检查，按设计视野投影到1280×720。"""
from sun_reel import *
import resvg_py,hashlib,re
scene=base.parent/'横版场景/逐日海岸/源件'
night=base.parent/'横版场景/全城开麦/源件'
hero=base.parent/'主角/第二版/源件'
digest={}
def read(path):
    raw=path.read_bytes()
    digest[str(path.relative_to(base.parent)) if path.is_relative_to(base.parent) else str(path)]=hashlib.sha256(raw).hexdigest().upper()
    return raw.decode('utf-8-sig')
for row in read(hero/'timings.tsv').splitlines():
    name,n,loop,*tags=row.split('\t')
    tracks['Apai_'+name]=dict(length=int(n),loop=int(loop),keys=[dict(tick=int(t.split('=')[0]),sprite=t.split('=')[1]) for t in tags])
for row in read(hero/'sprites.tsv').splitlines():
    page,name,*more=row.split('\t')
    if page not in sheets:
        pic=Image.open(project/f'Assets/Backbeat/Art/Apai/Apai_{page}.png')
        sheets[page]=dict(pic=pic,ppu=120,height=pic.height)
    cells[name]=sheets[page],dict(zip(['x','y','w','h','px','py'],map(int,more)))
def plate(stage,root=scene,camera=0):
    panel=Image.new('RGB',(1280,720),'#100b24')
    layers=json.loads(read(root/(stage+'.json')))['frames']
    for frame in layers:
        data=read(root/'分层'/(stage+'_'+frame['name']+'.svg'))
        offset=(1-frame['follow'])*108*camera
        data=re.sub(r'<svg [^>]+>',f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="{offset} 0 1920 1080">',data,count=1)
        im=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=data)))
        panel.paste(im,(0,0),im.convert('RGBA'))
    return panel
def pose(panel,k,clip,age,x,y,forward=False):
    return put(panel,k,clip,age,640+x*72,489.6-y*40.32,72,not forward)
def check():
    placements=[]
    for setting,samples in [
      ('Sunpier',[('Skip','SkipWheelWindup',36,4.4,0),('Skip','SkipWheelActive',24,4.4,0)]),
      ('Ridge',[('Flag','FlagPressWindup',28,4.4,-.2),('Flag','FlagPressActive',1,4.4,-.2)]),
      ('Corona',[('Helio','HelioRollWindup',35,3.85,0),('Helio','SplitHelioEclipseWindup',21,3.85,0),('Helio','SecondHelioFlareWindup',30,3.85,0)])]:
        if not (scene/(setting+'.json')).exists():continue
        bg=plate(setting)
        for i,(k,a,age,x,y) in enumerate(samples):
            case=setting+str(i);panel=bg.copy()
            actor=pose(panel,'Apai','Idle',8,-3.6,0,True)
            sp=pose(panel,k,a,age,x,y)
            panel.save(dst/(case+'.png'))
            placements.append([case,k,a,age,x,y,actor,sp])
    for setting,k,a,age,x,y in [('Harbor','Skip','SkipWheelActive',24,5.1,.7),('Overpass','Flag','FlagPressWindup',28,-4.4,-.6)]:
        panel=plate(setting,night,64)
        actor=pose(panel,'Apai','Idle',8,0,0,True)
        sp=pose(panel,k,a,age,x,y,x<0)
        panel.save(dst/(setting+'Guest.png'))
        placements.append([setting+'Guest',k,a,age,x,y,actor,sp])
    (dst/'配景原件SHA256.txt').write_text(''.join(v+'  '+k+'\n' for k,v in sorted(digest.items())),encoding='utf8')
    (dst/'配景.tsv').write_text('\n'.join('\t'.join(map(str,r))for r in placements),encoding='utf8')
    print(placements)
if __name__=='__main__':check()
