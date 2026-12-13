from pathlib import Path
import os, shutil
from PIL import Image
lab=Path(os.environ['LOCALAPPDATA'])/'TidePrint_01a27045'
p=lab/'Proof'
out=Image.new('RGB',(1440,4*408),(13,29,47))
for j,n in enumerate(['Title','Room','Growth','Battle','Mix','Wave','Strike','Parry']):
 src=p/('Scene'+n+'.jpg')
 shutil.copyfile(src,Path('Proof/Unity')/src.name)
 a=Image.open(src);a.thumbnail((716,403));out.paste(a,(720*(j%2),408*(j//2)))
out.save('Proof/StageSheet.jpg',quality=95)
