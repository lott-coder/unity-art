"""Hold the music and impact at the worst measured two-warning sample."""
from probe import *
if __name__=='__main__':
    x=[]
    for delta in [None,0,.042]:
        at=.249;d=1.4;pos=20.62+10*.87-.2
        bg=along('Bazaar',d,pos)
        events=[(at,'Duet4',.65),(at,'RankS',.42),(at,'ProcEncoreShow',.30),(at,'WarnSkipWheel',.4)]
        if delta is not None:events.append((at+delta,'WarnCut',.4))
        y=mix(bg,events)*env(ts(d),.024,.13)[:,None]
        x.append(y)
    sample('双警错位',np.concatenate(x))
