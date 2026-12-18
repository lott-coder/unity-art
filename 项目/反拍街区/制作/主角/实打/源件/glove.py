from pin import *
# Fast hand, elbow and downbeat. The bright fist stops on a folded elbow before unrolling.
for k,cp,th in [
 ('Jab',dict(body=(4,-106,19,-7),A=((-34,-132),(7,-156)),B=((64,-134),(107,-144,'strike',-7)),Bscale=1.26,drag=19),dict(body=(16,-105,29,-5),B=((89,-145),(151,-145,'strike',0)),Bscale=1.25,drag=62)),
 ('Elbow',dict(body=(15,-99,27,-9),A=((105,-125),(65,-154)),B=((-9,-120),(-45,-86)),drag=21,flick=-19),dict(body=(25,-92,41,-3),A=((142,-130),(91,-162)),drag=69)),
 ('Shoulder',dict(body=(20,-80,32,-3),A=((111,-104),(78,-70)),drag=33),dict(body=(37,-86,44,0),A=((142,-112),(99,-67)),drag=85)),
 ('DriveRush',dict(body=(33,-73,50,7),A=((121,-112),(86,-73)),drag=41),dict(body=(55,-70,63,10),drag=121)),
 ('RushPunch',dict(body=(13,-82,34,-6),B=((71,-119),(121,-129,'strike',-5)),Bscale=1.33,drag=41),dict(B=((121,-125),(179,-125,'strike',0)),Bscale=1.33)),
 ('ABorer',dict(body=(21,-54,53,-2),A=((91,-76),(130,-97,'strike',-16)),Ascale=1.54,drag=67),dict(Ascale=1.68,drag=138)),
 ('Duck',dict(body=(-1,-53,43,-4),B=((78,-54),(108,-73,'strike',-21)),drag=5),dict(body=(7,-55,61,7),drag=67)),
 ('AQuake',dict(body=(21,-81,27,-10),A=((80,-66),(133,-104,'palm',-28)),a=((-33,-46),(-88,-24,14)),Ascale=1.77,drag=8),dict(body=(35,-106,20,-22),A=((96,-101),(146,-168,'palm',-46)),drag=67)),
 ('AirHammer',dict(body=(-7,-94,63,23),A=((82,-54),(101,-7,'strike',63)),B=((119,-75),(137,-23,'strike',68)),drag=83),dict(Ascale=1.69,Bscale=1.39,drag=149)),
 ('AMeteor',dict(body=(21,-92,56,40),a=((99,-16),(30,-66,32)),drag=89),dict(ascale=1.49,drag=158))]:
 t,p,z=mark(A,k);hit(A,k,t,mod(p,**cp));new(A,k,t+1,mod(p,**th))
for k in ['HammerLive','DriveChargeLive']:
 t,p,z=mark(A,k);full=k.startswith('Drive')
 alter(A,k,t-2,body=(-6,-82,7,-2),A=((-45,-164),(-27,-215,'strike',-50)),Ascale=1.41,drag=-22,flick=9)
 alter(A,k,t-1,body=(13,-93,22,1),A=((35,-174),(93,-181,'strike',-3)),Ascale=1.55,a=((-34,-50),(-91,-23,13)),b=((80,-62),(73,-15,0)),drag=27)
 # Overload travels into the target. Shorter forearm at contact, deepest extension after the hold.
 q=mod(p,body=(19,-81,33,-4) if full else (30,-86,40,0),a=((-36,-44),(-90,-27,20)),b=((86,-55),(73,-15,0)),A=((64,-88),(103,-124,'strike',-6)) if full else ((112,-138),(162,-121,'strike',10)),B=((-10,-95),(-51,-81)),Ascale=1.96 if full else 1.76,drag=38 if full else 57,flick=-5,ext=True)
 hit(A,k,t,q)
 new(A,k,t+1,mod(p,body=(43,-83,45,2),A=((127,-125),(173,-119,'strike',10)),Ascale=2.01 if full else 1.88,drag=102,ext=True))
 new(A,k,t+2,mod(p,body=(59 if full else 52,-80,58,11),A=((158,-117),(216 if full else 200,-99,'strike',18)),Ascale=2.05 if full else 1.89,drag=144,ext=True))
for k in ('Lift','Scoop','DriveAlt','Break','AFracture','AirLeft','AirRight','Sweep','Slam','Bounce'):
 t,p,z=mark(A,k);name='b' if k=='AirLeft' else 'a'
 knee,foot=p[name];vertical=k in ['Slam','Bounce'];rise=k in ['Lift','Scoop','DriveAlt','AFracture']
 k2=off(knee,-13,-13 if vertical else 14 if rise else -7)
 ft=off(foot,-12 if vertical else -25,-24 if vertical else 28 if rise else -3)
 q={name:(k2,ft),name+'scale':p.get(name+'scale',1)+.07,'drag':p.get('drag',0)*.55}
 hit(A,k,t,mod(p,**q));new(A,k,t+1,mod(p,**{name+'scale':p.get(name+'scale',1)+.09,'drag':p.get('drag',0)*1.15}))

