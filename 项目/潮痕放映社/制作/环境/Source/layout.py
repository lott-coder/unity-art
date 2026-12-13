"""Working drawing. Unity coordinates, X right Y up Z to sea. All lengths metres."""
from pathlib import Path
import numpy as np, math, json
R=Path(__file__).resolve().parent.parent
cameras={
'Title':[(.32,1.50,-3.38),(.61,1.34,-1.25),31],
'Prep':[(.14,1.44,-4.18),(.27,1.13,-1.25),37],
'Main':[(5.46,1.25,-5.52),(.19,.73,-.43),35],
'Side':[(8.6,1.40,-.2),(0,1,0),32],
'Low':[(2.1,.48,-4.7),(0,1.63,2.5),43],
'Close':[(-1.4,1.42,-.54),(0,1.31,-2.5),31],
'Intro':[(4.64,1.67,-6.54),(.19,.73,-.25),37.3],'Boss':[(5.46,1.08,-5.52),(.19,1.03,-.43),43.5],'End':[(1.72,1.37,2.46),(0,1.17,-2.5),31]}
names=['ProjectionRoom','FloodedBoxOffice','MoonGallery','DawnScreen']
def project(key,pt):
 a,b,f=cameras[key]; v=np.subtract(pt,a); n=np.subtract(b,a); n=n/np.linalg.norm(n); x=np.cross([0,1,0],n); x/=np.linalg.norm(x); y=np.cross(n,x)
 return np.array([.5,.5])+np.array([v@x*9/16,-v@y])/(v@n*2*math.tan(math.radians(f/2)))
# Layout sections x y z width height depth
mass=[
 [('Hall',0,-.12,.2,9,.24,13),('Screen',-.42,2.08,5.4,4.07,2.54,.15),('Tide window',3.07,2.0,5.8,2.68,2.74,.12),('Projector',-.615,1.09,1.435,1.14,2.19,1.14),('Seats',1.88,.48,3.11,3.68,.96,2.76),('Player',1.27,.85,-1.25,.6,1.7,.5)],
 [('Sunken plaza',0,-.15,0,15,.3,13),('Tickets',-9.68,1.94,1.93,4.72,3.92,3.6),('Drowned quay',0,-.45,10,21,.64,6),('Wheel',-7.3,3.83,26.5,7.18,7.18,.85)],
 [('Tank footing',0,-.18,0,13,.36,27),('Portal',-2.54,3.13,12.8,8.06,8.06,.9),('Rib',-6.5,2,0,.3,4,24),('Rib',6.5,2,0,.3,4,24)],
 [('Breakwater',0,-.28,0,13,.56,15),('Sail',-6.03,2.86,13.5,9,4.62,.2),('Wharf',0,-.5,11.5,13,.65,8),('Lighthouse',-37,3.45,12.9,2,6.9,2)]]
if __name__=='__main__':
 import matplotlib.pyplot as plt
 from matplotlib.patches import Rectangle,Ellipse
 fig,axs=plt.subplots(4,3,figsize=(16,13),layout='constrained',width_ratios=[1,1.35,1.5])
 for i,parts in enumerate(mass):
  cam='Main' if i else 'Title'; eye,target,fov=cameras[cam]
  for col,ax in enumerate(axs[i]):
   ax.set_facecolor('#eef4f3'); ax.set_aspect('equal'); ax.grid(alpha=.22)
   ax.set_title(names[i]+'   /   '+['PLAN    X  +Z','SECTION   Z  +Y','CAMERA   16 : 9'][col],loc='left',fontsize=10)
   ax.set_xlim([(-12,12),(-9,26),(0,16)][col]); ax.set_ylim([(-9,16),(-2,11),(0,9)][col])
   if i==0 and col==0:ax.set(xlim=(-6,6),ylim=(-6.5,7))
   if i==0 and col==1:ax.set(xlim=(-6.5,8),ylim=(-1,5.5))
   if col==2:ax.axis('off');ax.add_patch(Rectangle((0,0),16,9,color='#e3edee'))
   for j,(label,x,y,z,w,h,d) in enumerate(parts):
    if col==2:
     corners=np.array([project(cam,(x+w*a,y+h*b,z)) for a in [-.5,.5] for b in [-.5,.5]])*[16,-9]+[0,9];l,t=corners.min(0);w,h=corners.ptp(0) if hasattr(corners,'ptp') else np.ptp(corners,axis=0)
    else:l,t,w,h=[(x-w/2,z-d/2,w,d),(z-d/2,y-h/2,d,h)][col]
    ax.add_patch(Rectangle((l,t),w,h,facecolor=['#78aba9','#fc9567','#efc678','#7693ae','#9a7281','#984f54'][j],edgecolor='#293850',alpha=.64))
    ax.text(l+w*.5,t+h*.5,label,fontsize=8,ha='center',va='center',clip_on=True)
   if col!=2:
    u,v=[(0,2),(2,1)][col]; ax.annotate('',(target[u],target[v]),(eye[u],eye[v]),arrowprops=dict(color='#006f91',arrowstyle='->'))
    ax.scatter(eye[u],eye[v],s=16,color='#006f91')
   if i:
    for x,z in [(0,-2.5),(0,2.5),(1.5,2.5),(-1.5,2.5)]:
     if col==2:
      p,q=[project(cam,(x,a,z))*[16,-9]+[0,9] for a in (0,1.8)];ax.add_patch(Ellipse((p+q)/2,(q[1]-p[1])*.35,q[1]-p[1],color='#243653'))
     elif col==1:ax.add_patch(Rectangle((z-.3,0),.6,1.8,color='#243653'))
     else:ax.scatter(x,z,c='#243653')
   if i==2 and col==0:ax.text(-4,9,'Manta   /   shoal',color='#163159')
   if i==3 and col==0:ax.text(-11,13,'<  Beacon  (-37, 12.9)')
 fig.savefig(R/'Design/Sections.png',dpi=110)
 for p in [(0,0,-2.5),(0,1.8,-2.5),(-1.5,0,2.5),(1.5,1.8,2.5),(-9.25,1.94,4.1),(3.7,4,22),(-37,3.45,12.9),(0,3,10),(-10,3,9)]:
  print(p,project('Main',p).round(3))
 (R/'Design/Camera.json').write_text(json.dumps(cameras,indent=1))




