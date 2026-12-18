from studio import *
def begin(name,d,wide=False):
    seed(name);return np.zeros((sec(d),2) if wide else sec(d))
def put(y,t,x,v=1,p=0):
    place(y,t,taper(norm(x),.00018,min(.012,len(x)/S*.18)),v,p)
def air(d,lo,hi,a=.001,tau=.07,order=2):
    t=T(d)
    return noise(d,lo,hi,order)*ease(t/a)*np.exp(-t/tau)
def clink(f=1420,d=.135,rich=1,shimmer=False):
    y=T(d)*0
    for k,r in enumerate((1,1.43,1.97,2.38,2.974,4.17,5.52,6.06)):
        if f*r>14800:break
        y+=ring(d,f*r*u(.986,1.018),.0006,d*u(.13,.31)/(1+k*.18),f*.042,.003,u(0,6))*(1 if k==0 else rich)/(1+k*.3)
    if shimmer:y+=ring(d,f*1.008,.001,d*.25)*.75
    return norm(y)+air(d,2000,10600,.0002,.003)*1.4
def thud(d=.38,f=93,b=102):
    return (ring(d,f,.0018,d*.19,b,.016)+.46*ring(d,f*1.72,.001,d*.124,b*2,.007)
            +.58*air(d,f*.55,f*2.66,.002,d*.16)+.31*air(d,370,1770,.001,.016))
def grit(y,start,d,n,lo=400,hi=4400,g=.27,pan=0,spread=.24,dec=True):
    for i in range(n):
        w=u(0,1);dt=d*w;f=np.exp(u(np.log(lo),np.log(hi)));v=g*u(.18,1)*(1-.77*w if dec else 1)
        width=u(.014,.074)
        put(y,start+dt,air(width,.65*f,2*f,.00033,width*.135)+ring(width,f,.00045,width*.13)*.42,v,np.clip(pan+u(-spread,spread),-.96,.96))
def mail(y,at,n,span,g=.22,f=1950,p=0):
    for i in range(n):
        dt=u(0,span)
        put(y,at+dt,clink(f*u(.79,1.75),u(.042,.13)),g*u(.32,1)*(1-.64*dt/span),np.clip(p+u(-.13,.13),-.95,.95))
def steel(y,t,f,v,d=.46,p=0):
    put(y,t,clink(f,d,.96,True),v,p)
    put(y,t+.003,clink(f*1.597,d*.62),v*.72,p)
    put(y,t+.002,air(.075,580,8400,.00024,.008),v*1.25,p)
    put(y,t+.006,thud(.18,f*.22,100),v*.62,p)
def boom(y,t,g=1,k=1,p=0):
    put(y,t,thud(1.62,44*k,79),1.03*g,p)
    put(y,t+.018,air(1.83,34,114,.028,.44),.94*g,p)
    put(y,t+.014,air(.45,120,680,.003,.073),.61*g,p)
    put(y,t+.11,ring(1.51,62*k,.04,.37,18,.10),.28*g,p)
def whoosh(d,f,b=-.5,center=.54):
    t=T(d);r=t/d
    x=np.zeros_like(t)
    for pos,octave,a in [(center-.33,b*-1,.43),(center-.13,b*-.5,.73),(center,b*.2,1),(center+.2,b,.55),(center+.36,b*1.41,.22)]:
        fr=f*2**octave
        x+=noise(d,fr*.55,fr*2.1,3)*np.exp(-((r-pos)/.155)**2)*a
    x+=noise(d,f*1.5,min(14900,f*5.5))*np.exp(-((r-center)/.21)**2)*.34
    return taper(x,d*.14,d*.18)
def drag(d,f,up=.17):
    t=T(d);r=t/d;k=u(0,6)
    ph=2*np.pi*f*(t+up*t*r/2+.00023*np.sin(41*t+k)+.00012*np.sin(94*t)+.00046*np.sin(12*t))
    env1=.64+.28*np.sin(t*88+np.sin(15*t)*5)+.11*np.sin(112*t)
    y=noise(d,.57*f,2.9*f)*1.2
    for i in (1,1.16,1.83,2.72,3.48):
        if i*f<9500:y+=np.sin(i*ph+u(0,5))*.37/i**.35
    return taper(y*env1,d*.12,d*.27)
def note(y,t,f,g=1,d=1.3,p=0,rise=.009):
    # lit wick / glass, forked fifth, sparse sympathetic partials
    x=np.zeros(sec(d))
    for k,(ratio,v) in enumerate([(1,1),(1.004,.45),(2,.33),(2.998,.13),(4.146,.22),(6.97,.11)]):
        if ratio*f<13400:x+=v*ring(d,ratio*f,rise,d*.23/(1+.4*k),f*.014,.04,.55*k)
    put(y,t,x,g,p)
def bell(y,t,f,v,d=4,p=0,crack=0,soft=0):
    # hum, prime, tierce, quint, nominal. The crack splits the same modal pairs twice.
    base=[(.501,.79,.54),(1,1,.41),(1.193,.51,.28),(1.503,.28,.31),(2.004,.68,.31),
          (2.528,.34,.205),(2.974,.32,.18),(3.797,.29,.169),(4.178,.23,.136),(5.414,.18,.107),(6.762,.148,.099),(8.15,.14,.083),(10.22,.087,.074),(13.56,.06,.048)]
    x=np.zeros(sec(d))
    for i,(h,a,w) in enumerate(base):
        ff=h*f;rise=.004+soft*.056+.019/(h+1)
        atten=(1+soft*h)**-.94
        dif=(.0012+.0005*(i%4)) + crack*[.006,.013,.021,.008,.018][i%5]
        x+=a*atten*(ring(d,ff,rise,d*w,ff*.004,.045,i*.97)+.72*ring(d,ff*(1+dif),rise*1.21,d*w*.72,ff*.004,.045,i*.97))
    put(y,t,x,v,p)
    put(y,t,air(.124,134,1350,.003,.028),v*.35*(1-soft),p)
def export(y,name,pk=-9,wet=.26,rt=.68,drive=1.72,cutoff=31):
    x=cavity(y,rt,wet)
    return write(name,x,pk,None,drive,False,cutoff)
