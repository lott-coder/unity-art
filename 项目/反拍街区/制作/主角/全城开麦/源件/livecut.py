from take import *
import csv
from collections import defaultdict
clips2=defaultdict(list)
for d in csv.DictReader((rev/'预览'/'Live.tsv').read_text().splitlines(),delimiter='\t'):clips2[int(d['take'])].append(d)
def cut():
 writer=imageio_ffmpeg.write_frames(str(rev/'预览'/'双人实招.mp4'),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=8,output_params=['-preset','veryfast','-movflags','+faststart'])
 writer.send(None);count=0
 for i,desc in [(5,'破浪  /  旋身冲肩'),(6,'滑垒  /  滑铲扬棒'),(9,'返场  /  回身反抽'),(1,'挑月  /  追跳连敲'),(27,'空中压棒'),(10,'返调  /  浮空强击'),(7,'全频反拍'),(8,'满贯终场')]:
  lines=clips2[i];assert len(lines)==84
  for row in lines:
   t=int(row['frame']);im=Image.open(Path(sys.argv[1])/f'hit-{i}-{t}.png').convert('RGB')
   d=ImageDraw.Draw(im);c=lime if row['artist']=='Apai' else sun
   d.rectangle((0,0,1279,84),fill='#151122')
   d.text((35,22),desc,font=mid,fill=milk)
   d.text((1232,30),'BACKBEAT    /    '+row['artist'].upper()+'     '+row['input'].replace(',','   '),font=mono,fill=c,anchor='ra')
   d.rectangle((0,643,1279,719),fill='#151122')
   d.text((34,665),'Unity 独立战斗取样    /    60 Hz',fill=hint,font=small)
   d.text((1229,666),f"{row['move'].upper()}    /   {int(row['age']):02d} F     {t:02d} / 83",font=mono,fill=milk,anchor='ra')
   d.line((0,643,int(1279*t/83),643),fill=c,width=3)
   writer.send(im.tobytes());count+=1
 writer.close()
 src=imageio_ffmpeg.read_frames(str(rev/'预览'/'双人实招.mp4'));print(next(src)['fps'])
 out=Image.new('RGB',(1280,8*147))
 for n,buf in enumerate(src):
  i,j=divmod(n,84)
  sel=[10,24,44,56]
  if i==4:sel=[9,20,26,36]
  if i==5:sel=[5,24,35,42]
  if i in [6,7]:sel=[8,26,46 if i==6 else 48,59]
  if j in sel:
   pic=Image.frombytes('RGB',(1280,720),buf).crop((202,96,1100,510)).resize((320,147),Image.Resampling.LANCZOS)
   out.paste(pic,(sel.index(j)*320,i*147))
 assert n+1==count==672;print(count,'decoded')
 out.save(rev/'预览'/'实招抽查.jpg',quality=94)
if __name__=='__main__':cut()

