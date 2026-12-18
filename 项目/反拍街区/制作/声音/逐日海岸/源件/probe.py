"""Fixed onset pressure tests. Relative gains from the project; no limiter inserted."""
from verify import *
from hazards import moves,warning
from places import discs
from functools import lru_cache
@lru_cache(160)
def snd(k):return load(k)
def mix(x,seq):
    for at,k,g in seq:put(x,at,snd(k) if isinstance(k,str) else k,g)
    return x
def shift(t,seq):return [(t+at,k,v) for at,k,v in seq]
def sample(nm,x):
    level=min(1,.859/abs(x).max())
    save(P/(nm+'.wav'),x*level)
    print(nm,len(x)/R,round(dB(abs(x).max()),3),level,flush=True)
matrix=[
('HammerFull',.65,['ProcKickDrum']),
('DriveFull',.65,['ProcKickDrum','ProcAmplifier']),
('BatFullSweet',.65,['ProcAmplifier']),
('BatAlt',.58,['Beat2Sweet','ProcChainScore','Launch']),
('BladeReturn',.58,['ProcQuickClip','Launch']),
('GunReturn',.58,['ProcTracer','ProcQuickClip','Launch']),
('BladeLU',.61,['ProcRoundDance']),
('GunU',.65,['ProcSheath']),
('Circle5',.65,['Launch']),
('NinthSweet',.65,['ProcOutfield']),
('Duet4',.65,['ProcEncoreShow']),
('HammerArmor',.54,[])]
def clash(k,j,pos,delay,warn=None):
    hit,gain,extra=matrix[j]
    bg=along('Helio' if k.startswith('Helio') else ['Dawn','Bazaar','Carnival'][pos],.338,[0,20.62,69.716][pos]+j*.87)
    when=.049+delay
    others=mix(bg,[(when,hit,gain),(when,'RankS',.42)]+[(when,u,.45 if u=='Launch' else .3) for u in extra])
    alarm=mix(blank(.338),[(.049,'Warn'+k if warn is None else warn,.70)])
    return alarm,others
def run():
    data=[]
    for k in moves:
        for j,(h,_,_) in enumerate(matrix):
            for pos in range(3):
                for delay in [-.019,0,.013,.051]:
                    a,b=clash(k,j,pos,delay)
                    data.append(dict(key=k,hit=h,position=pos,delay=delay,peak=tp(a+b),**signalmargin(a,b,.049)))
        sub=[r for r in data if r['key']==k]
        print(k,'peak',round(max(x['peak'] for x in sub),3),'min',min(sub,key=lambda r:r['mono_1.5_4k']),flush=True)
    csvout('同场压力',data)
    print('hot',max(data,key=lambda r:r['peak']),'over',sum(r['peak']>=0 for r in data))
def concurrent():
    data=[]
    for i,k in enumerate(['SkipWheel','SkipReturn','FlagPress']):
        for h in ['FlagPress','SkipWheel','SkipReturn','Hook','Cut','AnchorHook','TwinWave']:
            if k==h:continue
            for delay in (-.03,0,.042):
                for j in (1,3,5,9,10):
                    a,b=clash(k,j,j%3,.0)
                    c=mix(blank(.338),[(.049+delay,'Warn'+h,.4)])
                    a*=.4/.7
                    data.append(dict(warn=k,other=h,delta=delay,move=matrix[j][0],peak=tp(a+b+c),**signalmargin(a,b+c,.049)))
    csvout('双危险实测',data)
    print('two dangers',len(data),'max',max(r['peak'] for r in data),'min',min(r['mono_1.5_4k'] for r in data))
if __name__=='__main__':run();concurrent()

