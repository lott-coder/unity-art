from figures import *
import sys
from pathlib import Path
def test(cuts,path,m=3,cols=5,sx=80,sy=79):
    out=Image.new('RGB',(sx*cols,sy*((len(cuts)+cols-1)//cols)),'#766958')
    for ix,(c,a,d,i) in enumerate(cuts):
        img,_,_=render(c,a,d,i)
        box=img.getbbox()
        left=sx*(ix%cols);top=sy*(ix//cols)
        dr=ImageDraw.Draw(out)
        if ix//cols%2:dr.rectangle((left,top,left+sx-1,top+sy-1),'#3f424f')
        u=left+sx//2-X;v=top+sy-Y-9
        dr.ellipse((left+sx//2-11,top+sy-13,left+sx//2+11,top+sy-7),'#342c3b')
        out.paste(img,(u,v),img)
    out.resize((out.width*m,out.height*m),0).save(path)
if __name__=='__main__':
    out=Path(sys.argv[1])
    test([(c,'Idle',d,0) for c in names for d in views],out/'line.png',3,5,70,74)
    test([('Hero',a,'SE' if j%2==0 else 'E',i) for j,a in enumerate(('Walk','Run','Jump','Sword1','Saber1','Ultimate')) for i in range(8 if j<3 else 7 if j==3 else 8)],out/'move.png',2,8,100,80)
    test([(c,a,'SE',i) for c in ('Yan','Feng','Black') for a,i in [('Idle',0),('Wind',5),('Attack',0),('Hit',0),('Break',3),('Down',7)]]+[('XiaoMan','Gather','SE',i) for i in (0,2,4,6,8,9)],out/'foes.png',3,6,75,76)
