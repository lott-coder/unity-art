"""Two versions side by side and contact tests. Reads the delivered atlases; no game logic."""
from screen import *
from pathlib import Path
dst=dst/'R02'
initial=tracks.copy()
new=json.loads((base/'源件/impact_atlas.json').read_text(encoding='utf8'))
for sheet in new["sheets"]:
    if not sheet["name"].startswith("Impact_"):continue
    sheet["pic"]=Image.open(assets/sheet["name"])
    for c in sheet['sprites']:cells[c['name']]=sheet,c
tracks.update({v['name']:v for v in new['clips']})
for key,clip in initial.items():tracks['First'+key]=clip
preview=base.parent/'主角/第二版/源件'
for line in (preview/'timings.tsv').read_text(encoding='utf8').splitlines():
    name,ticks,loop,*tags=line.split('\t')
    tracks['Apai_'+name]=dict(length=int(ticks),loop=int(loop),keys=[dict(tick=int(t.split('=')[0]),sprite=t.split('=')[1])for t in tags])
for line in (preview/'sprites.tsv').read_text(encoding='utf8').splitlines():
    page,name,*more=line.split('\t')
    if page not in sheets:
        pic=Image.open(project/f'Assets/Backbeat/Art/Apai/Apai_{page}.png')
        sheets[page]=dict(pic=pic,ppu=120,height=pic.height)
    cells[name]=sheets[page],dict(zip(['x','y','w','h','px','py'],map(int,more)))
def panel(i,title,detail,bands=()):
    pic=Image.new('RGB',(1280,720),'#171325')
    d=ImageDraw.Draw(pic)
    d.polygon([(0,0),(919,0),(880,77),(0,101)],'#2c1d38')
    d.polygon([(28,25),(60,25),(42,76),(10,76)],hot)
    d.text((86,49),title,snow,typ[32],anchor='lm')
    d.text((1232,49),'BACKBEAT    /    HIT LAB      0'+str(i),hot,typ[21],anchor='rm')
    d.text((42,670),detail,dim,typ[21],anchor='lm')
    d.text((1230,670),'60 Hz   ·   无粒子对照',hot,typ[18],anchor='rm')
    for j,caption in enumerate(bands):
        x=1280*(j+.5)/len(bands)
        d.text((x,159),caption,snow,typ[22],anchor='mm')
        d.line((x-128,532,x+128,532),'#695070',2)
    return pic
def first(t):
    frame=panel(1,'同一组三连，比较接招姿势','J  轻拳      /      J  回肘      /      U  落槌                       第一版以通用受击作对照')
    d=ImageDraw.Draw(frame)
    t=t%102
    act,age=('Idle',t) if t<14 else ('HurtJab',max(0,t-17)) if t<29 else ('HurtElbow',max(0,t-33)) if t<53 else ('HurtHeavy',max(0,t-65))
    for j,k in enumerate(roles):
        x=283+j*265
        d.text((x,126),names[k],dim,typ[18],anchor='mm')
        for y,role,m,n in [(328,'First'+k,'Hurt' if act!='Idle' else act,'原通用'),(581,k,act,'分招')]:
            if not j:d.text((43,y-75),n,hot if y>500 else dim,typ[21],anchor='lm')
            d.line((x-100,y,x+100,y),'#493651',2)
            put(frame,role,m,age,x,y,72,j>1)
    return frame
def pair(t):
    frame=panel(2,'短打、脚击与落槌','同一角色与机位      /      上身挫动、前脚被扫走、折腰后仰',('J    短拳','K    扫腿','U    落槌'))
    tm=t%96
    for j,(move,s,hit,stop) in enumerate([('Jab',5,'HurtJab',3),('Sweep',9,'HurtKick',4),('Hammer',14,'HurtHeavy',10)]):
        cx=213+j*427
        at=tm-26
        tick=s+min(0,at)+max(0,at-stop)
        rate=90
        age=max(0,at-stop-(2 if j==2 else 0))
        baseX=cx+37
        drift=0 if age<3 else (88 if j==2 else 10)*(1-.85**(age-2))
        put(frame,SK,hit if at>=0 else 'Idle',age,baseX+drift,531,rate,True)
        cast=move if 0<=tick<tracks['Apai_'+move]['length'] else 'Idle'
        put(frame,'Apai',cast,max(0,tick),baseX-[121,132,132][j]-min(17,max(0,-at)*2),531,rate)
    return frame
def defenses(t):
    frame=panel(3,'同一身装备，三种受力结果','格挡保持双箱交叠      /      硬扛继续举箱      /      破防才摊开双臂',('挡住','扛住继续蓄力','真破防'))
    frameNo=t%96
    for j in range(3):
        t=frameNo-34
        if not j:
            act,age=('Block',max(0,t-5)) if 0<=t<=7 else ('Guard',26+max(0,t))
        elif j==1:
            s=max(0,34+min(0,t)+max(0,t-5))
            act,age=('HammerWindupArmor' if t>=0 and t<=7 else 'HammerWindup',s)if s<49 else ('HammerActive',s-49) if s<58 else ('Recovery',s-58)
        else:act,age=('Guard',max(0,t+40)) if t<0 else ('Break',max(0,t-9))
        put(frame,BA,act,age,195+426*j,531,110)
    return frame
def boss(t):
    frame=panel(4,'双拍里挨拳，哪一拍仍有威胁','右侧耳机离头才算真破势      /      左侧继续蓄势，另一名敌人的起手仍清晰',('横击蓄力','假停数拍','破势失衡'))
    z=t%86
    for j in range(3):
        t=z-25
        if j==0:
            tick=31+min(0,t)+max(0,t-4)
            a,v=('TrackWindupArmor' if 0<=t<=6 else 'TrackWindup',tick)if tick<57 else ('TrackActive',tick-57)if tick<66 else ('TrackRecovery',tick-66)
        if j==1:
            tick=7+min(0,t)+max(0,t-4)
            a,v=('TrackActive',0) if tick<0 else ('FeintArmor' if 0<=t<=6 else 'Feint',tick) if tick<16 else ('SecondQuakeWindup',tick-16) if tick<42 else ('SecondQuakeActive',tick-42) if tick<51 else ('QuakeRecovery',tick-51)
        if j==2:
            a,v=('TrackWindup',31+t) if t<0 else ('Break',max(0,t-9)) if t<36 else ('Broken',t-36)
        put(frame,DJ,a,v,205+425*j,531,99)
    return frame
def air(t):
    frame=panel(5,'从挑起到砸落，分清受力方向','浮空时交替接踢      /      砸落后贴地      /      弹起时捞回',('空中追踢','向下落槌','弹地 · 抄底'))
    for j,k in enumerate((SK,TR,BA)):
        u=t%98
        if u<18:act,age,up='Launch',u,162*(1-(1-u/18)**2)
        elif u<31:act,age,up='AirHit',max(0,u-21),162
        elif u<47:act,age,up='AirHit2',max(0,u-35),162-(u-40)**2*.22
        elif not j:act,age,up=('Fall',u-47,max(0,152-.32*(u-47)**2)) if u<69 else ('Down',u-69,0)
        elif u<65:act,age,up='Smash',max(0,u-57),max(0,151-19*max(0,u-57))
        elif j==1:act,age,up='Down',u-65,0
        elif u<77:act,age,up='Rebound',u-65,6.5*(u-65)
        else:act,age,up='Scoop',max(0,u-83),74+6*(u-77)-.12*(u-77)**2
        put(frame,k,act,age,218+j*424,531-up,92,True)
    return frame
if __name__=='__main__':
    proc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(dst/'命中反应对照.mp4')],stdin=subprocess.PIPE)
    for method,count,focus in [(first,102,(14,33,55,75)),(pair,96,(26,46)),(defenses,96,(35,48)),(boss,86,(26,42)),(air,98,(32,61,93))]:
        for t in range(count*2):
            pic=method(t)
            if t in focus:pic.save(dst/(method.__name__+str(t)+'.png'))
            proc.stdin.write(pic.tobytes())
    proc.stdin.close();assert proc.wait()==0
