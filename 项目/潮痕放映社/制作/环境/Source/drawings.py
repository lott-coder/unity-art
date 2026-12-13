from layout import *
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle
from matplotlib.ticker import MultipleLocator
fig,axs=plt.subplots(4,4,figsize=(17,12),layout='constrained')
ink='#243546';a='#c55a39';b='#efc88b';c='#27747b'
for i,(name,pieces,reels,span) in enumerate([
 ('LANTERN',[(0,.46,0,1.05,.92,1.1,a),(0,1,0,.53,.16,.86,c),(0,1.31,0,.46,.5,.78,c),(0,1.39,.50,.24,.24,.34,b)],[(0,1.84,-.32,.305,0),(0,1.84,.32,.305,0)],2.34),
 ('BOX OFFICE',[(0,.5,0,4.1,1,3,c),(0,1.76,0,4,1.52,2.96,ink),(0,2.68,0,4.42,.36,3.42,a),(0,2.44,-1.9,3.9,.38,.8,b)]+[(s*1.98,1.5,0,.22,3,3,a) for s in [-1,1]],[(0,3.26,-1.65,.57,2)],5),
 ('PORTAL',[(0,.3,0,13,.6,1,ink)],[(0,3.1,0,3.9,2)],14),
 ('SAIL',[(0,2.86,0,9,4.62,.09,b)]+[(s*4.76,3.1,0,.22,6.8,.28,a) for s in [-1,1]],[],11)
]):
 for j,ax in enumerate(axs[i]):
  ax.set_facecolor('#f4f0e8');ax.set_aspect('equal');ax.set_xlim(-span*.55,span*.55);ax.set_ylim((-span*.55,span*.55) if j==3 else (-span*.08,span*.94));ax.grid(alpha=.2)
  ax.set_title(name+'   /   '+['FRONT','SIDE','BACK','PLAN'][j],fontsize=10,loc='left')
  u,v=[(0,1),(2,1),(0,1),(0,2)][j]
  for item in pieces:
   x,y=item[u],item[v];w,h=item[u+3],item[v+3];ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,color=item[-1],ec=ink,alpha=.8))
  for item in reels:
   x,y,r=item[u],item[v],item[3]
   if item[-1] not in (u,v): ax.add_patch(Circle((x,y),r,fc=b,ec=ink,lw=2))
   else:
    w,h=(r*.25,r*2) if u==item[-1] else (r*2,r*.25)
    ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=c,ec=ink))
fig.savefig(R/'Design/Elevations.png',dpi=96)

