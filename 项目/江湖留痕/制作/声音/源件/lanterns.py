"""The lanterns, endings, time shifts, discovery and ink cue share the pitch set."""
from score import *
def signs():
    for i,key in enumerate(['Lamp1','Lamp2','Lamp']):
        b=Band(key,120,[4,5.8,7.52][i])
        add(b.buf,0,wood(706),.29)
        add(b.buf,.013,silkLift(),.24)
        line(b,'qin',.067,theme[:[1,3,5][i]],.69,-.131)
        b.note('jade',.077,81,2.88,.231,.252)
        if i>=1:b.note('jade',1.07,86,2.7,.184,.3)
        if i==2:
            b.note('cloud',.146,50,4.71,.153,.06)
            b.note('jade',3.03,81,3.42,.178,.28)
        b.finish(-20,-7,1.59,.296)
    for reunion,key in enumerate(['Hidden','Reunion']):
        b=Band(key,75,14)
        line(b,'qin',.013,theme,.686,-.24)
        b.note('ruan',.03,38,4.57,.406,.125)
        b.note('cloud',.04,57,4.91,.112,.32)
        if reunion:
            line(b,'xiao',.12,theme,.237,.204)
            line(b,'qin',3.93,[(0,65,.79),(.5,67,.58),(1,69,1.13),(1.95,72,.85),(3,69,.49),(3.5,65,.36),(4,62,3.43)],.56,-.13)
            line(b,'hu',4,[(0,62,1.25,-1.02),(1.5,65,.6),(2.46,67,.51),(3,69,3.06,-.68)],.377,.23)
            for i,k in enumerate((50,53,57,60,62,65,69,72,74)):b.note('qin',7.28+.104*i,k,2.22,.161,-.5+.096*i)
            b.note('jade',8.17,86,3.38,.17,.12)
            b.note('cloud',4,53,3.55,.163,-.35)
            b.note('ruan',4,41,3.47,.38,-.12)
            b.note('ruan',8,38,3.87,.49)
        else:
            line(b,'qin',4.36,[(0,67,.66),(.77,65,.44),(1.32,62,2.57,1.3),(3.31,57,.71),(4,50,3.78)],.548,-.03)
            add(b.buf,6.1,drop(722),.126,.39)
            add(b.buf,6.326,splash(.78),.064,.23)
        b.finish(-21,-7.3,2.68,.367)
    for night,key in enumerate(('ToDay','ToNight')):
        b=Band(key,120,4.4)
        notes=[57,62,69,74,81]
        if night:notes=notes[::-1]
        for i,k in enumerate(notes):b.note('qin',.054+.156*i,k,1.53,.35+.047*i,-.43+.179*i)
        b.note('jade' if not night else 'gong',.766,86 if not night else 57,2.968,.292,.1)
        add(b.buf,0,swish(.778,239,2640,.476),.25)
        b.finish(-21.6,-8,1.64,.28)
    b=Band('Discover',120,3.4)
    add(b.buf,0,wood(867),.48)
    line(b,'qin',.036,[(0,67,.56),(.278,69,.83),(.52,74,1.69)],.543,-.06)
    b.note('jade',.546,86,2.35,.269,.24)
    b.finish(-20.5,-8,1.14,.31)
    b=Band('Learn',120,6.9)
    t=tme(.165)
    add(b.buf,0,glide(t,327,1136,.054)*atk(t,.003)*exp(-t*22)*end(t,.022),.95)
    add(b.buf,.025,splash(.31),.467)
    for a,f,p in [(.106,1022,.31),(.183,862,-.34),(.29,1315,.44)]:add(b.buf,a,drop(f),.27,p)
    add(b.buf,.113,swish(.842,176,2048,.43),.216,np.linspace(-.47,.51,n(.842)))
    line(b,'qin',.48,[(0,50,2.61),(.39,57,1.87),(.74,62,1.51),(1.01,69,2.2,.72)],.503,-.27)
    b.note('jade',1.51,81,3.87,.246,.19)
    b.note('cloud',.31,62,3.7,.164,.09)
    b.finish(-20,-6.8,2.1,.36)
    b=Band('Victory',120,5.31)
    line(b,'qin',.017,[(0,50,1.4),(.257,57,1),(.5,62,.86),(.75,65,.65),(1,69,1.59),(1.9,62,2.11)],.585,-.17)
    b.note('drum',0,38,1.22,.663,.091)
    b.note('gong',1.91,62,2.76,.272,.2)
    b.finish(-20.7,-7.3,1.33,.293)
def silkLift():return swish(.283,370,3400,.43)
if __name__=='__main__':signs()

