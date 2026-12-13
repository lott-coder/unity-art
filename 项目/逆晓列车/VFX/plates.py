"""Read actual Unity output for the review boards and synchronized motion proofs."""
import json
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
from functools import lru_cache
root=Path('Build/Renders')
out=Path("Review");out.mkdir(exist_ok=True)
lib={r['name']:r for r in json.loads(Path('Index.json').read_text('utf8'))}
@lru_cache(None)
def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size)
navy='#151733';ink='#0c1126';ivory='#FFF1D5';mist='#ADB9D5';amber='#FFB64D';cyan='#6AE6F2';rose='#FF6DAD'
def label(d,x,y,s,h=21,c=ivory,strong=False,align='lm'):
    d.text((x,y),s,font=font(h,strong),fill=c,anchor=align)
def header(w,h,title,tag,accent,n):
    im=Image.new('RGB',(w,h),ink);d=ImageDraw.Draw(im)
    d.line((32,25,w-32,25),'#364363',2)
    d.polygon([(32,24),(165,24),(155,31),(32,31)],accent)
    label(d,33,65,'逆晓列车',31,ivory,True)
    label(d,183,66,title,26,accent,True)
    label(d,w-33,68,'VFX   /   '+n+'     '+tag,15,mist,False,'rm')
    return im,d
def still(path,width,height):
    img=Image.open(path).convert("RGB")
    return img.resize((width,height),Image.Resampling.LANCZOS)
def sheet(keys,title,tag,no,accent,cols=3,tile=450):
    h=int(tile/1.5);ch=h+58;w=64+tile*cols+10*(cols-1)
    im,d=header(w,104+(len(keys)+cols-1)//cols*ch+29,title,tag,accent,no)
    for i,k in enumerate(keys):
        z=k.split('/');name=z[0];f=lib[name]
        state=z[-1] if len(z)>1 else f['clips'][0]['name']
        ref=next(c for c in f['clips'] if c['name']==state)
        p=root/(name+'_'+state+'.png')
        x=32+(i%cols)*(tile+10);y=104+i//cols*ch
        im.paste(still(p,tile,h),(x,y))
        state_title={'Tell':'预告','Lock':'锁向','Active':'生效','Loop':'循环'}.get(state,'')
        lab=f['label'].split(' · ')[0] if state_title else f['label']
        col=accent if name not in ('SunTrail','SunHit','Dawn','Daybreak','Sunset','Parryable','Dash','Fan','Raven') else amber
        label(d,x+12,y+23,'%02d'%(i+1),14,col,True)
        label(d,x+4,y+h+24,lab,19,ivory,True)
        label(d,x+tile-9,y+h+25,state_title if state_title else ('%.3f'%ref['duration']).rstrip('0').rstrip('.')+' s',16,col,True,'rm')
    im.save(out/(no+'.jpg'),quality=96,subsampling=0)
def motion(names,title,no,accent):
    frames=[]
    for i in range(36):
        im,d=header(1164,1012,title,'分段慢放  ·  Unity 实录',accent,no)
        for j,key in enumerate(names.split()):
            x=32+(j%3)*370;y=103+j//3*301
            im.paste(still(root/f'Seq_{key}_{i:02d}.png',360,240),(x,y))
            name=lib[key]['label']
            if key=='Parry':name='弹反 · 截弧（减闪）'
            label(d,x+4,y+265,name,17,ivory,True)
            if no=='05':
                label(d,x+353,y+265,'预告' if i<12 else '锁向' if i<20 else '生效',15,accent,True,'rm')
            else:
                label(d,x+353,y+265,('%g'%lib[key]['clips'][0]['duration'])+' s',15,accent,True,'rm')
        d.line((32,997,1132,997),'#364363',3)
        d.line((32,997,32+1100*(i+1)/36,997),accent,3)
        frames.append(im)
    frames[0].save(out/(no+'.gif'),append_images=frames[1:],save_all=True,duration=80,loop=0,disposal=1,optimize=True)
if __name__=='__main__':
    if 'motion' in sys.argv:
        motion('ArcTrail SunTrail Parry Pursuit PerfectDodge Switch WindStep Swallow Dawn','双轮与追光','04',cyan)
        motion('Parryable Danger WindLanes Ring Raven RailSeal Landing Pendulum SideWind','预告、锁向与生效','05',rose)
    else:
        sheet('ArcTrail SunTrail Parry ArcHit SunHit PerfectDodge Pursuit Switch Finish Swallow WindStep Daybreak Sunset Dawn Break Hurt Block Dissolve'.split(),'双轮与追光','战斗  /  18 件','01',cyan)
        sheet([k+'/'+state for k in ['Parryable','Danger','Dash','Raven','Fan','Landing','Ring','WindLanes','RailSeal'] for state in ('Tell','Lock','Active')],'敌招预警','从左至右   预告   /   锁向   /   生效','02',rose,tile=389)
        sheet('SideWind/Tell SideWind/Lock SideWind/Active Pendulum/Tell Pendulum/Lock Pendulum/Active Checkpoint Saved Power Ticket Pickup'.split(),'车站与机关','关卡  /  7 件','03',amber)
