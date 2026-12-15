"""动作册和接触对照，由游戏成品按实际枢轴排演。"""
from stage import *
from figures import render,X,Y
def cover():
    rows=[[('LuoYan','Wait',2,'守驿人  ·  等信'),('Courier','Deliver',3,'山路送信'),('Guard','Wind',6,'守关追兵'),('QuYao','Teach',4,'班主  ·  授艺'),('Singer','Sing',3,'水上戏班')],
          [('Hero','Spear',4,'长枪  ·  冲阵'),('Hero','Dagger',7,'匕首  ·  回身'),('Hero','WindStep',3,'借风步'),('Hero','WaterStep',3,'掠水步')],
          [('Kin','Reunion',5,'亲人相认'),('Shen','TurnLamp',4,'翻灯  ·  空手'),('Feng','Wind',6,'首案  ·  覆舟掌'),('Feng','FinalWind',8,'终章  ·  分掌蓄势')]]
    pic=Image.new('RGB',(1520,1240),'#13212c');g=ImageDraw.Draw(pic)
    for j in range(1240):
        k=round(6*sin(j/120));g.line((0,j,1520,j),(21+k,36+k,45+k))
    g.rectangle((59,40,121,108),fill='#a33429');g.rectangle((63,44,117,104),outline=gold)
    for i,c in enumerate('江湖留痕'):label(pic,(78+24*(i%2),62+25*(i//2)),c,24,paper)
    label(pic,(150,71),'雁回岭  ·  听潮埠',52,paper,'lm')
    label(pic,(1454,76),'续 卷    /    人 物 与 身 法',23,gold,'rm','song')
    for r,row in enumerate(rows):
        baseline=(418,776,1126)[r]
        for j,(c,a,i,subtitle) in enumerate(row):
            x=56+round((j+.5)*1408/len(row))
            if r==1 and j==0:x-=52
            if r==1 and j==1:x+=30
            m=4.6 if r==0 else 4
            put(pic,x,baseline,c,a,'E' if r==1 else 'SE',i,m, r==0 and j in (1,4) or (r==2 and j>1))
            if not r:label(pic,(x,baseline+51),names[c],30,paper)
            label(pic,(x+(46 if r==1 and not j else 0),baseline+(92 if not r else 58)),subtitle,21 if not r else 26,gold if not r else ice if r==1 else paper,'mm','sans' if not r else 'kai')
        g.line((64,(138,556,886)[r],1456,(138,556,886)[r]),fill='#6c604e')
    pic.save(directory/'远行人物谱.png')
    trial=Image.new('RGB',(1280,542),'#233440')
    for j,d in enumerate(('S','N')):
        for v in range(2):
            x=160+v*320+j*635
            fr=render('Hero','Spear',d,4,test=not v)
            tile=fr[0].resize((fr[0].width*3,fr[0].height*3),0)
            trial.paste(tile,(x-X*3,256-Y*3),tile)
            label(trial,(x,345),('朝前' if j==0 else '朝后')+('  ·  近轴' if not v else '  ·  斜展'),24,gold)
    for j,(a,i,tag) in enumerate([('Sword1',2,'剑'),('Saber1',3,'刀'),('Spear',4,'长枪'),('Dagger',7,'匕首')]):
        x=[128,408,700,1130][j]
        put(trial,x,478,'Hero',a,'E',i,2)
        label(trial,(x,511),tag,22,paper)
    trial.save(directory/'四式与转角.png')
def cast(k,s):
    b=Image.new('RGB',(1280,720),'#13212a')
    g=ImageDraw.Draw(b)
    names2=['雁回岭    /    守驿人和来信','听潮埠    /    水上戏班','拜师    /    分途学艺','武学    /    四式对照','山水    /    两种身法','万家灯会    /    故人重逢','交手    /    冲阵与回身']
    label(b,(58,61),names2[k],36,paper,'lm');label(b,(1223,61),'江 湖 留 痕    ·    动 作 走 片',20,gold,'rm','song')
    g.line((58,110,1220,110),fill='#77644e');g.line((58,625,1220,625),fill='#77644e')
    def actors(x,y,c,a,dt,flip=False,scale=4,d='SE',lift=0,stop=None):
        i=num(c,a,max(dt,0)) if stop==None else stop
        put(b,x,y,c,a,d,i,scale,flip,lift)
    def note(x,y,text):label(b,(x,y),text,20,gold,'mm','sans')
    clip=lambda z:max(0,min(1,z))
    if k==0:
        # 侧面对向，信封朱印只由此时持信的一方显示。
        approach=clip(s/.8);left=-40+416*approach
        pair=[(left,'Courier','Run','Deliver',False),(520,'LuoYan','Wait','Receive',True)]
        for x,c,pre,act,flip in (reversed(pair) if s<1.4 else pair):
            actors(x,433,c,pre if s<.8 else act,s if s<.8 else s-.8,flip,d='E')
        actors(905,433,'Guard','Wind' if s<1.25 else 'Attack' if s<1.52 else 'Run',s-.45 if s<1.25 else s-1.25 if s<1.52 else s-1.52,True)
        note(436,519,'递信与收信');note(905,519,'追兵蓄势与出手')
    elif k==1:
        actors(245,433,'QuYao','Idle',s)
        actors(519,433,'Singer','Sing',s)
        actors(846,433,'Black','WindStep' if s<1.2 else 'Pushed' if s<1.58 else 'Idle',s-.4 if s<1.2 else s-1.2,True)
        actors(1046,433,'Guard','Wind' if s<1.2 else 'Pushed' if s<1.58 else 'Idle',s-.4 if s<1.2 else s-1.2,True)
        note(392,519,'曲遥与歌者');note(951,519,'黑衣客与追兵被推开')
    elif k==2:
        for x,t in [(327,'LuoYan'),(935,'QuYao')]:
            actors(x-82,443,'Hero','Learn',s%1.75)
            actors(x+82,443,t,'Teach',s%1.75,True)
            note(x,527,'陆青崖与'+names[t])
    elif k==3:
        for x,y,c,a,t in [(270,324,'剑  ·  连追','Sword1',0),(874,324,'刀  ·  横扫','Saber1',0),(270,548,'枪  ·  冲阵','Spear',0),(902,548,'匕首  ·  穿行回击','Dagger',0)]:
            dt=(s%1.18)*(.5 if s>=2.36 else 1)
            actors(x,y,'Hero',a,dt,False,3,'E')
            note(x,y+39,c)
            if a=='Dagger':actors(x+140,y,'XiaoMan','Idle',s,True,2.35)
    elif k==4:
        for y,a,lab in [(320,'WindStep','借风步'),(550,'WaterStep','掠水步')]:
            dt=(s%1.52)
            t=clip((dt-.4)/.44); x=315+t*640
            lift=sin(t*pi)*(64 if y==320 else 16)
            g.line((261,y+2,1034,y+2),fill='#496060')
            actors(x,y,'Hero',a,dt-.4,False,2.65,'E',lift)
            note(152,y-46,lab)
    elif k==6:
        # 首案擂台镜头的精灵尺寸，按根位移演示姿态与相对位置。
        mag=720/(2*6.65*28)
        dt=(s%2.4-.42)*(.5 if s>2.39 else 1)
        def ease(t):
            z=clip(t);return z*z*(3-2*z)
        for y,txt in [(303,'冲阵  ·  追兵后退'),(536,'穿行  ·  回到小满身旁')]:
            g.line((225,y+2,1173,y+2),fill='#354b52')
            label(b,(58,y-40),txt,19,gold,'lm','sans')
        move=ease((dt-.084)/.20)
        for j,(src,dst,y,when) in enumerate([(655,968,250,.171),(530,872,307,.135),(795,1080,354,.223)]):
            z=1-(1-clip((dt-when)/.29))**2
            actors(src+(dst-src)*z,y,'Guard','Idle' if dt<when or dt>when+.38 else 'Pushed',dt-when,True,mag)
        actors(325+411*move,303,'Hero','ReadySpear' if dt<0 or dt>=.42 else 'Spear',dt,False,mag,'E')
        slide=ease(dt/.201)
        for x,y in [(482,525),(614,560),(715,495)]:
            actors(x,y,'Black','Idle',s,dt<.1,mag,'SE')
        hit=dt-.48*(10 if dt>=.48*10/13 else 7)/13
        actors(801-12*ease((dt-.258)/.112)-12*ease((dt-.369)/.12),547,'Black','Hit' if 0<=hit<.27 else 'Idle',hit,dt<.15,mag,'E')
        actors(1000,496,'XiaoMan','Idle',s,True,mag)
        actors(320+557*slide,536,'Hero','ReadyDagger' if dt<0 or dt>=.48 else 'Dagger',dt,dt>=.48,mag,'E')
    else:
        for x,c,back in [(164,'Kin',False),(325,'Singer',True)]:
            actors(x,425,c,'Reunion',s%2.35,back,3.5)
        actors(596,425,'Shen','TurnLamp',s%2.2,False,3.5,'E')
        wind=s%2.1
        actors(966,425,'Feng','FinalWind' if wind<1.07 else 'FinalAttack' if wind<1.34 else 'Idle',wind-.13 if wind<1.07 else wind-1.07,True,4)
        note(246,518,'认亲');note(612,518,'沈照翻灯  ·  未叠灯牌');note(967,518,'封七  ·  终章蓄势与出手')
    note(640,668,['朱印信封在交接时换手','身形分辨  ·  无特效','学艺动作可配合两地任一顺序','前两轮原速    /    后两轮半速','相同起落点    /    仅示意根位移','翻灯换面见 06 帧    /    角色动作独立播放','首案擂台比例    /    原速与半速    /    位移示意'][k])
    return b
def movie():
    import imageio_ffmpeg
    video=imageio_ffmpeg.write_frames(str(directory/'远行动作.mp4'),(1280,720),fps=30,codec='libx264',quality=9,macro_block_size=1,ffmpeg_log_level='error',output_params=['-preset','veryfast','-movflags','+faststart'])
    video.send(None)
    for k,length in [(0,3.2),(1,3.6),(2,3.5),(3,4.72),(6,4.8),(4,3.04),(5,4.4)]:
        for frame in range(round(length*30)):
            video.send(cast(k,frame/30).tobytes())
    video.close()
if __name__=='__main__':
    cover()
    if '--movie' in sys.argv:movie()
