from pin import *
# Tail impacts only. Keep preceding calls, timing forks and the final weapon state intact.
for (w,k),(n,l,d) in orig.items():
 if 'Final' not in k and not k.startswith(('ACrush','AMatrix','MTriple','MStars','RFlash','RGrid')):continue
 if k.endswith(('Left','Right')):continue
 t,p,z=mark(w,k,(m.strikes.get((w,k)) or v.strikes[w,k])[-1])
 air=k.endswith('Air');sweet='Beat' in k
 if w==A:
  if 'Drive' in k:
   q=mod(p,body=(-14,-83,64,21),A=((83,-63),(104,-21,'strike',65)),B=((98,-72),(136,-29,'strike',53)),drag=78) if air else mod(p,body=(14,-79,44,1),A=((79,-142),(117,-112,'strike',28)),B=((90,-100),(116,-80,'strike',32)),drag=51)
  elif 'Crush' in k:
   q=mod(p,body=(13,-112,10,-18),A=((79,-151),(97,-219,'strike',-71)),Ascale=1.84,drag=-33) if air else mod(p,body=(12,-82,27,-7),A=((61,-69),(104,-121,'strike',-40)),Ascale=1.91,drag=13)
  else:q=mod(p,body=(5,-151,169,121),a=((74,-108),(135,-52,-31)),b=((-66,-106),(-122,-72,39)),drag=89)
 elif w==M:
  if 'Stars' in k:
   q=mod(p,a=p['a']-8,w=off(p['w'],-17,16 if air else -21),arc=p['arc']-6 if not air else p['arc']+9,flow=p.get('flow',0)-25,tail=p['tail']-14,batwidth=p.get('batwidth',1)+.09)
  else:
   swing='Triple' in k
   pos=(74,-157 if swing else -146) if air else (69,-110 if swing else -128)
   q=mod(p,hip=off(p['hip'],-19,7),a=p['a']-15,h=-17 if air else -4,w=pos,el=off(pos,-56,31),ef=off(pos,-26,-22),arc=(-26 if swing else -19) if air else (-4 if sweet else 0),depth=.97 if sweet else .89,tail=p['tail']-35,flow=24,front=False)
 else:
  q=mod(p,hip=off(p['hip'],-14),a=p['a']-9,h=p['h']-7,w=(82,-152 if 'Grid' in k else -148 if air else -117),el=(23,-111 if air or 'Grid' in k else -89),depth=.97,arc=9 if 'Grid' in k else -28 if air else -7,flow=3,front=False)
 hit(w,k,t,q,z);new(w,k,t+1,p,z)
 if w==M and 'Stars' in k:
  t,p,z=mark(w,k,42)
  q=mod(p,hip=off(p['hip'],-14),a=p['a']-11,w=off(p['w'],-37,14 if air else 8),arc=p['arc']+11,depth=.92,tail=p['tail']-22,flow=22,el=off(p['w'],-89,36))
  hit(w,k,t,q,z);new(w,k,t+1,p,z)

