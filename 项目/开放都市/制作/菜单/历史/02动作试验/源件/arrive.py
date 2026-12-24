from motion import *
# Child of Board, opening once per activation, independent of the page clock. Only touches the still's own entrance layers.
seconds=.76
def plunge(t):
 u=t/seconds
 d={}; r=between(u,.025,.696); idx=min(14,max(0,round(r*14)))
 frame=f'In{idx:02d}'; g=keyframes[frame];d['_frame']=frame
 # 3D first. Enter from overhead, skid through the light and roll into the close-up
 position=PchipInterpolator([0,.20,.37,.49,.64,.70,1],[(801,-220,2.8),(845,141,3.61),(942,354,4.20),(1152,372,5.3),(1380,241,9),(1414,163,10.6),(1417,128,10.6)])(min(1,u))
 x,y,k=position;cx,cy=g['center'];z=g['r']*k/304
 ox,oy,w,h,*_=layoutArt[0]
 d['Descent']=v(x+cx*k-ox-w/2,y+cy*k-oy-h/2,0,z,alpha=float(u<.697))
 d['PortraitDive']=v(0,35*(1-between(u,.70,1)),6*(1-between(u,.692,.955)),.92+.107*between(u,.658,.83)-.027*between(u,.83,1),alpha=float(u>=.697))
 splash=between(u,.15,.41)*(1-between(u,.44,.812))
 d['Break']=v(-223,-384-140*between(u,.2,.8),-8,.2+1.8*between(u,.165,.637),.16+1.56*between(u,.18,.56),splash)
 d['Foam']=v(-336,-365-359*u,25,1.67,alpha=between(u,.21,.32)*(1-between(u,.62,.915)))
 d['Surface']=v(-85*(1-between(u,.05,.88)),(603*(1-between(u,.017,.591))-31*between(u,.5,.68)*(1-between(u,.7,.95))),-17*(1-between(u,.045,.74)),1+.2*(1-between(u,0,.8)))
 return d
