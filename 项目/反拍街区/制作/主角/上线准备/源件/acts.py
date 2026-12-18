"""Authoring exposures at the real action frames. Engine handles horizontal displacement."""
from rin import *
from studio import read,dip,lift,gunlow,gunup,poseup,hook,wink
from collections import defaultdict
A='Apai';M='Mio';Rin='Rin';book={};strikes={}
game=Path('D:/やりたい放題/2D肉鸽')
def cfg():
 a=game/'Assets/Resources/Backbeat/Config'
 return {row['id']:row for file in a.glob('tbaction.json') for row in json.loads(file.read_text(encoding='utf-8-sig'))}
actions=cfg()
def clip(who,k,n,frames,loop=False,contact=()):
 frames=dict(frames)
 assert min(frames)==0 and max(frames)<n and not (set(contact)-frames.keys()),(who,k,n,frames.keys(),contact)
 assert (who,k) not in book
 book[who,k]=n,loop,dict(sorted(frames.items()))
 if contact:strikes[who,k]=list(contact)
def r(k,n,frames,loop=False,hits=()):clip(Rin,k,n,frames,loop,hits)
def action(who,k,hit,n,frames,key=None):
 act=actions.get(key or k,{})
 assert act.get('strike',hit)==hit,(k,act)
 total=act.get('length',n)
 if total!=n:
  t0=max(hit+2,0);frames={t if t<=t0 else min(total-1,round(t0+(t-t0)*(total-1-t0)/(n-1-t0))):v for t,v in frames.items()}
 clip(who,k,total,frames,False,(hit,))
def attack(k,hit,n,frames,key=None):action(Rin,k,hit,n,frames,key)
def get(w,k,t):return g.at(book[w,k][2],t)
def exposed(k,t):return e.current(e.mio[k][2],t)
def old(k,t):return e.current(ap.book[k][2],t)
motion=defaultdict(dict)
for k,t,po in read():motion[k][t]=po
for k,d in motion.items():r(k,96,d,True)
# Shift the pelvis over the planted foot on every passing position. Blades trail behind the elbow.
for weapon in ['','Gun']:
 isgun=bool(weapon)
 state='gun' if isgun else 'sword';rest=gunidle if isgun else idle
 for k in ['Run','In','Out']:
  seq={};along=k=='Run';rear=k=='In'
  for i,(t,step) in enumerate(ap.book[k][2]):
   x,y,a,h=step['body'];theta=math.cos(2*math.pi*t/ap.book[k][0])
   if along:
    legs=(*step['a'],*step['b']);hip=(x-2,y-3,28+theta*4,h)
    hand=(-60+theta*17,-104+theta*13) if not isgun else (-28+theta*48,-129-theta*12)
    ahead=(88-theta*16,-148+theta*21)
    el=(-32+theta*19,-133+theta*16);ef=(77-theta*7,-113)
    arc=(-186+theta*8 if not isgun else 27-theta*15);far=-10+theta*15
   else:
    def ankle(k,f):
     return (k,(f[0],max(-54,min(-19,f[1]+(14 if rear else -14))),f[2]))
    legs=(*ankle(*step['a']),*ankle(*step['b']))
    hip=(x,y-3,a-4 if rear else a+6,h)
    hand=(-60-theta*15,-123+theta*22);ahead=(62+theta*15,-135-theta*21)
    el=(-58,-141+theta*17);ef=(55,-112-theta*9)
    arc=(-133 if rear else -167)+theta*14 if not isgun else 54+theta*19;far=-48+theta*16
   seq[t]=pose(*hip,legs,hand,arc,ahead,far,23+theta*6 if along else theta*9,el=el,ef=ef,mode=state,back=rear,turn=rear,sheath=185 if along else 157)
  r(weapon+k,ap.book[k][0],seq,True)
low=pose(2,-70,44,9,crouch,(-36,-73),-191,(96,-87),-15,25,el=(-22,-112),ef=(81,-80),sheath=193)
glide=pose(-7,-48,52,6,((-59,-41),(-112,-19,7),(75,-53),(100,-24,-16)),(-51,-61),-188,(100,-75),-15,18,el=(-17,-104),ef=(67,-59),sheath=194)
coil=pose(-17,-92,6,6,stride,(-72,-100),-170,(49,-119),-8,7,el=(-73,-140),ef=(43,-97),sheath=157)
rise=pose(6,-127,15,-8,leap,(-60,-139),-198,(73,-192),-35,1,el=(-42,-165),ef=(85,-155))
air=pose(-3,-113,9,-1,((-32,-83),(-87,-84,49),(49,-115),(51,-57,23)),(-61,-133),-192,(77,-149),-4,36,el=(-53,-167),ef=(59,-115))
peak=mod(air,hip=(-9,-110),a=-8,h=6,w=(-79,-150),arc=-176,flow=44)
fall=mod(air,hip=(2,-95),a=29,h=12,legs=((-52,-65),(-66,-44,28),(72,-74),(76,-24,5)),w=(-32,-158),arc=-147,off=(99,-130),flow=65)
soar=mod(air,hip=(15,-83),a=62,h=16,legs=((-58,-69),(-114,-99,36),(73,-67),(18,-38,6)),w=(-42,-106),arc=-181,off=(145,-113),flow=37,el=(-3,-126),ef=(100,-103))
hurt=pose(-16,-95,-18,-19,stride,(-85,-87),-158,(38,-162),-22,4,el=(-88,-132),blink=True)
reel=mod(hurt,hip=(-28,-93),a=-35,h=-31,w=(-116,-108),arc=-149,off=(14,-121),el=(-116,-145),flow=-11)
fly=mod(reel,hip=(-11,-72),legs=((-9,-104),(38,-88,-7),(57,-56),(104,-84,-24)),a=-65,h=-56,w=(-118,-79),arc=-161,off=(-64,-152),el=(-125,-126),flow=48,sheath=189)
flat=pose(-7,-42,-87,-68,((55,-57),(83,-15,0),(64,-24),(117,-17,-7)),(-89,-43),-178,(-27,-58),0,32,el=(-76,-53),ef=(-49,-76),blink=True,sheath=184)
kneel=pose(-17,-55,24,31,((-55,-25),(-95,-18,3),(56,-72),(60,-15,0)),(-68,-54),-171,(76,-50),-20,18,el=(-59,-95),ef=(56,-97),sheath=186)
def guns(po,arc=38,far=None,**kw):
 return mod(po,mode='gun',arc=arc,far=po['far'] if far is None else far,**kw)
def armed(po,gm):
 if not gm:return po
 if po is flat:return guns(po,-10,8)
 if po is fly:return guns(po,-128,-31)
 if po is soar:return guns(po,4,-4)
 if po is reel or po is hurt:return guns(po,-115,-25)
 if po is kneel:return guns(po,17,-2)
 return guns(po,26 if po in (low,glide) else 44)
def alternate(seq,gm):return {t:armed(v,gm) for t,v in seq.items()}
for pre in ['','Gun']:
 gm=bool(pre);rest=gunidle if gm else idle
 for k,n,frames in [
 ('Jump',16,{0:low,2:rise,5:mod(rise,arc=-205,flow=-11),8:air,12:peak}),
 ('Chase',11,{0:coil,2:rise,5:air,8:peak}),
 ('Apex',14,{0:air,4:peak,9:air}),('Fall',16,{0:air,3:fall,7:mod(fall,arc=-118,flow=80),12:fall}),
 ('Land',5,{0:low,1:glide,2:low,4:coil}),('Slide',15,{0:coil,2:low,4:glide,9:low,12:coil,14:idle}),
 ('AirSlide',15,{0:air,2:soar,6:mod(soar,a=54,flow=49),9:soar,11:fall,14:air}),
 ('Hurt',21,{0:hurt,2:reel,5:hurt,9:low,13:coil,17:idle}),('AirHurt',21,{0:hurt,2:reel,4:fly,10:reel,16:air}),
 ('Down',26,{0:fly,3:flat,6:mod(flat,hip=(-2,-40),a=-79),9:flat,21:kneel}),
 ('Rise',19,{0:flat,4:kneel,8:low,12:coil,16:idle}),
 ('Lose',53,{0:hurt,3:reel,7:fly,11:flat,21:kneel,28:mod(kneel,h=18,flow=32),37:kneel,45:mod(kneel,h=43,blink=True)}),
 ('Win',72,{0:idle,6:hook,12:show,19:wink,25:poseup,31:mod(poseup,arc=-96,h=-6),36:poseup,45:wink,55:show,63:mod(show,h=-13,flow=-10),69:show})]:
  seq=alternate(frames,gm)
  if gm:
   for t,q in frames.items():
    if q is idle:seq[t]=rest
   if k=='Win':seq.update({19:guns(wink,-111,-84),25:guns(poseup,-110,-81),31:guns(poseup,-97,-94),36:guns(poseup,-109,-85),45:guns(wink,-112,-82)})
   if k in ('Lose','Down'):seq={t:(guns(q,-12,5) if q['a']<-73 else q) for t,q in seq.items()}
  r(pre+k,n,seq)
# Handing the UI the same cels at twice the native resolution.
def portraits():
 folder=home/'展示';folder.mkdir(exist_ok=True)
 for k in ['Select','Win','Lose','GunIdle','Idle']:
  for t,q in book[Rin,k][2].items():
   im=raster(draw(q,2));canvas=Image.new('RGBA',(960,784) if k=='Select' else (1344,840))
   canvas.paste(im,((552 if k=='Select' else 672)-832,740-1024))
   assert sum(canvas.getchannel(3).histogram()[1:])==sum(im.getchannel(3).histogram()[1:]),(k,t,im.getbbox())
   canvas.save(folder/f'Rin_{k}_{t:02d}.png')
if __name__=='__main__':portraits()

