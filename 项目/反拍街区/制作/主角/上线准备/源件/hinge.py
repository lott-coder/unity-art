"""Compare raw authoring holds against the actual exported Studio samples."""
from acts import *
from studio import tracks
from PIL import ImageDraw,ImageFont
from functools import lru_cache
import imageio_ffmpeg as ff
dest=home/'预览'
sheet=Image.new('RGB',(1440,520),'#211c39')
ft=ImageFont.truetype('msyhbd.ttc',19)
face=ImageFont.truetype('consolab.ttf',22)
@lru_cache(maxsize=64)
def frame(i,t):
 key=max(x for x in paths[i] if x<=t)
 d=paths[i][key]
 art=raster(draw(d))
 return art.resize((499,461),Image.Resampling.LANCZOS)
seq=tracks['Select'];paths=[{t:layers(p) for t,p in seq[:-1]},motion['Select']]
writer=ff.write_frames(str(dest/'凌选角对照.mp4'),(960,432),fps=60,codec='libx264',quality=None,output_params=['-crf','16','-movflags','+faststart'])
writer.send(None)
def val(key,po):
 return next(vals for k,_,vals in po if k==key)
with (dest/'换重.tsv').open('w') as stream:
 stream.write('mode\tframe\tsword\tzipX\tzipY\tleadShoeY\trearShoeY\n')
 for i,p in enumerate(paths):
  data=[]
  for t,v in p.items():
   row=[val('Sword',v)[2],*val('Zip',v)[:2],val('LeadShoe',v)[1],val('RearShoe',v)[1]]
   stream.write('\t'.join(map(str,[i,t]+row))+'\n')
   data.append(row)
  jumps=[(abs(x[0]-y[0]),math.hypot(x[1]-y[1],x[2]-y[2])*.6) for x,y in zip(data,data[1:]+data[:1])]
  print(i,len(data),max(a for a,b in jumps),max(b for a,b in jumps))
for t in range(96*3):
 n=t%96
 panel=Image.new('RGB',(960,432),'#28243f')
 d=ImageDraw.Draw(panel)
 d.line((0,342,960,342),'#706493')
 d.line((480,32,480,400),'#706493')
 for i,name in enumerate(['手摆关键姿势直接停留','Spine 分件曲线取样']):
  x=240+i*480
  d.text((x,45),name,anchor='mm',font=ft,fill=['#ffeecb','#94ebff'][i])
  cell=frame(i,max(x for x in paths[i] if x<=n))
  panel.paste(cell,(x-250,342-307),cell)
  d.text((x,387),f'SELECT    {n:02} / 96',anchor='mm',font=face,fill='#fff5db')
  if t in (12,20,28,32,40):
   j=[12,20,28,32,40].index(t)
   tile=panel.crop((x-170,109,x+118,369))
   painter=ImageDraw.Draw(tile)
   painter.text((12,9),str(n).zfill(2),font=face,fill='#94ebff' if i else '#ffeecb')
   sheet.paste(tile,(288*j,260*i))
 writer.send(panel.tobytes())
writer.close()
sheet.save(dest/'选角对照.png')
reader=ff.read_frames(str(dest/'凌选角对照.mp4'));assert next(reader)['fps']==60 and sum(1 for x in reader)==288

