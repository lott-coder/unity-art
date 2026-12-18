"""Check entire loops at their mixer weights and print the real PCM seam on either side."""
from show7 import *
def test():
    rows=[];output=[]
    for k,d in [('Ascent',100),('Zero',122.88),('Crown',120)]:
        paths=[(base/(k+l+'.wav')) for l in layers]
        assert all(sf.info(p).frames==n(d) for p in paths)
        x=blank(d)
        for name,p in zip(('base','heat','peak'),paths):
            x+=sf.read(p)[0]*.54
            peak=max(tp(x[max(0,i-48):i+R*3+48]) for i in range(0,len(x),R*3))
            z=np.concatenate((x[-n(1.33):],x[:n(1.33)]))
            output.append(z*env(ts(2.66),.026,.088)[:,None])
            margin=abs(x[-1]-x[0]).max()/np.quantile(abs(np.diff(z[n(1.23):n(1.43)],axis=0)),.999)
            rows.append(dict(group=k,layers=name,frames=len(x),peak=peak,seamP999=margin,monoDelta=dB(rms(x.mean(1))/rms(x))))
    write('全曲三档',rows)
    store('三组九次接缝',np.concatenate(output))
    print('max peak',max(a['peak'] for a in rows),'max seam',max(a['seamP999'] for a in rows))
if __name__=='__main__':test()
