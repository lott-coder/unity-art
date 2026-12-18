"""场景四层原件与敌方正式图集的定机位走片，不执行游戏逻辑。"""
from sun_setting import *
from sun_reel import table,txt
def encode():
    work=dst/'昼夜读招.mp4'
    lines=['frame\tstage\trelative\trole\tkey\tage\tsprite\thero']
    phases=[('Sunpier','朝阳栈桥','飞轮折返','Skip',4.4,0,'Idle:24 SkipWheelWindup SkipWheelActive SkipWheelRecovery'),
        ('Harbor','霓潮码头','飞轮折返','Skip',5.1,.7,'Idle:21 SkipWheelWindup SkipWheelActive SkipWheelRecovery:33'),
        ('Ridge','风机山道','落旗','Flag',4.4,-.2,'Idle:24 FlagPressWindup FlagPressActive FlagPressRecovery'),
        ('Overpass','霓虹高架','落旗','Flag',-4.4,-.6,'Idle:27 FlagPressWindup FlagPressActive FlagPressRecovery'),
        ('Corona','日冕剧场','逐日','Helio',3.85,0,'Idle:35 HelioRollWindup HelioRollActive HelioRollRecovery'),
        ('Corona','日冕剧场','合蚀','Helio',3.85,0,'Idle:25 HelioEclipseWindup HelioEclipseActive HelioEclipseRecovery'),
        ('Corona','日冕剧场','日珥','Helio',3.85,0,'Idle:22 HelioFlareWindup HelioFlareActive HelioFlareRecovery'),
        ('Corona','日冕剧场','分环追拍','Helio',3.85,0,'Frenzy SplitHelioEclipseWindup SplitHelioEclipseActive Feint SecondHelioFlareWindup SecondHelioFlareActive SplitHelioFlareRecovery Frenzy:23'),
        ('Corona','日冕剧场','破势姿势','Helio',3.85,0,'Frenzy:22 SplitHelioEclipseWindup:19 SplitHelioEclipseWindupArmor:5 Break:26 Broken:46'),
        ('Corona','日冕剧场','落败姿势','Helio',3.85,0,'Frenzy:26 Out')]
    shots={}
    encoder=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(work)],stdin=subprocess.PIPE)
    for j,(stage,title,attack,k,x,y,chain)in enumerate(phases):
        old=stage in ('Overpass','Harbor')
        if stage not in shots:shots[stage]=plate(stage,night if old else scene,64 if old else 0)
        seq=table(k,chain)
        for i,(a,age)in enumerate(seq):
            if a.endswith('Armor'):age+=19
            step,color=label(a,age)
            if a.endswith('Armor'):step,color='受力',gold
            panel=shots[stage].copy()
            heroSprite=pose(panel,'Apai','Idle',i,0 if old else -3.6,0,x>0)
            sprite=pose(panel,k,a,age,x,y,x<0)
            d=ImageDraw.Draw(panel)
            d.polygon([(0,0),(408,0),(385,55),(0,55)],deep)
            txt(d,23,26,f'{j+1:02}',gold,badge);txt(d,84,26,title,snow,typ[25]);txt(d,224,26,k.upper(),ice,typ[22])
            d.rectangle((0,647,1280,720),deep)
            d.rectangle((0,644,round(1280*(i+1)/len(seq)),648),color)
            txt(d,25,681,attack,snow,badge);txt(d,247,681,step,color,badge)
            txt(d,464,681,'F '+str(age+1).zfill(2),dim,typ[22])
            txt(d,1252,681,'角色配景试映    /    固定脚位    ·    无判定    ·    60 Hz',dim,small,'rm')
            encoder.stdin.write(panel.tobytes());lines.append(f'{len(lines)-1}\t{stage}\t{i}\t{k}\t{a}\t{age}\t{sprite}\t{heroSprite}')
    encoder.stdin.close();assert encoder.wait()==0
    n,duration=imageio_ffmpeg.count_frames_and_secs(str(work));assert n==len(lines)-1
    (dst/'昼夜读招.tsv').write_text('\n'.join(lines),encoding='utf8')
    print(n,duration)
if __name__=='__main__':encode()
