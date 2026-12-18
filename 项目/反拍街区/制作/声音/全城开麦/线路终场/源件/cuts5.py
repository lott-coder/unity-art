"""Compare the same releases when the warning channel is reassigned at its earliest legal edge."""
from show5 import *
def audit():
    # The two fronts from center leave at step 26, not 56.
    rows=[]
    t=26/60;u=t+18/60
    for old in (True,False):
        buf=blank(1.65)
        for k,at,deadline,g in [('FireSurgeRoll',0,t,.48),('SurgeGap',t,u,.48),('PrismGap',.0,18/60,.48)]:
            p=(P5/'修订前' if old else W5)/(k+'.wav')
            x=sf.read(p)[0];end=n(deadline-at)
            rows.append(dict(source='before' if old else 'now',key=k,length=len(x)/R,replaceAt=end/R,
               cutFrames=max(0,len(x)-end),margin_ms=(end-len(x))/48,levelAtEdge=float(dB(abs(x[end-1]).max())) if len(x)>=end else None))
            if k!='PrismGap':put(buf,at,x[:end],g)
        put(buf,u,small('WarnSurgeFlood'),.7)
        if old:y=buf
        else:y=np.concatenate([y,buf])
    report('换声边界',rows);print(rows)
    store('换声前后',y)
def compare():
    import pyloudnorm as loud
    rows=[];parts=[]
    for k in ('Anchor','Surge','Twin','Prism','Zero'):
        root=W5 if k in scores else HERE.parent/'母版'
        x=sum(sf.read(root/(k+post+'.wav'),frames=n(8.4))[0] for post in layers)
        x*=env(ts(8.4),.008,.21)[:,None]
        m=loud.Meter(R);before=m.integrated_loudness(x);x*=db(-20-before)
        rows.append(dict(name=k,original=before,matched=m.integrated_loudness(x),peak=tp(x)))
        parts.append(x)
    report('等响对照',rows);store('五场首领等响',np.concatenate(parts))
if __name__=='__main__':audit();compare()
