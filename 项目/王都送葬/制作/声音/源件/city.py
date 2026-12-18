from materials import *
def chain(y,at=0,k=1,v=1,p=0):
    # load alternates between links. The last pair is arrested under tension.
    for i,dt in enumerate([0,.13,.255,.343,.412,.463,.499,.713,.867,.944]):
        f=(342+39*i)*k
        q=at+dt;g=(.67+.06*i)*v
        steel(y,q,f,g*.66,.27,p)
        put(y,q+.017,clink(1920*k*u(.85,1.36),.139),g*.77,p)
        put(y,q+.023,thud(.22,f*.24,210),g*.55,p)
        mail(y,q,5,.069,.29*g,1460*k,p)
    put(y,at+.26,drag(.64,388*k,.86),.51*v,p)
    put(y,at+.744,drag(.52,1170*k,.56),.69*v,p)
    put(y,at+.97,ring(.52,935*k,.001,.12,-140,.037),.32*v,p)
def city():
    y=begin('FarBell',7.76,True)
    bell(y,.002,146.83,1.14,7.42,-.16,.48,.88)
    bell(y,.285,146.83,.35,5.7,.32,.48,.94)
    put(y,.084,air(3.8,41,130,.086,.72),.23,.08)
    export(lp(y,1220),'FarBell',-11,.66,4.62,1.22)
    y=begin('Coffin',2.72,True)
    for j,t in enumerate([0,.16,.43,.534,1.20,1.39]):
        put(y,t,thud(.34,79+14*j,122),.6 if j<5 else 1,.19*j-.4)
    put(y,.18,drag(1.25,87,-.23),.72,-.23)
    put(y,.34,air(1.1,180,1150,.28,.63),.7,.32)
    grit(y,.36,1.69,78,160,2560,.33)
    mail(y,1.63,12,.52,.21,1214,.2)
    export(y,'Coffin',-7,.36,1.2)
    y=begin('Chain',1.49)
    chain(y)
    c=export(y,'Chain',-5.6,.19,.63,2.43)
    y=begin('Swing',.753)
    put(y,0,drag(.416,513,.48),.49)
    bell(y,.074,293.66,1,.657,0,.56)
    put(y,.14,ring(.44,1471,.006,.126,-84,.052),.35)
    put(y,.37,clink(822,.31),.43)
    put(y,.02,whoosh(.49,520,.64),.51)
    w=export(y,'Swing',-6,.194,.56)
    y=begin('Omen',2.20);place(y,0,c);place(y,1.36,w,.89/.92)
    sf.write(OUT/'Omen.wav',y,S,subtype='PCM_16')
    for shelter in [False,True]:
        name='Arch' if shelter else 'Quake'
        y=begin(name,3.89,True)
        boom(y,0,1)
        put(y,.004,thud(.61,73,86),.86,.08)
        put(y,.029,air(.33,290,2430,.004,.052),.67,.12)
        boom(y,.161,.59,1.24,-.17)
        put(y,.247,drag(.47,153,-.32),.31,.38)
        grit(y,.038,1.55,68,280,3950,.32)
        bell(y,.063,146.83,1.03 if shelter else .58,3.63,-.17,.48,.57)
        if shelter:
            y=lp(y,630);y=hp(y,93)
            grit(y,.17,.65,15,340,1030,.17)
        export(y,name,-10.2 if shelter else -4.4,.59 if shelter else .27,2.37,1.53,27)
    for fallen in [False,True]:
        name='CrackDown' if fallen else 'CrackUp'
        y=begin(name,4.91 if fallen else 5.93)
        bell(y,0,220,1,3.04 if fallen else 5.58,0,.98,.13)
        bell(y,.319,220,.39,2.3 if fallen else 4.9,0,.98,.25)
        put(y,.314,clink(692,.24),.27)
        if fallen:
            grit(y,.06,1.02,29,180,2700,.182)
            put(y,.143,drag(.59,86,-.19),.31)
            y=lp(y,1530)
        else:mail(y,.51,6,.22,.115,1740)
        export(y,name,-9.4,.345 if fallen else .43,3.28,1.28)
    y=begin('Winch',2.75)
    for i,t in enumerate([0,.27,.49,.68,.83,.96,1.066,1.16,1.25,1.34,1.41,1.5,1.56,1.68]):
        put(y,t,thud(.19,153+26*np.sin(i),220),.78)
        steel(y,t+.025,755,.49,.18)
    put(y,.064,drag(1.69,191,.21),.73);boom(y,1.74,.63,1.55)
    export(y,'Winch',-7,.28,1.06)
    y=begin('Release',1.96,True)
    steel(y,0,219,.91,.74,-.34)
    put(y,.035,drag(.51,268,.34),.78,.21)
    for j,at in enumerate([.17,.309,.41,.47,.54]):
        steel(y,at,396+84*j,.46+j*.125,.4,.42-.18*j)
    steel(y,.592,442,1.58,1.1,.11)
    boom(y,.592,.89,1.28)
    put(y,.59,air(.72,720,7600,.0006,.065),1.15)
    for i in range(28):
        t=u(.63,1.63)
        put(y,t,clink(u(461,1710),.39),.79*(1.67-t),u(-.86,.86))
    export(y,'Release',-5,.29,1.45,1.99)
    y=begin('Kneel',2.96,True)
    for j,p in enumerate([-.4,.23,.05]):
        put(y,j*.085,drag(1.82,u(79,138),-.52),.58,p)
        put(y,j*.12,whoosh(2.02,u(44,113),-.36,.58),.79,p)
    for t in [0,.14,.23,.79,.926]:put(y,t,thud(.52,u(47,90),62),.43,u(-.48,.48))
    boom(y,1.054,.73,.9)
    bell(y,1.10,73.416,.41,1.78,-.18,.32,.37)
    grit(y,.34,1.62,76,94,1622,.38)
    export(y,'Kneel',-5.8,.29,2.3,1.62,26)
    y=begin('Fall',2.29,True)
    for p in [-.52,.04,.64]:
        put(y,0,whoosh(2.36,117+u(0,76),-.14,.84),.81,p)
        put(y,.52,whoosh(1.66,u(890,1190),-.72,.72),.33,p)
    put(y,.02,drag(1.97,319,-.47),.57,-.31)
    for i in range(44):
        at=u(.15,2.05)
        put(y,at,thud(.23,u(86,265),71),u(.13,.49),.87-at*.82)
    bell(y,.272,220,.71,1.73,-.37,.98,.13)
    grit(y,.38,1.55,140,550,4340,.33,0,.9,False)
    y[sec(2.14):]=0
    export(taper(y,.012,.26),'Fall',-7.3,.14,.77,1.39)
    y=begin('Land',8.27,True)
    for dt,f,v,p in [(0,.91,1.49,.06),(.088,1.31,1.02,-.5),(.226,.86,1.16,.46),(.51,.78,.68,-.34),(.941,.86,.48,.29),(1.312,.83,.31,.02)]:
        boom(y,dt,v,f,p)
        put(y,dt,air(.61,337*f,3150*f,.0009,.097),v*1.23,p)
        put(y,dt+.006,thud(.43,92*f,243),1.12*v,p)
        put(y,dt+.14,drag(.65,152*f,-.42),.46*v,p)
    for i in range(226):
        at=.018+u(0,1)**1.58*4.85
        put(y,at,thud(u(.115,.49),u(77,330),u(32,146)),u(.26,.94)*np.exp(-at*.97),u(-.97,.97))
    grit(y,.056,3.08,260,103,5910,.74,0,.91)
    grit(y,1.12,4.46,102,322,4100,.33,0,.86)
    bell(y,.17,146.83,1.05,6.46,-.04,.48,.32)
    bell(y,1.745,220,.67,4.86,-.28,.98,.19)
    bell(y,2.064,220,.29,3.68,-.28,.98,.24)
    for p in [-.41,.49]:put(y,.023,air(5.61,39,168,.17,1.28),1.13,p)
    export(y,'Land',-2.7,.44,3.74,2.78,25)
def ambient():
    for name,seconds,f,level in [('Wind',31,192,-32),('Vault',26,83,-34),('BlackSea',37,126,-31)]:
        y=begin(name,seconds+5,True)
        for p in [-.84,-.125,.81]:
            for j,c in enumerate([f,f*4,f*14]):
                t=T(seconds+5)
                sig=noise(seconds+5,c*.42,c*1.58,3)
                sig*=env(t,*sum(([i,u(.16,1)] for i in range(0,seconds+7,2)),[]))
                place(y,0,sig,[1,.36,.119][j],p)
        for i in range(9):
            at=i*seconds/9+u(0,1)
            if name=='Wind':
                put(y,at,whoosh(3.82,u(328,610),u(-.58,.51)),u(.14,.39),u(-.75,.75))
                put(y,at,drag(3.64,u(192,275),u(-.11,.12)),.067,u(-.51,.51))
            elif name=='Vault':
                put(y,at,ring(1.3,u(511,787),.003,.19,223,.02),u(.036,.133),u(-.71,.71))
                grit(y,at,.43,5,431,2722,.077)
            else:
                put(y,at,whoosh(4.16,92,-.24,.31),.88,u(-.56,.56))
                put(y,at+.19,whoosh(4.35,1157,-1.1,.24),.63,u(-.81,.81))
        n=sec(seconds);cross=ease(np.arange(sec(5))/sec(5)*1.2)[:,None]
        y[:sec(5)]*=np.sqrt(cross);y[n:]*=np.sqrt(1-cross)
        y=wrap_tail(y,n)
        y=cavity(np.concatenate([y[-S*3:],y]),2.45,.32 if name=='Vault' else .13)[S*3:]
        write(name,y,-11,level,1.26,True,48)
if __name__=='__main__':city();ambient()
