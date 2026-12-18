from score import *
import blade as d
import charge as c
# Draw exactly from the full coil and hold the wrist past the collision.
ripple=mod(c.loaded,hip=(-18,-60),a=48,w=(-12,-90),off=(13,-101),flow=49)
openblade=mod(v.sheath,hip=(3,-66),a=51,w=(21,-92),arc=-174,depth=.33,off=(-36,-91),el=(-20,-123),ef=(-3,-59),legs=d.heel,flow=24,h=-7)
knife=mod(v.dash,w=(76,-82),arc=-193,depth=.42,hip=(20,-61),flow=26,h=4,legs=d.heel)
flash=mod(v.slice,hip=(47,-65),a=49,h=-7,w=(158,-103),arc=-7,el=(99,-82),front=False,ef=(42,-108),off=(-27,-112),depth=1.22,sw=1.78,flow=36,legs=d.straddle)
blast=mod(flash,hip=(49,-76),a=35,w=(156,-154),arc=-20,el=(94,-113),sw=1.58,flow=80)
after=mod(v.throughback,hip=(32,-72),a=54,w=(50,-162),arc=-117,el=(61,-94),off=(-29,-84),legs=d.straddle,flow=73)
close=mod(v.sheath,legs=d.heel,a=22,hip=(-4,-76),flow=-7)
uncoil=mod(c.loadedgun,a=14,hip=(-12,-78),w=(64,-151),arc=21,off=(74,-94),far=-24,el=(11,-164),ef=(56,-63),flow=-6)
rail=mod(v.fire,a=25,h=-7,hip=(16,-101),legs=d.straddle,w=(145,-119),off=(125,-162),arc=-1,far=-1,el=(84,-105),ef=(66,-151),gd=1.46,flow=19)
recoil=mod(rail,a=-17,hip=(-8,-106),w=(88,-145),off=(72,-197),arc=-18,far=-20,el=(16,-101),ef=(19,-151),flow=-33)
cool=mod(v.cross,a=-12,h=7,w=(-38,-200),off=(58,-109),arc=-124,far=-46,el=(-83,-141),ef=(24,-65),flow=-16)
reveal={0:get(Rin,'RBladeCharge',32),2:ripple,4:openblade,6:knife,7:mod(knife,w=(106,-119),arc=-76,depth=.43,front=False),8:flash,11:blast,14:after,18:v.behind,22:close,26:v.lock,29:v.sheath,32:v.coil,36:v.idle}
put(Rin,'RBladeFull',38,8,reveal)
put(Rin,'RBladeFullHigh',38,8,{**reveal,7:mod(knife,w=(68,-133),arc=-88,depth=.6),8:mod(flash,hip=(23,-121),a=8,h=-24,w=(82,-179),arc=-54,el=(39,-133),flow=11),11:mod(blast,hip=(27,-111),a=23,h=-26,w=(102,-197),arc=-40,el=(63,-153)),14:v.high,16:v.recoil})
put(Rin,'RGunFull',38,8,{0:get(Rin,'RGunCharge',32),2:uncoil,4:d.align,6:mod(d.align,hip=(-3,-87),off=(122,-148),w=(115,-101)),7:mod(rail,gd=1.09),8:rail,11:recoil,14:mod(recoil,arc=-39,far=-9,h=8),17:cool,20:v.peel,24:v.cross,28:v.sight,33:v.gunidle,36:v.gunidle})

