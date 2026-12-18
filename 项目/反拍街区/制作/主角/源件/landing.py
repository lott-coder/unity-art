"""A/B revision: only the exit, no changes to hit poses, travel, timing or pivot."""
from beats import *
old=book['Windmill'][2]
def reset():
 book['Windmill']=(40,False,old)
def k(hip,near,far,push,reaching,tag,lock,**more):
 return pose(hip,near,far,reaching,push,drag=tag,flick=lock,**more)
def handL(x,y):return ((x,y),(-61,-11,'palm',0))
def handR(x,y):return ((x,y),(61,-11,'palm',0))
# The heel crosses in projection. The supporting left hand stays at -61,
# the leading foot takes the weight at 32 and the other shoe sets down at 36.
end=[
(28,k((3,-146,-157,-173),((71,-110),(136,-77,-115)),((-58,-173),(-112,-221,-14)),handL(-61,-58),handR(42,-65),74,15,plant=True,twist=1,ascale=1.22)),
(29,k((11,-132,-139,-146),((77,-93),(114,-46,-78)),((-31,-179),(-72,-225,-19)),handL(-64,-58),handR(22,-70),48,15,plant=True,twist=.8,ascale=1.22)),
(30,k((16,-116,-118,-111),((75,-87),(104,-35,-55)),((5,-163),(-23,-219,-35)),handL(-68,-47),((22,-95),(58,-26,'palm',-18)),35,18,plant=True,twist=.6,ascale=1.15)),
(31,k((21,-97,-97,-78),((75,-84),(67,-20,-11)),((14,-155),(-49,-194,-48)),handL(-72,-45),((9,-94),(55,-56)),23,23,plant=True,twist=.24)),
(32,k((18,-79,-73,-45),((62,-61),(47,-15,0)),((-11,-137),(-85,-184,-30)),handL(-77,-37),((15,-116),(62,-102)),22,16,twist=-.2,arms=1,cross=True)),
(33,k((12,-64,-47,-14),((60,-57),(47,-15,0)),((-49,-85),(-120,-86,13)),handL(-76,-52),((39,-114),(78,-108)),34,9,twist=-.66,arms=1,cross=True)),
(34,k((0,-59,-16,8),((56,-56),(47,-15,0)),((-53,-62),(-96,-44,24)),((-64,-72),(-77,-22,'palm',-11)),((56,-102),(86,-126)),43,0,twist=-.85,arms=1,cross=True)),
(35,pose((-11,-63,11,21),((-49,-52),(-65,-18,6)),((50,-57),toe[1]),((-65,-84),(-56,-43)),((66,-94),(82,-123)),drag=48,flick=-11)),
(36,pose((-14,-75,21,20),((-48,-48),home[1]),((50,-61),toe[1]),((-54,-92),(-35,-57)),((69,-103),(81,-134)),drag=53,flick=-15)),
(37,pose((-12,-90,20,15),((-44,-52),home[1]),((47,-62),toe[1]),((-52,-104),(-23,-86)),((60,-112),(71,-141)),drag=42,flick=-5)),
(38,change(compress,body=(-9,-104,14,9),A=((-50,-119),(-15,-111)),drag=29,flick=5)),
(39,change(base,drag=15,flick=7))]
def apply():
 clip('Windmill',40,*[(n,p) for n,p in old if n<=27],*end)
def atTick(keys,t):
 return [p for tick,p in keys if tick<=t][-1]
if __name__=='__main__':
 from inspect_pose import sheet
 book['Before']=(40,False,[(n,atTick(old,n)) for n in range(27,40)])
 book['After']=(40,False,[(27,atTick(old,27)),*end])
 sheet(['Before','After'],'Study',7,.61)





