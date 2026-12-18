"""Create mono and stereo listening reels, and a one-variable interruption test."""
from studio import *
from publish import LOOPS
from reference import stats
import json
def clip(k,d,start=0):
    x=read(k)
    return np.take(x,np.arange(n(start),n(start)+n(d)),axis=0,mode='wrap')
def tp(x):return dB(abs(sig.resample_poly(x,4,1,axis=0)).max())
def change(x,a,b):return np.clip((x-a)/(b-a),0,1)
def show(name,x,ceiling=.84):
    y=x*min(1,ceiling/abs(x).max())
    save(PLAY/(name+'.wav'),y)
    print(name,len(x)/R,'s / raw peak',round(dB(abs(x).max()),2),flush=True)
def showbeat(x,seq):
    for at,k,g in seq:put(x,at,read(k),g)
def sequence(name,lines,vol=.63):
    x=blank(lines[-1][0]+len(read(lines[-1][1]))/R+.2)
    for t,k in lines:put(x,t,read(k),vol)
    show(name,x)
    return lines
def songs():
    seq=blank(66.1)
    def section(x,s,g,r=.135):
        t=ts(len(x)/R);put(seq,s,x*env(t,.009,r)[:,None],g)
    section(clip('Title',7.68),0,.72)
    showbeat(seq,[(6.935,'Switch',.45),(7.123,'Switch',.45),(7.335,'Confirm',.45)])
    section(clip('Select',5.28),7.5,.72,.25)
    showbeat(seq,[(11.93,'Record',.45),(12.309,'Transition',.45)])
    t=ts(25.24)
    street=(clip('Street',25.24)+clip('Heat',25.24)*((change(t,4,5.35)-change(t,19.85,21.2))[:,None])
            +clip('Hype',25.24)*((change(t,9.1,10.45)-change(t,19.85,21.2))[:,None]))
    section(street,12.5,.54,.24)
    showbeat(seq,[(12.42,'Corner',.35),(12.51,'WaveStart',.48),(16.5,'RankB',.42),(21.6,'RankS',.42),
        (32.35,'TakeHit',.54),(37.3,'DropIntro',.48)])
    t=ts(18.5)
    drop=clip('Drop',18.5)+clip('DropHeat',18.5)*change(t,3.4,4.75)[:,None]+clip('DropDouble',18.5)*change(t,8.53,9.88)[:,None]
    section(drop,37.5,.54)
    showbeat(seq,[(46.03,'Frenzy',.53),(54.91,'DropBreak',.58),(55.83,'KO',.54),(56,'Win',.72)])
    show('夺台之夜',seq)
    for label,keys,duration,periods in [
        ('午夜街战',('Street','Heat','Hype'),80,[(9.1,38.75),(19.5,37.3),(44.5,78.65),(58.92,78.65)]),
        ('总控夺权',('Drop','DropHeat','DropDouble'),51.2,[(7.68,49.85),(24.25,49.85)])]:
        t=ts(duration)
        y=read(keys[0])
        for i,(a,b) in enumerate(periods):
            y+=read(keys[i%2+1])*(change(t,a,a+1.35)-change(t,b,b+1.35))[:,None]
        show(label,y*env(t,.001,.391)[:,None])
    seq=blank(8*3)
    for i,k in enumerate(LOOPS):
        x=read(k);put(seq,3*i,np.concatenate((x[-n(1.5):],x[:n(1.5)]))*env(ts(3),.031,.051)[:,None],.86)
    show('八处循环',seq)
def contacts():
    lines=[(.08,'Swing'),(.17,'Jab'),(.38,'Swing'),(.48,'Elbow'),(.71,'SwingHeavy'),(.86,'Lift'),
    (1.04,'Jump'),(1.18,'SwingAir'),(1.27,'AirLeft'),(1.45,'SwingAir'),(1.55,'AirRight'),(1.77,'SwingAir'),
    (1.89,'AirSlam'),(2.12,'Bounce'),(2.31,'Land'),(2.77,'SwingKick'),(2.92,'Sweep'),(3.16,'Shoulder'),
    (3.48,'KickBreak'),(4.1,'Jab2'),(4.315,'Duck'),(4.66,'Windmill'),(5.44,'Armored'),(5.88,'Block'),
    (6.13,'Block'),(6.47,'Break'),(7.26,'Slide'),(7.42,'Dodge'),(7.94,'Jab'),(8.15,'Elbow'),(8.3,'Swap'),
    (8.46,'Shadow'),(8.73,'Pincer'),(9.7,'TakeHit'),(10.38,'DropBreak'),(11.37,'KO')]
    sequence('短打与夹击',lines)
    lines=[]
    for j,(k,f) in enumerate([('Rush',31),('Hammer',49),('Wave',57),('Track',57),('Quake',46)]):
        lines.extend([(j*2+.06,'Warn'+k),(j*2+.06+f/60,'Fire'+k)])
    lines.extend([(10.1,'WarnTrack'),(11.05,'FireTrack'),(11.2,'Double'),(11.2+16/60,'WarnSecond'),(11.9,'FireSecond')])
    sequence('巡查队与双拍',lines)
    sequence('调台和评级',[(.06,'Switch'),(.17,'Switch'),(.265,'Switch'),(.38,'Confirm'),(.75,'Record'),(1.23,'Transition'),
         (1.91,'RankC'),(2.37,'RankB'),(2.83,'RankA'),(3.29,'RankS'),(3.75,'RankSS'),(4.21,'RankSSS'),
         (5.12,'Pause'),(5.61,'Resume'),(6.11,'Back'),(6.4,'Denied'),(6.93,'Lose'),(8.54,'Retry')])
    sequence('五处进场',[(.03,'Corner'),(1.72,'Alley'),(3.055,'Platform'),(5.15,'Roof'),(7.01,'Booth')])
def signalmargin(a,other,at):
    i=n(at);j=i+n(.12)
    def m(y,a=0,b=0):return dB(rms(flt(y[i:j].mean(1),a,b)))
    return {'mono_120ms':m(a)-m(other),'mono_1.5_4k':m(a,1500,4000)-m(other,1500,4000)}
def stress():
    # Same stock music, attacks, gains, onsets and control channel stops in each take.
    # Only the interrupted material switches to the short release.
    logs={}
    for arena in ['street','drop']:
        boss=arena=='drop';dur=5.1
        keys=['Drop','DropHeat','DropDouble'] if boss else ['Street','Heat','Hype']
        music=sum(clip(k,dur,6.4 if boss else 10) for k in keys)*.54
        attacks=blank(dur)
        seq=[(.125,'Swing',.38),(.212,'Jab',.58),(.378,'Swing',.38),(.478,'Elbow',.58),(.58,'Swap',.54),
             (.73,'Shadow',.51),(.73,'Lift',.38),(.799,'Jab2',.58),(.799,'Pincer',.54),(.799,'RankS',.42),
             (1.06,'SwingHeavy',.38),(1.255,'Windmill',.58),(1.824,'Slide',.48),(1.939,'Dodge',.54),
             (2.13,'SwingKick',.38),(2.287,'Sweep',.58),(2.436,'Swing',.38),(2.571,'Shoulder',.58),
             (2.741,'SwingHeavy',.38),(2.94,'Break',.58),(2.968,'RankSS',.42),(3.39,'Jump',.54),
             (3.686,'AirLeft',.58),(3.912,'AirRight',.58),(4.226,'AirSlam',.58),(4.461,'Bounce',.54)]
        if boss:
            seq=[(t,'Armored' if k in ['Jab','Elbow','Lift','Sweep','Shoulder','Windmill','Jab2'] else 'DropBreak' if k=='Break' else k,v) for t,k,v in seq if k!='Dodge']
            seq.append((1.679,'Dodge',.54))
        showbeat(attacks,seq)
        signals=blank(dur);other=attacks+music;events=[]
        if boss:
            for a,k,frames in [(.757,'Track',57),(3.086,'Quake',46)]:
                events.extend([(a,'Warn'+k,frames),(a+frames/60,'Fire'+k,9),(a+(frames+9)/60,'Double',16),
                    (a+(frames+25)/60,'WarnSecond',26),(a+(frames+51)/60,'FireSecond',9)])
        else:
            for a,k,frames,stop in [(.757,'Rush',31,16),(1.56,'Hammer',49,9),(2.96,'Wave',57,57)]:
                events.extend([(a,'Warn'+k,frames),(a+frames/60,'Fire'+k,stop)])
        trials=[];tails={}
        for old in (True,False):
            signals[:]=0
            for a,k,frames in events:
                prev=PLAY/'初版'/(k+'.wav');x=read(k)
                if old and prev.exists() and k!='WarnQuake':x=sf.read(prev)[0]
                count=n(frames/60)
                if prev.exists() and k!='WarnQuake':
                    v=abs(x[count-1]).max() if count<len(x) else 0
                    tails.setdefault(k,[]).append(round(float(v),6))
                put(signals,a,x[:count],.78 if k.startswith('Warn') else .52)
            mix=signals+other
            trials.append(mix.copy())
        margins={}
        for a,k,_ in events:
            if k.startswith('Warn'):
                margins[k+'@%.3f'%a]=signalmargin(signals,other,a)
        t=ts(dur)
        show('双拍截断对照' if boss else '街战截断对照',np.concatenate([x*env(t,.021,.089)[:,None] for x in trials]))
        if boss:
            orig=sf.read(PLAY/'初版'/'WarnQuake.wav')[0]
            t0=3.086
            old=signals.copy()
            put(old,t0,orig-read('WarnQuake'),.78)
            forCompare=[(a+other)[n(2.58):n(3.9)]*env(ts(1.32),.012,.049)[:,None] for a in [old,signals]]
            show('拍地预告对照',np.concatenate(forCompare))
            logs['oldQuake']=signalmargin(old,other,t0)
        logs[arena]=dict(events=events,peak_dBTP=tp(trials[1]),cut_discontinuities=tails,warnings=margins)
    (ROOT/'并发复验.json').write_text(json.dumps(logs,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(logs,indent=1))
def bench():
    rows={}
    for k in ['Title','Street','Drop','Select']:
        layers={'Street':['Heat','Hype'],'Drop':['DropHeat','DropDouble']}.get(k,[])
        x=clip(k,29.975)
        rows[k]=stats(x)
        if layers:rows[k+' + layers']=stats(x+sum(clip(h,29.975) for h in layers))
    (ROOT/'本作对照.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
if __name__=='__main__':songs();contacts();stress();bench()
