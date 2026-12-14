"""Offline listening reels only. Sources are read back from the game."""
from check import *
import imageio_ffmpeg,subprocess
DEMO=P/'试听'
DEMO.mkdir(exist_ok=True)
def read(key,start=0,d=None):
    return sf.read(RES/(key+'.wav'),start=idx(start),frames=-1 if d is None else idx(d),dtype='float32')[0]
def blank(d):return np.zeros((idx(d),2),'f')
def put(x,key,at,v,start=0,d=None,fade=0):
    y=read(key,start,d)
    if fade:
        n=min(idx(fade),len(y)//2)
        y[:n]*=np.linspace(0,1,n)[:,None]
        y[-n:]*=np.linspace(1,0,n)[:,None]
    place(x,y,at,v)
def show(name,x,target=-18.6):
    x=x.copy().reshape(len(x),-1)
    x*=db(min(target-pyln.Meter(R).integrated_loudness(x),-2.6-dbv(np.max(abs(x)))))
    x[-idx(.049):]*=np.linspace(1,0,idx(.049))[:,None]
    sf.write(DEMO/(name+'.wav'),x,R,subtype='PCM_16')
def journey():
    x=blank(84)
    for i,(name,start) in enumerate([('Winter',0),('Stage1',0),('Stage2',0),('Stage3',0),('Battle',0),('Boss',0),('BossHalf',8),('Return',0),('Spring',0)]):
        at=i*9
        put(x,'JourneyAudio/'+name,at,.34 if name in ('Battle','Boss','BossHalf') else .54,start,12 if i==8 else 9.69,.69)
    for at,k in [(8.72,'Depart'),(62.96,'Bell'),(62.96,'Clear')]:put(x,'JourneyAudio/'+k,at,.68)
    put(x,'CombatAudio/Phase',53.88,.76)
    show('从冬镇到春日',x)
    x=blank(32)
    for k,t,d in [('Breath',0,19),('TeaStall',4,15),('KiteShop',8,11),('Observatory',12,7),('FrozenStream',18,5),('Wheel',19.4,3.6),('PassWind',22.5,5),('TautLine',23.2,4.3),('IcePlain',27,5),('StarPool',28.8,3.2)]:
        put(x,'Ambience/'+k,t,.5 if k!='Breath' else .34,0,d,.41)
    show('一镇三谷',x)
    x=blank(21)
    for t,n in [(.1,'Move'),(.195,'Move'),(.29,'Move'),(.51,'Page'),(1.01,'Back'),(1.42,'Confirm'),(1.59,'Buy'),(2.44,'Equip'),(2.82,'Equip'),(3.32,'Token'),(4.95,'Deliver'),(7.04,'Bloom'),(10.1,'Tea'),(12.13,'Lose'),(14.25,'Retry'),(15.02,'Bell'),(15.02,'Win'),(16.86,'Bell'),(16.86,'Clear')]:
        put(x,'JourneyAudio/'+n,t,.34 if n=='Move' else .68)
    show('旅册与桥',x)
def ending():
    def version(s,extra):
        x=blank(20.7+extra)
        put(x,'EndingAudio/Offer',0,.68)
        put(x,'EndingAudio/Rise',2.7,.68)
        put(x,'JourneyAudio/Wake',4.18,.68)
        if extra:put(x,'JourneyAudio/Together',12.8,.68)
        put(x,'EndingAudio/'+s,12.8+extra,.68)
        return x
    go=version('Travel',0)
    stay=version('Stay',4.8)
    show('远行',go);show('相聚与安家',stay)
    x=blank(771/24)
    place(x,go[idx(2.7):],0)
    place(x,stay[idx(17.6):],433/24+.1)
    put(x,'Ambience/Breath',626/24,.48,0,145/24,.18)
    put(x,'JourneyAudio/Winter',626/24,.34,0,145/24,.29)
    show('满满两种落点',x)
    v=P.parent/'背上镇/预览/满满初醒.mp4'
    if v.exists():
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-i',str(v),'-i',str(DEMO/'满满两种落点.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',str(DEMO/'满满醒来.mp4')],check=True)
    y=blank(25.5)
    put(y,'JourneyAudio/Ending',0,.38,fade=.79)
    put(y,'JourneyAudio/Wake',4.18,.48)
    put(y,'JourneyAudio/Together',12.8,.48)
    show('备用单曲加相聚',y)
def combat():
    events=[(.024,'Run1'),(.25,'Run2'),(.47,'Run3'),(.79,'Plant'),(1.49,'Slash1'),(1.596,'Contact'),(1.83,'Slash2'),(1.936,'Contact'),(2.17,'Slash3'),(2.332,'Peel'),(2.86,'Dash'),(3.15,'Recall'),(3.15,'Break'),(4.31,'Drink'),(5.15,'Ready'),(6.15,'Recoat'),(6.36,'Phase')]
    # second windup is only .230 s after the first strike. Peel is deliberately late.
    for t in (7.5,):
        events.extend([(t,'Windup'),(t+.49,'Lock'),(t+1.16,'Rush'),(t+1.16,'Hurt'),(t+1.18,'Slash3'),(t+1.341,'Peel'),(t+1.39,'Windup'),(t+1.68,'Lock'),(t+2.21,'Dash'),(t+2.35,'Rush')])
    for a in (10.5,):
        for i in range(3):
            b=a+(.49 if i==0 else .29)
            c=b+(.82 if i==0 else .7)
            events.extend([(a,'WarnIce'),(b,'Lock'),(c,'Ice')])
            a=c+.15
    events.extend([(14.5,'WarnShock'),(15.62,'Shock'),(16.54,'WarnFreeze'),(18.68,'Freeze'),(19.56,'Contact'),(19.94,'Peel'),(20.33,'Break'),(21.33,'Defeat')])
    events.sort()
    report=[]
    for score in ('Boss','BossHalf'):
        x=blank(22.5)
        put(x,'JourneyAudio/'+score,0,.34,7,22.5,.28)
        track=[]
        until=0
        for t,n in events:
            warning=n in ('Windup','Lock','WarnIce','WarnFreeze','WarnShock')
            urgent=warning or n=='Break'
            v=.28 if n.startswith(('Walk','Run')) else .98 if urgent else .52 if n in ('Peel','Contact') else .76
            if not urgent and t<until:v*=.55
            if warning:until=t+sf.info(RES/'CombatAudio'/(n+'.wav')).duration
            y=read('CombatAudio/'+n)*v
            place(x,y,t)
            track.append((t,n,y))
        for t,n,y in track:
            if n not in ('Windup','Lock','WarnIce','WarnFreeze','WarnShock'):continue
            a=idx(t);b=a+idx(.09)
            foreground=y[:b-a].mean(axis=1)
            rest=x[a:b].mean(axis=1)-foreground
            report.append(dict(music=score,at=round(t,4),cue=n,foreground_dB=round(dbv(rms(foreground)),2),other_dB=round(dbv(rms(rest)),2),margin_dB=round(dbv(rms(foreground)/rms(rest)),2)))
        print(score,dbv(abs(x).max()),'peak in dBFS')
        if score=='BossHalf':show('连扑与落冰',x)
        else:show('守主单声道',x.mean(axis=1))
    exporter('预警.csv',report)
    print('minimum',min(row['margin_dB'] for row in report))
def seams():
    x=[]
    for key in list('JourneyAudio/'+name for name in songs)+['Ambience/'+f.stem for f in sorted((RES/'Ambience').glob('*.wav'))]:
        y=read(key)
        edge=np.r_[y[-R:],y[:R]]
        x.append(edge*env(time(2),.087,.087)[:,None])
    show('十九处回环',np.concatenate(x))
if __name__=='__main__':combat();ending();journey();seams()

