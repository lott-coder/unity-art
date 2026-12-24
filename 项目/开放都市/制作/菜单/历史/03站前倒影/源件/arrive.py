from motion import *
# One automatic pass on Board. It affects only the reflected street, wave
# and foam layers. Tabs and buttons remain available during entry.
seconds=.64
@lru_cache(None)
def rise():
 return PchipInterpolator([0,.08,.21,.42,.64,1],[25,2,-204,-884,-1378,-1610])
def plunge(t):
 u=t/seconds
 d={}; crest=1-between(u,.55,.72)
 d['Plunge']=v(0,float(rise()(u)),-12+12*u,1.21,1.31,crest)
 d['Sunburst']=v(72-313*u,float(rise()(u))*.71,-12+12*u,1.47-1.19*u,1.52-1.27*u,crest)
 splash=between(u,.09,.25)*(1-between(u,.34,.72))
 d['Break']=v(820,502-324*between(u,.2,.8),-8,.2+2.45*between(u,.115,.627),.23+2.5*between(u,.18,.53),splash)
 d['Foam']=v(470,830-2100*u,25,2.2,alpha=between(u,.12,.33)*(1-between(u,.62,.96)))
 d['Whitecap']=v(777,931-1136*between(u,.07,.81),-1-9*u,1.19,.94,splash)
 d['Surface']=v(-90*(1-between(u,.05,.88)),(556*(1-between(u,.015,.675))-31*between(u,.5,.68)*(1-between(u,.7,.95))),-13*(1-between(u,.055,.72)),1+.2*(1-between(u,.07,.8)))
 return d
