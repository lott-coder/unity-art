"""All instruments are made here. No soundfonts, sample packs or recorded records."""
from studio import *
def drums(kind):
    if kind in ('Kick','SubKick'):
        t=ts(.42)
        q=kind=='SubKick'
        ph=phase((49 if q else 54)+270*np.exp(-t/.0065)+38*np.exp(-t/.049))
        x=(np.sin(ph)+.18*np.sin(2*ph+.6)*np.exp(-t/.063))*dec(t,.14 if q else .099)
        x+=.4*noise(t,1300,6300)*dec(t,.0024,.00012)
        x+=.21*noise(t,105,530)*dec(t,.017)
        return unit(np.tanh(1.95*x))
    if kind in ('Snare','Rim','Clap'):
        t=ts(.345)
        if kind=='Clap':
            y=noise(t,750,7200)*dec(t,.052)*.55
            for dt in [0,.006,.012,.021]:
                y+=noise(t,960,3600)*np.exp(-np.maximum(0,t-dt)/.005)*(t>=dt)
            return unit(flt(np.tanh(1.4*y),660))
        r=kind=='Rim'
        hz=rand(321,336) if r else rand(184,195)
        p=phase(hz*(1+.52*np.exp(-t/.007)))
        y=(np.sin(p)+.41*np.sin(1.79*p)+.21*np.sin(3.16*p+.06))*dec(t,.037 if r else .052)
        y+=.49*noise(t,630,1840)*dec(t,.013)+.28*noise(t,4100,11500)*dec(t,.033)
        y+=(.16 if r else .68)*noise(t,1250,8380)*dec(t,.040,.003)
        return unit(flt(np.tanh(1.8*y),110,11800))
    if kind=='Conga':
        t=ts(.23);p=phase(315+147*np.exp(-t/.011))
        return unit((np.sin(p)+.6*np.sin(1.56*p)+.33*noise(t,630,4400))*dec(t,.044))
    op=kind in ('Open','Crash')
    t=ts(1.54 if kind=='Crash' else .52 if op else .126)
    z=sum(np.sign(np.sin(t*2*pi*f)) for f in (320.5,457.2,675.4,720,789,890,1130))
    y=flt(z*z/10,5950,13200)+.8*noise(t,6780,14000)+.25*noise(t,4200,5900)
    y+=.3*noise(t,9500,12600)*np.exp(-t/.012)
    x=y*dec(t,.357 if kind=='Crash' else .104 if op else rand(.012,.025),.007 if kind=='Shaker' else .0005)
    return unit(flt(x,4610,14400))

def patch(kind,m,d,g=1,end=None):
    h=freq(m); t=ts(d)
    if kind in ['Bass','Reese','Fret']:
        # fingered sub, parallel detuned treble and pluck
        hz=h*(1+.065*np.exp(-t/.009)+.0023*np.sin(32*t))
        if end!=None:hz=hz*2**(((end-m)/12)*np.clip((t-d+.093)/.075,0,1))
        p=phase(hz); q=kind=='Reese'
        bright=np.exp(-t/(.19 if q else .085))
        y=.83*np.sin(p)+.23*np.sin(2*p+.3)+bright*(.31*np.sin(3*p)+.15*np.sin(5*p))
        y+=.19*bright*noise(t,460,1950)*np.exp(-t/.018)
        if q:
            a=sig.sawtooth(p*2*.989)+sig.sawtooth(p*2*1.012)
            y+=.38*flt(a,90,620)*(.9+.33*np.cos(t*23.56))+.18*np.sin(3*p+.3*np.sin(t*19))
        if kind=='Fret':
            y+=.29*np.sin(4*p+np.sin(p*3)*bright)
        return np.tanh(y*1.56)*env(t,.004,.045)*np.exp(-t/(1.9 if q else .82))
    p=phase(h*(1+rand(-.001,.001)+.0029*np.sin(2*pi*t*rand(.71,1.24)+rand(0,6))+.00052*np.sin(t*49)))
    if kind in ['Keys','Bell','Chop']:
        c=kind=='Chop'
        mod=(1.56 if c else 1.1)*g*np.exp(-t/(.097 if c else .26))+.093
        x=np.sin(p+mod*np.sin(p*(2.003 if c else 1.001)))+.23*np.sin(2.0025*p+.92*mod)
        x+=.18*np.sin(3.997*p+.8)*np.exp(-t/.2)+.10*np.sin(p*6.96)*np.exp(-t/.072)
        x+=.18*np.sin(p*1.006)+.114*noise(t,1100,4260)*np.exp(-t/.01)
        if kind=='Bell':x=.65*np.sin(p+.7*np.sin(2.012*p)*np.exp(-t/.25))+.25*np.sin(p*3.02)*np.exp(-t/.34)
        return flt(np.tanh(x)*dec(t,.24 if c else 1.12,.002,.047),76,6200)
    if kind=='Pad':
        y=.5*sig.sawtooth(p*1.004,.37)+.75*sig.sawtooth(p*.995,.58)+.29*np.sin(p*2)
        return flt(y,135,1240)*env(t,.18,min(.45,d/3))
    if kind=='Clav':
        mod=2.1*np.exp(-t/.058)
        x=.52*np.sin(p+mod*np.sin(2*p))+.29*sig.sawtooth(p*.994,.75)+.18*noise(t,1200,4100)*np.exp(-t/.029)
        return flt(np.tanh(x*1.9),250,3850)*dec(t,.079,.001,.025)
    if kind in ['Horn','Bari','Stab']:
        growl=noise(t,0,92)
        k={'Horn':.041,'Bari':.067,'Stab':.022}[kind]
        ph=phase(h*(1.-.096*np.exp(-t/(k*.42))+.009*np.sin(32*t)*np.clip(t*4,0,1)+.003*growl))
        buzz=.69+.32*np.exp(-t/.153)+.04*growl
        if kind=='Bari':buzz*=.77
        y=np.sin(ph+buzz*np.sin(ph+.22)+.25*np.sin(2*ph+.29))
        y+=.49*sig.sawtooth(ph*1.003,.15)+.24*sig.sawtooth(ph*.996,.24)
        y+=.081*noise(t,720,4290)*(.38+np.exp(-t/.049))
        blare=flt(y,810,1750)
        y=np.tanh(1.24*(y+.62*blare))
        return flt(y,86,4500,3)*env(t,k*.4,min(d*.33,.09))*(.63+.39*np.exp(-t/.23))
    if kind in ('Lead','Wire'):
        glidein=1-.12*np.exp(-t/.022)
        ph=phase(h*(glidein+.011*np.sin(36*t)*np.clip(6*t,0,1)))
        z=np.sin(ph+.83*np.sin(ph*2)*np.exp(-t/.135))+.45*sig.sawtooth(ph*1.006,.58)
        if kind=='Wire':z+=.76*sig.sawtooth(ph*.991,.11)+.42*np.sin(ph*1.51)
        return flt(z,122,3100)*dec(t,.56,.012,.046)
    raise KeyError(kind)

def tuner(d):
    t=ts(d);w=t/d
    q=np.sin(phase(410+680*np.sin(3.8*w)**2+900*w))+np.sin(phase(850+4100*(1-w)**2))
    return unit((.15*q+noise(t,710,7900)*.58+noise(t,370,1750))*(.6+.5*np.sin(w*29)**3)*env(t,.006,.047))
