"""Read all three layers and the new daytime alerts on legacy music in production format."""
from show import *
from contextlib import ExitStack
def verify_routes():
    meters=[]
    for group in list(tunes)[:9]:
        with ExitStack() as stack:
            tracks=[stack.enter_context(sf.SoundFile(AUDIOS/(group+l+'.wav'))) for l in layers]
            assert len({len(t) for t in tracks})==1
            x=sum(t.read(dtype='float32') for t in tracks)*np.float32(.54)
            meters.append(dict(key=group,length=len(x)/R,tp4x=peak(x),mono=dB(rms(x.mean(1))/rms(x)),samplePeak=dB(np.max(np.abs(x)))))
            del x
        print(meters[-1],flush=True)
    csvout('满轨整曲',meters)
def former():
    groups={'Street':['Street','Heat','Hype'],**{k:[k+l for l in layers] for k in ('Tide','Sky','Merge','Ascent')}}
    data=[];ss=[]
    for j,group in enumerate(groups):
        for i,q in enumerate([0.0,9.84,48.304]):
            x=sum(sf.read(AUDIOS/(k+'.wav'),start=n(q),frames=n(2.1))[0] for k in groups[group])*.54
            for pre in ['SkipWheel','SkipReturn','FlagPress']:
                alarm=mix(blank(.45),[(.09,'Warn'+pre,.7)])
                for k in (0,2,3,5,8,9,10):
                    m,g,extra=matrix[k]
                    b=mix(x[:n(.45)].copy(),[(.09,m,g),(.09,'RankS',.42)]+[(.09,t,.45 if t=='Launch' else .3) for t in extra])
                    data.append(dict(group=group,at=q,key=pre,move=m,tp4x=tp(alarm+b),**signalmargin(alarm,b,.09)))
            if i==1:
                seq=shift(.08,chain(True) if not j%2 else danger('FlagPress'))
                seq+=shift(.08,ultimate(['Drive','Bat','Rin'][j%3]))
                ss.append(mix(x,seq)*env(ts(2.1),.012,.15)[:,None])
    csvout('夜城新敌',data);sample('夜城新敌',np.concatenate(ss))
    print(len(data),max(v['tp4x'] for v in data),min(data,key=lambda v:v['mono_1.5_4k']),flush=True)
def impact():
    out=[]
    for k,b in [('Hammer',5),('HammerFull',5),('BatCharge',7),('BatFull',7),('BatPerfect',7),('BatFullSweet',7)]:
        x=mix(blank(.84),[(0,k,1)])
        x*=db(-19-pyln.Meter(R).integrated_loudness(x))
        band=flt(x,45,160)
        r=800*b
        out.append(dict(key=k,length=b,start=dB(rms(band[:960])),hold=dB(rms(band[960:r])),post=dB(rms(band[r:r+4800])),top=dB(rms(flt(x[:960],1300,5500)))))
    csvout('停帧与随挥',out);print(out,flush=True)
if __name__=='__main__':impact();former();verify_routes()
