"""Three self-contained loops. The festival is the first place where all three themes meet."""
from return_home import *
# 8 quarter-note phrases. Notes are 12-tone equal temperament MIDI keys, decorated by Band.
ridgeA=[(.48,62,.51), (1,69,1.31,-1.3),(2.5,67,.38),(3,65,.43),(3.5,62,1.17),(5,60,.69),(6,62,1.43,-.91)]
ridgeB=[(0,57,1.43), (1.5,60,.47),(2,62,.72),(2.88,65,.13),(3,67,1.39),(4.5,65,.39),(5,62,1.77,-1.22)]
ridgeC=[(0,74,1.62,-1.64),(1.81,72,.17),(2,69,1.27),(3.52,67,.39),(4,69,.94),(5,65,.53),(6,67,1.37)]
ridgeD=[(.48,65,.47),(1,67,.89),(2,69,1.17,-1.67),(3.49,62,.42),(4,65,.59),(4.75,62,2.42,-.38)]
ask=[(0,62,.85,-1.20),(1,65,.67),(1.75,67,.47),(2.37,69,1.07,-.73),(3.63,67,.73),(4.55,65,.48),(5.12,67,1.42,-1.48)]
answer=theme+[(4.46,65,.396),(5,62,2.134,-1.41)]
wake=[(0,69,.47),(.51,72,.44),(1,74,.95),(2,77,.69),(2.72,74,.181),(3,72,.983),(4,69,1.03),(5.47,72,.45),(6,67,1.52,-.76)]
rise=[(0,74,.764,-1.7),(.75,77,.187),(1,79,.396),(1.49,77,.411),(2,74,.97),(3.03,72,.71),(4,69,.55),(4.65,67,.24),(5,69,1.79)]
fall=[(0,67,.768),(.78,69,.166),(1,72,.9),(2,67,.63),(3,65,.42),(3.51,62,.93),(5,60,.477),(5.5,62,1.88,-1.48)]
colors={38:(50,57,62,65,69),41:(53,60,65,69,72),36:(48,55,60,67,72),43:(55,62,67,69,74),46:(53,58,62,65,70),33:(45,52,57,60,64)}
def melody(b,parts):
    for i,(ins,part) in enumerate(parts):
        g,p={'qin':(.676,-.178),'hu':(.412,-.131),'xiao':(.393,.135),'pi':(.518,.154)}[ins]
        if part:line(b,ins,i*8,part,g,p)
        if ins=='xiao' and i not in (0,11) and part[0][0]==0:
            b.note('xiao',i*8-.13,part[0][1]-2,.094,.17,p)
def chord(b,t,r,z=.46):
    b.note('ruan',t,r,2.87,z,-.096)
    b.note('cloud',t+.052,r+12,3.92,.136,-.347)
    b.note('cloud',t+.18,r+19,3.78,.099,.416)
def brushes(b,t,notes,g=.16):
    for j,k in enumerate(notes):b.note('qin',t+j*.122,k,1.73,g+.012*j,-.48+.113*j)
def ridge():
    b=Band('RidgeMusic',72,96,True)
    melody(b,[('xiao',ridgeA),('qin',ridgeB),('xiao',ridgeC),('hu',ridgeD),
              ('qin',ridgeA),('xiao',ridgeB),('hu',ridgeC),('qin',ridgeD),
              ('xiao',ridgeC),('hu',ridgeA),('xiao',ridgeD),('qin',[])])
    for bar,r in enumerate([38,36,38,43,41,38,43,38,38,36,41,43,46,41,36,38,41,38,36,43,41,38,43,38]):
        t=bar*4;c=colors[r]
        chord(b,t,r,.464)
        if bar%2==0:b.note('ruan',t+2.76,r+7,1.99,.256,.18)
        if bar%4==1:b.note('jade',t+2.5,74,3.49,.122,-.496)
        if bar%8==0:b.note('gong',t,50,4.35,.151,.388)
        if bar%4==3:brushes(b,t+3.31,[50,53,55,57,60,62],.119)
        if bar%4!=3:
            for a,j in ([(0,1),(1.51,3),(2.48,2),(3,1)] if bar%2 else [(.54,0),(1,2),(1.75,1),(2.52,2)]):
                b.note('qin',t+a,c[j],1.64,rand(.146,.216),.47,.67 if j==3 else 0)
        if 7<bar<19:
            b.note('drum',t,33,1.373,.29,-.077)
            b.note('drum',t+2.51,42,.623,.139,.158)
            if bar%2:b.note('ban',t+3.49,72,.16,.127,-.42)
        if bar in (4,10,16):
            line(b,'hu',t,[(0,57,2.39,-.79),(2.5,60,1.29),(4,62,2.98)],.145,-.349)
    line(b,'qin',88,[(0,50,2),(.29,57,1.8),(2.51,62,2.23,.71),(4.79,57,1.7)],.457,-.18)
    b.finish(-21.8,-6.9,2.88,.399,notch=True)
def waterfront(festival):
    key='FestivalMusic' if festival else 'PortMusic'
    b=Band(key,100 if festival else 90,96,True)
    if festival:
        melody(b,[('qin',answer),('xiao',ridgeA),('hu',ask),('xiao',answer),('pi',wake),('hu',ridgeC),
                  ('xiao',rise),('qin',fall),('hu',ridgeD),('xiao',ask),('hu',answer),('qin',rise)])
    else:
        melody(b,[('pi',ask),('xiao',fall),('hu',wake),('pi',fall),('xiao',ask),('hu',rise),
                  ('qin',wake),('pi',fall),('hu',ask),('xiao',wake),('qin',fall),('pi',[])])
    roots=[38,41,43,38,36,41,43,38,41,36,46,41,43,41,36,38,38,41,36,43,43,38,41,36]
    for bar,r in enumerate(roots):
        t=bar*4;c=colors[r];chord(b,t,r,.51)
        busy=bar%8 not in [3,7]
        if busy:b.note('ruan',t+2.5,r+7,1.26,.31,-.16)
        if bar%4==3:brushes(b,t+3.02,[50,53,55,57,60,62,65],.157)
        elif bar%4==0:b.note('gong',t,62,2.55,.117,.28)
        if bar%4 in (0,2):
            line(b,'qin',t,[(.02,c[0],1.37),(.74,c[1],1.55),(1.49,c[2],1.38),(2.5,c[1],1.16),(3.46,c[3],1.58)],.236,.448)
        elif bar%2:
            line(b,'qin',t,[(.48,c[1],1.67),(1,c[2],1.08),(1.75,c[3],1.48),(2.48,c[2],1.44)],.194,.416)
        if festival or 3<bar<21:
            b.note('drum',t,38 if festival else 42,.977,.394,-.116)
            if busy:
                for j in ([.75,1.5,3] if festival else [1.5,2.75]):b.note('drum',t+j,45,.493,.216,.196)
            for j in ([1,2.54,3.5] if busy else [2.5]):
                b.note('ban',t+j,74,.167,.157,-.396)
                if not festival:b.note('ban',t+j+.054,79,.113,.086,-.37)
        if busy:
            for j,i in [(0,0),(.54,1),(.78,2),(1.54,1),(2,3),(2.72,2),(3.49,1)]:
                b.note('pi',t+j,c[i],.64,rand(.118,.227),-.46)
        if bar%8 in (1,5):
            for i in range(6):b.note('pi',t+2.36+i*.137,c[3],.41,.14+.011*i,-.277)
        if festival and bar%4==0:
            b.note('jade',t+1.02,86,2.979,.116,.376)
            line(b,'hu' if bar in (0,12) else 'xiao',t,[(0,57,1.54),(1.61,60,.78),(2.61,62,2.36)],.172,-.24)
    if not festival:line(b,'pi',88,[(.46,55,.66),(.94,60,.73),(1.46,65,1.75),(3.5,62,.41),(4,60,2.63)],.49,-.038)
    b.finish(-21.5,-6.9,1.936 if festival else 1.772,.315,notch=True)
if __name__=='__main__':ridge();waterfront(False);waterfront(True)

