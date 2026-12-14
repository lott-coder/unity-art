from pathlib import Path
import os
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
for idx,row in enumerate(['Title Route Stitches Errands Battle Exposure EndOffer EndWake','Town Pier Opening Door Settings Help Purchase Clear','Friend1 Friend2 Friend3 EndTogether EndTravel EndValleys Trial0 Trial1 Trial2','Title Route Battle EndWake']):
 names=row.split()
 a=Image.new('RGB',(1280,360*((len(names)+1)//2)),'#202f35')
 for j,n in enumerate(names):
  b=Image.open('Proof/Play/'+n+'.png');b.thumbnail((640,360),Image.Resampling.LANCZOS)
  a.paste(b,(j%2*640+(640-b.width)//2,j//2*360+(360-b.height)//2))
 a.save('Proof/'+('Play'+str(idx) if idx!=3 else 'Overview')+'.jpg',quality=94)

