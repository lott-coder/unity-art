"""离线走片。所有动作取自已打包的 Sprite 图集。环境初验只在评审时作为布景。"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import math,sys,json,hashlib
from pathlib import Path
from functools import lru_cache
from poses import *
root=Path(__file__).resolve().parents[1]
scenery=root.parent/'首案环境/预览/初验'
directory=root/'预览'
u=Path(sys.argv[1]) if len(sys.argv)>1 else Path('D:/やりたい放題/HD2DTest')
spec=json.loads((u/'ArtHandoff/QiduActors.json').read_text(encoding='utf-8'))
atlas={v['id']:Image.open(u/('Assets/Resources/QiduActors/'+v['id']+'.png')).convert('RGBA') for v in spec['actors']}
idx={f['name']:f for v in spec['actors'] for f in v['frames']}
gold='#e9bb7c';paper='#faedce';ice='#85ead6';quiet='#bbcdc7'
@lru_cache(maxsize=120)
def font(n,f='kai'):return ImageFont.truetype('C:/Windows/Fonts/'+{'kai':'simkai.ttf','sans':'msyh.ttc','song':'simsun.ttc'}[f],n)
def label(board,xy,s,n=22,col=paper,align='mm',f='kai',stroke=0):
    ImageDraw.Draw(board).text(xy,s,font=font(n,f),fill=col,anchor=align,stroke_width=stroke,stroke_fill='#151522')
def num(c,a,t):
    n,d,loop,marks=listcuts(c)[a]
    return min(n-1,max(0,int(t*n/d)%(n if loop else 1000000)))
@lru_cache(maxsize=2400)
def get(c,a,d,i,m,flip=False):
    rec=idx[f'{c}_{a}_{d}_{i:02}']
    x,y,w,h=rec['rect'];px,py=rec['pivot']
    obj=atlas[c].crop((x,y,x+w,y+h))
    if flip:obj=obj.transpose(Image.Transpose.FLIP_LEFT_RIGHT);px=w-px
    return obj.resize((round(w*m),round(h*m)),0),round(px*m),round((h-py)*m)
def put(board,x,y,c,a='Idle',d='SE',i=0,m=3,flip=False,lift=0,shadow=True):
    obj,px,py=get(c,a,d,i,m,flip)
    if shadow:
        g=ImageDraw.Draw(board,'RGBA')
        w=round((15 if c=='Feng' else 9 if c=='XiaoMan' else 12)*m)
        for f in (1,.8,.6):
            g.ellipse((x-w*f,y-4*m*f,x+w*f,y+4*m*f),fill=(12,12,24,70))
    board.paste(obj,(round(x-px),round(y-py-lift)),obj)
@lru_cache(maxsize=8)
def bg(name):return Image.open(scenery/(name+'.png')).convert('RGB')
def board():
    # 一页角色谱
    w,h=1620,1030
    pic=Image.new('RGB',(w,h),'#111d26');g=ImageDraw.Draw(pic)
    for j in range(h):
        k=round(9*math.sin(j/140))
        g.line((0,j,w,j),(21+k,36+k,45+k))
    g.rectangle((58,44,120,113),fill='#a33429')
    g.rectangle((62,48,116,109),outline='#e9bb7c',width=1)
    for i,c in enumerate('江湖留痕'):label(pic,(77+24*(i%2),67+25*(i//2)),c,24,paper)
    label(pic,(146,80),'栖灯渡',62,paper,'lm')
    label(pic,(378,88),'灯 照 归 人   /   人 物 谱',24,gold,'lm','song')
    label(pic,(1558,85),'卷一    ·    九人',24,quiet,'rm')
    g.line((60,146,1560,146),fill='#6a6053')
    rows=[[('Hero','陆青崖','青衣游侠','ReadySword',2,'SE',0),('XiaoMan','小满','聚敌','Gather',3,'SE',0),('Shen','沈照','挂灯船娘','Lamp',4,'SE',0),('Lu','阿芦','船工','Idle',0,'SE',0),('Kin','寻亲人','灯市守候','Seek',2,'SE',1),('Vendor','摊主','夜市','Talk',2,'SE',1)],
          [('Yan','燕九','回风拳','Wind',5,'SE',0),('Black','黑衣客','伏流手','Wind',6,'SE',0),('Black','黑衣客','踏浪步','WindStep',6,'SE',1),('Feng','封七','覆舟掌','Wind',6,'SE',1)]]
    for n,slots in enumerate(rows):
        baseline=432 if n==0 else 874
        for j,(c,name,note,a,i,d,flip) in enumerate(slots):
            x=60+round((j+.5)*1500/len(slots))
            put(pic,x,baseline,c,a,d,i,4 if n==0 else 5,flip)
            label(pic,(x,baseline+57),name,36,ice if c=='Hero' else paper)
            label(pic,(x,baseline+100),note,19,gold,'mm','sans')
    g.line((60,596,1560,596),fill='#6a6053');label(pic,(62,624),'交 锋',22,gold,'lm','song')
    pic.save(directory/'人物谱.png')
def exposure():
    out=Image.new('RGB',(1280,780),'#101b23')
    for j,color in enumerate(('#d3c097','#353746','#222638')):
        g=ImageDraw.Draw(out);y=j*260
        g.rectangle((0,y,1280,y+260),fill=color)
        label(out,(48,y+43),('日光底色','夜色底色','深色甲板')[j],24,paper if j else '#202334','lm')
        for i,(c,a,n,d) in enumerate([('XiaoMan','Gather',4,'SE'),('Hero','Sword1',2,'E'),('Hero','Saber1',3,'E'),('Black','Wind',6,'SE'),('Black','Break',4,'SE'),('Feng','Wind',6,'SE')]):
            put(out,(87,280,537,840,1001,1172)[i],y+193,c,a,d,n,2.58,i>2)
            label(out,((87,280,537,840,1001,1172)[i],y+231),('聚敌','追月','横澜','蓄招','破势','覆舟掌')[i],21,paper if j else '#202334')
    out.save(directory/'换底.png')
def scene(name,t):
    board=bg(name).copy()
    add=[]
    def one(c,x,y,a='Idle',d='SE',back=False,at=None,lift=0,ix=None):
        scale=720/(2*{'Arena':6.15,'Start':7.75,'Deck':7.45}[name]*28)
        if at==None:at=t
        if ix==None:ix=num(c,a,at)
        add.append((y,x,c,a,d,ix,scale,back,lift))
    def seq(c,acts,dt):
        for item in acts:
            if dt<item[0]:return item[1],num(c,item[1],dt)
            dt-=item[0]
        return 'Idle',num(c,'Idle',dt)
    if name=='Start':
        one('Vendor',338,372,'Talk');one('Kin',538,228,'Seek','SE',True,at=t%2.45)
        one('Shen',733,449,'Lamp','SE',True,at=t%3.1);one('Lu',819,532,'Idle','SE',True)
        # 两段步态按走过的像素数取相位。动线只为表演复核。
        for j in range(2):
            c='XiaoMan' if j else 'Hero'
            s=max(0,t-.26*j);y=316-17*j;start=419-70*j
            m=720/15.5/28;lift=0
            if s<1.28:a='Walk';h=s;x=start+s*24*m/.64
            elif s<2.35:a='Run';h=s-1.28;x=start+48*m+h*56*m/.354
            elif s<2.79:a='Jump';h=s-2.35;x=start+48*m+1.07*56*m/.354+h*620;lift=(64-j*15)*sin(pi*h/.44)
            elif s<3.01:a='Turn';h=s-2.79;x=start+48*m+1.07*56*m/.354+.44*620-h*110;lift=(32-j*10)*sin(pi*h/.22)
            elif s<4.16:a='Run';h=s-3.01;x=start+48*m+1.07*56*m/.354+.44*620-.22*110-h*56*m/.354
            else:a='Idle';h=s-4.16;x=start+48*m+1.07*56*m/.354+.44*620-.22*110-1.15*56*m/.354
            one(c,x,y,a,'E' if a!='Idle' else 'SE',s>=2.79,h,lift)
    elif name=='Arena':
        one('XiaoMan',481,325,'Idle')
        z=t%3.12
        x=535+min(.18,max(0,z-.36))*337
        if z>2.83:x-=min(1,(z-2.83)*4)*61
        a,i=seq('Hero',[(.36,'ReadySword'),(.18,'Dash'),(.21,'Sword1'),(.21,'Sword2'),(.21,'Sword3'),(.33,'ToSaber'),(.33,'Saber1'),(.21,'ToSword'),(.79,'ReadySword'),(.27,'Hit')],z)
        one('Hero',x,414,a,'E',False,ix=i)
        a,i=seq('Yan',[(.45,'Idle'),(.65,'Wind'),(1.08,'Break'),(.65,'Wind'),(.27,'Attack')],z)
        one('Yan',704-max(0,min(1,(z-2.76)/.07))*57,412,a,'SE' if a!='Attack' else 'E',True,ix=i)
        one('Vendor',205,325,'Idle');one('Kin',278,411,'Idle','SE',False)
    else:
        z=t%3.7
        act,fr=seq('Hero',[(.40,'ReadySaber'),(.33,'Saber1'),(.33,'Saber2'),(.33,'Saber3'),(.21,'ToSword'),(.21,'Sword3'),(.47,'ReadySword'),(.58,'Ultimate'),(.84,'ReadySword')],z)
        if 2.28<=z<2.52:fr=5
        if 2.52<=z<2.86:act='Ultimate';fr=6+min(7,int((z-2.52)*8/.34))
        one('Hero',599,402,act,'E',ix=fr)
        one('XiaoMan',446,338,'Gather' if z<.62 else 'Idle','SE',False,at=z)
        foe=[(682,411,.16,False),(779,339,.87,True),(687,502,.38,False),(464,457,.52,True)]
        for j,(x,y,offset,step) in enumerate(foe):
            wind='WindStep' if step else 'Wind';swing='AttackStep' if step else 'Attack'
            aa,ii=seq('Black',[(offset,'Idle'),(.8,wind),(.27,swing),(1.88-offset,'Idle')],z)
            if j==0 and .83<=z<1.91:aa,ii='Break',num('Black','Break',z-.83)
            if z>2.48:aa,ii='Break',num('Black','Break',z-2.48)
            n=min(1,max(0,(z-.15)/.42))*(1-min(1,max(0,(z-3.4)/.30)))
            one('Black',x+(1-n)*(74 if j!=3 else -51),y,aa,'SE' if j!=2 else 'NE',j!=3,ix=ii)
        aa,ii=seq('Feng',[(.94,'Wind'),(.27,'Attack'),(.37,'Idle'),(.94,'Wind'),(1.08,'Break')],z)
        one('Feng',896,451,aa,'SE',True,ix=ii)
    for y,x,c,a,d,i,m,flip,lift in sorted(add):put(board,x,y,c,a,d,i,m,flip,lift)
    return board
def revision():
    # 独立改变长巾色阶
    from figures import render,X,Y
    canvas=Image.new('RGB',(1280,480))
    for j,name in enumerate(('Deck','Start')):
        s=bg(name).crop((330,222,970,462))
        for version in range(2):
            f=s.copy()
            for x,a,n in [(130,'Run',3),(307,'Saber1',3),(469,'Ultimate',5)]:
                obj,_,_=render('Hero',a,'E',n,test=version==0)
                obj=obj.resize((obj.width*2,obj.height*2),0)
                f.paste(obj,(x-X*2,192-Y*2),obj)
            label(f,(22,28),'同袍色' if not version else '浅青巾缘',22,paper,'lm',stroke=1)
            canvas.paste(f,(version*640,j*240))
    canvas.save(directory/'长巾对照.png')
def movie():
    import imageio_ffmpeg
    p=imageio_ffmpeg.write_frames(str(directory/'栖灯渡走片.mp4'),(1280,720),fps=30,codec='libx264',quality=9,macro_block_size=1,ffmpeg_log_level='error',output_params=['-preset','veryfast','-movflags','+faststart'])
    p.send(None)
    for name,length,title in [('Start',5.25,'灯市    /    步行   ·   奔跑   ·   跃起换向'),('Arena',6.24,'擂台    /    连追   ·   切换   ·   横扫'),('Deck',7.4,'客船    /    聚敌   ·   破势   ·   回风')]:
        for frame in range(round(30*length)):
            obj=scene(name,frame/30)
            g=ImageDraw.Draw(obj,'RGBA')
            g.rectangle((0,652,1279,719),fill=(12,19,28,226))
            label(obj,(40,685),title,24,paper,'lm')
            label(obj,(1230,685),'栖灯渡    ·    离线人物走片',17,gold,'rm','sans')
            p.send(obj.tobytes())
    p.close()
if __name__=='__main__':
    board();exposure();revision()
    for s,at in [('Deck',2.37),('Start',2.54),('Arena',.62)]:
        print(s,hashlib.sha256((scenery/(s+'.png')).read_bytes()).hexdigest())
        scene(s,at).save(directory/(s+'.png'))
    if '--movie' in sys.argv:movie()
