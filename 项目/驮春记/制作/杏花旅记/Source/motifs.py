import ink as a
from ink import *
def emblem():
 new(484,210,3)
 # a sleeping mountain tapir carrying its town
 for x in [135,195,286,327]:
  ellipse(x,165,30,20,'#213843',gold,3)
  for j in [-9,0,9]:ellipse(x+j,178,3,5,'#d49a67')
 ellipse(245,121,147,54,'#162936',gold,4)
 for i in range(21):
  x=140+i*11;y=147+13*sin(i*.13);leaf(x,y,13,6,3.68,jade,fir,'#557c78')
 for col,w,h in [(gold,24,4),(red,19,4),(jade,12,3),(ink,7,2)]:
  curve([(141,96),(234,126),(314,115),(369,88)],col,w)
 for i in range(12):star(164+i*17,104+7*sin(i*.27),4,gold)
 for x,y,s in [(204,75,.78),(314,69,.9),(263,88,1.2)]:
  rect(x-26*s,y-11*s,53*s,29*s,3,wood,gold,2)
  poly([(x-39*s,y-6*s),(x-22*s,y-18*s),(x,y-44*s),(x+34*s,y-8*s)],apricot)
  line([(x-39*s,y-6*s),(x,y-44*s),(x+34*s,y-8*s)],gold,2)
  for q in [-16,0,16]:rect(x+q*s-3,y,7*s,11*s,1,pale)
 twig(228,88,213,18,7);twig(220,53,185,35,5)
 for x,y in [(228,28),(200,32),(184,24),(214,17),(235,41),(205,48)]:bloom(x,y,13,.2,x==214)
 ellipse(353,118,60,53,ink,gold,3)
 for x,y,r in [(310,87,26),(373,77,22)]:
  ellipse(x,y,r,40,ink,gold,3);ellipse(x,y+3,r-9,28,red,apricot,3)
 ellipse(346,127,48,42,ink)
 curve([(375,125),(419,131),(402,185),(442,153)],gold,31)
 curve([(374,125),(419,131),(402,185),(442,153)],ink,25)
 ellipse(443,152,8,11,apricot)
 curve([(331,128),(340,138),(354,133),(355,125)],pale,4)
 ellipse(342,145,10,4,'#ae5342');bloom(370,101,14,1)
 for x,y in [(74,98),(39,142),(92,168),(424,95),(150,38),(455,116)]:star(x,y,7,gold)
 finish('Manman',5,2)
def symbols():
 for n in ['Soil','Shoot','Floss','WarmCup','Cloud','FirstStar','Bowl','Kite','Compass','Seed','Dew','Flash','TeaCup','Shell','Locked','Direction','ShellEmpty','LeafMark','Check','Crown','Window','Route','EnemyLock']:
  new(180,180,3)
  if n=='Soil':
   for i in range(3):
    y=73+24*i;p=[(15,y+12),(56,y-21),(83,y-2),(114,y-22),(165,y+12),(118,y+25),(58,y+18)]
    poly(p,[gold,apricot,wood][i]);line(p[:5],pale,5)
   leaf(89,56,54,28,-.6,fir,jade,gold);leaf(89,56,43,23,-2.55,jade,celery,pale)
  if n in ['Shoot','LeafMark']:
   curve([(41,157),(108,119),(54,69),(127,21)],wood,12)
   for x,y,u,r in [(78,121,-2.75,70),(81,99,-.3,78),(93,68,-2.43,63),(109,50,-.4,50)]:
    leaf(x,y,r,38,u,fir,jade,gold)
   if n=='Shoot':bloom(119,43,32);bloom(56,111,20,1,True)
  if n=='Floss':
   for x,y in [(44,122),(74,151),(21,88)]:
    curve([(x-4,y+9),(x+46,y-10),(x+33,y-45),(x+64,y-65)],fir,5)
    for t in range(5):leaf(x+60,y-59,31,16,t*.6-1.9,'#bf7151',gold,pale)
    dot(x+61,y-60,6,red)
  if n in ['WarmCup','TeaCup','Bowl']:
   if n!='Bowl':
    for x in [71,100,122]:curve([(x,58),(x+15,35),(x-23,36),(x-6,10)],gold,5)
   rect(54,132,73,18,7,ink,gold,4)
   poly(bez([(14,77),(24,164),(154,168),(166,77)]),fir)
   ellipse(90,77,76,26,sky,ink,3);ellipse(90,75,68,18,pale);ellipse(92,81,58,12,'#c37332' if n!='Bowl' else '#7bbabe')
   curve([(17,88),(32,111),(144,121),(164,85)],gold,6);bloom(85,119,21,0,n=='Bowl')
   if n=='Bowl':poly([(117,84),(149,76),(137,111)],'#efd5a5');line([(117,84),(137,111),(149,76)],wood,3)
  if n=='Cloud':
   for x,y,r in [(50,92,31),(89,76,41),(122,94,31)]:
    dot(x,y,r,fir,gold,3);dot(x+5,y-4,r*.73,jade)
   curve([(26,123),(82,105),(112,141),(162,100)],fir,12)
   poly([(32,138),(126,43),(113,81),(159,74),(65,148),(75,112)],gold)
   line([(32,138),(126,43),(113,81),(159,74)],pale,5)
  if n in ['FirstStar','Compass','Window']:
   dot(90,90,73,wood if n=='Compass' else ink,gold,5);dot(90,90,61,fir if n=='Compass' else ink,apricot,3)
   for j,(x,y) in enumerate(loop(90,90,53,24)):dot(x,y,3 if j%3==0 else 1.5,beige)
   if n=='Compass':
    poly([(51,140),(78,79),(130,32),(102,100)],gold);poly([(51,140),(78,79),(90,90)],apricot);poly([(130,32),(102,100),(90,90)],red)
    dot(90,90,12,wood,gold,4)
   if n=='FirstStar':
    star(90,90,52,gold);star(90,90,28,pale,8);star(141,33,24,apricot);star(33,132,13,apricot)
   if n=='Window':
    line([(90,39),(90,93),(128,109)],gold,10);dot(90,90,11,pale)
  if n=='Kite':
   for f in [-1,1]:
    curve([(90,87),(98+13*f,136),(63+73*f,111),(86+52*f,160)],red,5)
    p=[(90,18),(90+64*f,45),(90+73*f,88),(90+31*f,72),(90+39*f,132),(90,95)]
    poly(p,fir);line(p,wood,4)
    poly([p[0],p[1],p[3],p[5]],apricot);line([p[0],p[3],p[4]],gold,4);dot(90+44*f,54,9,pale)
   line([(90,20),(90,109)],wood,4);bloom(90,65,18)
  if n=='Seed':
   for w,c in [(94,wood),(81,gold),(61,'#d47532'),(41,'#f5af45')]:leaf(90,158,104,w,-1.57,c,c,pale)
   curve([(90,74),(71,30),(98,39),(109,23)],celery,8);leaf(87,57,65,33,-.63,fir,celery,pale);leaf(83,53,62,35,-2.55,jade,celery,pale)
   star(69,93,14,pale)
  if n=='Dew':
   p=bez([(94,10),(68,45),(12,100),(56,144)])+bez([(56,144),(92,192),(205,135),(94,10)])
   poly(p,fir);poly([(x*.84+14,y*.84+15) for x,y in p],jade);dot(88,113,36,sky);dot(78,91,15,pale);star(139,42,23,gold)
  if n=='Flash':
   for j in range(3):
    x=60+j*41;y=131-j*16
    poly([(x-53,y),(x+12,y-72),(x-2,y-7),(x+22,y-14),(x-39,y+28),(x-15,y)],celery if j==1 else pale)
  if n in ['Shell','ShellEmpty']:
   p=[(90,9),(156,52),(142,125),(90,171),(38,125),(24,52),(90,9)]
   poly(p,'#487993' if n=='Shell' else '#203b51')
   if n=='Shell':
    poly([p[0],p[1],(91,76),p[5]],'#acf1f4');poly([p[0],(91,76),p[5]],pale)
    poly([(91,76),p[2],p[3],p[4]],'#6bcbd8');poly([p[4],p[5],(91,76),p[3]],'#96e4f4')
   line(p,sky if n!='Shell' else '#e0ffff',8)
  if n=='Locked':
   ellipse(90,72,39,52,None,wood,15);rect(27,74,126,85,16,wood)
   dot(90,104,16,gold);line([(90,103),(90,134)],gold,13)
  if n in ['Direction','Route']:
   p=[(90,8),(161,158),(90,123),(19,158),(90,8)];poly(p,pale);poly([p[0],p[1],p[2]],apricot);line(p,wood,6)
  if n=='Check':
   dot(90,90,77,fir,gold,6);line([(41,91),(78,123),(139,53)],pale,18)
  if n=='Crown':
   for f in [-1,1]:
    p=[(90,154),(90+31*f,108),(90+57*f,94),(90+67*f,35)];line(p,wood,12);line([(90+41*f,102),(90+28*f,53)],wood,10)
    bloom(89+65*f,41,23)
   star(90,70,27,gold)
  if n=='EnemyLock':
   for u in range(4):
    line([(90+72*cos((u+t)*pi/2),90+72*sin((u+t)*pi/2)) for t in np.linspace(.11,.89,14)],gold,10)
   dot(90,90,19,pale)
  finish(n,5,2)
 new(208,208)
 for r,c in [(98,wood),(95,gold),(91,red),(87,apricot),(83,beige),(77,'#ebcc97')]:dot(104,104,r,c)
 for x,y in loop(104,104,87,56):dot(x,y,2.1,pale)
 finish('Hoop',6,3,'cloth')
 new(208,208);dot(104,104,100,None,red,5)
 for x,y in loop(104,104,93,8):star(x,y,7,red)
 finish('SelectRing',4)
if __name__=='__main__':emblem();symbols()

