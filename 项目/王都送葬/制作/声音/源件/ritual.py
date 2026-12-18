from materials import *
def rituals():
    y=begin('Drink',.81)
    put(y,0,thud(.104,266,402),.71)
    put(y,.022,clink(1293,.241),.47)
    for i in range(13):
        q=.034+i*.018+u(-.008,.008)
        put(y,q,ring(.088,u(462,978),.001,.019,-237,.025),u(.17,.47))
    put(y,.082,air(.391,490,4320,.078,.15),.58)
    note(y,.173,587.33,.35,.54)
    export(y,'Drink',-8.4,.17)
    for name,pitches in [('Light',[293.66,440,587.33,698.46]),('Rest',[440,349.23,293.66]),
                        ('Reclaim',[220,329.63,440,659.25,880]),('Kindle',[293.66,440,587.33,880]),
                        ('Learn',[440,587.33,739.99,880])]:
        y=begin(name,2.08)
        put(y,0,air(.246,220,3590,.018,.084),.88)
        put(y,.021,whoosh(.676,509,.52 if name!='Rest' else -.72,.38),.88)
        if name in ('Reclaim','Learn'):
            grit(y,.012,.59,61,861,6896,.25,0,.1,False)
            put(y,.014,ring(.455,442,.081,.19,-348,.197),.46)
        else:
            grit(y,.016,.92,78,170,4130,.31)
            put(y,.016,thud(.449,113,101),.68)
        for i,f in enumerate(pitches):
            note(y,(.079 if name in ('Reclaim','Kindle') else .148)*i+.044,f,.44-i*.033,1.224)
        export(y,name,-8.5,.33,1.68)
    for name,notes in [('Open',[146.83,220]),('Bury',[146.83,220,261.63,293.66]),
                       ('Inherit',[220,293.66,440,587.33]),('Defile',[146.83,155.56,110,73.42]),
                       ('Death',[146.83,138.59,110,73.42]),('Victory',[146.83,220,293.66,349.23,440])]:
        y=begin(name,3.96 if name!='Open' else 1.98,True)
        if name in ['Death','Defile']:
            put(y,0,drag(.693,129,-.63),.62)
            put(y,.021,whoosh(.94,281,-1,.25),.65)
            boom(y,.053,.71,1)
            if name=='Defile':
                steel(y,.12,336,.67,.63,.19)
                grit(y,.149,1.22,66,163,1780,.42)
            else:mail(y,.285,19,.418,.39,734)
        elif name=='Bury':
            put(y,.112,air(.86,212,1488,.144,.53),.56)
            grit(y,.034,.98,76,193,2334,.35)
            put(y,.34,thud(.261,79,86),.61)
        elif name=='Inherit':
            steel(y,.017,588,.69,.72)
            put(y,.103,whoosh(.647,323,.65),.62)
        elif name=='Victory':
            boom(y,0,.71,1.07)
            put(y,.08,drag(.832,193,-.37),.46)
            grit(y,.42,.86,56,536,3540,.29)
        else:put(y,.009,air(.27,252,784,.009,.086),.78)
        for i,f in enumerate(notes):
            note(y,i*(.285 if name!='Inherit' else .172),f,.56,1.93 if name!='Open' else 1.48,(i%2-.5)*.54,.083)
        if name=='Victory':bell(y,.729,146.83,.51,3.08,0,.31,.34)
        export(y,name,-7.4 if name in ['Death','Victory'] else -9.5,.36,2.38,1.48)
    y=begin('Bell',2.61,True)
    bell(y,0,110,.77,2.51,0,.26,.11);put(y,.046,drag(.57,152,-.43),.51)
    steel(y,.003,220,.45,.58,.21)
    export(y,'Bell',-8.8,.39,2.05)
def ui():
    for name,f,d in [('Select',745,.106),('Accept',587.33,.363),('Back',392,.247),('Denied',154,.167),('Lock',1110,.105)]:
        y=begin(name,d)
        put(y,0,thud(.079,161 if name!='Lock' else 370,178),.68)
        put(y,.001,air(.064,530,5870,.00046,.009),.92)
        if name=='Denied':
            for t in (.001,.079):put(y,t,drag(.076,185,-.46),.84)
        elif name=='Lock':
            put(y,.017,clink(1680,.084),.51)
        elif name=='Select':put(y,.005,clink(f,.072),.42)
        else:
            note(y,.002,f,.42,d*.89)
            note(y,.049,f*(1.5 if name=='Accept' else .75),.48,d*.73)
            put(y,.018,drag(.076,449,-.21),.39)
        export(y,name,-13.8 if name in ['Select','Lock'] else -11.5,.106,.29,1.42)
if __name__=='__main__':rituals();ui()
