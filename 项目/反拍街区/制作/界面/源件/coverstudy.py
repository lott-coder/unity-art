from study import pic,place,txt,Image,K,C,L,P,out
rows=[]
for k in range(2):
 a=pic('Night',960,540)
 place(a,'Frequency',640,270,630,540)
 place(a,'Platter',695,258,446)
 place(a,'Boom',676,257,377)
 place(a,'Live',855,422,103,angle=-14)
 place(a,'Lettering',256,148,480,200)
 txt(a,177,42,14,'阿拍    /    午夜地下电台',C)
 for i,lab in enumerate(['开始演出','招式表','退出游戏']):
  x=200+(2-i)*14 if k==0 else 168+269*i; y=289+i*60 if k==0 else 451
  place(a,'SwitchOff',x,y,237,51)
  if not i:place(a,'Current',x-8,y,269,60)
  txt(a,x,y-2,22,lab)
 txt(a,220,485 if k==0 else 504,15,'W / S    选择        J    确认')
 rows.append(a)
b=Image.new('RGB',(960,1080))
for i,a in enumerate(rows):b.paste(a,(0,i*540))
b.save(out/'封面两版.jpg',quality=92)
