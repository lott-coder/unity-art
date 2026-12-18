"""Paired clips from identical inputs, plus a separate capture with later runtime changes."""
from weight_test import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import subprocess,imageio_ffmpeg as ff,io
current='Duet'if (t/'Duet/drive.tsv').exists()else 'Live'
pair={k:read(k)for k in ('Before','After',current)}
black='#11111f';paper='#ffefdc';red='#ff6259';gold='#ffcb63';mint='#bfff50';blue='#62edeb';muted='#c4bedb'
@lru_cache(24)
def face(n):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
def label(d,x,y,value,n=24,c=paper,a='lm'):d.text((x,y),value,font=face(n),fill=c,anchor=a)
def flag(d,x,y):
    for offset in (0,14,28):d.polygon([(x+offset,y+21),(x+offset+10,y+21),(x+offset+20,y),(x+offset+10,y)],red)
def still(which,name,index):
    row=pair[which][name][index]
    with Image.open(t/which/row['shot'])as pic:return pic.convert('RGB')
def cut(which,name,index,width=418,height=302,center=640):
    x=min(1280-width,max(0,center-width//2))
    return still(which,name,index).crop((x,508-height,x+width,508))
def paired(test,i,title,description,duet=False):
    im=Image.new('RGB',(1280,720),black);d=ImageDraw.Draw(im);flag(d,34,27)
    label(d,100,37,'BACKBEAT    /    CONTACT',20,gold);label(d,1240,37,'同帧对照     × 0.25     /     60 Hz',21,muted,'rm')
    label(d,31,101,title,42,paper);label(d,1244,103,f'{i:03} F',31,gold,'rm')
    cx=640
    if test=='Elite':cx=1048
    if test in ('Rush','Slide','Dive'):cx=595
    if test in ('Charge','BatFull','BladeFull'):cx=725
    for j,kind in enumerate(('Before',current if duet else 'After')):
        cur=pair[kind][test][i]
        x=32+j*616
        shot=cut(kind,test,i,422,296,cx)
        im.paste(shot.resize((600,421),Image.Resampling.LANCZOS),(x,143))
        d.rectangle((x,564,x+599,570),fill=muted if j==0 else mint)
        label(d,x,600,'RC4  原动作' if j==0 else '双方新动作' if duet else '敌方新动作',23,muted if j==0 else mint)
        if j==1:label(d,x+599,600,cur['key'],21,muted,'rm')
    label(d,32,667,description,26,paper)
    return im
def full(test,i,title,detail):
    im=still(current,test,i);d=ImageDraw.Draw(im)
    d.rectangle((0,0,1280,63),fill=black);flag(d,24,20)
    label(d,92,30,title,25,paper);label(d,1252,30,'原速   /   60 Hz',20,mint,'rm')
    d.rectangle((0,662,1280,720),fill=black)
    label(d,28,691,detail,22,gold);label(d,1252,691,pair[current][test][i]['key']+'    '+str(i).zfill(3),19,muted,'rm')
    return im
def encode(name,spec,speed,render):
    cmd=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(o/(name+'.mp4'))]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    lines=['frame\tgroup\tinputTick']
    try:
        for key,start,end,title,note in spec:
            for i in range(start,end+1):
                frame=render(key,i,title,note).tobytes()
                for j in range(speed):proc.stdin.write(frame);lines.append(str(len(lines)-1)+'\t'+key+'\t'+str(i))
    finally:proc.stdin.close()
    assert proc.wait()==0
    (o/(name+'.tsv')).write_text('\n'.join(lines),encoding='utf8')
    print(name,len(lines)-1,flush=True)
def board(name,title,items):
    w,h=1304,146+246*len(items)
    im=Image.new('RGB',(w,h),black);d=ImageDraw.Draw(im)
    flag(d,25,25);label(d,89,35,'BACKBEAT    /    CONTACT',18,gold)
    label(d,1276,35,'战斗相机裁切     /     60 Hz',18,muted,'rm')
    label(d,25,87,title,36,paper)
    for j,(test,frames,tag,sub) in enumerate(items):
        y=129+246*j
        for i,tick in enumerate(frames):
            q=cut(current,test,tick,410,204,705 if test in ('Charge','BatFull','BladeFull') else 620 if test in ('Rush','Armor','Smash')else 647)
            im.paste(q,(25+422*i,y))
        label(d,25,y+220,tag,19,mint);label(d,237,y+220,sub,18,paper);label(d,1279,y+220,' / '.join(str(a).zfill(3) for a in frames),16,muted,'rm')
    im.save(o/(name+'.png'))
def abboard(duet=False):
    im=Image.new('RGB',(1320,1048),black);d=ImageDraw.Draw(im)
    flag(d,32,25);label(d,99,36,'BACKBEAT     /     CONTACT',19,gold);label(d,1288,36,'双方动作对照    /    60 Hz' if duet else '同条件对照    /    60 Hz',20,muted,'rm')
    label(d,30,91,'打实这一拍',37,paper);label(d,495,96,'RC4    原动作',22,muted,'mm');label(d,1020,96,'双方新动作' if duet else '敌方新动作',22,mint,'mm')
    for j,(test,tick,tag,prompt) in enumerate([('Hammer',15,'落槌','收腹折腰'),('Bat',11,'横贯','扭肩沉髋'),('Blade',6,'刀斩','斜切肩线'),('HeavyKO',15,'最后一击','压身再倒地')]):
        y=141+j*221
        label(d,33,y+76,tag,29,paper);label(d,34,y+118,prompt,21,gold)
        for i,k in enumerate(['Before',current if duet else 'After']):
            q=cut(k,test,tick,425,170,640)
            im.paste(q.resize((518,207),Image.Resampling.LANCZOS),(240+i*532,y))
    im.save(o/('双方打实对照.png' if duet else '打实这一拍.png'))
if __name__=='__main__':
    abboard()
    abboard(True)
    board('三人满蓄','贴身满蓄    /    接住 · 解冻 · 甩出',[
        ('Charge',[41,52,54],'阿拍   /   重拳','首姿追加保持 9 帧，解冻后髋部向后带动双腿。'),
        ('BatFull',[41,53,55],'弥音   /   全垒打','首姿追加保持 10 帧，球棒越过肩线后，身体横飞。'),
        ('BladeFull',[42,53,55],'凌   /   蓄锋','首姿追加保持 9 帧，帽檐与手掌露在刀线上方。')])
    board('挡扛破','低音墙    /    卸力和卸防',[
        ('Block',[5,6,11],'挡住','合拢双臂，屈膝顶住，再回架防。'),
        ('Armor',[34,49,56],'硬扛','出手前吃拳，举臂仍在。第 49 帧照常砸下。'),
        ('Break',[26,45,70],'真破防','第二次挡住后防线打开。真破追加保持 8 帧。'),
        ('HeavyKO',[15,25,39],'板仔   /   落败','用最后一拳压弯对手，再进入倒地。')])
    board('首领反应','鲸弦    /    扛住 · 破势 · 终结',[
        ('Open',[6,48,62],'硬扛','弦还绷着。预告后继续释放涡心。'),
        ('Poise',[6,40,68],'破势','第 6 帧撤销未发威胁，放松持琴手，维持失衡。'),
        ('Killer',[15,25,65],'重击落败','护势仍在时受到致命重击，保持 7 帧再倒下。')])
    if '--duet' in sys.argv:
        encode('双方命中慢放',[
            ('JJK',0,43,'轻拳接肘，脚下挑起','轻拳先落到脸上，回肘折腰。挑起时双脚同时离地。'),
            ('Hammer',8,34,'落槌','接触时屈肘，受力方折腰。解冻后拳头送出，身体向后弹开。'),
            ('Bat',4,26,'横贯','肩线横过球棒，膝盖和手腕随之压低。'),
            ('Blade',1,19,'刀斩','肩臂沿刀线弹起，随后回拧。'),
            ('Charge',35,55,'过载重拳','顶住 9 帧。注意板仔抬起的手和帽檐。'),
            ('BatFull',35,56,'全垒打','贴身保持 10 帧，再顺着挥棒方向甩开。'),
            ('BladeFull',35,56,'拔刀蓄锋','刀锋压住上身，追加保持 9 帧。'),
            ('Rush',24,57,'板仔冲撞','卡在接触的一瞬，解冻后继续冲过。'),
            ('Break',21,64,'架防与真破','先是合臂抵挡，下一击才卸开防御。'),
            ('HeavyKO',8,42,'最后一拳','击倒最后一人，保留命中瞬间。')],4,lambda *a:paired(*a,duet=True))
        sys.exit()
    if '--stills' in sys.argv:sys.exit()
    if '--pair' in sys.argv:encode('命中前后对照',[
        ('JJK',0,46,'轻拳接肘，再挑起','先看下颏，再看背部弯折。挑空时双脚离地。'),
        ('Kick',4,28,'横扫下盘','滑轮先被挑开，上身随后侧倒。'),
        ('Hammer',4,39,'落槌','接触时收腹，解冻后身体继续折下，再向后甩开。'),
        ('Bat',1,32,'横贯','偏肩承受棒击，胸口向另一侧扭开。'),
        ('Blade',0,25,'刀斩','斜切肩线，手臂扬起，前脚失去支撑。'),
        ('Charge',32,55,'过载重拳','满蓄时先压缩上身，解冻后再甩向墙面。'),
        ('Rush',20,60,'板仔冲撞','蓄势后压低撞入，拖脚回收。'),
        ('Break',20,63,'低音墙破防','挡住时双臂收紧，真破时肩臂张开。'),
        ('Armor',24,63,'低音墙硬扛','挨拳仍保留砸地起手，危险按时生效。'),
        ('Poise',0,33,'鲸弦破势','拨弦被打断，身体与琴身分开。'),
        ('HeavyKO',6,40,'重击终结','最后一击也完整显示承力，再接上原来的落败。')],4,paired)
    encode('双方交手原速' if current=='Duet' else '街区交手原速',[
        ('JJK',0,67,'板仔    /    轻拳 · 回肘 · 挑空','接触后追加保持 2、3、4 帧。后排高音头继续瞄准。'),
        ('Kick',0,53,'板仔    /    横扫','前轮挑起，支撑腿失衡。'),
        ('Hammer',0,57,'板仔    /    落槌','追加保持 7 帧。后排预告时钟从 15 走到 22。'),
        ('Whiff',0,49,'板仔    /    挥空','同一记落槌，离开攻击距离，无接触停顿。'),
        ('Bat',0,53,'弥音    /    横贯','实棒打在肩线，扭腰后退。'),
        ('Blade',0,45,'凌    /    刀斩','前肩翻起，手臂沿斜线甩开。'),
        ('Charge',0,101,'阿拍    /    过载重拳','追加保持 9 帧，抛向锁边，碰壁反弹。'),
        ('BatFull',0,101,'弥音    /    全垒打','追加保持 10 帧，再转入横飞。'),
        ('BladeFull',0,101,'凌    /    拔刀蓄锋','追加保持 9 帧，解冻后再甩出。'),
        ('Rush',0,89,'板仔    /    打实','第 39 帧冲撞命中，双方停住 3 帧再接惯性。'),
        ('RushMiss',0,89,'板仔    /    错线','起手相同。目标离开这一排，冲过后直接刹车。'),
        ('Slide',0,89,'滚轴客    /    飞铲','降低重心，以前脚领铲，滑过后收腿。'),
        ('Break',0,89,'低音墙    /    真破防','两次挡住，随后真破，追加保持 8 帧。'),
        ('Armor',0,89,'低音墙    /    未破防','第 34 帧硬扛，第 49 帧按时砸中，双方保持 3 帧。'),
        ('Elite',0,57,'精英锚王    /    撞墙','第 12 帧撞飞，第 27 帧实墙接触，向街内回弹。'),
        ('LiftAir',0,117,'板仔    /    空中追击','挑起、空接、下砸，最后核对落地反弹。'),
        ('HeavyKO',0,57,'板仔    /    落槌终结','第 15 帧击倒最后一人，保持 7 帧再进入落败后段。'),
        ('Dive',0,89,'霆翼    /    掠空','合翼贴地冲入，打实后恢复滑行。'),
        ('Open',0,89,'鲸弦    /    继续蓄势','起手中被打，涡心照常出手。'),
        ('Poise',0,89,'鲸弦    /    破势','预置低护势，轻拳打断预告，追加保持 8 帧。'),
        ('Killer',0,89,'鲸弦    /    最后一击','预置低生命，重击穿过残存护势，追加保持 7 帧。')],1,full)

