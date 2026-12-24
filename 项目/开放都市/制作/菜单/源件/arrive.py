from motion import *
# A Board-only unscaled clock. The person and the horizon travel independently.
seconds=.86
@lru_cache(None)
def fall():return PchipInterpolator([0,.13,.32,.51,.68,.84,1],[-1008,-901,-546,-155,-27,-3,0])
def plunge(t):
 u=min(1,t/seconds)
 d={}
 roll=1-between(u,.012,.88)
 d['Surface']=v(0,362-727*between(u,.018,.916),-180*roll,1+.094*sin(pi*roll))
 d['PortraitDive']=v(0,float(fall()(u)))
 d['Foam']=v(786,773-1402*u,10,1.48,alpha=.64*between(u,.17,.46)*(1-between(u,.53,.94)))
 # Text stays upright. The actual interactive bounds are never displaced by the entrance clip.
 d['FirstWord']=v(0,-36*(1-between(u,.39,.86)),0,1,alpha=between(u,.39,.7))
 d['StationTag']=v(alpha=between(u,.36,.65))
 d['Resume']=v(alpha=between(u,.51,.81))
 return d
