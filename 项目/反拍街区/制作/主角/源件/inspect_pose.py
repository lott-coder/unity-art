from beats import *
from PIL import ImageDraw,ImageFont
def sheet(names,name,columns=7,px=.55):
 rows=sum(m.ceil(len(book[v][2])/columns) for v in names)
 sw,sh=int(432*px),int(305*px)
 out=Image.new('RGB',(sw*columns,sh*rows),'#1e1e35'); canvas=ImageDraw.Draw(out)
 row=0
 for name0 in names:
  for j,(t,p) in enumerate(book[name0][2]):
   f=render(p);x=sw*(j%columns)+sw//2;y=(row+j//columns)*sh+int(px*264)
   box=f.getbbox()
   if box[3]>323 and name0 not in ('Slam','Bounce','In','Out'): print(name0,t,'touch',box[3]-320)
   if min(box[0],512-box[2],box[1],384-box[3])<3:print('CUT',name0,t,box)
   f=f.resize((int(512*px),int(432*px)),Image.Resampling.LANCZOS)
   canvas.line((x-sw//2,y,x+sw//2,y),fill='#464060')
   out.paste(f,(x-f.width//2,y-int(320*px)),f)
   canvas.text((x-sw//2+2,y+2),name0+'  '+str(t),fill='#a9a9ce',font=ImageFont.truetype('consola.ttf',12))
  row+=m.ceil(len(book[name0][2])/columns)
 out.save(root/'预览'/(name+'.png'))
if __name__=='__main__':
 from landing import apply
 apply()
 for i in range(0,len(book),6):sheet(list(book)[i:i+6],'Strip'+str(i))


