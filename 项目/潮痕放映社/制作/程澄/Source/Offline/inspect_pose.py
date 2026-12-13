from view import *
from dance import lengths,rig,point
st=Studio()
clips=pickle.load(open(out/'motion.pkl','rb'))
kn=list(rig)
def snap(n,t,angle=0,h=188,w=143,size=350,z=86,tilt=0,x=0,y=0,ss=2):
 times,m=clips[n];mm=m[np.argmin(abs(times-t))];st.pose(mm)
 return st.snap(angle,z,h,w,size,tilt,x,y,ss)
keys={'RoomIdle':[0,2200,2710,4250,6200],'BattleIdle':[0,1800],'Guard':[265],'Parry':[50,120,190,390],'Dodge':[150,220],'Hit':[96],'HeavyHit':[180],'Down':[590,1490],'Victory':[500,1310],'Draw':[130,230,340],'Heavy':[170,290,485],'Project':[310,540],'Heal':[147,385]}
if __name__=='__main__':
 ang=float(sys.argv[1]);ims=[snap(n,t,ang,198,148,310,88,7) for n in keys for t in keys[n]]
 join(ims,6).save('Key'+sys.argv[1]+'.png')
 if not ang:
  ims=[snap('RoomIdle',t,0,39,42,330,155,0,4,-5) for t in [0,830,865,2100,4260,6200]];join(ims,3).save('Look.png')
