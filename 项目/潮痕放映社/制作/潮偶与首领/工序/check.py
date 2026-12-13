from pathlib import Path
from PIL import Image,ImageDraw
import sys
p=Path(sys.argv[1])/'contact'
for i in range(5):
 if len(sys.argv)>2 and str(i) not in sys.argv[2]:continue
 cuts=[x.split()[1] for x in (p/'mesh.txt').read_text().splitlines() if x.startswith(['TicketGull','ReelCrab','LampJelly','TicketMaster','ScreenWhale'][i]) and not x.split()[1].endswith('P2')]
 if i==4:cuts=[x+'P2' if x.startswith('M') else x for x in cuts]
 out=Image.new('RGB',(1100,len(cuts)*172),'white');d=ImageDraw.Draw(out)
 for r,c in enumerate(cuts):
  files=sorted(p.glob(str(i)+'_'+c+'_*.jpg'),key=lambda x:int(x.stem.split('_')[-1]))
  for j,f in enumerate(files):
   im=Image.open(f);im.thumbnail((208,168))
   out.paste(im,(55+j*209,r*172));d.text((2,r*172+13),c,fill='black')
 out.save(p.parent/f"check{i}.jpg",quality=92)
