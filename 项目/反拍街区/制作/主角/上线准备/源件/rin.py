"""RIN • house tempo. Local drawings are in 1/120 m, +y down, facing screen right."""
import sys,io,math,os,json,hashlib,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
home=here.parent
sys.path.insert(0,str(home.parent/'地面承力'/'源件'))
import ground as g
from ground import ap,e
from body import p,l,o,at,ang,length,between,svg,raster,group,tr,mod,elbow,Image
I='#100E23';N='#192344';B='#3A5286';D='#657BB4';H='#94EBFF';C='#42B7F0';A='#FF5827';R='#BD2D32';V='#692745';S='#FFA56C';W='#FFFBE9';Y='#FFBE48';K='#6F3B40'
def face(blink=False,back=False,smile=False):
 hair=p(N,'M-24 29L-45 22L-36 13L-53 5L-42-7L-45-27L-23-36L13-33L34-24L28-5L13 11Z',4)
 crest=p(H,'M-34 3L-53-16L-35-18L-58-41L-24-35L-36-50L1-40L11-48L26-36L45-34L36-22L48-20L32-10L25-11L19-15L13-9L1-15L-13-6L-7-18L-24-9Z',4)+p(C,'M-50-37L-11-21L-35-19L-43-14L-32-2L-17-14L-12-13L1-22L8-15L18-22L26-13L35-22L21-17L23-27L0-24L-21-32L-14-22Z')+p(W,'M-48-38L-24-32L-6-24ZM-22-42L12-31L12-36L26-31L36-32L23-26L1-29Z')
 if back:return hair+p(B,'M-29-16L23-18L32-7L12 14L5 32L-28 15Z')+crest+l(A,'M-39 2L4 11L24 3',6)
 f=p(S,'M-18-24L28-21L31-5L37 3L31 6L32 15L20 26L2 24L-3 36L-21 25L-13 12L-18 6Z',4)
 f+=p('#CA5744','M-18-12L14-19L7-3L3 2L8 4L5 13L20 24L-4 20L-10 30L-20 24Z')+p(N,'M-28-19L16-19L-2-2L4 10L-6 7L-11 17L-24 3Z')
 f+=p(W,'M9-3L28-7L27 1L15 4Z',2)+o(I,23,-2,3.9)+o(W,24,-4,1.2) if not blink else l(I,'M12 0L25-3',3)
 f+=l(I,'M7-10L18-7L30-14',4)+l(I,'M14 11L26 9' if not smile else 'M11 8L19 13L29 9',2.3)+l(W,'M7 6L13 4',2)
 f+=p(S,'M-8 1Q-22-10-24 2Q-23 14-9 14Z',3)+l(K,'M-19 3L-14 7L-13 4',2)+o(H,-15,14,5,2)+l(A,'M-34-8L-14-3L-4-9',5)
 return hair+f+crest
def collar(back=False):
 a=p(N,'M-29-72L11-74L36-58L27-17L32 7L-24 10L-29-35L-40-57Z',5)
 a+=p(B,'M0-49L31-57L14-20L2-16L16-39L-3-25Z')+p(H,'M-3-58L23-51L1-35L9-48L-7-45Z')
 a+=p(A,'M-45-84L-16-74L1-64L-3-38L-16-3L-41-9L-32-39L-40-57L-34-68ZM10-65L30-75L42-56L26-15L17-13L26-50Z',4)
 a+=p(R,'M-36-66L-8-48L-27-51L-18-32L-39-12L-29-36ZM31-53L38-55L24-20L29-46Z')+l(Y,'M-38-78L-11-66L-6-52M22-67L31-68L35-57',4)
 if back:a+=p(A,'M-35-57L17-67L30-54L21-24L-15-4L-34-7Z')+p(I,'M-29-56L15-59L-7-35L3-37L-13-13L-10-31L-25-21L-9-46Z')+l(H,'M-22-37L9-51L-16-19',4)
 a+=p(A,'M-37-81L-9-76L9-70L33-77L25-60L2-56L-27-64Z',3)
 a+=p(I,'M-28-9L27-15L27 1L-26 9Z',3)+l(D,'M-22-5L23-10',3)+p(H,'M4-11L23-13L23-3L6 0Z',2)+l(N,'M10-7L19-8',3)
 return a
def stream():
 return p(R,'M3-4L-50 18L-99 21L-76 32L-114 46L-61 38L1 8Z',4)+p(A,'M1-9L-62 6L-106-2L-86 12L-131 16L-66 25L3 5Z',4)+p(Y,'M-14-1L-71 11L-49 16Z')+l(W,'M-42 7L-48 21M-53 9L-59 23',4)
def blade():
 return p(N,'M-41-6L27-7L26 7L-40 6Z',3)+l(H,'M-36-4L-40 4M-28-4L-32 4M-20-4L-24 4M12-4L8 4',3)+p(H,'M16-10L120-8Q164-9 199-24L170-1Q138 10 19 9Z',4)+p(W,'M23 3L115 2L98 6Q147 4 185-15L168-3Q136 7 22 7Z')+p(B,'M21-9L113-6L153-10L86-1L95-6L60-2L68-6L24-3Z')+p(A,'M16-21L28-24L29 1L22 20L15 17L19 1Z',3)+o(Y,23,-1,5,2)+l(W,'M47-6L38 5M56-6L50 5',3)
def sheath(stowed):
 return p(N,'M1-8L141-7L184-12L178 0L114 8L0 8Z',4)+p(B,'M18-5L153-3L94 0L150 2L17 5Z')+p(A,'M0-12L16-11L14 11L0 10ZM152-7L169-8L166 1L150 3Z',3)+l(H,'M30-6L25 6M40-6L35 6',3)+(p(I,'M-55-7L2-5L2 6L-55 6Z',3)+l(H,'M-46-5L-43 5M-34-5L-31 5M-22-5L-19 5',4)+p(A,'M-7-16L3-18L4 17L-4 20Z',3) if stowed else '')
def gun(far=False):
 return p(N,'M-16-24L57-24L59-5L43-1L30-2L20 8L8 9L2 19L-16 16L-8-6L-17-9Z',4)+p(C if far else H,'M-19-25L-7-29L53-27L60-22L58-12L45-11L35-14L23-10L-15-11Z',3)+p(W,'M-6-26L53-25L55-20L21-21L16-17L8-21L-16-22Z')+p(I,'M1-21L6-21L0-12L-5-12ZM11-20L15-21L10-13L5-13ZM43-23L54-23L54-16L42-16Z')+p(A,'M37-31L46-31L49-25L35-25ZM20-10L38-10L34-5L16-4Z',2)+l(B,'M4 6L15 5L19 0',3)
def thigh(n):
 return p(N,'M-18-5L11-11L21 8L18 30L24 45L14 63L-14 62L-24 43L-18 36L-24 17Z',4)+p(B if n else '#273469','M-18 3L4 8L-4 20L12 15L17 31L-8 43L-17 38L-11 20L-21 18Z')+p(I,'M-23 18L15 23L17 35L-23 28Z')+l(H,'M-21 20L-10 22',4)+p(D,'M4 35L17 30L10 39L14 39L-8 51Z')
def shin(n):
 return p(N,'M-16-3L13-6L19 11L13 32L17 46L10 59L-10 60L-18 51L-15 42L-20 19Z',4)+p(B if n else '#243263','M-13 7L13 5L4 19L7 24L-6 40L-16 28Z')+p(A if n else R,'M-15 8L-3 17L-6 36L-17 23Z')+l(H,'M-13 40L11 36M-14 47L13 43',3)
def sneaker():
 return p(W,'M-14-13L4-17L23-4L37 2L40 10L31 15L-17 14L-20 7Z',4)+p(H,'M-16 9L11 7L37 6L34 12L-16 12Z')+p(N,'M-15-12L5-15L13-6L26 0L10 5L-15 5Z')+p(A,'M-17 4L-11-7L-6-8L-4 0L16-3L2 4Z')+l(W,'M6-10L-1-6M13-6L6-3',3)
def sleeve(n):
 return p(A if n else R,'M-17-5L-3-14L13-10L21 7L15 15L21 28L12 43L-10 48L-19 38L-17 26L-23 19Z',4)+p(R if n else V,'M-15 5L-6 22L11 17L-1 32L14 31L-3 43L-15 38Z')+p(Y,'M-17 0L-4-10L9-8L17 3L2-3Z')+l(I,'M-18 14L16 10M-14 33L15 28',5)+l(W,'M-8 18L13 15',3)
def wrist(n):
 return p(N,'M-13-6L12-7L15 7L9 49L-11 48L-16 13Z',4)+p(B,'M-10 5L9 4L5 17L-9 31L-11 17Z')+l(H if n else C,'M-12 12L11 6M-9 19L10 14M-9 39L10 36',4)
def grip():
 return p(N,'M-12-9L-4-14L9-11L14-5L11 8L3 12L-11 8L-15 2Z',3)+p(B,'M-12-5L-4-11L8-9L-2-4L5 2L-7 7Z')+l(H,'M-8 0L0-4M-3 5L6 1',3)+l(A,'M-11-7L-3-10',3)


stand=((-39,-66),(-53,-15,0),(56,-64),(51,-15,0))
stride=((-42,-56),(-82,-18,5),(70,-66),(64,-15,0))
leap=((-43,-76),(-86,-103,76),(56,-131),(45,-73,25))
lunge=((-43,-55),(-96,-24,13),(75,-63),(66,-15,0))
crouch=((-46,-49),(-79,-15,0),(62,-56),(64,-15,0))
def pose(x,y,a,h,legs,w,arc,off,far=-6,flow=0,**kw):
 return dict(hip=(x,y),a=a,h=h,legs=legs,w=w,arc=arc,off=off,far=far,flow=flow,**kw)
idle=pose(-4,-116,9,-2,stand,(-53,-116),-162,(78,-148),-5,-6,el=(-58,-148),ef=(63,-112),sheath=155)
gunidle=pose(-8,-115,5,0,stand,(-22,-112),29,(83,-139),-8,2,el=(-61,-127),ef=(69,-121),mode='gun',sheath=157)
show=pose(-9,-121,-4,-4,stand,(-69,-159),-130,(76,-171),-3,5,el=(-65,-116),ef=(42,-123),smile=True,sheath=161)
slice=pose(27,-90,45,9,lunge,(126,-126),-3,(-32,-120),flow=19,el=(71,-111),ef=(10,-141),twist=-1,back=True,front=True,depth=1.07,sw=1.38,sheath=185)
fire=pose(9,-99,21,1,stride,(122,-111),-3,(127,-154),-3,15,mode='gun',el=(71,-103),ef=(85,-147),sheath=164)
def layers(q):
 items=[];hip=q['hip'];a=q['a'];mode=q.get('mode','sword');twist=q.get('twist',1)
 point=at(hip,(7,-95),a)
 def add(key,art,pt,theta=0,x=1,y=1):
  items.append((key,art,(*pt,theta,x,y)))
 def segment(k,art,f,t,h):
  add(k,art,f,ang(f,t)-90,1,max(.1,length(f,t)/h))
 def leg(near):
  k,f=q['legs'][:2] if near else q['legs'][2:];side='Lead' if near else 'Rear'
  segment(side+'Hip',thigh(near),at(hip,(-13 if near else 13,1),a*.33),k,54)
  segment(side+'Shin',shin(near),k,f,55)
  add(side+'Shoe',sneaker(),f[:2],f[2],q.get('kick' if near else 'lift',1),q.get('kick' if near else 'lift',1))
 def arm(near):
  side='Near' if near else 'Far'
  joint=at(hip,((-21 if near else 21)*twist,-60),a)
  w=q['w'] if near else q['off']
  j=q.get('el' if near else 'ef') or elbow(joint,w,1 if near else -1)
  segment(side+'Coat',sleeve(near),joint,j,45);segment(side+'Wrap',wrist(near),j,w,46)
  angle=q['arc'] if near else q['far']
  if mode=='gun' or (mode=='one' and not near):add(side+'Pistol',gun(not near),w,angle,q.get('gd',1),1)
  if near and mode=='sword':add('Sword',blade(),w,angle,q.get('depth',1),q.get('sw',1))
  add(side+'Grip',grip(),w,angle)
 def portrait():add('Crest',face(q.get('blink'),q.get('turn'),q.get('smile')),point,q['h'])
 def chest():add('Zip',collar(q.get('back')),hip,a)
 # Scabbard anchors to the hip. Tilting it up keeps it clear of the floor in low strikes.
 attach=at(hip,(-20,-21),a)
 sa=q.get('sheath',180+min(10,max(-25,a*.32-11)))
 if 80<sa<180:sa=max(sa,180-math.degrees(math.asin(max(0,min(1,(-attach[1]-10)/186)))))
 add('Scabbard',sheath(mode!='sword'),attach,sa,.84,1)
 add('Ties',stream(),at(hip,(-20,-16),a),q['flow'])
 arm(False);leg(False)
 if not q.get('highkick'):leg(True)
 chest()
 if mode!='gun':
  add('HolsterL',gun(),at(hip,(-24,-5),a),0 if a<-58 else 114+a*.45,.78,.74)
  if mode!='one':add('HolsterR',gun(True),at(hip,(12,-8),a),70+a*.45,.68,.7)
 if q.get('front'):portrait()
 arm(True)
 if not q.get('front'):portrait()
 if q.get('highkick'):leg(True)
 return items
def draw(q,s=1):
 return svg(q if type(q)==list else layers(q),s,(-416,-512,832,768))
def proof():
 from PIL import ImageDraw,ImageFont
 im=Image.new('RGB',(1550,700),'#28243d');d=ImageDraw.Draw(im);font=ImageFont.truetype('consolab.ttf',21)
 d.line((0,344,1550,344),fill='#655d83')
 for i,(key,po) in enumerate([('BLADE',idle),('DUAL',gunidle),('CUT',slice),('FIRE',fire)]):
  cell=raster(draw(po))
  X=[284,615,969,1345][i]
  im.paste(cell,(X-416,344-512),cell)
  d.text((X-47,365),key,font=font,fill=H)
 for i,(key,cell,pt) in enumerate([('APAI',ap.render(ap.base),(256,320)),('MIO',e.render(e.idle),(384,480)),('RIN',raster(draw(idle)),(416,512)),('RIN',raster(draw(gunidle)),(416,512)),('SELECT',raster(draw(show)),(416,512))]):
  cell=cell.resize(tuple(round(v*.6) for v in cell.size),Image.Resampling.LANCZOS)
  x=190+i*296;im.paste(cell,(x-round(pt[0]*.6),642-round(pt[1]*.6)),cell)
  d.text((x-36,652),key,font=font,fill=W)
 im.save(home/'预览'/'Rin.png')
if __name__=='__main__':proof()

