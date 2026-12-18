"""Check alignment of the short add-on clicks. Use whole-stereo polarity only."""
from stress import *
import itertools
def test():
    out=[];q=[14,18,43,19,20,32];members=list(itertools.product([1,-1],repeat=len(q)))
    v=np.zeros((len(members),len(singles),3))
    for j,(move,gain,disc,extra) in enumerate(singles):
        g='Volt' if j%2 else 'Lyra';at=.176
        x=full(g,.701,12.4+j*.611)
        e=[(at,move,gain),(at,'RankS',.42),(at,'Launch',.45),(at,'Warn'+('VoltDive' if g=='Volt' else 'LyraWell'),.7)]
        if extra and extra!='Launch':e.append((at,extra,.33))
        y=mix(x,e)[n(at):n(at+.152)]
        order=[disc]+[i for i in (18,43,19,20,24) if i!=disc][:4]
        base=np.array([mix(blank(.152),[(0,normal(i),.27)]) for i in order])
        layers0=np.array([mix(blank(.152),[(0,master(i),.24)]) for i in order])
        for h,s in enumerate(members):
            z=np.cumsum(base+np.array([s[q.index(i)] if i in q else 1 for i in order])[:,None,None]*layers0,axis=0)
            v[h,j,:]=np.max(abs(y+z[[1,2,4]]),axis=(1,2))
    for h,s in enumerate(members):
        out.append(dict(invert=' '.join(str(i) for a,i in zip(s,q) if a<0),n=sum(a<0 for a in s),peak=dB(np.max(v[h])),bat=dB(np.max(v[h,4]))))
    tab(ROOT/'短脉冲排查.csv',out)
    for i in sorted(out,key=lambda z:(z['peak']+.022*z['n']))[:6]:print(i)
if __name__=='__main__':test()
