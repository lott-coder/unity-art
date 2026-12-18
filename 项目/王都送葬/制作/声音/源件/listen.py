"""Offline listening reels and equal-level comparisons, independent of the game."""
from publish import *
import json
PRE=ROOT/'试听';PRE.mkdir(exist_ok=True)
def read(k,at=0,d=None):
    x,s=sf.read(OUT/(k+'.wav'),start=sec(at),frames=-1 if d is None else sec(d))
    assert s==S
    return x
def bed(y,t,k,v,offset,d,a=.4,b=.7):
    clip=read(k,offset,d)
    place(y,t,taper(clip,a,b),v)
def events(y,rows):
    for t,k,v,*p in rows:place(y,t,read(k),v,p[0] if p else 0)
def reel(name,y,g=1):
    x=taper(y,.012,.35)*g
    pk=dB(peak(sg.resample_poly(x,4,1,axis=0)))
    print(name,len(x)/S,round(pk,3),flush=True)
    assert pk<-.75
    sf.write(PRE/(name+'.wav'),x,S,subtype='PCM_16')
def fight(duck,delay=0,gain=.70,borrow=.90,short=False):
    y=np.zeros((sec(6),2))
    bed(y,0,'Unbound',.52,63.84,6,.035,.54)
    events(y,[(.03,'Run3',.53),(.32,'Run2',.53),(.56,'SwordDraw',.47),(.71,'SwordAir',.56),(.85,'Glance2',.63,-.15),
        (1.31,'Switch',.49),(1.76,'KnifeDraw',.47),(1.825,'KnifeAir',.56),(1.905,'Glance3',.63),
        (2.15,'KnifeDraw',.47),(2.215,'KnifeAir',.56),(2.295,'Glance1',.63),(2.73,'Guard',.43)])
    if duck:
        y*=env(T(6),0,1,.73,1,.8,.45,3.21,.45,3.55,1)[:,None]
    bed(y,0,'Wind',.66,7,6)
    events(y,[(.468,'Heave',.70,.16),(1.498,'EnemyAir',.57,.16),(1.648,'Block',.70),
              (2.18,'Brace',.61,.18),(3.33,'EnemyAir',.57,.12),(3.48,'Block',.7),
              (3.91,'KnifeDraw',.47),(3.975,'KnifeAir',.56),(4.055,'Break',.83),(4.97,'Execute',.85)])
    signals=[(.8,'Chain',.92,.3),(2.16,'Swing',.89,.3),(3,'Quake',.54,.36),(3,'Borrow',borrow,.26),(3+delay,'Pursue',gain,.234)]
    stems=[]
    for at,k,v,window in signals:
        x=np.zeros_like(y);events(x,[(at,k,v,.16 if k=='Pursue' else 0)])
        if short and k=='Borrow':x*=0;events(x,[(at,'BorrowShort',v)])
        y+=x;stems.append(x)
    result={}
    for (at,k,v,window),x in zip(signals,stems):
        sl=slice(sec(at),sec(at+window))
        aa=x[sl].mean(1);bb=(y-x)[sl].mean(1)
        result[k]=[round(float(dB(rms(a)/rms(b))),2) for a,b in [(aa,bb),(lp(hp(aa,1400),4500),lp(hp(bb,1400),4500))]]
    result['mix4x']=round(float(dB(peak(sg.resample_poly(y,4,1,axis=0)))),3)
    return y,result
def compare():
    a,ba=fight(False);b,bb=fight(True)
    print(ba,bb,flush=True)
    gap=np.zeros((sec(.5),2))
    reel('战斗预兆对照',np.vstack([taper(a,.01,.25),gap,taper(b,.01,.25)]),db(-3))
    first,bc=fight(True,.11,.95)
    result,bd=fight(True,.11,.95,.9,True)
    reel('震后追击对照',np.vstack([taper(b,.01,.25),gap,taper(first,.01,.25),gap,taper(result,.01,.25)]),db(-3))
    print('Pursuit',bc,bd)
    report={'unattenuated':ba,'duck':bb,'timed':bc,'short':bd}
    old=PRE/'初混节选.wav'
    if not old.exists() and len(sys.argv)>1:
        x,s=sf.read(Path(sys.argv[1])/'before.wav',frames=S*10)
        sf.write(old,x,S,subtype='PCM_16')
    if old.exists():
        x,s=sf.read(old);y=read('Warden',0,10)
        v=[]
        for z in (x,y):
            q=z*db(-21-loud(z))
            v.append(taper(q,.021,.45))
        report['reflection']=[[round(float(loud(z)),2),round(float(np.corrcoef(z.T)[0,1]),3),round(float(dB(peak(z))),2)] for z in v]
        reel('长混响对照',np.vstack([v[0],gap,v[1]]))
    (ROOT/'同场对照.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    return result
def cutscene(b):
    y=np.zeros((sec(82),2))
    bed(y,0,'Wind',.66,0,24,.31,1)
    bed(y,4,'Procession',.68,52,18,1.8,1.78)
    events(y,[(.25,'FarBell',.70),(3.34,'Coffin',.68),(5.52,'Walk1',.47),(6.12,'Walk2',.47),(6.73,'Walk4',.47),
        (7.3,'Walk3',.47),(8.1,'Chain',.92),(9.46,'Swing',.89),(10.30,'Quake',.8),
        (12.41,'Run1',.53),(12.72,'Run4',.53),(13.06,'Run3',.53),(13.36,'Run2',.53),(14.21,'CrackUp',.64,-.36),
        (18.58,'Winch',.64,.21),(20.81,'Bell',.53)])
    bed(y,13,'Vault',.56,1,10)
    bed(y,21,'Warden',.52,0,14,.18,.66)
    events(y,[(21.45,'Heave',.7,.21),(22.48,'EnemyAir',.57,.21),(22.63,'Block',.70),(23.51,'Sweep',.7,-.08),
        (23.95,'EnemyAir',.57),(24.1,'Parry',.84),(24.61,'Press',.58),(25.4,'Slam',.72),(25.4,'Glance1',.63),
        (26.45,'Switch',.49),(26.96,'Pass',.56),(27.29,'KnifeHit',.65),(27.69,'Chase',.60),(27.93,'Glance2',.63),
        (28.72,'Evade1',.58),(29.29,'Switch',.49),(29.94,'Star',.61,-.25),(31.15,'Sentinel',.7,.22),
        (31.64,'Burst',.76,-.25),(31.64,'Interrupt',.55,.2),(32.7,'Drink',.68),(33.52,'Bell',.58)])
    place(y,34.54,taper(b,.024,.14))
    events(y,[(40.64,'Victory',.78),(44.17,'Bury',.72)])
    bed(y,39.17,'Wind',.48,2,18,.42,2)
    events(y,[(47.5,'Release',.84),(48.3,'Kneel',.85),(49.46,'Fall',.77),(51.75,'Land',.96)])
    bed(y,55,'BlackSea',.62,4,26,2,1)
    bed(y,57,'Crossing',.68,0,11,1.4,1.82)
    events(y,[(58.71,'Walk1',.47),(59.28,'Walk3',.47),(59.85,'Walk4',.47),(60.42,'Walk2',.47),
        (60.98,'CrackDown',.72,-.36),(65.73,'Light',.63)])
    bed(y,66,'Gate',.68,29,16,.67,1.92)
    reel('从棺中到陵门',y,db(-2))
def weapons():
    y=np.zeros((sec(30),2))
    events(y,[(.24,'Walk1',.47),(.77,'Walk3',.47),(1.21,'Run1',.53),(1.49,'Run4',.53),(1.91,'Evade2',.58)])
    for i,(k,h,w) in enumerate([('Sword',.29,.14),('Knife',.145,.08),('Staff',.28,.12)]):
        for j in range(2):
            t=3+i*2.6+j*1.23
            events(y,[(t,k+'Draw',.47),(t+h-w,k+'Air',.56),(t+h,k+'Hit' if j else k+'Miss',.65 if j else .4)])
    events(y,[(11.2,'Heave',.7),(11.65,'Glance2',.63),(12.23,'EnemyAir',.57),(12.38,'Block',.7),
        (13.26,'Sweep',.7),(13.7,'EnemyAir',.57),(13.85,'Parry',.84),(15.12,'Borrow',.9),(16.96,'Press',.58),
        (17.75,'Slam',.72),(17.75,'Spend',.56),(17.75,'Break',.83),(19.05,'Execute',.85),
        (21.16,'Reap',.56),(22.51,'Stitch',.57),(23.52,'Halo',.71),(25.34,'Reclaim',.68),(27.37,'Death',.68)])
    reel('武器与攻防',y,db(-3))
def suite():
    # Same-level musical cuts with short, equal-power overlap
    parts=[('Vigil',19,13),('Procession',51,19),('Warden',0,20),('Unbound',46,24),('Crossing',22,17),('Gate',25,21.666)]
    y=np.zeros((sec(sum(r[-1] for r in parts)-len(parts)+1),2))
    at=0
    for k,t,d in parts:
        z=read(k,t,d)
        a=np.sqrt(taper(np.ones(len(z)),.065 if not at else 1,1 if k!='Gate' else .3))
        place(y,at,z*a[:,None],db(1))
        at+=d-1
    reel('第十三位抬棺人',y)
    pieces=[]
    for k in MUSIC[:-1]+BEDS:
        z=read(k)
        pieces.append(taper(np.vstack([z[-S*2:],z[:S*2]]),.31,.37))
    reel('八处循环',np.vstack(pieces))
if __name__=='__main__':cutscene(compare());weapons();suite()
