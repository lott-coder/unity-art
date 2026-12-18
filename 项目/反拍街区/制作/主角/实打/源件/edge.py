from pin import *
# Sword edge glances down in a cut, climbs through a lifted target. Lead shoe stays planted.
blades={
 'BladeJ':(59,-124,-13,19,1, -2),'BladeJJ':(55,-105,-14,18,-3,-32),'BladeLift':(78,-93,-16,20,-8,-44),
 'BladeU':(91,-128,-12,32,4,8),'BladeUHigh':(78,-174,-54,13,-19,-35),
 'BladeLU':(72,-111,-4,23,-3,18),'BladeDash':(86,-86,-8,37,-6,-19),'RinAlt':(84,-121,2,27,-5,-14),
 'RChaseBlade':(79,-106,-13,25,-2,-34),'RSiegeBlade':(97,-129,3,36,-1,25),'RSiegeBladeHigh':(79,-199,-42,17,-17,-23),
 'RBladeFull':(61,-105,1,32,-6,-9),'RBladeFullHigh':(57,-162,-47,6,-24,-52),
 'BladeAirJ':(76,-121,-6,30,-1,14),'BladeAirJJ':(78,-108,-22,19,-10,-39),
 'BladeAirU':(77,-43,57,61,22,67),'RBridgeBlade':(83,-39,66,64,33,82),
 'ToBlade':(73,-96,-16,24,-9,-41),'AirToBlade':(75,-106,-25,26,-12,-45)}
for k,(x,y,theta,angle,head,release) in blades.items():
 t,p,z=mark(Rin,k)
 charged='Full' in k;heavy=charged or k.startswith(('RSiege','BladeU','BladeAirU','RBridge'))
 if k=='RBladeFull':
  alter(Rin,k,t-1,w=(51,-113),el=(7,-85),a=36,arc=-104,sw=1.07,depth=.34,flow=5)
 if k=='BladeU':
  alter(Rin,k,t-2,w=(15,-187),el=(-21,-140),a=8,hip=(-15,-98),h=-11,arc=-105,depth=.89,flow=-21)
  alter(Rin,k,t-1,w=(78,-164),el=(35,-113),a=24,arc=-59,depth=.81,flow=-4)
 ex=x-52;ey=y+26 if theta<0 else y+15
 if angle>45:ex=x-32;ey=y-46
 q=mod(p,hip=off(p['hip'],-21 if charged else -9,4 if angle<40 else -4),a=angle,h=head,w=(x,y),el=(ex,ey),arc=theta,sw=1.73 if charged else 1.48 if heavy else 1.29,depth=.92 if charged else p.get('depth',1)*.90,flow=-13 if charged else 7,front=False)
 if k in ['BladeJ','BladeJJ','RBladeFull','RinAlt']:q=mod(q,off=(-55,-101),ef=(-24,-138))
 hit(Rin,k,t,q,z)
 after=mod(p,hip=off(p['hip'],5,1),arc=release,flow=p['flow']+24,sw=p.get('sw',1)+.1)
 if k=='BladeAirU':after=mod(after,w=(95,-29),el=(73,-86),a=72,h=37,flow=75)
 if k=='RBridgeBlade':after=mod(after,w=(83,-13),el=(77,-74),a=80,h=47)
 if charged and 'High' not in k:
  new(Rin,k,t+1,mod(after,w=(120,-107),el=(72,-96),a=44,flow=39,depth=1.08))
  new(Rin,k,t+2,mod(after,w=(162,-121),el=(113,-95),a=52,hip=(55,-68),flow=81,arc=-14))
 else:new(Rin,k,t+1,after,z)
# Keep both bores level at discharge. Recoil starts on the next action tick.
for k in ['GunJ','GunJJ','GunDash','GunLift','GunLU','GunU','RGunFull','RBuoy','RChaseGun','RSiegeGun','GunAirJ','GunAirJJ','GunAirU','RBridgeGun','ToGun','AirToGun']:
 t,p,z=mark(Rin,k);near=k not in ['GunJ','GunAirJ'];far=k not in ['GunJJ','GunAirJJ']
 force=1.47 if k in ('GunU','RGunFull','RSiegeGun','GunAirU','RBridgeGun') else 1
 q=mod(p,hip=off(p['hip'],4,2),a=p['a']+4,h=p['h']-4,gd=p.get('gd',1)+.08,flow=p.get('flow',12)-16)
 def recoil(n,delta):
  shift=math.ceil(force*delta)
  if near:n=mod(n,w=off(n['w'],-shift,-shift),arc=n['arc']-shift,el=off(n['el'],-shift,-shift//2) if n.get('el') else None)
  if far:n=mod(n,off=off(n['off'],-shift,-shift-3),far=n['far']-shift-1,ef=off(n['ef'],-shift,-shift//2) if n.get('ef') else None)
  return mod(n,a=p['a']-shift*.71,hip=off(p['hip'],-shift*.44,-3),flow=n.get('flow',0)+shift,gd=p.get('gd',1)*.98)
 if k=='GunAirU':
  p=mod(p,arc=47,far=74,off=(117,-78))
  q=mod(q,arc=47,far=74,off=(117,-78))
 if k=='RChaseGun':q=mod(q,hip=off(p['hip'],3,-3),a=p['a']+1,flow=7)
 hit(Rin,k,t,q)
 new(Rin,k,t+1,recoil(p,13))
 if force>1:new(Rin,k,t+2,recoil(p,21))
for pre in ['','Gun']:
 for k in ['RinK','RinKJ','RinBreak','RinScoop','RinSlam','RinBounce']:
  key=pre+k;t,p,z=mark(Rin,key);a,b,c,d=p['legs']
  lead=b[0]>d[0];down=k in ['RinSlam','RinBounce']
  step=(-16,-17 if down else 6)
  legs=(off(a,-9,-7),off(b,*step),c,d) if lead else (a,b,off(c,-9,-7),off(d,*step))
  hit(Rin,key,t,mod(p,legs=legs,flow=p['flow']-20,h=p['h']-5))
  new(Rin,key,t+1,p)

