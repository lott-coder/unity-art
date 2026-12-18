from second import *
from compare import shape
from listen import tp,signalmargin
from collections import defaultdict
import json
import pyloudnorm as loud
M=loud.Meter(R)
def saveclip(label,x):
    top=tp(x)
    print(label,round(len(x)/R,3),round(top,3),'dBTP')
    save(AUD/(label+'.wav'),x*min(1,db(-1.5-top)))
    return float(top)
def mix(buf,seq,old=False):
    for t,k,g in seq:put(buf,t,load(k,old),g)
def bed(d,boss=False,o=0):
    x=blank(d)
    for k in (['Drop','DropHeat','DropDouble'] if boss else ['Street','Heat','Hype']):
        y=load(k)
        x+=y[np.arange(n(o),n(o)+len(x))%len(y)]*.54
    return x
def roll(q):
    z=blank(sum(len(x) for x in q)/R)
    i=0
    for a in q:z[i:i+len(a)]=a;i+=len(a)
    return z
def eq(x,y):
    a,b=M.integrated_loudness(x),M.integrated_loudness(y)
    g=min(a,b)
    return x*db(g-a),y*db(g-b)
def compare(results):
    # No music or compressor: compare both recordings at matched integrated loudness.
    seq=[(.04,'Swing',.38),(.123,'Jab',.58),(.247,'Swing',.38),(.347,'Elbow',.58),(.644,'SwingKick',.38),(.794,'Sweep',.58),
        (1.149,'SwingAir',.38),(1.232,'AirLeft',.58),(1.382,'SwingAir',.38),(1.482,'AirRight',.58),
        (1.946,'Block',.54),(2.299,'Armored',.54),(2.652,'Break',.58),(3.24,'DropBreak',.58)]
    a,b=blank(4),blank(4);mix(a,seq,True);mix(b,seq)
    a,b=eq(a,b)
    results['AB_LUFS']=[M.integrated_loudness(y) for y in [a,b]]
    saveclip('拳脚前后',roll([a,b]))
    x=blank(9.2)
    seq=[(.065,'SwingHammer',.42),(.84,'SwingHammer',.42),(1.073,'Hammer',.67),
        (1.75,'SwingAirHammer',.42),(1.9,'AirHammer',.67),(2.65,'HammerBlock',.58),(3.16,'HammerArmor',.58),(3.7,'Break',.58),
        (4.33,'Jab',.58),(4.53,'Elbow',.58),(4.684,'SwingHammer',.42),(4.917,'Hammer',.67),
        (5.21,'Slide',.48),(5.312,'SwingRush',.38),(5.412,'RushPunch',.58),(5.628,'Jab',.58),(5.824,'Elbow',.58),(6.11,'Lift',.58),
        (6.683,'Slide',.48),(6.795,'SwingScoop',.38),(6.912,'Scoop',.58),(6.912,'Launch',.45),(7.154,'Jump',.54),
        (7.373,'AirLeft',.58),(7.588,'AirRight',.58),(7.765,'SwingAirHammer',.42),(7.915,'AirHammer',.67),(8.308,'Land',.54)]
    mix(x,seq)
    saveclip('落槌与滑步',x)
    results['hits']=seq
def discs(results):
    x=blank(8.4)
    for i,k in enumerate(['Echo','Air','Break']):
        t=i*2.8
        mix(x,[(t,'Needle',.45),(t+.44,'Get'+k,.45),(t+1.39,'Proc'+k,.3),
            (t+2.04,['Pincer','Scoop','Break'][i],.58),(t+2.04,'Proc'+k,.3)])
    saveclip('三组入手与触发',x)
    vals={}
    for k in ('Echo','Air','Break'):
        p=load('Proc'+k).mean(1)[:n(.2)];q=load('Get'+k).mean(1)[:len(p)]
        vals[k]=np.corrcoef(p,q)[0,1]
    results['motif_correlation_first_200ms']=vals
def transitions(results):
    x=blank(13.05)
    seq=[(0,'OnAir',.34),(1.6,'OpenDeck',.45),(3.24,'Switch',.45),(3.334,'Switch',.45),
        (3.52,'RouteIn',.45),(4.286,'RouteOut',.45),(5.06,'Needle',.45),(5.50,'GetEcho',.45),
        (6.32,'StageIn',.45),(7.14,'PageIn',.45),(7.94,'PageOut',.45),
        (8.78,'GoRight',.46),(9.42,'Clear',.54),(9.99,'UnfoldWin',.37),(11.51,'UnfoldLoss',.37)]
    mix(x,seq)
    saveclip('唱盘翻面',x);results['menu']=seq
    # Explicit skip and reversal use only the current sound. Remove upcoming impacts.
    x=blank(4)
    for t,k,length in [(0,'OpenDeck',.284),(.56,'PageIn',.167),(.74,'PageOut',.6),(1.57,'Needle',.376),(2.44,'RouteIn',.279),(2.733,'RouteOut',.64)]:
        a=load(k)[:n(length)];put(x,t,a*env(ts(len(a)/R),.0001,.015)[:,None],.45)
    mix(x,[(.284,'Skip',.45),(.394,'Switch',.45),(1.946,'Skip',.45),(1.977,'GetAir',.45),(3.523,'Switch',.45),(3.602,'Switch',.45)])
    saveclip('快进与折返',x)
    # Win and Lose remain the first-edition music. Compare early and late visual entrances.
    x=blank(7.7)
    for t,k in [(0,'Win'),(4.3,'Lose')]:
        segment=load(k)[:n(4)]
        put(x,t,segment*env(ts(len(segment)/R),.0001,.116)[:,None],.72)
        put(x,t+.49,load('UnfoldWin' if k=='Win' else 'UnfoldLoss'),.37)
    saveclip('两种结算',x)
def hazards(results):
    logs={}
    stress=[]
    for j,k in enumerate(['Rush','Hammer','Wave','Track','Quake','Second']):
        t=.576;boss=j>=3
        x=bed(1.84,boss,j*2.56)
        proc=['ProcEcho','ProcAir','ProcBreak'][j%3]
        attack=blank(1.84)
        seq=[(.042,'Jab',.58),(.238,'Elbow',.58),(.356,'SwingHammer',.42),(.589,'Hammer',.67),(.589,proc,.3),(.589,'RankS',.42),
          (.857,'Slide',.48),(.98,'SwingRush',.38),(1.08,'RushPunch',.58),(1.29,'Jab2',.58)]
        mix(attack,seq)
        alert=blank(1.84)
        nframes=[31,49,57,57,46,26][j]
        mix(alert,[(t,'Warn'+k,.78),(t+nframes/60,'Fire'+k,.52)])
        y=x+attack+alert;logs[k]={'peak_dBTP':tp(y),**signalmargin(alert,x+attack,t)}
        stress.append(y*env(ts(1.84),.013,.095)[:,None])
    saveclip('满层六种预警',roll(stress));results['hazards']=logs
    crowd=blank(2.52);attack=blank(2.52);warning=blank(2.52)
    crowd+=bed(2.52,False,6.542)
    mix(crowd,[(.137,'SwingHammer',.42),(.379,'ProcBreak',.3),(.833,'SwingScoop',.38),(.95,'Launch',.45),
               (1.26,'AirLeft',.58),(1.427,'AirRight',.58),(1.73,'SwingAirHammer',.42)])
    mix(attack,[(.37,'Hammer',.67),(.95,'Scoop',.58),(1.88,'AirHammer',.67)])
    mix(warning,[(.357,'WarnWave',.78),(1.307,'FireWave',.52),(1.867,'WarnRush',.78),(2.3837,'FireRush',.52)])
    exp=[];ab=[]
    for copies in [4,1]:
        x=crowd+warning+copies*attack
        ab.append(x*env(ts(2.52),.013,.064)[:,None])
        exp.append(dict(copies=copies,peak_dBTP=tp(x),**signalmargin(warning,crowd+copies*attack,.357)))
    saveclip('四人同拍对照',roll(ab));results['crowd']=exp
    # Blend every stock danger onset with every new contact under a high musical load.
    worst=[];keys=['Jab','Elbow','Sweep','Hammer','AirHammer','Scoop','RushPunch','Block','Armored','Break','DropBreak','HammerBlock','HammerArmor']
    for i,w in enumerate(['Rush','Hammer','Wave','Track','Quake','Second']):
        a=blank(.23);put(a,.013,load('Warn'+w),.78)
        b=bed(.23,i>=3,[4,6.7,11.33,4.11,11.41,15.46][i])
        for k in keys:
            for delay in [-.013,.013,.049]:
                u=b.copy()
                mix(u,[(.013+delay,k,.67 if k in ('Hammer','AirHammer') else .58),(.013+delay,'Proc'+['Echo','Air','Break'][i%3],.3)])
                worst.append(dict(attack=k,delay=delay,warn=w,peak=tp(a+u),**signalmargin(a,u,.013)))
    results['sweep']=dict(n=len(worst),max_peak=max(worst,key=lambda t:t['peak']),min_margin=min(worst,key=lambda t:t['mono_1.5_4k']),
        below0=int(sum(item['mono_1.5_4k']<0 for item in worst)))
    (V2/'同时起手.json').write_text(json.dumps(worst,indent=2),encoding='utf8')
def promo():
    x=blank(29.35)
    for key,s,d,g in [('Title',0,2.52,.72),('Select',2.36,3.736,.72)]:
        y=load(key)[:n(d)];put(x,s,y*env(ts(d),.016,.158)[:,None],g)
    put(x,5.8,bed(12.08,False,8)*env(ts(12.08),.22,.23)[:,None])
    put(x,17.58,bed(7.43,True,3.14)*env(ts(7.43),.24,.135)[:,None])
    mix(x,[(0,'OnAir',.34),(1.61,'OpenDeck',.45),(3.28,'Switch',.45),(3.392,'Switch',.45),(3.58,'RouteIn',.45),
           (4.48,'Needle',.45),(4.92,'GetEcho',.45),(5.62,'StageIn',.45),(6.026,'Corner',.35),(6.19,'WaveStart',.48),
           (6.598,'SwingHammer',.42),(7.11,'Swing',.38),(7.194,'Jab',.58),(7.32,'Swing',.38),(7.42,'Elbow',.58),
           (7.612,'SwingHammer',.42),(7.845,'Hammer',.67),(8.128,'Slide',.48),(8.235,'SwingRush',.38),(8.335,'RushPunch',.58),
           (8.515,'Jab',.58),(8.722,'Elbow',.58),(8.971,'Lift',.58),(9.135,'Jump',.54),(9.343,'AirLeft',.58),
           (9.55,'AirRight',.58),(9.832,'AirSlam',.58),(10.058,'Bounce',.54),(10.237,'Slide',.48),(10.376,'SwingScoop',.38),
           (10.493,'Scoop',.58),(10.493,'Launch',.45),(10.715,'Jump',.54),(10.915,'SwingAirHammer',.42),(11.065,'AirHammer',.67),
           (11.315,'Land',.54),(11.888,'GoRight',.46),(12.913,'WarnRush',.78),(13.43,'FireRush',.52),(13.364,'Slide',.48),(13.457,'Dodge',.54),
           (13.775,'Jab2',.58),(13.987,'Elbow2',.58),(14.115,'Swap',.54),(14.265,'Shadow',.51),(14.265,'Lift',.38),
           (14.55,'Pincer',.54),(14.55,'ProcEcho',.3),(14.55,'AirLeft',.58),(14.796,'RankS',.42),
           (15.41,'Block',.54),(15.69,'Block',.54),(16.019,'Break',.58),(16.291,'Jab',.58),(16.291,'KO',.43),(16.832,'Clear',.54),
           (17.329,'StageIn',.45),(17.724,'DropIntro',.48),(18.533,'HammerArmor',.58),(18.954,'Frenzy',.53),
           (19.51,'WarnTrack',.78),(19.759,'Jab',.58),(19.992,'Elbow',.58),(20.46,'FireTrack',.52),(20.61,'Double',.52),
           (20.87666667,'WarnSecond',.78),(21.09,'Slide',.48),(21.31,'FireSecond',.52),(21.31,'Dodge',.54),
           (21.66,'DropBreak',.58),(22.297,'Jab',.58),(22.505,'Elbow',.58),(22.694,'SwingHammer',.42),
           (22.927,'Hammer',.67),(23.203,'Slide',.48),(23.4,'RushPunch',.58),(23.72,'Scoop',.58),(24.084,'AirLeft',.58),
           (24.41,'SwingAirHammer',.42),(24.56,'AirHammer',.67),(24.56,'KO',.43),(25.44,'UnfoldWin',.37)])
    y=load('Win')[:n(4.43)]
    put(x,24.92,y*env(ts(4.43),.0001,.47)[:,None],.72)
    saveclip('落槌开播',x)
def run():
    results={}
    compare(results);discs(results);transitions(results);hazards(results);promo()
    print(json.dumps({k:v for k,v in results.items() if k not in ('menu','hits')},indent=2))
    (V2/'并发复验.json').write_text(json.dumps(results,indent=2),encoding='utf8')
if __name__=='__main__':run()

