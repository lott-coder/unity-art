"""Read-only reel from the native sprite sheets. No hazards, physics or game logic."""
from screen import *
dst=dst/'晴昼'
meta=json.loads((base/'源件/sun_manifest.json').read_text(encoding='utf8'))
for sheet in meta['sheets']:
    if sheet['name'].startswith(('Sun_','City_')) or any(c['name'].startswith(('Anchor_','Twin_')) for c in sheet['sprites']):
        sheet['pic']=Image.open(assets/sheet['name'])
        for c in sheet['sprites']:cells[c['name']]=sheet,c
tracks.update({c['name']:c for c in meta['clips']})
bold=font(54);small=font(19);badge=font(28);mid=font(26);number=font(85)
deep='#171225';gold='#ffd057';sun='#ff4c48';ice='#9be7dd';sand='#f8dfa4';navy='#29203b';slate='#6f586d'
def txt(d,x,y,text,color=snow,face=mid,anchor='lm'):
    d.text((x,y),text,fill=color,font=face,anchor=anchor)
def basepage(id,title,sub,day):
    frame=Image.new('RGB',(1280,720),deep)
    d=ImageDraw.Draw(frame)
    color=ice if day else '#372447'
    d.polygon([(0,0),(678,0),(570,641),(0,641)],color)
    d.polygon([(0,514),(269,502),(598,510),(575,641),(0,641)],sand if day else '#271e37')
    d.polygon([(0,65),(0,108),(339,108),(366,65)],deep)
    for i in range(3):
        x=24+i*16;d.polygon([(x,97),(x+11,74),(x+20,74),(x+9,97)],sun)
    txt(d,98,85,'BACKBEAT   /   SUN TOUR',snow,small)
    txt(d,690,86,title,gold,bold)
    txt(d,1230,81,f'{id:02}',navy,number,'rm')
    txt(d,690,160,sub,snow,mid)
    d.line((694,202,1236,202),slate,2)
    txt(d,34,682,'晴昼海岸    /    敌人动作',snow,badge)
    txt(d,1244,684,'成品图集原速取样      60 Hz',dim,small,'rm')
    return frame
def table(k,chain):
    result=[]
    for piece in chain.split():
        name,_,n=piece.partition(':')
        for j in range(int(n) if n else tracks[k+'_'+name]['length']):result.append((name,j))
    return result
def label(a,i):
    if a=='SkipWheelActive':return ('去程' if i<24 else '返程蓄势' if i<36 else '回程',gold if 24<=i<36 else sun)
    if a.endswith('Windup'):return ('独立预告' if a.startswith('Second') else '预告',gold)
    if a.endswith('Active'):return '出手',sun
    if a.endswith('Recovery'):return '收招',ice
    return {'Feint':('追拍间隔',gold),'Walk':('逼近',salt),'Frenzy':('分环',gold),'Broken':('失衡',dim),'Break':('破势',sun),'Out':('落败',ice),'Armored':('承力',sun)}.get(a,('就位',snow))
salt=snow
def showpiece(id,k,title,sub,chain,keys,desc,day=True):
    still=basepage(id,title,sub,day);d=ImageDraw.Draw(still)
    for i,(key,a,labelA) in enumerate(keys):
        x=775+176*i
        d.line((x-77,407,x+77,407),slate,2)
        put(still,k,key,a,x,407,49,False)
        txt(d,x,446,labelA,snow,small,'mm')
    seq=table(k,chain)
    txt(d,683,576,desc,dim,typ[22])
    for frameNo,(a,i) in enumerate(seq):
        f=still.copy();d=ImageDraw.Draw(f);titleA,c=label(a,i)
        pic=put(f,k,a,i,279,519,105)
        txt(d,684,519,titleA,c,badge);txt(d,1228,519,'F '+str(i+1).zfill(2)+'   /   '+str(tracks[k+'_'+a]['length']).zfill(2),dim,small,'rm')
        d.rectangle((0,638,round(1280*(frameNo+1)/len(seq)),643),fill=sun)
        yield f,pic
def pulse(id,title,sub,roles,action,day):
    still=Image.new('RGB',(1280,720),deep);d=ImageDraw.Draw(still)
    d.polygon([(0,155),(1280,130),(1280,566),(0,590)],ice if day else navy)
    txt(d,48,64,title,gold,typ[43]);txt(d,1233,69,sub,snow,typ[22],'rm')
    txt(d,44,675,'BACKBEAT   /   SUN TOUR      '+str(id).zfill(2),sun,small)
    txt(d,1237,675,'姿势对照    /    固定原点    60 Hz',dim,small,'rm')
    for j,(k,head) in enumerate(roles):
        x=round((j+.5)*1280/len(roles))
        txt(d,x,537,head,deep if day else snow,mid,'mm')
        d.line((x-132,483,x+132,483),slate,2)
    seq=[table(k,action)for k,head in roles]
    for t in range(len(seq[0])):
        f=still.copy();d=ImageDraw.Draw(f);pics=[]
        for i,(k,head)in enumerate(roles):
            act,tick=seq[i][t]
            pics.append(put(f,k,act,tick,(i+.5)*1280/len(roles),483,97,i>=2))
        d.rectangle((0,623,round(1280*(t+1)/len(seq[0])),627),fill=sun)
        yield f,' '.join(pics)
def encode():
    path=dst/'晴昼海岸动作谱.mp4'
    movie=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(path)],stdin=subprocess.PIPE)
    rolls=[
    showpiece(1,'Skip','飞轮手   SKIP','弧刃回旋   /   去回各有一趟','Walk:30 SkipWheelWindup SkipWheelActive SkipWheelRecovery Idle:12',[('SkipWheelActive',1,'去程  24'),('SkipWheelActive',24,'蓄势  12'),('SkipWheelActive',36,'回程  24')],'抬腕就是招回，接住轮刃后再追。'),
    showpiece(2,'Flag','旗手   FLAG','落旗   /   锁住当前位置的纵列','Walk:30 FlagPressWindup FlagPressActive FlagPressRecovery Idle:20',[('FlagPressWindup',36,'立旗'),('FlagPressActive',0,'压下'),('FlagPressRecovery',24,'收旗')],'左右离开旗杆落点，趁他收旗还手。',False),
    showpiece(3,'Helio','日轮   HELIO','逐日   /   向前推出滚轮','Walk:24 HelioRollWindup HelioRollActive HelioRollRecovery Idle:15',[('HelioRollWindup',12,'发令'),('HelioRollWindup',35,'指向'),('HelioRollActive',0,'推出')],'看发令手指向哪一排，向上或向下换排。'),
    showpiece(4,'Helio','日轮   HELIO','合蚀   /   双掌从两侧压近','Idle:27 HelioEclipseWindup HelioEclipseActive HelioEclipseRecovery Idle:12',[('HelioEclipseWindup',27,'展开'),('HelioEclipseActive',0,'合拢'),('HelioEclipseRecovery',16,'垂腕')],'左右移进预告锁定的光缝。',False),
    showpiece(5,'Helio','日轮   HELIO','日珥   /   压低轮环贴地扫出','Idle:25 HelioFlareWindup HelioFlareActive HelioFlareRecovery Idle:12',[('HelioFlareWindup',32,'蹲压'),('HelioFlareActive',0,'低扫'),('HelioFlareRecovery',34,'回收')],'看到低扫的预告再起跳。'),
    showpiece(6,'Helio','日轮   HELIO','半血分环   /   合蚀追接日珥','Frenzy SplitHelioEclipseWindup SplitHelioEclipseActive Feint SecondHelioFlareWindup SecondHelioFlareActive SplitHelioFlareRecovery Frenzy:10',[('SplitHelioEclipseActive',0,'合蚀'),('Feint',7,'间隔  18'),('SecondHelioFlareWindup',33,'独立预告  46')],'先入缝，等低扫。追拍预告期间仍能破势。',False),
    pulse(7,'短打、横踢与重挫','接触首格即受力，重拳压腹后仰身',[('Skip','飞轮手'),('Flag','旗手'),('Helio','破势后的日轮')],'Idle:19 HurtJab:14 HurtElbow:15 HurtKick:25 HurtHeavy:36 Down:27 Idle:15',True),
    pulse(8,'精英与队员的撞墙反应','横飞、挤压、反弹与倒地',[('Anchor','锚王'),('Skip','飞轮手'),('Flag','旗手'),('Twin','双频')],'Idle:20 Flung:22 Collision:17 Fall:16 Down:28 Idle:21',False),
    showpiece(9,'Helio','日轮   HELIO','破势、失衡与落败姿势','Frenzy:20 Armored:6 Frenzy:12 Break:27 Broken:32 Out',[('Armored',0,'硬扛'),('Broken',7,'破势'),('Out',23,'落败')],'破势时双臂垂下，落败时两片轮环伏地。')]
    lines=['frame\tsection\tlocalTick\tsprites']
    for j,clip in enumerate(rolls):
        for i,(im,p) in enumerate(clip):
            movie.stdin.write(im.tobytes());lines.append(f'{len(lines)-1}\t{j+1}\t{i}\t{p}')
            if (j+1,i) in [(1,66),(2,57),(3,60),(6,64),(8,43)]:im.save(dst/f'动作谱{j+1}.png')
    movie.stdin.close();assert movie.wait()==0
    n,duration=imageio_ffmpeg.count_frames_and_secs(str(path));print(n,duration);assert n==len(lines)-1
    (dst/'动作谱.tsv').write_text('\n'.join(lines),encoding='utf8')
if __name__=='__main__':encode()
