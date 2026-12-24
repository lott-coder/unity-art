from ink import *
import cen
import numpy as np
from scipy.interpolate import PchipInterpolator
# one flat transform per moving print in the same hip space, independent absolute angles
# x,y,scale,torso,face, tuft, near arm two + hand, far arm, near thigh shin toe, far thigh shin toe, straps
R0=[1130,853,2.75,8,-4,-18, -24,-56,-58, 34,60,43, 26,11,-6, -5,-54,48, 16,35]
D0=[374,499,1.37,-25,-2,-7, 91,44,26, -73,-107,-92, -94,17,8, 46,93,-65, -9,11]
C0=[1362,495,1.91,-54,-12,-18, -16,-27,0, 119,91,93, -80,33,-1, 54,79,-54, -27,-5]
T0=[121,686,.546,12,1,-6, -14,-23,-18, 23,47,29, 19,7,-4, -6,-38,24, 27,48]
ends=[R0,D0,C0,T0]; names=['Roam','District','Controls','Time']
def rot(x,y,r):
 q=radians(r); return np.array([x*cos(q)-y*sin(q),x*sin(q)+y*cos(q)])
def buildpose(l):
 x,y,s,b,h,t,u,v,g,a,c,z,n,m,f,p,q,j,long,short=l
 d={'CenYe':(x,y,0,s,s)}
 def mark(id,xy,r=0,sx=1,sy=1):d[id]=(*xy,r,sx,sy)
 def arm(id,side,ua,la,hand):
  upper=rot(side*21,-136,b); elbow=upper+rot(0,97,-ua); wrist=elbow+rot(0,91,-la)
  mark(id+'Sleeve',upper,-ua);mark(id+'Cuff',elbow,-la)
  if id=='Near':
   flat=b<-42 and abs(la)<45 and abs(ua)<43
   mark('Grip',wrist,-hand);mark('Palm',wrist,-hand,int(flat),1);mark('Fingers',wrist,-hand,int(not flat),1)
  else:mark('BackHand',wrist,-hand,-1,1)
 def leg(id,side,th,sh,toe):
  top=np.array([side*16,0]); knee=top+rot(0,138,-th); ankle=knee+rot(0,132,-sh)
  mark(id+'Cargo',top,-th); mark(id+'Shin',knee,-sh)
  mark(id+'Heel',ankle,toe); mark(id+'Shoe',ankle,toe,(-1 if th<-42 or b<-22 else 1),1)
 arm('Far',1,a,c,z); leg('Far',-1,p,q,j)
 mark('Long',(38,-3),long); mark('Short',(38,-3),short)
 mark('Jacket',(0,0),b)
 leg('Near',1,n,m,f)
 mark('Hood',(6,6),b)
 hp=rot(-14,-210,b);mark('Nape',hp,h,.72,.93);mark('Glance',hp,h)
 mark('Knot',hp+rot(29,-24,h),t)
 arm('Near',-1,u,v,g)
 return d
mapping={'NearHeel':'Heel','FarHeel':'Heel','FarShoe':'Runner','NearShoe':'Runner','BackHand':'Fingers'}
def skel(l):
 pose=buildpose(l); s=''
 for name,(x,y,a,sx,sy) in pose.items():
  if name=='CenYe' or not sx:continue
  w,h,ox,oy,b,k=parts[mapping.get(name,name)]
  s+=at(b[b.index('>')+1:-6],x,y,a,sx,sy)
 return at(s,l[0],l[1],0,l[2])
def rough():
 cen.design()
 for i,l in enumerate(ends):
  fig=skel(l)
  artbox=box(0,0,1600,900,'#ff9350')+disk(l[0]-50,403,330,W)
  artbox+=box(0,0,1600,90)+box(0,825,1600,75)
  artbox+=box(745 if i==1 else 50,160,760 if i!=0 else 560,565,R,0,'opacity=".35"')
  render(svg(1600,900,artbox+fig),.68).save(checks/f'pose{i}.png')
if __name__=='__main__':rough()
