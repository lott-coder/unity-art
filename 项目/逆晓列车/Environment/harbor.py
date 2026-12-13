# Vermilion harbour. Hip roofs with lifted swallow tails, floating stalls, enamel bridge signals.
def roof(x,y,z,w,d,h,shade):
    # Double-curved hip surface, ten panels and a separate ridge.
    def p(i,j,s):
        return (x+i*w*(.5-.161*j),y+s*d*.5*(1-j),z+h*(.18*abs(i)**3+.88*j*j))
    for s in LR:
        for i in range(10):
            a=i*.2-1;b=a+.2
            for k in range(3):
                t=k/3;u=t+1/3
                v=[p(a,t,s),p(b,t,s),p(b,u,s),p(a,u,s)]
                g.add(v+v,[[0,1,2,3],[7,6,5,4]],[shade if i%3 else (J if shade==SE else U),DW] if s<0 else [DW,shade if i%3 else (J if shade==SE else U)])
                beam(v[0],v[3],.061,BR if i%5 else C)
            beam(p(a,0,s),p(b,0,s),.17,WD,.21)
            beam(V(p(a,0,s))+V((0,0,.084)),V(p(b,0,s))+V((0,0,.084)),.052,G)
        for j in LR:
            beam(p(j,0,s),p(j,1,s),.12,G)
            beam(p(j,0,s),V(p(j,0,s))+V((j*.29,.28*s,.266)),.113,G)
        a,b,c=p(s,0,1),p(s,0,-1),p(s,1,1)
        g.add([a,b,c,a,b,c],[[0,1,2],[3,5,4]],shade)
    beam(p(1,1,1),p(-1,1,1),.189,BR)
    for j in LR:orb(p(j,1,1),(.128,.132,.159),G,8,4)
def lampstring(p,q,n,sag):
    rag(p,q,.043,BR,16,sag)
    for i in range(1,n):
        a=i/n;v=V(p).lerp(V(q),a);v.z-=sin(pi*a)*sag+.399
        lantern(v,.576 if i%3 else .71,YL if i%3 else FR)
begin('HarborArch','Night')
for s in LR:
    beam((s*3.635,0,-1.176),(s*3.18,0,-2.117),.35,W,.426)
    beam((s*3.18,0,-2.117),(s*2.981,0,-2.382),.231,C)
    cyl((s*3.63,0,-1.168),.334,.11,YL,12)
for s in LR:
    x=3.634*s
    lathe((x,0,-1.27),[(0,.251),(.28,.549),(1.21,.561),(1.31,.609),(1.51,.592),(1.59,.417),(2.018,.383),(2.13,.353),(6.62,.321),(6.73,.482),(7.11,.423),(7.88,.319)],[C,W,S,B,G,W,C,R,G,W,R],12)
    for t in LR:
        box((x,t*.318,3.252),(.048,.034,4.176),G)
        box((x,t*.374,4.36),(.461,.088,1.156),BR,.041)
        panel((x,t*.423,4.36),.392,1.082,WAVE,front if t<0 else rot(90,0,180))
    beam((x,0,4.285),(s*2.476,0,5.491),.247,R,.29)
    beam((x,0,4.652),(s*2.591,0,5.581),.075,G)
    for j in [0,1]:
        xx=s*(4.067+j*.703)
        beam((xx,0,6.18),(xx,0,5.55-j*.374),.046,BR)
        lantern((xx,0,4.99-j*.364),.881,FR if not j else YL)
for h,w,d,c in [(5.524,9.161,.278,R),(5.729,9.22,.086,G),(6.191,9.987,.409,W),(6.427,10.35,.127,G)]:
    box((0,0,h),(w,.666,d),c,.081,r=.044,t=C)
roof(0,0,6.51,10.65,1.689,.706,SE)
for s in LR:
    box((0,s*.349,5.994),(1.326,.175,1.383),BR,.047,r=.021,t=G)
    panel((0,s*.448,5.994),1.281,1.321,CREST,front if s<0 else rot(90,0,180))
    for i in range(3):box((s*(1.082+.661*i),0,5.857),(.084,.306,.546),G)
end()
begin('NightMarket','Night')
random.seed(833)
# Local bay and bands of reflected light. A jetty roughly 38 metres long.
cyl((0,0,-.362),25,.34,DP,48)
for j in range(437):
    x=random.uniform(-22.4,22.4);y=random.uniform(-21.5,21.5)
    if x*x+y*y>538:continue
    box((x,y,-.182),(.021+random.random()*.102,random.uniform(.333,2.663),.017),random.choice([SE,SE,GL,SE,S]),.006)
for x,y in [(4,-12),(6,-2),(1,8),(-6,13),(-9,-7)]:
    for k in range(54):
        xx=x+random.uniform(-1.3,9)
        box((xx,y+random.uniform(-2,2),-.148+random.random()*.019),(.07+random.random()*.19,random.uniform(.15,1.62),.016),random.choice([YL,C,F,H,R,T]),.026)
part('Arcades')
for idx,(x,y,w,d,levels) in enumerate([(-4,-11,5.38,6,2),(2,-4.12,6.4,5.7,1),(-5,4.515,7.7,7.2,3),(-1,12.3,5.83,6.12,1),(5,6,4.41,4.8,1)]):
    box((x,y,.13),(w+1.09,d+1.28,.542),BR,.54,r=.074,t=A)
    for i in range(levels):
        a=w*.79**i;b=d*.79**i;z=.41+i*3.334
        box((x,y,z+1.336),(a-.361,b-.463,2.662),WD,.184,r=.146,t=DW)
        for s in LR:
            xx=x+s*(a/2-.106)
            yy=y+s*(b/2-.192)
            box((xx,y,z+1.397),(.122,b-.68,1.756),YL if (idx+i)%2 else H)
            box((x,yy,z+1.397),(a-.68,.129,1.756),H if i%2 else YL)
            for k in range(7):
                box((xx+s*.081,y+(k-3)*(b-.65)/6,z+1.454),(.108,.066,1.99),DW)
                box((x+(k-3)*(a-.65)/6,yy+s*.084,z+1.454),(.078,.111,1.99),DW)
            for off in [.748,1.854,2.105]:
                box((xx+s*.083,y,z+off),(.072,b-.523,.072),R)
                box((x,yy+s*.087,z+off),(a-.52,.089,.071),W)
            for t in LR:
                cyl((x+s*a*.5,y+t*b*.5,z+1.349),.147,2.691,R,8)
                if i==levels-1 or s>0:lantern((x+s*(a*.5+.46),y+t*(b*.5+.363),z+1.81),.91,YL if i%2 else FR)
        roof(x,y,z+2.718,a+1.967,b+1.8,1.295,SE if idx%2==0 else R)
    if levels>1:
        t=.41+levels*3.334+.386
        lathe((x,y,t),[(0,.605),(.672,.298),(.8,.48),(1.037,.21),(1.279,.319),(2.893,.01)],[C,H,R,G,C],10)
part('Wharf')
for j,(x,y,h) in enumerate([(7,-12,7.161),(7,3,6.33),(4,13,8.722),(-9,16,10.453)]):
    cyl((x,y,h/2),.142,h,WD,8)
    orb((x,y,h),(.271,.271,.321),YL)
    if j:lampstring(last,(x,y,h),9,1.836)
    last=(x,y,h)
for i in range(26):
    box((7.63,i-12,.225),(2.37,.955,.344),WD if i%3 else A,.071)
    if i%4==0:
        for s in LR:cyl((7.623+s*1.01,i-12,.383),.108,1.086,BR,8)
for i,(x,y) in enumerate([(11.42,-9.62),(13.6,4.63),(3.4,-16.41),(-10.5,9.39)]):
    box((x,y,.189),(2.59,5.488,.589),W,.96,r=.093,t=C)
    box((x,y,.496),(2.11,4.362,.137),A,.648)
    for s in LR:
        for t in LR:cyl((x+s*.751,y+t*.85,1.332),.061,1.693,WD,8)
    box((x,y,2.269),(2.461,2.529,.203),SE if i%2 else R,.411,r=.065,t=G)
    lantern((x+.366,y-1.216,1.674),.773)
    lantern((x-.414,y+1.181,1.675),.773,FR)
end()
begin('StagSignal','Night')
lathe((0,0,0),[(-3,.443),(-2.26,1.333),(-.37,1.088),(-.14,1.443),(.357,1.271),(.528,.822),(3.58,.598),(3.762,.884),(3.87,.807),(4.3,.73)],[C,W,C,B,G,R,BR,G,W],12)
for s in LR:
    box((0,s*.771,2.154),(1.132,.369,2.763),B,.161,r=.107,t=C)
    for i,c in enumerate([FR,YL,L]):
        cyl((0,s*.98,2.973-i*.799),.316,.156,BR,16,front)
        cyl((0,s*1.086,2.973-i*.799),.239,.111,c,16,front)
part('Crown',(0,0,4.192))
ring((0,.421,5.554),2.435,.104,.138,C,64,front)
ring((0,.421,5.554),2.258,.031,.051,YL,64,front)
orb((0,0,5.101),(.978,.778,1.196),E,10,7)
orb((0,-.692,4.628),(.468,.684,.468),T,10,5,rot(26))
orb((0,-1.21,4.354),(.353,.208,.217),W,8,4)
cyl((0,-.778,5.63),.217,.206,F,12,front)
for s in LR:
    orb((s*.56,-.579,5.151),(.211,.167,.134),B,8,5,rot(0,-25*s))
    orb((s*.599,-.69,5.151),(.122,.096,.061),L,8,5)
    orb((s*1.008,.085,5.444),(.288,.209,.742),C,8,5,rot(0,s*55))
    base=(s*.533,0,5.886)
    for j,(x,y,z) in enumerate([(1.086,0,6.864),(2.263,.056,7.35),(3.031,.185,8.579),(3.26,.46,9.527)]):
        pt=(s*x,y,z)
        beam(base,pt,.255-j*.041,G,b=.041)
        orb(pt,(.161-j*.021,)*3,YL,8,4)
        base=pt
    for a,b,k in [((1.086,0,6.864),(.953,-.272,8.344),.146),((2.263,.056,7.35),(2.114,-.033,8.928),.154),((3.031,.185,8.579),(4.191,.055,9.288),.096)]:
        beam((s*a[0],*a[1:]),(s*b[0],*b[1:]),k,H)
        orb((s*b[0],*b[1:]),(.101,)*3,HOT,8,4)
    lantern((s*2.249,0,6.583),.811,FR)
end()



