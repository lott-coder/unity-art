from pathlib import Path
import os
from PIL import Image
p=Path(os.environ['LOCALAPPDATA'])/'TidePrint_01a27045'/'Proof'
for j,names in enumerate(('Title Room Growth Prepare Memory Memories','Dialogue Ending Result Defeat Confirm Settings','Pause Mix Strike Wave Impact Tutorial','Mid TitleWide Wide Mix43 Room43 Settings720').split('|') if False else ['Title Room Growth Prepare Memory Memories','Dialogue Ending Result Defeat Confirm Settings','Pause Mix Strike Wave Impact Tutorial','Mid TitleWide Wide Mix43 Room43 Settings720']):
 out=Image.new('RGB',(1376,3*394),(28,30,33))
 for i,n in enumerate(names.split()):
  a=Image.open(p/(n+'.jpg'));a.thumbnail((680,382))
  out.paste(a,((i%2)*688,394*(i//2)))
 out.save('Proof/Sheet'+str(j)+'.jpg',quality=95)
