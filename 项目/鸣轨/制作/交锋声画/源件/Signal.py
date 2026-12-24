"""RailImpact. Sample-free master, 48 kHz. python Signal.py <Audio>"""
from pathlib import Path
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from numpy import sin,cos,pi,exp
out=Path(sys.argv[1])
sr=48000
rng=np.random.default_rng(12114)
def clock(length):
    global t
    t=np.arange(round(sr*length))/sr
def filt(y,lo,hi):
    return sosfilt(butter(3,[lo,hi],btype='bandpass',fs=sr,output='sos'),y)
def air(lo,hi):
    y=filt(rng.normal(size=len(t)),lo,hi)
    return y/y.std()
def env(at,dec,rise=.00035):
    x=np.maximum(t-at,0)
    return (1-exp(-x/rise))*exp(-x/dec)
def ding(freq,dec,at=0,rise=.00045,slide=0,tau=.016):
    x=t-at
    return env(at,dec,rise)*sin(2*pi*(freq*x+slide*tau*(1-exp(-np.maximum(x,0)/tau))))
def room(y,level=.17):
    z=y.copy()
    for s,k in [(11,.7),(23,-.42),(31,.39),(41,-.26),(58,.2),(85,-.12),(102,.075)]:
        i=round(sr*s*.001)
        if i<len(t):z[i:]+=y[:-i]*k*level
    return z
def save(name,y,peak):
    y=filt(y,38,15900)
    y=room(y)
    y*=np.minimum(1,(t[-1]-t)/.015)
    y=y/np.max(abs(y))*peak*.63
    sf.write(out/('Rail'+name+'.wav'),y,sr,subtype='PCM_16')
def ring(hz,dec,at=0):
    return sum(vol*ding(hz*m,dec/d,at,.00032) for m,vol,d in [(1,.68,1),(1.019,.29,1.2),(1.81,.54,1.9),(2.73,.41,1.5),(3.89,.27,1.7),(5.47,.22,2),(6.52,.17,2.7)])
def glove():
    who='Jin'
    for move in ['Light','Heavy','Air']:
        heavy=move=='Heavy'
        drop=move=='Air'
        light=move=='Light'
        delay=.044 if light else .051 if heavy else .047
        key=who+move
        clock(delay+(.106 if light else .16))
        # Leading edge of a glove.
        def gust(at,width):
            return exp(-((t-at)/width)**2)*np.minimum(t/.008,1)
        y=.77*air(115,360)*gust(delay*.86,delay*.54)
        y+=.44*air(410,1220)*gust(delay*.81,.039+.027*heavy)
        y+=.25*air(1100,4100)*gust(delay*.62,.022+.034*heavy)
        y+=.89*air(76,185)*gust(delay,.036)
        y+=.34*air(530,1700)*gust(.48*delay,.016)
        if drop:y+=.74*air(175,390)*gust(delay+.003,.041)+.36*air(1640,4600)*gust(delay*.42,.024)
        save('Swing'+key,np.tanh(y*.64),.239 if light else .303)
        clock(.235 if light else .425 if heavy else .31)
        # Crack, brief compression, torn fibres and damped weight. Heavy has a second push.
        A=.012 if light else .016
        y=1.34*air(2240,9500)*env(0,.0049)+1.1*air(540,3300)*env(.001,.010)
        for i in range(7 if not light else 4):
            y+=rng.uniform(.24,.64)*air(1000,7400)*env(.004+i*.0028,.002)
        y+=1.52*ding(109 if light else 68 if heavy else 79,.028 if light else .062,.002,.00065,241,.013)
        y+=.86*air(118,378)*env(.003,.022 if light else .037)
        y+=.47*air(370,1090)*env(.012,.018 if light else .038,.003)
        y+=.86*ding(188,.035,.003,.001,385,.009)+.64*air(390,1840)*env(.009,.017)
        y+=.41*air(1330,4800)*env(.012,.009)
        if heavy:
            y*=1-.81*exp(-((t-.029)/.009)**2)
            y+=1.06*ding(53,.065,.039,.003,118,.022)+.51*air(106,580)*env(.038,.052,.0015)
            y+=.42*air(1500,4700)*env(.039,.033,.002)
            for i in range(10):
                y+=.17*air(1700,6500)*env(.05+.009*i+rng.uniform(-.003,.003),.003)
        if drop:
            y+=1.23*ding(57,.059,.017,.001,210,.025)+.39*air(189,790)*env(.023,.036)
        save('Hit'+key,np.tanh(y*.91),.465 if light else .586 if heavy else .53)
glove()
# Single-edge sword. Pitch tracks through the pass. The strike has a separate short, bright edge.
rng=np.random.default_rng(72022)
for move in ['Light','Heavy','Air']:
    heavy=move=='Heavy'
    drop=move=='Air'
    light=move=='Light'
    clock(.150 if light else .211 if heavy else .207)
    def sweep(at,width):
        return exp(-((t-at)/width)**2)*np.minimum(t/.006,1)
    fall=np.tanh((.041-t)/(.017 if drop else .023))
    hz=(2170 if drop else 1530 if heavy else 1950)+(1350 if drop else 870)*fall+air(30,310)*113
    phi=2*pi*np.cumsum(hz)/sr
    y=(.51*sin(phi)+.21*sin(phi*1.948)+.47*air(2600,7600))*sweep(.036,.016 if light else .028)
    y+=.48*air(940,2300)*sweep(.043,.019 if light else .034)
    y+=.28*air(4400,11900)*sweep(.023,.014)
    y+=(.73 if heavy or drop else .44)*air(255,850)*sweep(.052,.022 if light else .036)
    if heavy:y+=.31*air(710,1470)*sweep(.069,.028)
    if drop:y+=.61*air(135,470)*sweep(.069,.021)
    save('SwingXi'+move,np.tanh(y*.82),.28 if light else .326)
    clock(.235 if light else .425 if heavy else .31)
    # Dry slicing snap and two inharmonic edge bands, no long metallic body resonance.
    lead=2628 if light else 1670 if heavy else 2130
    d=.016 if light else .027 if heavy else .021
    y=.93*air(3520,12500)*env(0,.004)+.75*air(1180,4600)*env(.001,.008)
    y+=.86*ding(lead,d,.0001,.00017,462,.004)+.66*ding(lead*1.532,d*.83,.001,.0002)
    y+=.47*ding(lead*2.308,.014,.002,.00023,761,.009)
    y+=.86*air(510,1680)*env(.003,.012 if light else .024)
    y+=.84*air(168,590)*env(.005,.017 if light else .033)
    y+=.46*air(2000,6900)*env(.006,.013 if light else .022,.002)
    if heavy:
        y*=1-.86*exp(-((t-.024)/.007)**2)
        y+=.76*air(630,1960)*env(.03,.023,.001)+.48*air(2060,7320)*env(.029,.011)
        y+=.83*air(88,335)*env(.033,.044,.003)+.36*ding(113,.034,.03,.002,138,.019)
    if drop:y+=.75*ding(123,.031,.009,.001,768,.018)+.56*air(182,570)*env(.019,.023)
    # Thin sliding edge. Inharmonic convergence cuts off before the next cue.
    edge=env(.002,.023 if light else .036,.0025)
    freq=(2130 if light else 1520 if heavy else 1890)
    sweep_phase=2*pi*(freq*t+(.9 if drop else .42)*freq*.021*(1-exp(-t/.021)))
    y+=edge*(.86*sin(sweep_phase)+.49*sin(sweep_phase*1.72)+.38*air(3400,6700))
    y+=.45*ding(freq*1.09,.026 if light else .033,.007,.002,65,.023)
    save('HitXi'+move,np.tanh(y*.95),.433 if light else .556 if heavy else .492)
# Keep common cue noise streams bit-identical across weapon revisions.
rng.bit_generator.state={'bit_generator':'PCG64','state':{'state':23628463939893754226256413526718542591,'inc':264286563325777327411923237750488365875},'has_uint32':0,'uinteger':0}
clock(.265)
y=.88*air(760,5600)*env(0,.006)+.65*air(290,1330)*env(.002,.013)
y+=ring(1445,.036)+.48*ring(2180,.026,.009)+.54*ring(1928,.034,.046)
save('HitGuard',np.tanh(y),.415)
# Signal relay cues and short, overdriven electrical fifths
def bell(hz,at,d):
    return sum(v*ding(hz*m,d/(1+m*.17),at,.0018) for m,v in [(1,1),(2.007,.32),(2.997,.23),(4.056,.18),(5.4,.1)])
def chord(hz,at,d):
    p=sum(ding(hz*m,d,at,.002,4,.009) for m in [1,1.008,1.498,2,3.01])
    return filt(np.tanh(p*2.1)*env(at,d,.001),88,2850)
clock(.69)
save('Start',.49*bell(587.33,0,.082)+.7*bell(880,.115,.14)+.66*chord(146.83,.112,.112)+.35*air(580,4500)*env(.113,.021)+.7*ding(86,.047,.11,.001,260),.408)
clock(.589)
save('KO',.79*bell(880,.159,.06)+.82*bell(440,.244,.087)+.47*air(280,1550)*env(.033,.066,.006)+.7*ring(388,.122,.055)+.67*ding(49,.105,.048,.002,160,.04)+.56*chord(73.42,.053,.096),.34)
clock(.91)
save('Result',.53*bell(880,0,.086)+.51*bell(659.25,.109,.095)+.67*bell(587.33,.221,.16)+.52*chord(73.42,.22,.167)+.37*chord(110,0,.061),.387)
# One periodic stereo bed. Wind through cables, receding rail whine, distant thunder.
clock(16)
w=2*pi*t/16
def wind(lo,hi):
    # Use a circular spectral window for a continuous loop across sample zero.
    f=np.fft.rfftfreq(len(t),1/sr)
    a=np.fft.rfft(rng.normal(size=len(t)))
    b=np.fft.irfft(a*exp(-((f-(lo+hi)/2)/((hi-lo)*.47))**2)*(f>39))
    return b/b.std()
bed=.35*wind(80,337)*(.65+.24*sin(w)+.11*cos(3*w))
bed+=.24*wind(280,1040)*(.63+.14*sin(2*w)+.21*sin(w-.6))
bed+=.13*wind(1260,3680)*(.5+.22*sin(w)+.14*sin(4*w))
bed+=.15*sin(2*pi*146.875*t+.73*sin(3*w))+.056*sin(2*pi*292*t+2*sin(w))
bed+=.072*sin(2*pi*657*t+14*sin(w))*(.51+.46*cos(w+1))
bed+=.78*wind(43,105)*exp(-((t-10)/2.17)**2)*(.62+.21*cos(9*w)+.17*sin(13*w))
channels=[]
for ch in range(2):
    y=bed+.153*wind(235,1280)+.066*wind(2450,5800)
    y+=.04*sin(2*pi*1101*t+4*sin(2*w)+ch)*(.51+.46*cos(w-.43))
    channels.append(y)
z=np.stack(channels,axis=1)
sf.write(out/'RailPlatform.wav',z/abs(z).max()*.139*.63,sr,subtype='PCM_16')



