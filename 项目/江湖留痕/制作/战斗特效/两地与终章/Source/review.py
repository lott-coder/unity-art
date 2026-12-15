from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
import numpy as np,sys
sys.dont_write_bytecode=True
import passfx,look
src=Path(sys.argv[1]); dst=Path('Preview')
kai=lambda n:ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',n)
ya=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def fetch(f):return np.asarray(Image.open(dst/(f+'.png')).convert('RGB'),dtype=np.int16)
def diff(a,b):
    d=abs(fetch(a)-fetch(b)).max(2)
    return f'{a},{b},{np.sum(d>24)},{d.max()}'
s='A,B,pixelsAbove24,maxRGB\n'+'\n'.join(diff(a,b) for a,b in [('Overlap','Under'),('Overlap','Sign'),('Overlap','Unlit'),('Overlap','Off'),('Cut','FarHand')])+'\n'
print(s);(dst/'Compare.csv').write_text(s)
rows=['name,frame,layer,alphaPeak,edgeMax,left,bottom,right,top']
for rec in passfx.records:
 for i in range(rec[2]):
  for layer in (0,1):
   k=rec[5]/(1+layer)
   a=np.array(look.gettile(src/'Ink',rec,i,layer))[:,:,3]
   h,w=a.shape; yy,xx=np.where(a>=min(128,a.max()))
   edge=max(a[[0,-1]].max(),a[:,[0,-1]].max())
   assert a.max()>2 and edge<=12
   bb=(np.array([xx.min()+.5-w/2,h/2-yy.max()-.5,xx.max()+.5-w/2,h/2-yy.min()-.5])/k).round(4)
   if rec[0]=='RushWarn' and layer==0:print(i,bb)
   rows.append(','.join(map(str,(rec[0],i,layer,a.max(),edge,*bb))))
(dst/'Slices.csv').write_text('\n'.join(rows)+'\n')
film=ff.write_frames(str(dst/'长风与潮声.mp4'),(1280,720),fps=30,quality=8,codec='libx264',pix_fmt_out='yuv420p',macro_block_size=1,output_params=['-movflags','+faststart'])
film.send(None)
names=['长枪','匕首','借风步','掠水步','灯街叠招','封七直冲']
notes=['劲风沿前进方向收拢，三处接触各自出现','穿到小满身边，回身短切两次','雁翎随气流抬升，玉柳在落脚处等候','分波贴住水面，停步后水纹散去','刀光、直冲和圆形预警同屏，落点在左下','灯街两侧留白，冲刺时撤掉直线预警']
for factor in [1,2]:
 for j in range(6):
  frames=30 if j<4 else 48
  for i in range(frames):
   im=Image.open(src/'Proof'/'Film'/f'{j}_{i:02}.jpg').convert('RGB')
   d=ImageDraw.Draw(im,'RGBA')
   d.rectangle((0,0,1280,54),fill=(6,14,19,192));d.rectangle((0,658,1280,720),fill=(6,14,19,204))
   d.text((30,7),'江湖留痕',font=kai(34),fill='#ffe9b7')
   d.text((208,9),names[j],font=ya(23),fill='#f2fdfb')
   d.text((1245,13),'栖灯渡样场    /    预设时序    /    '+('原速' if factor==1 else '半速'),font=ya(18),fill='#b5d6d1',anchor='ra')
   d.text((30,670),notes[j],font=ya(22),fill='#fcf6e4');d.rectangle((0,717,1280*(i+1)/frames,720),fill='#76c9bd')
   frame=im.tobytes()
   for _ in range(factor):film.send(frame)
film.close()
sheet=Image.new('RGB',(1600,1486),'#111e29')
d=ImageDraw.Draw(sheet);d.text((46,21),'江湖留痕',font=kai(55),fill='#f5ddb0');d.text((335,34),'两地武学   /   万家灯会',font=ya(26),fill='#e7f2ed');d.text((1542,40),'栖灯渡三维样场    ·    局部取景',font=ya(20),fill='#aacaca',anchor='ra')
for i,(f,note,x0,y0) in enumerate([('Spear','长枪     ·    向前聚拢',956,516),('Cut','匕首     ·    回身第一击',1052,520),('Wind','借风步     ·    雁翎离地',956,492),('Water','掠水步     ·    分波贴水',970,520),('Street','封七     ·    直冲蓄势',956,523),('Overlap','灯街     ·    两种威胁与刀光同屏',956,516)]):
 a=Image.open(dst/(f+'.png'));x=40+(i%2)*772;y=107+i//2*457
 if i>=4:a=a.crop((x0-445,y0-233,x0+445,y0+233)).resize((748,392))
 else:a=a.crop((x0-374,y0-196,x0+374,y0+196))
 sheet.paste(a,(x,y));d.text((x,y+401),note,font=ya(23),fill='#e5e7da')
sheet.save(dst/'武学.png')

