"""Read-only reel from the native sprite sheets. No hazards, physics or game logic."""
from screen import *
dst=dst/'母带'
meta=json.loads((base/'源件/master_manifest.json').read_text(encoding='utf8'))
for sheet in meta['sheets']:
    if sheet['name'].startswith(('Master_',)) or any(c['name'].startswith(('Anchor_','Twin_')) for c in sheet['sprites']):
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
    txt(d,98,85,'BACKBEAT   /   MASTER',snow,small)
    txt(d,690,86,title,gold,bold)
    txt(d,1230,81,f'{id:02}',navy,number,'rm')
    txt(d,690,160,sub,snow,mid)
    d.line((694,202,1236,202),slate,2)
    txt(d,34,682,'母带进阶    /    敌人动作',snow,badge)
    txt(d,1244,684,'成品图集原速取样      60 Hz',dim,small,'rm')
    return frame
def table(k,chain):
    result=[]
    for piece in chain.split():
        name,_,n=piece.partition(':')
        for j in range(int(n) if n else tracks[k+'_'+name]['length']):result.append((name,j))
    return result
def label(a,i):
    if a.endswith('Windup'):return ('独立预告' if a.startswith('Second') else '预告',gold)
    if a.endswith('Active'):return '出手',sun
    if a.endswith('Recovery'):return '收招',ice
    return {'Feint':('追拍间隔',gold),'Walk':('逼近',salt),'Frenzy':('半血',gold),'Broken':('失衡',dim),'Break':('破势',sun),'Out':('落败',ice),'Armored':('承力',sun)}.get(a,('就位',snow))
salt=snow
def showpiece(id,k,title,sub,chain,keys,desc,day=True):
    still=basepage(id,title,sub,day);d=ImageDraw.Draw(still)
    for i,(key,a,labelA) in enumerate(keys):
        x=768+184*i
        d.line((x-77,407,x+77,407),slate,2)
        put(still,k,key,a,x,407,43,False)
        txt(d,x,446,labelA,snow,small,'mm')
    seq=table(k,chain)
    txt(d,683,576,desc,dim,typ[22])
    for frameNo,(a,i) in enumerate(seq):
        f=still.copy();d=ImageDraw.Draw(f);titleA,c=label(a,i)
        pic=put(f,k,a,i,269,519,98)
        txt(d,684,519,titleA,c,badge);txt(d,1228,519,'F '+str(i+1).zfill(2)+'   /   '+str(tracks[k+'_'+a]['length']).zfill(2),dim,small,'rm')
        d.rectangle((0,638,round(1280*(frameNo+1)/len(seq)),643),fill=sun)
        yield f,pic
def pulse(id,title,sub,roles,action,day):
    still=Image.new('RGB',(1280,720),deep);d=ImageDraw.Draw(still)
    d.polygon([(0,155),(1280,130),(1280,566),(0,590)],ice if day else navy)
    txt(d,48,64,title,gold,typ[43]);txt(d,1233,69,sub,snow,typ[22],'rm')
    txt(d,44,675,'BACKBEAT   /   MASTER      '+str(id).zfill(2),sun,small)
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
    path=dst/'母带进阶动作谱.mp4'
    movie=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(path)],stdin=subprocess.PIPE)
    moves=[
    ('Ink','喷漆手','横喷','InkJet',26,'绕到喷枪后面，等枪口垂下再出手。'),
    ('Axle','滚轴客','飞铲','AxleSlide',28,'鞋轮前探时起跳，落地追他的收腿。'),
    ('Baffle','贝斯盾','箱震','BafflePulse',30,'背箱高抬，离开近圈或跳过声波。'),
    ('Kite','风筝客','坠剪','KiteDrop',20,'纸鸢升起后移开脚步，趁他收线进攻。'),
    ('Lyra','鲸弦','拨潮','LyraString',35,'抬起琴框拉响高弦，沿街面换排。'),
    ('Lyra','鲸弦','涡心','LyraWell',31,'高举手腕再压下，离开被锁定的水圈。'),
    ('Lyra','鲸弦','鲸跃','LyraBreach',42,'琴弦压低，迎着掀起的鲸尾浪跳过去。'),
    ('Volt','霆翼','掠空','VoltDive',32,'收翼，前肩下沉，换排躲开穿场冲刺。'),
    ('Volt','霆翼','接地','VoltRod',40,'高举双槌，左右避开落雷的纵列。'),
    ('Volt','霆翼','翼幕','VoltWings',28,'双翼撑开，赶在合拢前靠近他。')]
    rolls=[]
    for idx,(k,title,action,key,t,hint)in enumerate(moves,1):
        n,a,r=(tracks[k+'_'+key+s]['length'] for s in ('Windup','Active','Recovery'))
        rolls.append(showpiece(idx,k,title+'   '+k.upper(),action+'    /    '+str(n)+'  ·  '+str(a)+'  ·  '+str(r)+'   帧',f'Walk:24 {key}Windup {key}Active {key}Recovery Idle:15',[(key+'Windup',t,'预告'),(key+'Active',0,'出手'),(key+'Recovery',14,'收势')],hint,idx not in (1,2,8,10)))
    for idx,k,title,one,two,text in [(11,'Lyra','鲸弦','LyraWell','LyraBreach','离开水圈，等低浪再跳。'),(12,'Volt','霆翼','VoltWings','VoltDive','先靠近，再换排躲开掠空。')]:
        rolls.append(showpiece(idx,k,title+'   '+k.upper(),'半血追拍    /    重新预告',f'Frenzy:30 {one}Windup {one}Active Feint Second{two}Windup Second{two}Active {two}Recovery Frenzy:14',[(one+'Active',0,'第一拍'),('Feint',8,'留拍  20'),('Second'+two+'Windup',31,'独立预告')],text,idx==11))
    rivals=[(p[0],p[1]) for p in moves[:4]]
    bosses=[('Lyra','鲸弦'),('Volt','霆翼')]
    rolls.extend([pulse(13,'轻拳、脚击与重挫','对照受力方向',rivals,'Idle:19 HurtJab:14 HurtElbow:15 HurtKick:25 HurtHeavy:36 Down:27 Idle:15',True),
        pulse(14,'挑空与回弹','位移由战斗驱动，画面固定原点',rivals,'Idle:19 Launch:18 AirHit:12 AirHit2:12 Smash:10 Rebound:16 Flung:15 Collision:15 Down:30 Out:42',False),
        pulse(15,'承力、破势与落败','破势后可继续追打',bosses,'Frenzy:21 Armored:6 Frenzy:16 Break:27 Broken:28 HurtHeavy:26 Flung:17 Collision:18 Down:30 Broken:20 Out',True)])
    lines=['frame\tsection\tlocalTick\tsprites']
    for j,clip in enumerate(rolls):
        for i,(im,p) in enumerate(clip):
            movie.stdin.write(im.tobytes());lines.append(f'{len(lines)-1}\t{j+1}\t{i}\t{p}')
            if (j+1,i) in [(1,70),(2,68),(3,51),(4,44),(5,73),(7,80),(9,59),(10,52),(11,150),(12,146),(15,251)]:im.save(dst/f'动作谱{j+1}.png')
    movie.stdin.close();assert movie.wait()==0
    n,duration=imageio_ffmpeg.count_frames_and_secs(str(path));print(n,duration);assert n==len(lines)-1
    (dst/'动作谱.tsv').write_text('\n'.join(lines),encoding='utf8')
if __name__=='__main__':encode()