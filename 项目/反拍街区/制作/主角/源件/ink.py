"""阿拍 / Backbeat • layered vector master. All paths in local drawing units."""
import math as m
from math import cos,sin,radians as r,degrees as d,atan2,hypot
from pathlib import Path
from io import BytesIO
import resvg_py
from PIL import Image
root=Path(__file__).resolve().parent.parent
I='#100e23'; D='#302b53'; P='#554e8b'; E='#a39de2'; A='#d6fc21'; B='#83bd1e'; G='#427328'; W='#fff9e6'; T='#b6c5d7'; F='#ffae67'; S='#c86547'; R='#743853'; M='#ff58ac'; Y='#fff876'
def path(c,s,w=0,line=I):
 return f'<path d="{s}" fill="{c}" stroke="{line if w else "none"}" stroke-width="{w}"/>'
def line(c,s,w=2):return path("none",s,w,c)
def dot(c,x,y,rad,w=0):
 return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" stroke="{I}" stroke-width="{w}"/>'
def group(name,tx,art):
 return f'<g id="{name}" transform="{tx}">{art}</g>\n'
def tr(p,a=0,x=1,y=1):return 'translate(%.2f %.2f) rotate(%.2f) scale(%.3f %.3f)'%(*p,a,x,y)
def rot(x,y,a):return x*cos(r(a))-y*sin(r(a)),y*cos(r(a))+x*sin(r(a))
def at(p,off,a=0):
 x,y=rot(*off,a);return p[0]+x,p[1]+y
def vec(a,b):return b[0]-a[0],b[1]-a[1]
def ang(a,b):x,y=vec(a,b);return d(atan2(y,x))
def length(a,b):return hypot(*vec(a,b))
def between(a,b,q):return tuple(x+(y-x)*q for x,y in zip(a,b))
def head(pt,angle,turn,blink,flick):
 # Swept locks sit outside the ear band. Two irises are exposed only in front view.
 hair=path(D,'M-12 15Q-35 15-34-3L-43 0L-41-11L-35-15Q-52-20-42-28L-24-30Q-31-39-17-41L-2-33C5-48 17-41 19-34Q28-41 35-30L33-22Q48-16 39-6L27-4Z',5)
 hair+=path(P,'M-43-24L-29-28L-5-21L-30-21L-35-17ZM-26-35L-19-39L-3-30L-12-27ZM-37-11L-27-17L-13-13L-34-8Z')
 hair+=path(E,'M-43-24L-28-28L-25-26L-41-22ZM-26-35L-19-39L-11-35L-20-36Z')
 hair+=path('#b2a6ff','M-34-27L-42-23L-44-19L-42-26L-26-29L-26-35L-20-40L-14-40L-22-34L-23-28ZM-39-10L-36-14L-31-13L-39-6Z')
 hair+=group('lock',tr((-15,3),flick),path(D,'M-1-8Q-28-3-30 6L-24 10L-11 6L-19 19L-9 20L6 0',4)+path(P,'M-23 0L-15-3L-19 5L-28 6Z')+line(A,'M-20-2L-17 7',3))
 face=path(S,'M-17-13L15-25L27-14L26-2L32 5L27 8L26 16L21 24L14 24L-5 15L-19 9Z',4.5)
 face+=path(F,'M3 0L24-12L24-1L29 5L23 6L24 12L20 21L14 21L7 17L12 14L4 14L2 9Z')
 face+=path(R,'M-5-12L27-17L24-5L6 2L3 10L-11 15Z')
 face+=path(I,'M1-9L9-7L23-4L26-6L23-1L9-2Z')
 face+=path(W,'M7 -3L22-2L20 4L13 4Z')+path(I,'M16-2L21-2L20 4L16 4Z')+dot(Y,19,0,1.2) if not blink else line(I,'M9 3L21 1',2.5)
 face+=path(I,'M12 12L24 10L21 14L18 13Z')+path(W,'M13 11L23 10L20 12Z')+path(W,'M4 6L9 5L8 7L4 9Z')
 if turn=='back':face=path(D,'M-15-25L24-24Q35-11 28 4L32 9L15 18L13 15L2 22L-16 8Z',4)+path(P,'M17-17L32-12L25 0L21-6L9-1Z')
 if turn=='front':
  face+=path(F,'M19-5L28-8L27 4L23 8L20 6L22 2Z')+path(I,'M18-2L30-9L29-4L22-1Z')+path(W,'M21 0L27-2L25 4L21 4Z')+dot(I,23,2,1.8)+path(S,'M18 5L21 8L16 8Z')
 fringe=path(I,'M-19-16Q2-35 26-30L34-24L42-25L42-16L36-9L28-12L28-9L22-6L14-10L16-6L6-3L-3-8L-7 3L-21-4Z')
 fringe+=path(P,'M-7-21L11-31L26-28L16-26L24-18L12-24L12-20L2-24Z')
 fringe+=path(W,'M-1-25L0-33L7-39L17-36L13-32L21-24L19-18L14-16L8-22L11-15L6-11L2-13L-2-22Z',3)+path('#dbcaff','M1-26L6-32L6-27L14-23L17-18L9-22L8-17Z')
 fringe+=line(M,'M30-17L34-22',3)
 band=path(W,'M-26 0L-25-16Q-20-38-3-40L5-37Q-12-32-12-10L-15 4Z',4)+path(T,'M-24-6L-18-23L-15-22L-15-8Z')
 band+=dot(I,-16,2,18.5)+dot(T,-17,2,15)+dot(W,-18,0,14)+dot(I,-18,1,10.5)
 band+=line(A,'M-23-1V5M-18-5V6M-13-3V3',3)+line(W,'M-24 14L-23 19L-18 21',2.4)
 return group("Head",tr(pt,angle,-1 if turn=='left' else 1,1),hair+face+fringe+band)
def torso(hip,a,turn,lag):
 # high collar, raglan windbreaker with a cut-away hem and a pirate station insignia
 h=path(I,'M-25-12L-23-48L-6-73L13-71L29-47L27-1L-7 8L-25 5Z',4)
 h+=path(W,'M-15-40L28-52L24-11L10-4L-21-9Z')+path(T,'M-14-29L18-20L1-19L22-13L4-9L-18-12Z')
 h+=path(I,'M-8-48L17-52L18-47L13-47L12-30L7-28L8-42L-1-39Z')
 h+=path(S,'M-13-81L13-82L16-58L6-49L-13-58Z',4)+path(R,'M-12-72L12-78L15-68L-5-57Z')
 hood=path(A,'M-7-77Q-31-83-51-73Q-56-65-43-58L-44-47L-21-40L20-57L27-75L6-65Z',5)
 hood+=path(B,'M-50-66L-23-71L-35-65L-10-65L-33-57L-42-60L-46-53L-6-44L-8-67L-38-63Z')
 hood+=path(Y,'M-48-72Q-31-80-15-75L-36-72L-51-69Z')+line(I,'M-51-63L-30-60L-17-65',2.5)
 h+=hood
 if turn=='back':
  h+=path(A,'M-29-65Q-1-52 23-65L38-58L30-23L36-14L27-5L-32-4L-38-17L-32-28L-42-47Z',4)
  h+=path(B,'M-32-40L-18-8L16-7L-12-13L24-13L-22-26Z')
  h+=path(I,'M-21-30L-13-49L16-53L4-40L23-41L-11-13L-1-32Z')+path(W,'M-12-39L-8-46L6-47L-2-39Z')
 else:
  h+=path(A,'M14-58L26-72L36-66L33-50L37-43L34-24L44-18L39-7L26-9L24-39Z',4)
  h+=path(G,'M21-54L31-63L28-41L32-17L26-14Z')
  h+=path(A,'M-32-64L-5-58L5-49L-2-26L4-15L-4-5L-31-3L-45-13L-37-25L-42-43Z',4.5)
  h+=path(B,'M-31-58L-6-53L-12-41L1-44L-10-34L-13-19L-2-18L-29-8L-40-13L-34-22Z')
  h+=path(I,'M-23-23L-6-17L-27-15L-39-21ZM-9-50L-3-45L-6-32Z')+line(W,'M4-49L-2-28L2-15',2)
  h+=line(I,'M10-58L19-51L22-32',2.6)+path(M,'M19-36L24-37L25-28L21-26Z',1.8)
 h+=path(I,'M-28-6L21-10L21 2L-21 6Z')+path(P,'M-16-5L8-7L6-1L-16 0Z')+path(W,'M6-8H18V0H6Z')+path(I,'M10-6H16V-3H10Z')
 tag=path(M,'M-4-1L3-2L6 18L0 40L-10 37L-6 23Z',3)+path(W,'M-7 26L2 22L2 26L-7 31ZM-5 19L2 16L3 19L-5 22Z')
 return group('Jacket',tr(hip,a),h+group('Pass',tr((-22,-6),lag-a*.54),tag))

def shoe(pt,a,front,zoom):
 # foot pad meets baseline at ankle +15
 h=path(W if front else T,'M-17-13L-7-10L5-14L10-5L25 0Q33 1 33 10L27 13L7 13L2 10L-4 13L-17 13L-19 7Z',4)
 h+=path(T if front else E,'M-18 4L-13-9L-4-7L-7-4L-1 2L27 6L30 9L12 9L3 6L-15 8Z')
 h+=path(I,'M-17-10L5-12L17-1L9 4L-6 3L-11-4L-18-4Z')
 h+=path(A,'M-16-4L-5 0L12-4L1 4L-13 4ZM10 8L28 8L26 12L15 12Z')
 h+=line(W,'M3-6L10-9M7-3L14-6',2.5)+line(I,'M-19 7L-7 8M12 6L30 6',1.7)
 h+=path(M,'M-19-8L-13-7L-13-3L-19-4Z')
 return group('sole'+str(front),tr(pt,a,zoom*1.13,zoom),h)
def bone(name,start,end,standard,art,mirror=1):
 return group(name,tr(start,ang(start,end)-90,mirror,max(.12,length(start,end)/standard)),art)
def leg(side,joint,knee,foot,front,zoom=1):
 a=foot[2];foot=foot[:2]
 shade=P if front else '#403966'; lite=E if front else '#7672a8'
 u=path(D,'M-17-5Q2-23 17-6L26 12L22 16L26 36L20 52Q16 67-8 65L-21 54L-24 42L-20 35L-25 18Z',5)
 u+=path(shade,'M-17 1L-6 9L-1 40L-9 52L-18 45L-10 43L-20 35L-22 16Z')
 u+=path(I,'M16 1L23 15L20 30L13 21L17 41L8 56L6 26L-4 14L12 20Z')
 u+=path(lite,'M-19 3L-16 14L-19 29L-22 16Z')
 u+=path(A if front else B,'M-14 4L-9 9L-10 28L-15 34Z')
 u+=path(D,'M-18 24L1 21L4 36L-1 42L-17 41L-21 35Z',2.5)+path(shade,'M-19 24L0 22L1 27L-6 31L-20 29Z')
 u+=line(lite,'M-15 26L-4 25',1.5)
 lower=path(D,'M-19-4Q-5-17 15-10L23 0L21 8L24 20L15 35L17 43L10 49L-13 48L-20 40L-17 32L-25 23L-18 19L-23 11Z',5)
 lower+=path(shade,'M-20-1L-11-7L9-6L-11 0L0 5L-15 4L-18 12L-6 22L-20 21L-14 30L-7 30L-11 38L9 41L-15 41L-15 31L-22 24L-17 19L-21 11Z')
 lower+=path(I,'M-4 11L20 1L13 12L21 18L8 33L14 41L-5 36L5 33L0 29L12 20L9 17L15 10L-2 16Z')
 lower+=path(lite,'M-20 1L-16-3L-12-1L-19 4ZM-18 21L-9 26L-14 28Z')
 lower+=path(A if front else B,'M-16 40L12 41L11 47L-11 47Z',2)+line(I,'M-7 41V47M-2 41V47',1.5)
 lower+=path('#aaaaff' if front else '#6b6cb4','M-18-5L-11-7L-18 4L-19 14L-22 10ZM-22 23L-16 26L-12 36L-18 32Z')
 return bone('Cargo'+side,joint,knee,54,u)+bone('Fold'+side,knee,foot,55,lower)+shoe(foot,a,front,zoom)
def hand(pt,a,pose,front,power):
 if pose=='palm':
  h=path(D,'M-11-9L7-9L16-2L26 2L27 7L19 9L1 9L-15 7L-18 3L-13-2Z',3.5)
  h+=path(F,'M9 1L17 0L26 3L26 6L15 6L9 4Z')+line(I,'M20 2L19 6',2)+path(W,'M-10-6L7-7L10-2L-14 0Z')
 elif pose=='sign':
  h=path(S,'M-8-9L1-11L12-18Q19-20 17-14L10-7L27-9Q32-8 30-4L14 2L18 9L12 13L-3 11L-10 7Z',4)+path(F,'M4-4L24-8L29-6L7 1Z')+path(D,'M-8-10L7-10L11 3L9 10L-4 11L-11 4Z')
 else:
  h=path(S,'M-5-10L7-14L15-12L19-6L18 5L12 10L1 12L-8 8Z',4)
  h+=path(F,'M5-12L14-11L18-5L16 4L9 4Z')+line(I,'M11-6L17-5M12-1L17 0',1.6)
  h+=path(D,'M-10-8L4-13L11-6L9 4L15 7L7 11L-9 9Z',2.5)
  h+=path(P,'M-7-5L3-11L7-6L-3-2Z')+line(A,'M4-5L6 1',2.7)
 return group('hand'+str(front),tr(pt,a,power,power),h)
def arm(side,start,elbow,wrist,front,power=1):
 # large break in sleeve color beyond elbow
 base=A if front else '#b8de25';mid=B if front else '#608624'; low=G if front else '#314b31'
 u=path(base,'M-14-7Q4-24 18-6L21 8L17 14L23 26L19 40L8 46L-14 43L-22 37L-25 26L-21 22L-24 8Z',4.6)
 u+=path(mid,'M15-5L19 8L14 13L20 26L12 40L-18 39L-19 31L2 33L15 25L6 18Z')
 u+=path(low,'M19 25L16 38L-14 40L-2 35L4 29L12 29Z')
 u+=path(Y if front else B,'M-19 11L-14-4L-2-12L8-10L-7-4L-11 5Z')
 u+=path(I,'M-21 12L-13 9L-6 13L-13 14L-9 19L-24 22ZM-20 25L-4 21L-12 30L-20 31Z')
 u+=path(W,'M-18 4L-8-2L-14 6L-19 8Z')
 l=path(base,'M-16-6L-2-11L17-8L22-2L18 5L20 12L12 23L13 29L-11 31L-18 24L-18 18L-23 14L-20 8L-23 3Z',4.5)
 l+=path(mid,'M-20 4L-19 15L-10 16L-4 24L6 17L1 27L-13 28L-17 23L-16 18L-22 14Z')
 l+=path(I,'M-19 8L-6 9L-19 13ZM8-8L18-3L14 3L6 8L2 13L13 10L13 16L6 25L19 14L17 7L21-3Z')
 l+=path(Y,'M-17-4L-10-8L1-6L-12-2L-16 4Z')
 l+=path(W if front else T,'M-13 23L13 24L10 39L-9 39Z',3.7)+path(T if front else E,'M-11 25L-3 24L-5 37L-9 37Z')+line(I,'M-10 28L13 31M-9 33L12 35',1.8)
 pose=wrist[2] if len(wrist)>2 else 'fist'
 a=wrist[3] if len(wrist)>3 else ang(elbow,wrist)
 return bone('Raglan'+side,start,elbow,39,u)+bone('Cuff'+side,elbow,wrist[:2],42,l)+hand(wrist[:2],a,pose,front,power)

def draw(p,scale=1):
 x,y,a,tilt=p['body']; hip=(x,y)
 # arm and leg A are near except when rolling through a turn
 turn=p.get('turn','right'); twist=p.get('twist',1)
 side=1 if twist>=0 else -1
 legs=[];arms=[]
 for j,key in enumerate('ab'):
  k,f=p[key]; e,w=p[key.upper()]
  z=1 if j else -1
  near=p.get('legs',0)==j
  legs.append(leg(key,at(hip,(z*12*twist,1),a*.4),k,f,near,p.get(key+'scale',1)))
  front=p.get('arms',0)==j
  arms.append(arm(key,at(hip,(z*19*twist,-55+z*2),a),e,w,front,p.get(key.upper()+'scale',1)))
 n=p.get('legs',0);q=p.get('arms',0)
 torsoart=torso(hip,a,turn,p.get('drag',0))
 headart=head(at(hip,(-4 if turn=='left' else 7,-89),a),tilt,turn,p.get('blink',False),p.get('flick',0))
 pants=group('Belt',tr(hip,a),path(D,'M-24-9L21-12L27 7L17 20L-8 21L-27 11Z',4)+path(I,'M-16 2L20-4L7 10L15 18L-10 15Z'))
 art=arms[1-q]+legs[1-n]+pants
 if p.get('cross',False): art+=torsoart+legs[n]
 else:art+=legs[n]+torsoart
 art+=headart+arms[q] if p.get('shield',False) else arms[q]+headart
 if p.get('plant',False): art=legs[1-n]+pants+torsoart+arms[1-q]+headart+arms[q]+legs[n]
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(512*scale)}" height="{round(384*scale)}" viewBox="-256 -320 512 384" stroke-linecap="round" stroke-linejoin="round">{art}</svg>'
def render(p,s=1):
 return Image.open(BytesIO(resvg_py.svg_to_bytes(svg_string=draw(p,s)))).convert('RGBA')


