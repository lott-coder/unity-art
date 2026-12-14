from reel import *
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
import subprocess,sys
cuts=json.loads((folder/'manifest.json').read_text('utf8'))
im=Image.new('RGB',(1216,len(cuts)*171))
for l,(n,k,i,shot) in enumerate(cuts):
 for j in range(4):
  q=Image.open(folder/f'{n+round(j*(k-1)/3):05d}.jpg')
  im.paste(q.resize((304,171)),(j*304,l*171))
im.save('预览/抽帧.jpg',quality=91)
if len(sys.argv)<2:quit()
proc=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','24','-i','-','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','预览/行过三谷.mp4'],stdin=subprocess.PIPE)
for n,k,i,shot in cuts:
 if str(n) in sys.argv:continue
 overlay=Image.new('RGBA',(960,540));d=ImageDraw.Draw(overlay)
 d.rounded_rectangle((23,476,266,518),10,fill=(20,38,49,209));d.rectangle((38,488,40,507),fill=(249,182,92))
 d.text((52,484),places[i],fill='#ffdaa0',font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',18))
 d.text((131,485),shot,fill='#fff5de',font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',17))
 d.text((935,510),'驮春记    /    Unity 场景预览',anchor='rs',fill='#fff5de',font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',15),stroke_width=1,stroke_fill=(32,40,49,188))
 for j in range(k):
  frame=Image.open(folder/f'{n+j:05d}.jpg').convert('RGBA')
  frame=Image.alpha_composite(frame,overlay).convert('RGB')
  proc.stdin.write(frame.tobytes())
proc.stdin.close();assert proc.wait()==0
