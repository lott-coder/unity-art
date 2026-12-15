"""Offline listening prints and stress comparison. No runtime logic."""
from audit import *
from functools import lru_cache
P=ROOT/'试听'
@lru_cache(maxsize=60)
def sample(k):return sf.read(lib/(k+'.wav'),dtype='float32')[0]
def bed(x,k,at,offset,d,g,fade=.55):
    y=sample(k)
    z=np.r_[y,y][n(offset):n(offset)+n(d)]
    t=tme(d)
    add(x,at,z*(atk(t,fade)*end(t,fade))[:,None],g)
def shots(x,events):
    for at,k,g in events:add(x,at,sample(k),g)
def export(name,x,boost=True):
    peak=measure(x)
    print(name,round(peak,3),'dBTP raw')
    if boost:x=x*amp(min(-2.35-peak,-17-M.integrated_loudness(x)))
    sf.write(P/(name+'.wav'),x,SR,subtype='PCM_16')
def scene():
    x=stereo(58)
    bed(x,'Day',0,2.7,9,.84)
    bed(x,'Travel',2.87,6.87,9,.49)
    bed(x,'Night',8,1.58,13,.91)
    shots(x,[(4.31,'Jump',.58),(4.75,'Land',.6),(5.9,'Discover',.49),(7.81,'ToNight',.68),
             (12.64,'Lamp1',.69),(14.21,'Lamp2',.69),(16.088,'Lamp',.72)])
    bed(x,'Wreck',19.35,4.18,16.44,.92)
    shots(x,[(19.75,'Oar',.57)])
    add(x,24.5,fight()[:n(10.2)],.84)
    shots(x,[(34.38,'Learn',.51)])
    bed(x,'Day',36.6,12,21.4,.42)
    shots(x,[(36.2,'Hidden',.74),(46.46,'Reunion',.78)])
    export('灯照归人',x)
def fight():
    x=stereo(10.2)
    bed(x,'Battle',0,30.1,9.38,.43,.242)
    events=[(.38,'Warning',.88),(.57,'Light',.67),(.57,'Touch',.56),(.81,'Light2',.67),(.81,'Touch2',.56),
            (1.18,'Hurt',.855),(1.7,'Gather',.72),(1.96,'Warning',.88),(2.18,'Light3',.67),(2.18,'Touch3',.56),
            (2.44,'Switch',.59),(2.44,'Heavy',.65),(2.44,'Break',.821),(2.478,'Warning',.88),
            (3.16,'Jump',.6),(3.6,'Land',.65),(3.76,'Oar',.52),(4.16,'Light',.67),(4.16,'Touch2',.56),
            (4.42,'Light2',.67),(4.42,'Touch',.56),(4.475,'Warning',.88),(4.7,'Light3',.67),(4.7,'Break',.81),
            (5.39,'Switch',.6),(5.39,'Heavy',.66),(5.39,'Touch3',.56),(5.88,'Switch',.6),(5.88,'Light',.64),
            (5.88,'Touch',.56),(6.13,'Light2',.66),(6.13,'Touch2',.56),(6.14,'Warning',.88),
            (6.49,'Finish',.77),(6.49,'Break',.71),(7.76,'Victory',.63)]
    shots(x,events)
    with open(ROOT/'群战排时.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['s','cue','gain']);w.writerows(events)
    return x
def ab():
    # Five targets, same clip, same phase, same trigger. Only multiplicity changes.
    results=[]
    for count in (5,1):
        x=stereo(4.2)
        bed(x,'Battle',0,7.41,4.2,.43,.13)
        bed(x,'Wreck',0,2.54,4.2,.46,.13)
        for at,k,g in [(.547,'Touch',.56),(1.632,'Break',.82),(2.79,'Break',.71)]:
            add(x,at,sample('Finish' if at==2.79 else 'Heavy'),.71 if at==2.79 else .65)
            add(x,at,sample(k),count*g)
        y=stereo(4.2)
        for at in (.564,1.671,2.811):add(y,at,sample('Warning'),.88)
        m=x.mean(1);h=y.mean(1)
        ratios=[]
        for at in (.564,1.671,2.811):
            j=n(at); sl=slice(j,j+n(.12))
            ratios.append(round(db(rms(h[sl])/rms(m[sl])),2))
        q=x+y
        print(count,round(measure(q),3),ratios)
        results.append((count,q,measure(q),ratios))
    with open(ROOT/'同拍对照.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['instances','dBTP4x','Warning-Touch','Warning-Break','Warning-Finish+Break'])
        for c,_,p,r in results:w.writerow([c,round(p,3),*r])
    # Exact same attenuation for both so unsafe unmerged audio can be compared.
    z=np.r_[results[0][1],stereo(.55),results[1][1]];export('五人同拍对照',z)
def buttons():
    x=stereo(16.5)
    shots(x,[(0,'Menu',.72),(.38,'Back',.72),(.94,'Step',.8),(1.15,'Step2',.8),(1.36,'Step3',.8),
       (1.69,'Jump',.65),(2.13,'Land',.75),(2.7,'Light',.72),(2.96,'Light2',.72),(3.22,'Light3',.72),
       (3.7,'Switch',.61),(3.848,'Heavy',.71),(4.58,'Touch',.68),(4.84,'Touch2',.68),(5.1,'Touch3',.68),
       (5.49,'Hurt',.74),(6.07,'Break',.78),(6.91,'Warning',.78),(7.42,'Gather',.71),(8.35,'Oar',.63),
       (9,'Finish',.73),(10.5,'Discover',.63),(12.28,'Learn',.67),(14.4,'ToDay',.61)])
    export('掌中声',x)
if __name__=='__main__':
    export('五面潮群战',fight());ab();scene();buttons()

