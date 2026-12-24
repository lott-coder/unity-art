"""Distant ridges and lettering for the showcase. Use a local copy of Ma Shan Zheng (OFL)."""
from paint import *
from scipy.ndimage import gaussian_filter
def stage(font):
    s,c=canvas(1920,1080)
    c.drawPaint(paint(grad((0,0),(0,H),['0b1022','171e38','202844','344562','202840'])))
    halo(c,495,569,780,650,'ab4441',.21)
    halo(c,1533,482,760,670,'018da4',.16)
    rng=random.Random(117)
    def cloud(x,y,l,h,co,a):
        profile=np.array([rng.uniform(-.25,.62) for i in range(31)])
        def pt(t):return (x+l*t, y+h*(sin(t*5)*.76+.15*sin(t*24+3)+.49*profile[min(30,max(0,int(t*30)))]))
        sweep(c,pt,lambda z:h*bell(z)**.45,co,a,96)
    for i in range(44):
        x=rng.uniform(-320,1920);y=rng.uniform(72,923)
        cloud(x,y,rng.uniform(152,614),rng.uniform(2,21),'929cc6',rng.uniform(.008,.038))
    # irregular peaks, terraces and wind-swept pine clusters
    def pine(x,y,h,col,a):
        dx=rng.uniform(-.17,.17)*h
        poly(c,[(x-.034*h,y+3),(x+.034*h,y+3),(x+dx,y-h)],col,a)
        for i in range(6):
            p=.07+.128*i;w=h*(.096+.158*p)
            xx=x+dx*(1-p)
            yy=y-h+h*p
            poly(c,[(xx,yy-h*.11),(xx+w*.62,yy+.061*h),(xx+w*1.1,yy+h*.088),(xx+w*.4,yy+h*.1),(xx+w*.55,yy+h*.14),(xx-w,yy+h*.13),(xx-w*.49,yy+h*.06)],col,a)
    for z in range(4):
        pts=[];ht=722+z*92;rng2=random.Random(z+44)
        for x in range(0,1921,3):
            yy=ht+(91-z*11)*sin(x*.0061-z*1.1-.4)+37*sin(x*.015+z*3+.26)+19*sin(x*.033+z*1.6)+9*sin(x*.065)+rng2.uniform(-6,6)
            pts.append((x,yy))
        col=['253149','1a253f','111b31','090f22'][z]
        poly(c,pts+[(1930,1090),(-2,1090)],col,[.5,.67,.83,.96][z])
        for x,y in pts:
            if rng2.random()<.14+.1*z:
                pine(x,y+6,rng2.uniform(5,17+z*z*6),col,[.26,.52,.75,.93][z])
            if rng2.random()<.2:poly(c,[(x,y),(x+29,y+44),(x+79,y+91),(x+12,y+44)],'090e1e',.089)
        if z<3:
            for i in range(13):cloud(rng.uniform(-315,1900),ht+rng.uniform(-15,120),rng.uniform(50,626),rng.uniform(1,11),'8396bc',rng.uniform(.024,.092))
            halo(c,870,ht+93,1640,132,'6b85a8',.14)
    for i in range(117):
        x=rng.uniform(23,1897);y=rng.uniform(68,1004)
        r=rng.uniform(.25,1.77)
        c.drawCircle(x,y,r,paint('ecb482' if x<W else '92ccf3',rng.uniform(.15,.46)))
    c.drawPaint(paint(grad((0,0),(0,H),[('080f23',.17),('080c1c',.32),('070c19',.53)])))
    # thin central divider, gilded ends
    for y,m in [(32,1),(1048,-1)]:
        poly(c,[(958,y+31*m),(961,y+31*m),(960,y+513*m)],grad((960,y),(960,y+514*m),[('d7bf8c',.64),('dec39b',.02)]))
        star(c,960,y+21*m,17,.38,90,'efc685',.92)
        c.drawCircle(960,y+51*m,2.5,paint('f5d09c',.86))
    a=np.asarray(image(s).convert('RGB'),np.float32)
    rng3=np.random.default_rng(521)
    gr=rng3.normal(0,1,(1080,1920))
    grain=gr*1.6+gaussian_filter(gr,(.7,8))*8+gaussian_filter(gr,(8,7))*40
    a=np.clip(a+grain[:,:,None],0,255).astype('uint8')
    im=Image.fromarray(a);d=ImageDraw.Draw(im)
    face=ImageFont.truetype(str(font),94)
    for off,label,shade in [(0,'拳风','#fce8bd'),(960,'刀光','#d3f8ff')]:
        d.text((off+48,61),label,font=face,anchor='lt',fill=shade,stroke_width=0)
        x=off+252
        # little cinnabar seal, with one or two engraved cuts
        d.rounded_rectangle((x,67,x+27,108),radius=4,fill='#be4438')
        d.rounded_rectangle((x+3,70,x+24,105),radius=2,outline='#f6a078',width=1)
        d.line((x+8,96,x+19,79),fill='#ffdbac',width=3)
        if off:d.line((x+8,85,x+15,76),fill='#ffdbac',width=2)
    im.save(DEST/'Stage.png')
if __name__=='__main__':stage(sys.argv[1])

