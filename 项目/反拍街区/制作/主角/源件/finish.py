"""Reserve existing sub-asset IDs and UV origins on the base sheets. Extend page 2 at its top."""
from landing import *
import csv,sys
def finish(work):
 work=Path(work)
 rows=list(csv.reader((work/'sprites.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'))
 cues=list(csv.reader((work/'timings.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'))
 assert len(rows)==173
 im=Image.open(work/'Apai_2.png').convert('RGBA')
 page=Image.new('RGBA',(2048,2048))
 page.paste(im,(0,2048-im.height))
 x=4;y=im.height+4;top=y
 wind=next(i for i in cues if i[0]=='Windmill')
 wind[:]=wind[:3]+[k for k in wind[3:] if int(k.split('=')[0])<=27]
 for t,p in end:
  f=render(p)
  l,u,w,h=f.getbbox()
  assert all(v>2 for v in (l,u,512-w,384-h))
  h=max(321,h)
  crop=f.crop((l-2,u-2,w+2,h+2))
  assert h<325,(t,h)
  if x+crop.width>2044:x=4;y=top+4
  cel=f'Apai_Exit_{t:02}'
  page.paste(crop,(x,2048-y-crop.height))
  rows.append([2,cel,x,y,*crop.size,258-l,h-318])
  wind.append(str(t)+'='+cel)
  x+=crop.width+4
  top=max(top,y+crop.height)
 height=(top+11)//8*8
 page.crop((0,2048-height,2048,2048)).save(work/'Apai_2.png')
 for name,values in [('sprites',rows),('timings',cues)]:
  with open(work/(name+'.tsv'),'w',newline='',encoding='utf-8') as file:
   csv.writer(file,delimiter='\t').writerows(values)
 print(len(rows),'sprites','page2',height,'all pages',(4096+height)/128,'MiB')
if __name__=='__main__':finish(sys.argv[1])

