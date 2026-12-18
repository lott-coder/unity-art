"""No limiter. Freeze everything except warning partials to isolate masking."""
from qc import *
from stage import warning
import functools
singles=[
('AQuake',.65,10,'Launch'),('AMeteor',.58,36,''),('MReel',.58,38,'Beat2Sweet'),('MSteal',.58,39,'BeatPrep'),
('MArcSweet',.65,14,'BeatSweet'),('RBladeFull',.65,32,'BladeChargeRelease'),('RGunFull',.65,32,'GunVolley'),
('RBridgeGun',.58,33,'GunVolley'),('ACrush3',.65,42,'Launch'),('AMatrix5',.65,42,''),
('MTriple2',.51,18,'MTripleOpen'),('MTriple3Sweet',.65,42,''),('MStars2Sweet',.51,18,''),('MStars3Sweet',.65,42,''),
('RFlash4',.65,42,''),('RGrid5',.65,42,''),('BladeLU',.58,26,''),('GunLU',.58,27,'GunVolley')]
@lru_cache(240)
def backing(g,j,z,solo=.27,layer=.24):
    move,gain,disc,extra=singles[j]
    t=.084;x=full(g,.439,[.46,19.827,54.116][z]+j*.746)
    e=[(t,move,gain),(t,normal(disc),solo),(t,master(disc),layer),(t,'RankS',.42)]
    if extra:e.append((t,extra,.45 if extra=='Launch' else .26 if extra=='GunVolley' else .33))
    return mix(x,e)
def song(k,z):
    p=haz[k][1]
    if p in groups:return p
    return ('Tide','Merge','Carnival')[z] if p in ('Ink','Axle') else ('Skyrail','Dawn','Carnival')[z]
def trial(k,j,z,shift=0,other='',alarm=None):
    target=.084+shift
    x=backing(song(k,z),j,z).copy()
    if other:mix(x,[(.084,'Warn'+other,.4)])
    y=mix(blank(.439),[(target,'Warn'+k if alarm is None else alarm,.40 if other else .70)])
    return y,x,target
def compare(label):
    a=[];b=[]
    for k in haz:
        for j,t in enumerate(singles):
            for z in range(3):
                for off in [-.024,0,.017,.044]:
                    x,y,at=trial(k,j,z,off)
                    a.append(dict(key=k,hit=t[0],disc=t[2],pos=z,delay=off,peak=tp(x+y),**signalmargin(x,y,at)))
    for k in list(haz)[:4]:
        for other in [*list(haz)[:4],'Cut','SkipWheel','FlagPress','AnchorHook']:
            if other==k:continue
            for j in [2,6,9,10,13,15]:
                for off in [-.029,0,.042]:
                    x,y,at=trial(k,j,j%3,off,other)
                    b.append(dict(key=k,other=other,hit=singles[j][0],pos=j%3,delay=off,peak=tp(x+y),**signalmargin(x,y,at)))
    for k,group in [('单危险',a),('双危险',b)]:
        dest=ROOT if not label else D/'调整前'
        dest.mkdir(exist_ok=True);tab(dest/(k+'.csv'),group)
        print(k,len(group),'peaks',max(group,key=lambda r:r['peak']),'weakest',min(group,key=lambda r:r['mono_1.5_4k']),flush=True)
        for key in dict.fromkeys(x['key'] for x in group):
            sub=[e for e in group if e['key']==key]
            print(key,round(min(x['mono_1.5_4k'] for x in sub),3),round(max(x['peak'] for x in sub),3))
def polys():
    results=[];samples=[]
    for j,(move,gain,disc,extra) in enumerate(singles):
        for z in [1,2,3,5]:
            g='Volt' if j%2 else 'Lyra';at=.176
            extraIDs=[disc]+[q for q in (18,43,19,20,24,21) if q!=disc][:z-1]
            for scaled in [False,True]:
                x=full(g,.701,12.4+j*.611)
                y=blank(.701)
                e=[(at,move,gain),(at,'RankS',.42),(at,'Launch',.45)]
                if extra and extra!='Launch':e.append((at,extra,.33))
                ratio=1/z**.7 if scaled else 1
                for i in extraIDs:e.extend([(at,normal(i),.27*ratio),(at,master(i),.24*ratio)])
                mix(x,e);mix(y,[(at,'Warn'+('VoltDive' if g=='Volt' else 'LyraWell'),.7)])
                results.append(dict(key=move,records=z,scale=ratio,peak=tp(x+y),**signalmargin(y,x,at)))
                if j==15 and z==5:samples.append((x+y)*env(ts(.701),.034,.117)[:,None])
    tab(ROOT/'同拍多盘.csv',results);demo('五盘并发',np.vstack(samples))
    print('scaled',max(x['peak'] for x in results if x['scale']<1),'unity',max(x['peak'] for x in results if x['scale']==1))
if __name__=='__main__':compare('pre' in sys.argv);polys()
