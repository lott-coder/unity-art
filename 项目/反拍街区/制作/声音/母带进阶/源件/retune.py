from stress import *
def retune():
    out=[]
    for k in ['LyraBreach','BafflePulse','InkJet','AxleSlide','VoltRod','KiteDrop']:
        for factor in (1.,1.65,2.4,3.1):
            trialwave=warning(k,factor,False)
            levels=[];pks=[]
            for j,z in [(2,2),(4,0),(4,1),(10,1),(13,1),(6,0),(15,0)]:
                for delay in [-.024,0,.044]:
                    x,y,t=trial(k,j,z,delay,alarm=trialwave)
                    levels.append(signalmargin(x,y,t)['mono_1.5_4k']);pks.append(tp(x+y))
            x,y,t=trial(k,2,2,0,'Cut',trialwave)
            result=dict(key=k,partial=factor,minHead=min(levels),worstTP=max(pks),cut=signalmargin(x,y,t)['mono_1.5_4k'])
            print(k,factor,*[round(v,2) for v in list(result.values())[2:]],flush=True);out.append(result)
    tab(ROOT/'试配.csv',out)
if __name__=='__main__':retune()
