"""Paint masks and local displacements in original sheet coordinates.
The two RGBA/RG maps store three independent inverse bind offsets. UV only.
No outline or graphic is generated in the player."""
from stride import *
def plates():
 # Keep the eyes, hand support, sleeve emblem and pocket stitch work rigid.
 global X,Y
 def canvas(name,w,h,ox=0,oy=0):
  global X,Y,key
  key=name
  Y,X=np.mgrid[:h:2,:w:2].astype('f')+.5;X+=ox;Y+=oy
 def smooth(v):
  t=np.clip(v,0,1);return t*t*(3-2*t)
 def spot(x,y,w,h):return np.exp(-((X-x)/w)**2-((Y-y)/h)**2)
 def send(*terms):
  # positive screen-space y points down
  d=np.stack([x+0*X for pair in terms for x in pair],axis=2)
  for suf,sl in [('AB',d[:,:,:4]),('C',d[:,:,[4,5,4]])]:
   v=np.rint(np.clip(sl*2+128,0,255)).astype('uint8')
   Image.fromarray(v).save(work/(key+suf+'.png'))
 def wave(weight,amplitude,phase):
  return (weight*amplitude*np.sin(phase),weight*amplitude*np.cos(phase))
 # Drifting tips and a separately turning hood and far hand. Narrow
 # guard area keeps both hand-drawn lid exposures registered.
 canvas('Current',1254,1254)
 guard=smooth((np.hypot((X-300)*.78,Y-760)-106)/105)
 lock=spot(299,230,220,191)*guard
 hood=spot(584,339,167,270)*guard
 bangs=spot(66,686,136,250)*guard
 tail=spot(558,85,220,135);short=spot(750,147,88,84)
 side=spot(1125,565,131,192)
 sleeve=spot(836,771,222,197)
 send((lock*23+bangs*8-hood*8-7*sleeve,lock*8+bangs*22+hood*6-9*sleeve),
      (-lock*9+bangs*8-7*tail+12*side, -lock*17+hood*13-11*bangs+17*short+33*tail+6*side),
      (16*tail-11*short-21*side+hood*7-8*bangs, -9*tail-17*short+25*side-9*hood+6*bangs))
 # Two pieces of webbing, inked return edges where the originals intersect.
 canvas('Jacket',1024,840)
 loose=spot(336,119,117,145);collar=spot(333,315,109,118)
 shoulder=spot(443,436,153,230);sleeve=spot(372,590,98,124)
 send((12*loose-7*collar,-19*loose+10*collar),
      (-11*shoulder-16*sleeve,7*shoulder-3*sleeve),
      (-8*loose+5*collar,-9*loose-8*collar+6*spot(510,520,150,179)))
 Image.open(work/'Jacket.png').crop((0,0,1024,840)).save(work/'Torso.png')
 for name,d,under in [
 ('Lanyard','M0 775L56 780L212 828L298 857L378 857L449 821L467 803L488 782L478 813L395 910L0 961Z','M375 862Q446 837 463 800L491 784Q463 822 375 862Z'),
 ('Tag','M119 711H393L460 766L490 780L467 807L426 830L373 849L296 847L217 821L111 786Z','M339 822Q417 838 475 789L478 801Q431 848 339 822Z')]:
  if name=='Tag':
   tag=layer('M134 771C246 688 288 826 365 826Q419 825 464 798L491 782Q443 851 331 830Q302 826 283 820C225 785 186 750 134 771Z','#ff421b','#1e1934',2)
   render(svg(512,384,tag,0,650),3).resize((512,384),Image.Resampling.LANCZOS).save(work/'Tag.png')
   continue
  im=cut(st,d)
  a=np.array(im);a[:,:,3][((a[:,:,0]<100)|(a[:,:,1]>140))&(np.indices(a.shape[:2])[1]>433)]=0
  im=fill(layer(under,'#ff411d','#211a32',2),Image.fromarray(a))
  im.crop((0,650,512,1034)).save(work/(name+'.png'))
 canvas('Sway',512,384,0,650)
 u=np.clip((470-X)/452,0,1);strength=u**1.25
 send((4*strength,-55*strength*np.cos(u*4)),(-9*strength,55*strength*np.sin(u*4)),(5*strength,22*strength))
 # Keep lumbar line and crossed arms fixed. The sternum lifts the zipper
 # and near shoulder, separate from the wind in the two free ends.
 rest=Image.open('原画/Rest.png')
 rest.crop((600,0,1536,1024)).save(work/'Pillow.png')
 low=Image.new('RGBA',(704,1184));low.paste(rest.crop((0,0,606,1024)),(80,80));# Slice through the transparent gap. Let the back thigh extend under the near knee.
 split='M-80 712L230 690L280 677L295 665L307 656L317 652L325 644L330 621L360 554L400 512L445 501L474 510L508 523L609 544L680 569L683 1120H-80Z'
 lower=render(svg(704,1184,path(split,'#ffffff'),-80,-80),2).getchannel('A').resize(low.size,Image.Resampling.LANCZOS)
 back=render(svg(704,1184,path(split.replace('474 510L508 523L609 544','474 518L508 531L609 552'),'#ffffff'),-80,-80),2).getchannel('A').resize(low.size,Image.Resampling.LANCZOS)
 for n,mask in [('Shins',np.array(lower)),('FarShin',255-np.array(back))]:
  part=low.copy()
  part.putalpha(Image.fromarray((np.asarray(low.getchannel('A'))*(mask/255.)).round().astype('uint8')))
  part.save(work/(n+'.png'))
 canvas('RestAir',936,1024,600)
 chest=spot(934,452,199,129)*smooth((X-640)/145)*smooth((Y-299)/101)
 fold=spot(1059,553,136,110); hair=spot(1328,69,145,93)+spot(981,148,98,103)
 u=smooth((X-859)/695)*smooth((Y-515)/98)
 send((-11*chest+4*fold,-12*chest-6*fold),
      (8*hair+4*u,4*hair+23*u*np.cos(X/140)),
      (-5*hair+3*u,7*hair+20*u*np.sin(X/140)))
 canvas('Swing',704,1184,-80,-80)
 # Two shin rotations with a feathered patella and a third ankle control.
 m=smooth((555-X)/170)
 far=m*smooth((524-X)/130)*smooth((529-Y)/97)+smooth((387-X)/61)*smooth((Y-418)/85)
 far=np.minimum(1,far)
 near=m*smooth((Y-547)/145)
 toe=smooth((Y-803)/146)*smooth((351-X)/86)
 send((-.119*(Y-610)*near,.119*(X-430)*near),
      (0,0),
      (-.085*(Y-915)*toe,.085*(X-201)*toe))
 canvas('Reach',704,1184,-80,-80)
 send((-.096*(Y-265)*far,.096*(X-488)*far),(0,0),(0,0))
def lids():
 # The artwork remains behind the eyelashes. Taper the upper line
 # and preserve the lock crossing the inside corner of the far eye.
 sheet=Image.new('RGBA',(800,160))
 base=Image.open('原画/Dive.png').crop((198,670,398,830))
 for j in range(4):
  u=[0,.36,.71,1][j]
  lines=''
  if j:
   for start,ctrl,end,bend in [
    ((464,380),(478+111*u,282+64*u),(703,151),(-31,4)),
    ((96,466),(212,433+133*u),(301,474),(-3,-21))]:
    x,y=start;a,b=ctrl;h,k=end
    if x>400:
     upper='L478 302Q568 217 683 146L700 144L703 151'
     if j==3:upper='Q623 350 687 180L700 144L703 151'
     lines+=path(f'M{x} {y} Q{a} {b} {h} {k} L686 150 Q586 200 476 307Z','#fcfbfc')
     if j==3:lines+=path('M470 359Q610 196 696 158Q684 345 470 369Z','#fcfbfc')
     lines+=path(f'M449 397Q{a} {b-14} 721 131L700 178Q{a+10} {b+10} 449 397 ','#211c35')
    else:
     lines+=path(f'M90 471Q185 431 284 447L304 474Q{a} {b+7} 90 471','#fcfbfc')
     if j==3:lines+=path('M121 469L282 451L299 480Q229 557 121 469Z','#fcfbfc')
     lines+=path(f'M87 462Q{a} {b-11} 304 464L300 479Q{a} {b+12} 116 482Z','#211c35')
  cell=Image.alpha_composite(base,render(svg(800,640,lines),.25))
  sheet.paste(cell,(j*200,0))
 sheet.save(work/'Blink.png')
if __name__=='__main__':plates();lids()
