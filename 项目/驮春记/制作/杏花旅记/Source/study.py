from PIL import Image,ImageFont,ImageDraw,ImageFilter
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
t=lambda f:Image.open('../背上镇/预览/'+f+'.png').convert('RGB').resize((960,540))
a=Image.new('RGB',(1920,1080))
ink='#213e46';red='#ad3e2b';paper='#fbeac7'
def label(x,y,s,n=22,col=ink,anchor='mm'):
 d.text((x,y),s,col,anchor=anchor,font=ImageFont.truetype('Source/'+('MaShanZheng-Regular' if n>=24 else 'LXGWWenKai-Medium')+'.ttf',n))
def box(x,y,w,h,c):d.rounded_rectangle((x,y,x+w,y+h),9,c)
for i in range(4):
 b=t(['Title','Title','PlayHome','PlayEye'][i]);d=ImageDraw.Draw(b)
 if i<2:
  if i==0:
   box(-8,-8,265,558,paper);box(235,0,10,540,red)
  else:box(23,14,218,500,ink)
  label(130,100,'驮春记',66,ink if i==0 else paper)
  label(130,165,'青 禾 杏 花 旅 记',15,red if i==0 else paper)
  for j,k in enumerate(['继续','新旅程','设置','退出']):
   if not j:box(41,211,171,46,red)
   label(127,233+j*55,k,24,paper if (not j or i) else ink)
 elif i==2:
  b=b.filter(ImageFilter.GaussianBlur(6));d=ImageDraw.Draw(b)
  box(75,63,810,424,ink);box(88,71,784,405,paper)
  for j,k in enumerate(['行程','委托','绣纹','逆霜']): box(117+j*98,36,89,42,red if j==0 else ink);label(161+j*98,56,k,18,paper)
  box(476,70,8,408,'#c99a68')
  label(132,128,'青禾的旅册',37,ink,'lm')
  for j,k in enumerate(['杏溪埠   先烧一壶水','风筝垭   风知道回家的路','冻星台   借一颗星']):
   if not j:box(115,179,332,61,ink)
   label(138,208+j*70,k,19,paper if j==0 else ink,'lm')
  box(506,100,336,135,'#9ecac8')
  d.polygon([(506,165),(595,108),(667,192),(749,118),(842,208),(842,235),(506,235)],'#467475')
  d.ellipse((683,121,769,207),outline='#ad5228',width=5)
  label(524,270,'先烧一壶水',29,ink,'lm');label(524,312,'让冰封渡口的水车重新转起来',18,ink,'lm')
  label(524,356,'梨婆   ·   缺口碗    未拾',17,red,'lm');box(662,397,162,47,red);label(743,420,'出发',22,paper)
 else:
  box(58,442,850,75,ink);label(105,478,'青禾',24,'#f7be76');label(175,479,'这一路，春天跟着我走了这么远。满满，这一颗还给你。',18,paper,'lm')
 a.paste(b,(960*(i%2),540*(i//2)))
a.resize((1200,675)).save('Proof/Study.jpg',quality=94)

