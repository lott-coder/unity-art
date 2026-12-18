from pulse import *
from grid import grid
def board(only=''):
 for n,ids in [
 ('Extras',[(A,'HammerLive'),(A,'DriveAlt'),(M,'BatDrop'),(M,'BatSpin'),(M,'BatAlt'),(M,'BatChargeBeat')]),
 ('Pulse',[(M,k+'Live') for k in ('BatJab','BatDash','BatSweep','BatBeat')]),
 ('FinalA',[(A,'Drive'+k) for k in ('Final','Left','Right','FinalAir')]),
 ('FinalM',[(M,'BatFinalBeat'),(M,'BatFinalAir')]),
 ('FinalR',[(Rin,'RinFinal'),(Rin,'RinFinalGunAir')])]:
  if only and n!=only:continue
  cells=[]
  for who,k in ids:
   keys=book[who,k][2]
   ticks=list(keys)
   for t,q in keys.items():
    if k.startswith('Drive') and t<34 and k.endswith('Air'):continue
    if k.startswith('BatFinalAir') and t<47:continue
    if k.startswith('RinFinalGunAir') and 4<=t<30:continue
    src,(x,y)=source(who,q)
    cells.append((k+' '+str(t),raster(src),x,y))
  grid(cells,n+'.png',7,.4,229,183)
if __name__=='__main__':board()

