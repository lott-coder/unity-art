from press import *
out=base.parent/'预览'
def pic(n,w,h=None):
 return Image.open(art/(n+'.png')).resize((w,h or w),Image.Resampling.LANCZOS)
def place(dst,n,x,y,w,h=None,angle=0):
 a=pic(n,w,h)
 if angle: a=a.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 dst.alpha_composite(a,(int(x-a.width*.5),int(y-a.height*.5)))
def txt(dst,x,y,s,t,c=P,cn=True):
 f=ImageFont.truetype(str(family if cn else base/'Anton.ttf'),s)
 ImageDraw.Draw(dst).text((x,y),t,font=f,anchor='mm',fill=c)
def discs():
 a=Image.new('RGBA',(990,486),K)
 for i in range(9):
  n='Disc%02d'%(i+1);x=i%3*330+87;y=i//3*161+81
  place(a,n,x,y,152);place(a,n,x+137,y,78)
 a.convert('RGB').save(out/'盘标校样.jpg',quality=94)
def printproof(t,mark=True):
 a=pic('Night',960,540);txt(a,176,56,37,'挑一张开场')
 txt(a,785,58,17,'三选一    /    只在本局生效',C)
 for i,(j,n,tag,desc) in enumerate([(1,'双采样','I   反拍','本体和分身先后击中同一人，\n额外震开附近敌人一次。'),(4,'升调','JJK  →  空格  →  J','挑空后立刻跳起追击，第一脚会\n让对手在空中多停一拍。'),(8,'黑胶旋风','JKK','倒立风车收招时，把卷中的人\n拉回你脚边。')]):
  x=183+i*297;on=([0,1,2,1,0,0,1,0][min(int(t/.25),7)]==i)
  place(a,'Sleeve',x,275,264,336)
  if on and mark:place(a,'Picked',x,275,264,336)
  selected=1.12<=t<=1.46 and on
  angle=7 if on else 0
  place(a,'Disc%02d'%j,x,204-9*on+12*selected,144+on*10,angle=angle)
  if selected:place(a,'Needle',x+69,181,69,78,-24+min(1,(t-1.12)/.15)*27)
  txt(a,x-75,139,18,'%02d'%j,L,False)
  txt(a,x,313,27,n);txt(a,x,344,17,tag,C)
  for k,v in enumerate(desc.splitlines()):txt(a,x,379+21*k,14,v)
 txt(a,480,491,18,'A / D    选片        J    落针')
 return a.convert('RGB')
if __name__!="__main__":
 pass
else:
 discs()
 q=Image.new('RGB',(960,1080))
 for i in range(2):q.paste(printproof(.82,i).convert('L').convert('RGB'),(0,i*540))
 q.save(out/'选片灰度对照.jpg',quality=92)
 frames=[printproof(i/20) for i in range(41)]
 frames[0].save(out/'翻片试样.webp',save_all=True,append_images=frames[1:],loop=0,duration=50,quality=84)
 
