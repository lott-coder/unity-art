"""MIO · a percussion captain. Body unit 1/120 world, Y points down in the painting."""
from pathlib import Path
import sys,math,io,hashlib,copy
here=Path(__file__).resolve().parent
rev=here.parent
sys.path.insert(0,str(rev.parent/'第二版'/'源件'))
import heavy as ap
import ink
from ink import tr,at,path as p,line as l,dot as o,rot,ang,length,between,group
import resvg_py
from PIL import Image
I='#100D22';N='#271D49';V='#5C3F9B';P='#AB89F9';H='#FFA8DB';M='#FF55BD';F='#B82687'
W='#FFF5DB';D='#BEB8D7';Z='#827999';A='#FFB629';Y='#FFF175';B='#ED6225';R='#8D344A'
S='#FFC08E';Q='#CE6550';E='#FFFDFB'
def head(blink=False,back=False,smile=False):
 # The swept front panels leave a thin blade of skin between brim and eyebrow.
 hair=p(I,'M-16 24Q-40 7-33-16Q-25-42 11-31L26-20L19-4L-9 23L-18 31Z',4)+p(V,'M-30-19L-14-27L1-11L-19 13L-18 19L-28 7L-22 5L-31-1L-19-1Z')
 hair+=p(M,'M-31 0L-23 5L-18 20L-25 15Z')
 face=p(Q,'M-19-8Q-8-30 19-19L24-7L23-2L30 5L25 8L24 17L15 25L-6 16L-15 5Z',3.8)
 face+=p(S,'M1 0L23-5L23 0L27 5L22 7V13L13 13L20 16L22 15L15 21L3 16L-4 9Z')
 face+=p(I,'M0-7L16-4L22-7L23-4L17-1L6-2Z')
 face+=l(I,'M4 1L9 4L20 3',2.4) if blink else (p(I,'M0-2L6 1L22-3L19 5L9 6Z')+p(E,'M8 2L19 0L18 4L11 5Z')+o(I,16,2,3)+o(Y,17,1,1))
 face+=p(R,'M9 13L22 11L19 14L14 14Z') if not smile else p(W,'M7 10L23 10L18 15L13 15Z',1.7)
 face+=l(W,'M3 7L7 7',1.6)+o(I,7,10,1)
 fringe=p(I,'M-24-18L27-19L20-5L17-10L3-1L8-10L-4-4L-11 22L-16 7L-24-2Z',2.7)+p(V,'M-20-16L2-17L-9-8L-13 9L-17 1L-13-8L-21-5Z')
 fringe+=p(M,'M-12-12L-4-14L-10-7L-13 5Z')+p(P,'M7-13L15-14L7-9Z')
 ear=o(Q,-15,6,7,2.5)+l(S,'M-19 6L-16 3L-12 6',2)+o(I,-17,10,3)+o(A,-20,18,8,2.6)+o(N,-20,18,4)+p(Y,'M-21 13L-16 15L-20 16Z')
 visor=p(A,'M-33-8L-36-20Q-12-36 20-25L26-17L50-13L52-10L22-8L10-14L-14-7L-26-1Z',4)+p(B,'M-31-12L2-22L17-19L11-15L-25-5Z')
 visor+=p(Y,'M-32-19L-18-25L13-26L-14-22L-33-15Z')+p(W,'M13-20L45-14L25-13L11-16Z')
 visor+=p(I,'M-26-20L-14-24L-10-11L-24-7Z')+l(W,'M-22-15L-20-18L-17-15L-16-20',1.8)
 visor+=l(W,'M-6-20L-3-15M0-21L3-16',2.2)
 if back:return hair+p(N,'M-22-14L23-22L34-5L27 14L19 22L-7 22L-21 6Z',3)+p(V,'M17-10L26-3L21 13L18 8L5 15Z')+visor+ear
 return hair+face+fringe+ear+visor
def pony():
 # Twin spiraling tips, one light strike and two tape bands.
 return (p(N,'M6-1Q-16-28-42-12Q-65-2-72 30L-82 50L-66 41Q-78 68-105 72Q-73 83-48 62L-52 77Q-29 62-31 30L-24 43L-16 13L3 9Z',4.5)
 +p(V,'M-10-5Q-42-19-61 15L-50 12L-68 37L-48 24L-66 58L-44 45L-40 28L-41 17L-31 31L-25 6Z')
 +p(P,'M-6-1L-35-9L-52 1L-35-4L-23 0L-45 6L-53 14L-28 5L-24 13L-20 3Z')
 +p(M,'M-71 44L-50 31Q-60 63-90 71Q-66 71-50 56L-43 39L-42 58L-35 49L-47 71L-45 55L-60 68L-77 74L-96 72Z')
 +p(H,'M-76 68L-62 57L-56 50L-59 60Z')+l(I,'M-48 17L-56 27',3)
 +p(A,'M-12-11L0-10L6-2L-7 14L-15 11L-10 3Z',3)+p(Y,'M-11-9H-2L-5 5L-10 9Z')+p(M,'M-8-8L-22-28L-15-30L-2-10Z',2.5))
def body(back=False):
 neck=p(Q,'M-10-84L11-82L14-59L4-46L-12-61Z',4)+p(I,'M-10-73L13-70L13-64L-9-67Z')
 vest=p(N,'M-20-58L11-61L25-48L28-34L19-24L17-8L-19-7L-19-30L-29-53Z',4)+p(V,'M-6-46L23-45L25-37L-3-35L7-39Z')+p(A,'M9-32L18-31L14-27L15-23L9-25L6-21Z')
 # Off-white varsity jacket, orange lining. Open hem on the forward side.
 coat=p(W,'M-28-60L-36-73L-9-69L-2-57L-6-35L-4-19L-18-11L-38-16L-34-27L-40-37L-42-56Z',4.5)
 coat+=p(D,'M-39-49L-24-53L-32-46L-25-42L-23-30L-10-25L-32-21L-37-37L-24-35Z')+p(A,'M-34-69L-9-65L-8-56Z')
 coat+=p(W,'M7-63L21-72L20-62L31-59L34-49L28-20L20-16L19-29L22-40L13-56Z',4)
 coat+=p(A,'M12-64L19-68L15-59L24-51L21-47Z')+p(D,'M29-45L24-24L27-38L24-48Z')
 coat+=l(I,'M-29-20L-10-17M-21-60L-7-54L-18-54',2.4)
 coat+=p(M,'M-24-28L-10-26L-12-23L-22-24Z')+p(E,'M-30-61L-12-55L-17-39L-19-48Z')
 if back:
  coat=p(W,'M-34-60L-28-70L4-61L22-70L34-49L28-30L34-19L21-13L-22-10L-37-23L-31-35Z',4.5)
  coat+=p(D,'M-23-63L5-55L22-60L0-45L-13-47L-31-33L-23-22L25-26L7-15L-24-15L-33-24Z')
  coat+=p(I,'M-19-49L18-52L21-27L-22-23Z')+p(A,'M-15-28L-14-44L-5-38L2-49L9-36L14-42L16-32L6-28L1-38L-5-30Z')
 return neck+vest+coat+p(I,'M-26-12L23-13L32 1L13 15L-17 17L-32 5Z',3)+p(V,'M-26-8L-4-2L18-8L21 1L-5 10L-24 6Z')+p(M,'M-25-14L21-12L20-7L-24-8Z',2)+p(Y,'M-7-14H3V-5H-7Z',2)
def ribbon():
 return p(M,'M-2-6L8-4L3 23L9 40L-5 54L-9 47L-5 41L-10 31Z',3)+p(F,'M-5 5L-2 27L6 36L-5 45L-7 32Z')+l(W,'M-5 5L3 10M-6 13L2 17',2.6)
def stick():
 return (p(W,'M-31-9L-24-10L-21-6L32-6L67-11L126-15L137-13L141-6L141 7L137 13L126 15L66 11L32 6L-22 6L-25 10L-31 9Z',4.4)
 +p(D,'M39 2L128 5L138 0L136 10L126 12L79 9Z')
 +p(A,'M124-13L135-12L139-5L139 7L134 12L124 13Z',2.6)+l(Y,'M129-10L135-7V-2',3)
 +p(N,'M-23-7H36V7H-23Z',2)+p(M,'M-30-7H-25V7H-30Z')+l(M,'M-18-5L-14 5M-7-5L-3 5M4-5L8 5M15-5L19 5M26-5L30 5',3)
 +p(N,'M54-9L93-12L80-5L118-9L109 11L90 10L102 2L67 7L78-1L52 3Z')
 +p(A,'M58-7L77-9L73-5L84-6L64 0L67-4L56-3Z')+l(M,'M89 0L104-3L96 4L103 4',2.5)
 +l(I,'M43-8V8M49-8V8M119-13V13',2.5)+l(E,'M71-10L115-12',2))


def shoe():
 return (p(W,'M-17-15L6-19L12-10L19-6Q38-4 38 8L35 14H-19L-21 3Z',4)
 +p(N,'M-19-1L-9-4L4-15L9-10L-3 2L14 1L20 5L-18 6Z')+p(A,'M-17-12L1-16L-5-9L-18-2ZM-6 2L4-8L13-8L6-1Z')
 +p(D,'M-18 7H21L34 2L35 8L-17 12Z')+p(M,'M-18 6L-5 7L-9 12L-18 12Z')+l(I,'M-19 6L22 6L36 2M13-6L9-3M18-4L15-1',2.2))
def thigh(near):
 return (p(N,'M-12-8L10-10L20-1L18 23L22 34L17 53L8 64L-12 61L-20 52L-16 42L-23 23Z',4)
 +p(V if near else '#372865','M-12 1L9 3L11 16L7 22L15 28L18 35L14 44L3 39L8 46L-14 51L-12 44L-5 44L-12 37L-1 38L-18 27Z')
 +p(A if near else B,'M-16 6L-9 12L-6 32L-17 36L-21 28Z')+p(W if near else D,'M-16 7L-9 12L-7 16L-17 13Z')
 +p(I,'M-10 26L4 23L12 37L-7 40Z')+l(M,'M-8 29L4 27',2.7)+l(P,'M2 12L9 17',2.8))
def calf(near):
 return (p(N,'M-16-7L3-12L16-6L13 5L18 14L13 21L10 36L-10 40L-17 31L-13 23L-20 12Z',4)
 +p(V,'M-16 4L8-5L-4 6L12 5L-9 16L-6 19L7 17L-11 27L-8 19Z')
 +p(W if near else D,'M-13 30L11 26L9 55H-7Z',3.8)+p(A,'M-12 31L9 28L8 36L-11 39Z')+l(I,'M-10 42L8 39',2.6)+p(M,'M-16-4L-4-8L-8-2L-16 1Z'))
def sleeve(near):
 return (p(W if near else D,'M-17 0L-10-12L5-16L17-7L20 9L16 15L23 24L16 44L-5 50L-20 40L-16 33L-22 29L-18 20L-22 12Z',4)
 +p(D if near else Z,'M11-6L18 9L11 16L21 25L11 39L-13 41L3 35L-6 32L12 24L1 26L12 12L5 10Z')
 +p(A,'M-17 1L-4-10L10-9L13-4L-1-4L-19 11Z')+p(I,'M-17 14L-4 6L3 11L-8 21L-13 21Z')+l(W,'M-12 14L-6 10L-6 14',1.7)+l(I,'M-18 27L-6 24M5 33L19 28',2.6))
def cuff(near):
 return (p(W if near else D,'M-17-6L-1-12L16-6L21 5L17 11L17 17L10 27L-9 31L-19 14L-16 8L-21 5Z',4)
 +p(D if near else Z,'M-15 0L-1 7L-10 8L-1 17L14 12L6 26L-8 27L-16 14L-13 6Z')
 +p(N,'M-13 23L13 19L10 40L-8 41Z',3.5)+l(A,'M-10 28L11 25M-8 34L10 31',3.4)+l(I,'M5 9L18 3',2.5))
def hand(opened=False):
 art=p(I,'M-10-10L2-14L12-7L10 8L2 13L-10 8L-13 0Z',3)+p(V,'M-10-6L0-10L5-6L-5 0L1 6L-10 6Z')+p(M,'M-7-5L3-7L-1-2L5-3L-4 6L-2 1L-6 2Z')
 if opened:return art+p(S,'M4-11L23-18L25-14L14-6L22-3L20 1L9 7L4 2Z',3)
 return art+p(S,'M3-11L10-12L13-8L11 5L4 8L6-3Z',2.6)+l(I,'M7-5L12-5M8 0H12',1.6)+p(S,'M-10-8L-5-13L5-13L7-9L-4-6Z',2)
# Explicit heel and toe supports. Bat coordinates are wrist, arc angle and foreshortening.
stand=((-25,-67),(-47,-16,0),(50,-67),(45,-16,0))
wide=((-48,-55),(-72,-16,0),(60,-61),(65,-16,0))
sit=((-54,-41),(-86,-16,0),(70,-52),(75,-16,0))
lunge=((-44,-44),(-99,-24,12),(77,-61),(64,-16,0))
slide=((-41,-46),(-94,-21,8),(70,-39),(129,-30,-20))
leap=((-36,-62),(-71,-98,54),(49,-119),(37,-63,23))
def pos(x,y,a,h,legs,wrist,arc,tail=0,free=None,depth=1,**kw):
 return dict(hip=(x,y),a=a,h=h,legs=legs,w=wrist,arc=arc,tail=tail,free=free,depth=depth,**kw)
def mod(d,**kw):return dict(d,**kw)
def tie(q):
 return at(q['w'],(21*q['depth'],0),q['arc'])
def blend(u,v,t):
 z=copy.deepcopy(u if t<.5 else v)
 def mid(a,b):return tuple(mid(m,n) for m,n in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*t
 for k in ('hip','a','h','legs','w','arc','tail','depth'):
  z[k]=mid(u[k],v[k])
 if u['free'] or v['free']:z['free']=mid(u['free'] or tie(u),v['free'] or tie(v))
 for k in ('flow','twist','batwidth'):
  d=0 if k=='flow' else 1
  z[k]=mid(u.get(k,d),v.get(k,d))
 return z
def elbow(pt,wr,sign):
 return at(between(pt,wr,.5),(0,sign*max(3,math.sqrt(max(0,44**2-(length(pt,wr)*.5)**2)))),ang(pt,wr))
def layers(q):
 # Absolute transforms are also used as the authoring space for the cutouts.
 L=[];hip=q['hip'];a=q['a'];h=q['h'];back=q.get('back',False);tw=q.get('twist',1)
 H=at(hip,(6,-88),a)
 def put(key,art,point,angle=0,sx=1,sy=1):L.append((key,art,(*point,angle,sx,sy)))
 def bone(key,art,pt,dst,size):put(key,art,pt,ang(pt,dst)-90,1,length(pt,dst)/size)
 def leg(n):
  k,f=q['legs'][0:2] if n else q['legs'][2:]
  j=at(hip,((-13 if n else 13),2),a*.4);tag='Near' if n else 'Far'
  bone(tag+'Cargo',thigh(n),j,k,54);bone(tag+'Stripe',calf(n),k,f,54)
  put(tag+'Sneaker',shoe(),f[:2],f[2])
 def arm(n):
  t='Near' if n else 'Far'
  j=at(hip,((-20 if n else 20)*tw,-53),a)
  w=q['w'] if n else q['free'] or tie(q)
  el=q.get('el' if n else 'ef') or elbow(j,w,q.get('ns' if n else 'fs',1 if n else -1))
  bone(t+'Jacket',sleeve(n),j,el,43);bone(t+'Cuff',cuff(n),el,w,42)
  if not n and q['free']:put('Cue',hand(True),w,q.get('cue',ang(el,w)))
 put('HighPony',pony(),at(H,(-29,-22),h),q['tail'])
 arm(False);leg(False);leg(True)
 put('Bomber',body(back),hip,a)
 put('Tag',ribbon(),at(hip,(-23,-8),a),q.get('flow',20))
 def putbat():
  put('Slugger',stick(),q['w'],q['arc'],q['depth'],q.get('batwidth',1))
  if not q['free']:put('FarGrip',hand(),tie(q),q['arc'])
  put('Grip',hand(),q['w'],q['arc'])
 def face():put('Visor',head(q.get('blink'),q.get('turn'),q.get('smile')),H,h)
 if q.get('front'):face()
 arm(True);putbat()
 if not q.get('front'):face()
 return L
def svg(L,s=1,view=(-384,-480,768,704)):
 art=''.join(group(n,tr((x,y),a,sx,sy),part) for n,part,(x,y,a,sx,sy) in L)
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(view[2]*s)}" height="{int(view[3]*s)}" viewBox="{" ".join(map(str,view))}" stroke-linecap="round" stroke-linejoin="round">{art}</svg>'
def draw(q,s=1):return svg(layers(q),s)
def raster(source):return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=source))).convert('RGBA')
def render(q,s=1):return raster(draw(q,s))
idle=pos(-6,-112,8,3,stand,(24,-141),-123,-16,(67,-132),cue=-18,ef=(42,-101))
listen=pos(-9,-116,-4,-8,stand,(-46,-145),-113,-26,(25,-202),cue=-36,ef=(60,-163),smile=True)
hit=pos(19,-83,37,3,lunge,(113,-110),-7,42,twist=-.8,el=(90,-88),ef=(75,-135),back=True,flow=83,batwidth=1.32)
low=pos(1,-66,48,15,sit,(82,-51),8,31,(-62,-91),flow=78)
if __name__=='__main__':
 art=Image.new('RGB',(1700,395),'#36304f')
 for i,im in enumerate((ap.render(ap.base),*[render(q) for q in (idle,listen,hit,low)])):
  x,y=(256,320) if not i else (384,480)
  art.paste(im,(145+i*316-x,346-y),im)
 art.save(rev/'预览'/'首看.png')
