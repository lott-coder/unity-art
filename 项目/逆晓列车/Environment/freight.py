# Freight yards at the jet stream.
def suitcase(p,w,h,d,c,badge=True):
    x,y,z=p
    box((x,y,z+h*.5),(w,d,h),c,.072,r=.06,t=BR)
    box((x,y,z+h*.717),(w+.006,d+.007,h*.041),BR,.07)
    for s in LR:
        xx=x+s*w*.316
        box((xx,y,z+h*.5),(.057,d+.033,h+.019),T if c!=A else DW,.012,r=.01,t=G)
        box((xx,y-d/2-.026,z+.67*h),(.097,.022,.11),G,.01)
        box((x+.12*s,y,z+h+.054),(.039,.048,.098),C,.011)
    box((x,y,z+h+.103),(.263,.072,.044),DW,.014)
    if badge:panel((x,y-d*.5-.007,z+h*.42),w*.232,h*.356,TICKET,rot(90,14))
begin('Suitcases','Cloud')
suitcase((-.25,0,0),.97,.61,.626,R)
suitcase((.551,.171,0),.526,.86,.48,SE)
suitcase((-.204,.016,.651),.741,.523,.493,A)
end()
begin('FreightRack','Cloud')
for s in LR:
    for t in LR:
        x=1.52*s;y=4.2*t
        box((x,y,3.94),(.228,.275,8.118),SE,.042,r=.036,t=G)
        box((x,y,.233),(.553,.566,.608),BR,.071)
        box((x,y,8.173),(.249,.282,.397),YL,.039)
    for j in range(3):
        z=j*2.48+.413
        beam((-1.5,s*4.2,z),(1.5,s*4.2,z+2.43),.104,H)
        beam((1.5,s*4.2,z),(-1.5,s*4.2,z+2.43),.106,H)
random.seed(76)
for j in range(4):
    z=j*2.48+.299
    box((0,0,z),(3.31,8.823,.312),WD,.131,r=.077,t=H)
    for s in LR:
        box((s*1.666,0,z),(.074,7.894,.13),R)
        for i in range(4):box((s*1.709,-3.3+2.19*i,z),(.044,.893,.108),YL)
    if j==3:break
    for k in range(4):
        y=-3.03+2.02*k
        if k==1 and j==2:continue
        if (k+j)%3==1:
            suitcase((.63,y-.497,z+.167),1.16,.74,.823,SE)
            suitcase((.612,y+.437,z+.167),1.18,1.227,.894,R)
            suitcase((.621,y-.481,z+.952),1.169,.74,.713,H)
        else:
            h=random.uniform(1.31,2.057)
            box((0,y,z+.159+h/2),(2.668,1.879,h),[A,SE,R,S][k],.081,r=.092,t=C)
            for s in LR:
                box((0,y+s*.567,z+.159+h/2),(2.703,.108,h+.061),BR,.031)
                panel((s*1.346,y,z+.199+h/2),.813,.676,CREST if j==0 else DAWN,rot(90,0,s*90))
for s in LR:
    beam((s*1.542,-4.278,7.824),(s*1.542,-2.77,8.891),.116,C)
    beam((s*1.542,4.278,7.824),(s*1.542,-2.77,8.891),.091,C)
end()
begin('WindVane','Cloud')
lathe((0,0,0),[(-1.4,.302),(0,1.137),(.641,1.169),(.77,.941),(1.811,.782),(2,.872),(2.223,.744),(8.818,.46),(8.984,.705),(9.262,.683),(9.375,.484),(10.19,.257)],[S,R,C,E,G,R,J,G,SE,C,S],12)
for i in range(4):
    a=i*pi*.5
    beam((.671*sin(a),.671*cos(a),2.22),(.425*sin(a),.425*cos(a),8.81),.117,E)
for j in range(3):
    ring((0,0,6.62+j*.671),1.529-.12*j,.114,.109,M if j%2 else G,28,rot(y=15))
part('Arrow',(0,0,10.512))
# Split feather vanes and pierced blade.
box((0,.514,10.697),(.273,9.127,.239),BR,.094)
for s in LR:
    for j in range(3):
        beam((0,-2.371+j*.574,10.69),(0,-4.077+j*.574,10.697+s*1.32),.331,R if j!=1 else E,.216)
    beam((0,3.184,10.697+s*1.271),(0,5.256,10.697),.196,G)
    beam((0,3.184,10.697+s*1.271),(0,3.63,10.697),.174,E)
    ring((s*.094,0,10.697),2.196,.116,.128,G,48,side)
orb((0,0,10.697),(.658,.658,.684),G)
cyl((0,0,11.673),.191,1.67,BR,12,top=.083)
orb((0,0,12.624),(.236,.236,.278),L)
part('Rotor',(0,-.783,6.402))
for k in range(6):
    m=rot(y=60*k)@front;ctr=V((0,-.783,6.402))
    pts=[(.06,.559),(.253,.38),(1.004,2.128),(.793,2.517),(-.031,2.11)]
    prism(ctr,pts,.083,E if k%2 else R,m)
    beam(ctr+m@V((0,.222,.085)),ctr+m@V((.757,2.463,.085)),.082,G)
ring((0,-.783,6.402),2.829,.118,.094,C,56,front)
cyl((0,-.651,6.402),.511,.761,BR,24,front)
disk((0,-1.037,6.402),.488,COMPASS,front)
end()
begin('WindRail','Cloud')
for s in LR:
    box((s*.581,0,.023),(.166,21,.277),J,.083,r=.033,t=C)
    box((s*.581,0,.184),(.126,21,.068),L,.052)
    for j in range(4):
        y=-8.73+5.976*j
        cyl((s*.703,y,-1.226),.223,2.484,BR,8,top=.361)
        for i,c in enumerate([C,L]):
            ring((0,y+.37*i,1.76),1.687-i*.112,.087,.103,c,24,front,start=90+40*s,stop=345+40*s)
        for k in range(3):beam((s*.704,y+k*.42,.146),(s*.712,y+.274+k*.42,.535),.106,E)
end()
begin('SkyIsland','Cloud')
random.seed(874)
def crag(x,y,z,w,h):
    lathe((x,y,z),[(-h,.039),(-h*.811,.413*w),(-h*.572,.564*w),(-h*.325,.881*w),(-h*.171,.859*w),(-h*.105,.988*w),(-.316,.953*w),(.063,.816*w)],[VIO,S,VIO,P,SE,J,M],9,phase=.36)
crag(0,0,0,9.856,16.77)
for k in range(11):
    a=2*pi*k/11;x=8.71*cos(a);y=8.71*sin(a)
    crag(x,y,random.uniform(-2.7,.8),random.uniform(1.3,3.513),random.uniform(6,14))
    if k%3==0:crag(x*1.733,y*1.733,4.193,1.492,3.761)
for k in range(16):
    a=random.random()*pi*2;rr=random.uniform(3.157,7.391);x=rr*cos(a);y=rr*sin(a);h=random.uniform(1.031,4.189)
    cyl((x,y,h*.5),.162,h,WD,6)
    for i in range(3):cyl((x,y,h*(.52+.222*i)),h*(.342-i*.058),h*.484,J if i==0 else M,7,top=.078)
lathe((0,0,0),[(0,2.321),(.318,2.333),(.612,1.91),(6.488,1.109),(6.765,2.054),(7.013,2.17),(7.237,1.424),(8.997,1.364),(9.153,1.997),(9.446,1.83),(10.714,.192),(12.887,.051)],[B,R,E,W,C,B,YL,G,W,R,G],12)
for k in range(8):
    a=k*pi/4
    cyl((1.366*cos(a),1.366*sin(a),8.069),.116,1.993,S,6)
for k in (0,1):ring((0,0,2.52+k*2.51),11.992-k,.075,.069,IC,48,rot(y=12,z=33),start=11,stop=254)
end()
begin('CloudBank','Cloud')
random.seed(726)
for j in range(29):
    x=random.uniform(-15,15);y=random.uniform(-17,17);z=random.uniform(-4,.8)
    r=random.uniform(2.55,7.153)
    lathe((x,y,z),[(-.44*r,.148),(-.268*r,.878),(.081*r,1),(.243*r,.899),(.444*r,.641),(.514*r,.344),(.532*r,.055)],[P,FG,IC,IC,E,E],12,dx=r,dy=r*.783)
for j in range(23):
    x=random.uniform(-13,13);y=random.uniform(-22,22);z=random.uniform(-3,2.3)
    orb((x,y,z),(random.uniform(4.5,10.1),.262,.072),IC,8,4)
end()

