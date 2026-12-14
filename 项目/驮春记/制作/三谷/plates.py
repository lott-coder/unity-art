from draw import *
from preview import temp
from PIL import ImageOps
labels=['Watermill','PaperHouse','StarPool']
def jpg(n):return Image.open('预览/'+n+'.jpg')
def frame(p,im,xy,sz):
 p.paste(ImageOps.fit(im,sz,method=Image.Resampling.LANCZOS),xy)
def sheet():
 base=Image.new('RGB',(2370,1996),'#f4eedc');d=ImageDraw.Draw(base)
 words(d,(58,32),'驮春记    /    三谷行脚',56,15)
 words(d,(1585,60),'关卡构件      ·      Unity 2021.3      /      01',32,6)
 for l,key in enumerate(labels):
  t=132+607*l
  words(d,(62,t),places[l]+'     '+['引水入埠','挂纸听风','杏根与天仪'][l],36,2)
  d.line([(464,t+28),(2306,t+28)],'#b1977a',2)
  frame(base,jpg(key+('_Spring_Hero' if l==2 else '_Hero')),(59,t+66),(909,510))
  frame(base,jpg(key+'_Detail0'),(982,t+66),(656,510))
  frame(base,jpg(key+'_Detail1'),(1652,t+66),(656,510))
 base.save('预览/近景.jpg',quality=95,subsampling=0)
 base.resize((1185,998),Image.Resampling.LANCZOS).save('预览/近景小图.jpg',quality=94)
def align():
 out=Image.new('RGB',(2304,2140),'#f5ecd8');d=ImageDraw.Draw(out)
 words(d,(48,27),'同尺轮廓复查     /     设定    ·    灰模    ·    Unity 成件',47)
 for i,n in enumerate(names):
  g=jpg(n+'_Guide');L=labels[i]
  y=126+i*667;words(d,(50,y),places[i],32,2)
  for j,side in enumerate(['Front','Side','Rear','Plan']):
   # keep the same vertical scale, align center, allow a small base datum correction
   u=65+798*j+395;v=1904
   w=(57 if i==2 else 70)
   im=g.crop((u-int(5.5*w),v-int(5.5*w),u+int(5.5*w),v+int(5.5*w))).resize((422,422))
   def comp(key):
    s=jpg(key);return ImageOps.fit(s,(422,422))
   grey=comp(n+'Grey'+side);done=comp(L+'_'+side);b=Image.blend(grey,done,.57)
   x=53+559*j
   out.paste(im.resize((240,240)),(x,y+56))
   out.paste(grey.resize((240,240)),(x+250,y+56))
   out.paste(b.resize((240,240)),(x,y+309))
   out.paste(done.resize((240,240)),(x+250,y+309))
   words(d,(x+4,y+553),['正面','侧面','背面','俯视'][j]+'     右下为定稿',24,7)
 out.save('预览/正交比对.jpg',quality=94)
if __name__=='__main__':sheet();align()
