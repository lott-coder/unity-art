"""Real-time listening prints from the shipped game WAVs, no runtime dependencies."""
from return_home import *
from audit import measure
from functools import lru_cache
import csv
P=HERE/'试听'
sample=lru_cache(maxsize=16)(base)
def take(x,at,key,g,offset=0,d=None,fade=0,pan=None):
    wav=sample(key)
    if d:
        s=wav[n(offset):n(offset)+n(d)]
        if len(s)<n(d):s=np.r_[s,wav[:n(d)-len(s)]]
    else:s=wav[n(offset):]
    if fade:
        t=tme(len(s)/SR);s=s*(atk(t,fade)*end(t,fade))[:,None]
    if pan is not None:s=s.mean(1)[:,None]*np.array([sqrt(1-pan),sqrt(1+pan)])
    add(x,at,s,g)
def write(name,x):
    peak=measure(x)
    gain=min(-2.59-peak,-17.73-M.integrated_loudness(x))
    sf.write(P/(name+'.wav'),x*amp(gain),SR,subtype='PCM_16')
    print(name,len(x)/SR,round(peak,2))
def vocal(bed_gain):
    w=stereo(17.76)
    take(w,0,'PortNight',.558,12.41,17.76,.29)
    take(w,0,'PortMusic',bed_gain,14.21,17.76,.29)
    y=stereo(17.76)
    # A solo phrase and its answer, then the choice of a choir in the finale.
    take(y,.62,'SongCall',.782)
    take(y,5.79,'SongReply',.812)
    take(y,10.99,'SongTogether',.72)
    ratios=[]
    for start in (.62,5.79,10.99):
        j=n(start);sl=slice(j,j+n(4.83))
        ratios.append(round(db(rms(y[sl].mean(1))/rms(w[sl].mean(1))),2))
    return w+y,ratios
def encounter():
    a=stereo(12)
    take(a,0,'Battle',.412,6.41,12,.31)
    take(a,0,'Festival',.36,13.6,12,.31)
    events=[(.52,'Spear',.622),(.52,'Touch',.56),(1.14,'Spear',.622),(1.14,'Touch2',.56),
        (1.94,'Switch',.522),(1.94,'Dagger',.602),(1.94,'Touch3',.56),(2.46,'Dagger',.602),(2.46,'Touch',.56),
        (3.33,'WindStep',.696),(3.828,'Land',.612),(4.51,'WaterStep',.682),(5.08,'Land',.623),
        (5.89,'BossCharge',.86),(6.01,'Dagger',.56),(6.01,'Touch2',.51),(6.27,'Spear',.58),(6.27,'Break',.823),
        (7.592,'Gather',.711),(8.377,'Spear',.59),(8.377,'Touch',.56),(8.88,'BossCharge',.86),
        (9.069,'Dagger',.57),(9.069,'Touch3',.53),(9.402,'WindStep',.657),(9.82,'BossRush',.842),
        (10.612,'Finish',.728),(10.612,'Break',.708),(11.356,'Exit',.597)]
    with (HERE/'动作排时.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['s','cue','gain']);w.writerows(events)
    for at,k,g in events:
        if k=='BossCharge' and at<7:
            z=sample(k)[:n(.38)]; add(a,at,z*end(tme(.38),.022)[:,None],g)
        else:take(a,at,k,g)
    return a
def scenic():
    a=stereo(76)
    take(a,0,'RidgeDay',.864,.37,8,.436)
    take(a,.37,'RidgeMusic',.528,0,9,.689)
    take(a,4,'Paper',.592)
    take(a,6.8,'RidgeNight',.806,12.297,7.96,.71)
    take(a,8.632,'ReturnBell',.78)
    take(a,13.45,'PortDay',.877,0,6.647,.624)
    take(a,13.74,'PortMusic',.528,0,6.169,.578)
    take(a,19.37,'PortNight',.492,12.41,11.86,.621)
    take(a,19.52,'SongCall',.71)
    take(a,24.69,'SongReply',.776)
    take(a,29.89,'Festival',.754,1.219,9.2,.69)
    take(a,30.13,'FestivalMusic',.511,0,8.483,.581)
    add(a,37.896,encounter(),.886)
    take(a,49.12,'Festival',.383,20.23,14.56,.573)
    take(a,49.436,'EndLanterns',.85,0,13.88,.189)
    take(a,62.656,'EndLetters',.842,9.056,13.344,.33)
    return a
def endings():
    a=stereo(45.6)
    take(a,0,'EndLanterns',.86);take(a,23.2,'EndLetters',.86)
    return a
def seams():
    a=stereo(len(loops)*3.43)
    for i,k in enumerate(loops):
        y=sample(k);add(a,i*3.43,np.r_[y[-n(1.62):],y[:n(1.62)]]*(atk(tme(3.24),.134)*end(tme(3.24),.137))[:,None],.687 if 'Music' in k else 1)
    return a
if __name__=='__main__':
    write('山河答灯',scenic());write('破势与直冲',encounter());write('同灯两归',endings())
    before,rs0=vocal(.53); after,rs1=vocal(.142)
    write('渡歌相认',after)
    write('配乐前后',np.r_[before[:n(10.92)],stereo(.59),after[:n(10.92)]])
    write('八处接缝',seams())
    with (HERE/'渡歌对照.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['Music gain','Call dB','Reply dB','Choir dB']);w.writerow([.53,*rs0]);w.writerow([.142,*rs1])
    print(rs0,rs1)

