"""Collect unscaled 720p camera regions for inspecting appearance and transitions."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,csv
src=Path(sys.argv[1]);label=sys.argv[2]
data=list(csv.DictReader(open(src/'Take.tsv',encoding='utf-8-sig'),delimiter='\t'))
font=ImageFont.truetype('consolab.ttf',16)
def sample(k,t):
 row=next(a for a in data if int(a['take'])==k and int(a['frame'])==t)
 return Image.open(src/f'take{k}'/f'{t:03}.jpg'),row
def panel(seq,f,cols=5):
 w=320;h=266
 output=Image.new('RGB',(w*cols,(len(seq)+cols-1)//cols*h),'#120e23')
 pen=ImageDraw.Draw(output)
 for j,(i,t) in enumerate(seq):
  x=(j%cols)*w;y=(j//cols)*h
  frame,p=sample(i,t)
  left=round(float(p['X'])*72+640-125)
  top=round(295-72*float(p['Z']))
  output.paste(frame.crop((left,top,left+w-2,top+h-27)),(x,y))
  pen.text((x+6,y+h-24),f"{i}/{t:03}  "+p["sprite"].replace("Apai_",""),fill="#daff30" if p["cues"] else "#EEEFFA",font=font)
 output.save(src/(label+f+'.jpg'),quality=95)
panel([(1,t) for t in [45,52,53,54,56,117,124,125,126,127,128,129,130,131,133]],'jump')
panel([(0,t) for t in [35,36,38,40,42,45,47,48,49,50,61,63,65,66,67,68,69,71,73,75,80,81,82,83,85]],'heavy')
