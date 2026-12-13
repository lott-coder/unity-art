"""Tide, original score. Bars 4/4. Tune tokens are MIDI note/eighths, a dot is a rest."""
import sys
from players import Studio
# (bass, voicing from low to high). '/' in a name indicates a pedal.
H={
'D':(38,[54,57,61,64]), 'D6':(38,[54,57,59,64]), 'D/F':(42,[57,62,64,69]),
'D/A':(33,[54,57,62,64]),'D7':(38,[54,57,60,64]),
'C':(36,[55,59,62,64]),'C/E':(40,[55,60,62,67]),
'Bm':(35,[54,57,62,66]),'Bm/A':(33,[54,59,62,66]),
'G':(31,[54,59,62,69]),'G6':(31,[55,59,64,69]),'G/B':(35,[55,59,62,66]),'Gm':(31,[55,58,62,64]),
'F#m':(30,[54,57,61,64]),'F#7':(30,[52,58,61,66]),'F#/A#':(34,[52,58,61,66]),
'Em':(40,[55,59,62,66]),'E7':(40,[56,59,62,66]),'Em/B':(35,[55,59,62,64]),
'A':(33,[55,57,61,64]),'A6':(33,[54,57,61,64]),'As':(33,[55,59,62,64]),
'A/C':(37,[52,57,61,64]),'A/G':(31,[52,57,61,64]),
'B7':(35,[54,57,63,66]),'Bb':(34,[53,57,62,65]),
'Bm6':(35,[55,59,62,66]),'G#':(32,[54,59,62,65]),
'F#b9':(30,[52,55,58,61]), 'C/B':(35,[55,60,64,67]),
'G/F':(30,[55,59,62,67]),'D/B':(35,[54,57,62,64]),'F#m/A':(33,[54,57,61,64])}
def tune(s,part,bar,line,v=85,p=.08,tr=0,gate=.91,late=0):
    for i,measure in enumerate(line.split('|')):
        tick=0.
        for word in measure.split():
            key,_,a=word.partition('/')
            k=float(a or 1)
            if key!='.':
                b=4*(bar+i)+tick/2+late
                s.note(part,b,int(key)+tr,k/2*gate,v*(1.04 if tick in (0,3) else .966),p,.012)
            tick+=k
        assert tick==8,(bar+i,measure,tick)
def chord(s,inst,b,notes,dur,v,p=0,spread=.014):
    for j,m in enumerate(notes):
        s.note(inst,b+j*spread,m,dur,v*(1.07 if j==len(notes)-1 else .95),p+.068*(j-len(notes)/2))
def sheet(line):
    return [H[x] for x in line.split()]
# 'Seat 14 by the window'. A high E is left suspended for the next bar.
head='69/2 74 76/2 73 71/2|66/3 ./2 64 66 69|71/2 69 66/2 62 64/2|61/4 ./2 64 69'
answer='74/3 76 78/2 81/2|76/3 73 69/2 66/2|67/2 71 74/2 69 66/2|64/5 . 66 68'
bridge='71/2 73 74/2 78 76/2|75/3 71 66/2 . 63|64/2 67 71/2 74 78/2|76/3 . 73/2 69/2|71/3 69 66/2 62/2|64/2 68 71/2 76 74/2|73 71 69/3 66 64/2|62/3 ./3 64 66'
verse='69/2 74 76/2 73 71/2|66/5 . 69 73|74/2 78 81/2 76 71/2|70/3 . 66/2 61/2|62/3 66 69/2 73/2|71/2 70 67/2 64 ./2|66/3 64 62/2 59/2|57/4 ./4'
A='D Bm G A D F#m Em As'
B='Bm B7 Em A/C G E7 As D'
C='D D/F G F#7 Bm Gm D/A As'
def booth():
    s=Studio('ProjectionRoom',80,32)
    changes=sheet(' '.join([A,'D/F Bm G6 A6 D F#m Em A',B,C]))
    for i,(r,h) in enumerate(changes):
        k=i*4; section=i//8
        s.note('felt',k,r+12 if r<35 else r,2.41,63,-.18)
        s.note('felt',k+.52,h[0],1.58,48,-.24)
        s.note('felt',k+1.02,h[1],1.46,47,-.17)
        s.note('felt',k+1.55,h[2],1.13,43,-.11)
        if i%4!=3:
            s.note('felt',k+2.53,h[3] if i%2 else h[1]+12,1,46,-.12)
            s.note('felt',k+3.04,h[1],.93,39,-.23)
        if section in [1,2] or i in [5,6,26,27,28]:
            chord(s,'tines',k+.07,h,2.93,37,-.39,.043)
            s.note('bass',k,r,1.83,52)
            if i%4!=3:s.note('bass',k+2.52,r+12,.89,39)
        if 8<=i<24:
            for j in [0,.55,1.55,2.05,3.55]:
                s.kit('brush',k+j,33 if j in [.55,1.55,3.55] else 24,.45)
            if i%4!=3:s.kit('stick',k+2,31,-.48)
            for j,m in enumerate([0,1,2,1]):
                s.note('nylon',k+.53+j,h[m],.44,48 if j!=2 else 57,.46)
        if i in range(4,8) or i in range(12,22) or i in range(24,30):
            chord(s,'bow',k+.11,[h[0],h[2],h[3]],3.69,42 if i<16 else 53,-.22,.064)
        if i in (3,7,11,19,23,27):
            s.note('harbour',k+2.53,h[2]+12,.78,37,.55)
            s.note('harbour',k+3.04,h[1]+12,.88,32,.55)
    tune(s,'felt',0,head+'|'+answer,84)
    tune(s,'air',8,head+'|74/3 76 78/2 81/2|85/2 81 76/2 73 69/2|71/2 67 64/2 66 69/2|64/4 ./3 66',78,.13)
    tune(s,'harbour',8,head,39,.52,late=.035)
    tune(s,'felt',16,bridge,85)
    tune(s,'cello',16,'59/6 57/2|54/6 51/2|52/6 55/2|57/4 61/4|62/5 59/3|56/4 59/4|57/6 ./2|54/6 ./2',59,.35)
    tune(s,'nylon',24,verse,89,.22)
    tune(s,'felt',24,verse,54,-.1,late=.024)
    s.bounce(2.54,-22.2)

def ending():
    s=Studio('LastScreening',72,24)
    for i,(r,h) in enumerate(sheet(A+' '+B+' '+C)):
        k=4*i
        s.note('felt',k,r+12 if r<=35 else r,2.54,61,-.16)
        if i%4<3 or i==15:
            s.note('felt',k+.58,h[0],1.63,39,-.22)
            s.note('felt',k+1.04,h[2],1.34,43,-.24)
            s.note('felt',k+2.51,h[1],.98,36,-.2)
        if 3<=i<21:
            chord(s,'bow',k+.13,[h[0]-12,h[1],h[2]],3.71,45 if i<8 or i>14 else 55,.025,.04)
        if 8<=i<16:
            chord(s,'felt',k+1.51,h[1:],1.81,49,-.18,.068)
            s.note('nylon',k+2,h[0],1.67,43,.38)
            s.note('nylon',k+2.52,h[2],1.27,51,.43)
            s.note('nylon',k+3.03,h[3],.8,55,.45)
        if i in (1,5,17,21):s.note('harbour',k+2.56,h[3]+12,1.16,38,.5)
    tune(s,'felt',0,head+'|'+answer,76,-.04,gate=1.08,late=.046)
    tune(s,'air',8,bridge,72,.16,gate=.93)
    tune(s,'cello',8,'59/7 .|63/5 59/3|55/6 59/2|57/6 61/2|62/5 59/3|56/6 52/2|57/4 55/4|54/7 .',53,-.33)
    tune(s,'felt',16,verse,75,.09,gate=1.03,late=.072)
    s.bounce(3.35,-23)
    s=Studio('SeaCoda',64,8,False)
    for i,(r,h) in enumerate(sheet('D Bm G Gm D/A D6')):
        k=i*4
        s.note('felt',k,r+(12 if r<35 else 0),2.78,51,-.18)
        chord(s,'felt',k+.6,h[:3],2.82,36,-.1,.105)
    tune(s,'felt',0,head.split('|')[0]+'|66/5 ./3|71/3 69 66/2 62/2|64/4 ./4|69/3 66/2 64/3|62/7 .',73,.1,gate=1.1)
    s.note('harbour',20.09,76,2.35,35,.43)
    s.bounce(3.88,-23.8,wind=True)


def groove(s,i,r,h,nxt,bridge=False):
    k=4*i
    cut=i in [7,15,23,31,39]
    if bridge:
        off=[0,.75,2,2.75,3.5]
        bass=[(0,0,1.18), (1.5,7,.34), (2,12,.42),(2.75,7,.43),(3.5,nxt-r,.28)]
    else:
        off=[0,1.75,2.5] if i%2 else [0,.75,2.5,3.25]
        bass=[(0,0,.64),(.77,12,.36),(1.52,7,.4),(2.25,0,.23),(2.51,12,.42),(3.27,7,.23),(3.52,nxt-r-1,.33)]
        if i%2:bass=[(0,0,.72),(.77,7,.36),(1.27,12,.22),(1.76,0,.42),(2.52,7,.61),(3.25,12,.19),(3.62,nxt-r+1,.29)]
    if cut:off=[0,.75,2];bass=[(0,0,.5),(.77,7,.4),(1.52,12,.33),(2.,0,.45),(3.5,nxt-r+2,.37)]
    for a,q,t in bass:
        s.note('bass',k+a,r+q,t,84 if q==0 else 71 if t>.3 else 62,0,.004)
    for t in off:s.kit('kick',k+t,89 if t==0 else 76)
    for j in range(8 if not cut else 5):
        s.kit('open' if j==5 and i%2 else 'hat',k+j*.5+.017*(j%2),63 if j%2 else 46,-.37)
        if j in [1,3,6] and i%2==0:s.kit('hat',k+j*.5+.267,34,-.29)
        if i>=8:s.kit('brush',k+j*.5-.057,42 if j%2 else 51,.53)
    for t in ([1] if cut else [1,3]):
        s.kit('snare',k+t+.019,68 if bridge else 73,.095)
        s.kit('stick',k+t+.032,51,-.21)
    if i%2:s.kit('snare',k+2.27,37,.1)
    if cut:
        for j,t in enumerate([2.5,2.75,3.02,3.5,3.75]):
            if j<2:s.kit('snare',k+t,48+j*13)
            else:s.kit('tom',k+t,59,-.37+.18*j,[0,0,50,47,43][j])
    if i%8==0:s.kit('crash',k,60,-.47)
    for j in ([.02,1.52,2.78] if not bridge else [0,2.52]):
        if cut and j>2:continue
        chord(s,'tines',k+j,h,.61 if not bridge else 1.27,58 if j==.02 else 53,-.3)
    for j in [.51,1.27,2.51,3.52]:
        if cut and j>2:continue
        chord(s,'nylon',k+j,h[1:]+[h[0]+12],.155,38 if j==1.27 else 46,.42,.009)
    if i in range(8,16) or i>=24:
        chord(s,'bow',k+.1,[h[1],h[2]],2.43 if cut else 3.64,51,-.21)
bounce='69 74 76/1.5 73/.5 . 71 69 66|. 69 71 74/2 73 69 66|67/1.5 69/.5 71 . 74/2 78 76|. 73 69 66 64/2 . 69|74/2 76 78 . 81 78 74|73/1.5 69/.5 . 76 73/2 69 66|67 69 . 71 74/1.5 78/.5 76 74|73/3 . 69/2 ./2'
sky='78/3 81 83/2 81 78|76/2 73 69/2 . 71 73|74/2 78 81 83/2 81 78|76/2 73 69 66/2 . 69|74/1.5 76/.5 78/2 81 . 78 76|75/3 71 66/2 . 63|64 66 67 71 74/2 78 76|73/2 71 69/2 . 64 68'
low='69/2 66 62 64/2 66 69|71/3 69 ./2 73 71|69/2 66 64/3 61 64|66/2 70 73 76/2 . 73|74/3 69 71/2 69 66|67/3 64 62/3 .|64/2 . 67 71/2 74 78|76/4 ./2 64 68'
last='69/2 74 76/2 73 71/2|66/2 . 69 74/2 78 76|74 71 . 69 67/2 66 62|64/2 . 69 73/2 76 79|78/2 76 74 73 69 . 66|71/2 74 76 78/2 81 78|79/2 78 76/2 74 71 69|64/3 . ./2 64 68'
def battle():
    s=Studio('Battle',128,40)
    changes=sheet('D Bm G A D F#m Em A Bm F#m G A D B7 Em A D G F#m F#7 Bm Gm Em As D Bm G A D F#m Em A D/F Bm G A D Bm Em A')
    for i,(r,h) in enumerate(changes):
        groove(s,i,r,h,changes[(i+1)%40][0],16<=i<24)
        if i in range(16,24):
            for j,q in enumerate([0,1,2,3,2,1,3,2]):
                s.note('pluck',i*4+j*.5,h[q],.36,63 if j%3==0 else 53,.39)
        if i in [3,11,21,27,35]:
            for j,q in enumerate([2,1,0]):
                s.note('harbour',i*4+2.51+j*.52,h[q]+12,.43,49,.55)
    tune(s,'reed',0,bounce,104,.08,gate=.79)
    tune(s,'harbour',0,bounce,59,-.15,gate=.68,late=.036)
    tune(s,'air',8,sky,91,.13)
    tune(s,'felt',8,sky,64,-.13,gate=.72)
    tune(s,'nylon',16,low,96,.14,gate=.91)
    tune(s,'felt',16,low,62,-.14,gate=.86,late=.026)
    tune(s,'reed',24,bounce,104,.12,gate=.81)
    tune(s,'tines',24,bounce,62,-.23,gate=.75,late=.025)
    tune(s,'horn',24,'./3 57 61/2 ./2|./2 54 59 ./2 62 61|59/2 ./2 62/2 ./2|. 64/2 . 61/2 ./2|62/2 . 66 ./2 69/2|. 69 64 61/2 ./3|59/2 62/2 . 66 64 62|61/3 ./5',63,-.37,gate=.68)
    tune(s,'air',32,last,89,.1)
    tune(s,'harbour',32,last,58,-.17,gate=.61,late=.022)
    s.bounce(1.47,-20.3)


shadow='66 71 73/2 69 67 . 66|62/3 59 ./2 62 66|67/3 66 64 62 59 55|58/3 . 61 66 . 70|71/2 73 74/2 78 81/2|79/3 74 71 . 69 67|64/2 67 71 74/2 73 69|70/4 ./2 66 70'
bell='83/2 81 78 76/2 74 73|74/4 . 71 74 78|79/3 76 74 71 . 67|70/4 ./2 73 78|79 78 76 74 71/2 74 76|78/3 76 . 74 73 69|71/2 67 64 67/2 71 74|73/3 . ./2 66 70'
pressure='59/3 62/3 66/2|67/3 66/3 62/2|64/3 59/3 55/2|58/3 61/3 66/2|59/3 62/3 66/2|67/3 64/3 60/2|55/3 59/3 64/2|58/4 ./2 61 66'
horizon='74/3 71 66/2 67 69|74/4 73/3 69|76/2 74 73/2 69 66/2|70/3 73 78/3 76|74/2 71 67 69/2 71 74|73/2 69 66/2 . 62 66|67/3 71 74/2 79 78|76/3 73 70/2 66/2'
def boss():
    s=Studio('Boss',144,48)
    changes=sheet('Bm G Em F#7 Bm G6 Em F#b9 Bm G Em F#7 G D/F Em F#7 Bm G Em F#7 Bm C/B Em F#b9 G A D/F F#7 G F#m Em F#7 Bm G Em F#7 Bm G6 Em F#b9 Bm G Em F#7 G D/F Em F#b9')
    for i,(r,h) in enumerate(changes):
        k=4*i; j=i%8; part=i//8; cut=j==7; bridge=part==3
        if r>=40:r-=12
        if i%8 in (0,4):s.kit('crash',k,68 if j==0 else 45,.43)
        if i in [7,23,31,39,47]:s.kit('swell',k+1,55,-.54)
        for t in ([0,1.5,3] if not cut else [0,.75,1.5]):
            s.note('bass',k+t,r,1.18 if t<3 else .68,92 if t==0 else 75)
            s.note('cello',k+t,r+12,.63,86,-.27)
            if part!=3:s.note('cello',k+t,r+19,.43,68,.22)
        if not bridge:
            for t in ([0,1.5,3] if j%2 else [0,.76,1.5,2.52,3.27]):
                s.note('surge',k+t,r,.34 if t%1 else .63,101 if t==0 else 81,.06,0)
            if j in [0,2,4,6]:
                s.kit('tom',k,108,.36,37)
                s.kit('tom',k+.039,87,-.4,43)
                s.kit('tom',k+1.51,88,.32,41)
            # 3+3+2 figure with a bright answering upper voice.
            pitches=[r+12,h[0],h[1],r+12,h[0],h[2],h[1],h[0]]
            if j%2:pitches[5:]=[h[3],h[2],h[1]]
            for u,m in enumerate(pitches[:6] if cut else pitches):
                v=79 if u in [0,3,6] else 61
                s.note('pluck',k+u*.5,m,.31,v,.32)
                if part!=2:s.note('cello',k+u*.5,m,.235,v-5,.32)
                if part in [1,4,5]:
                    s.note('felt',k+.25+u*.5,h[[2,0,1,3,2,0,1,3][u]]+12,.19,42 if u%2 else 52,-.5)
        else:
            for u,z in enumerate([0,1,2,3,2,0,1,2]):
                s.note('felt',k+.5*u,h[z],.63,62,-.4)
        for beat in ([0,1.5] if cut or bridge else [0,.75,1.5,2.75,3] if j%2 else [0,1.5,2.5,3.25]):
            s.kit('kick',k+beat,98 if beat==0 else 82)
        for beat in ([2] if part in [0,2,3] or cut else [1,3]):
            s.kit('snare',k+beat+.01,72 if not bridge else 60)
            s.kit('tom',k+beat+.024,66,-.32,45)
        if not cut:
            for u in range(8):
                if part not in [2,3]:s.kit('ride' if (u%4==0 and part in [1,5]) else 'hat',k+u*.5,52 if u%2==0 else 41,-.39)
                if part==2 and u in [0,3,5,6]:s.kit('tom',k+u*.5,77,.32,48 if u==5 else 41)
        else:
            for u,t in enumerate(([2.5,3,3.5] if part==3 else [2.25,2.5,2.75,3,3.5,3.75])):
                s.kit('tom',k+t,78-u*2,-.44+u*.18,[50,48,47,45,43,41][u])
        if part!=2:chord(s,'bow',k,[h[0],h[2],h[3]],2.29 if cut else 3.74,64 if not bridge else 71,.24,.034)
        if not bridge and part!=2:
            for t in ([0,1.5] if j%2 else [0,3]):
                chord(s,'horn',k+t,[r+12,r+19],.66 if t==0 else .42,68,-.29)
    tune(s,'horn',0,shadow,94,.02,gate=.89)
    tune(s,'felt',0,shadow,62,.07,gate=.86)
    tune(s,'bow',8,bell,95,.08,gate=.97)
    tune(s,'reed',8,bell,90,-.09,gate=.9)
    tune(s,'horn',16,pressure,98,-.03,gate=.72)
    tune(s,'felt',16,pressure,85,.04,gate=.81)
    tune(s,'harbour',16,pressure,55,.31,tr=12,gate=.73,late=.09)
    tune(s,'air',24,horizon,97,.13)
    tune(s,'felt',24,horizon,76,-.13,gate=.9)
    tune(s,'horn',32,shadow,103,-.06)
    tune(s,'bow',32,shadow,80,.11,tr=12)
    tune(s,'reed',32,shadow,77,.08,tr=12)
    tune(s,'bow',40,bell,89,.17)
    tune(s,'air',40,bell,101,.09)
    tune(s,'horn',40,bell,84,-.13,tr=-12)
    s.bounce(2.16,-19.75)
def closes():
    s=Studio('Victory',128,4,False)
    tune(s,'felt',0,'69 74 76/2 . 73 74 78|81/3 78 83/2 81/2|86/6 ./2',89,.12)
    tune(s,'harbour',0,'69 74 76/2 . 73 74 78|81/3 78 83/2 81/2|86/6 ./2',68,-.17,late=.022)
    for k,key in [(0,'D'),(2.5,'D/F'),(4,'G'),(6,'As'),(8,'D6')]:
        r,h=H[key]
        s.note('bass',k,r,2 if k!=8 else 3.25,85)
        chord(s,'tines',k,h,1.64 if k<8 else 3.43,61,.31)
        chord(s,'bow',k,h[:3],1.65 if k<8 else 3.34,61,-.37)
        s.kit('kick',k,75)
    for j in [1,3,5,7,7.5]:s.kit('snare',j,61)
    s.kit('crash',8,63,-.32)
    s.bounce(2.13,-20.4)
    s=Studio('Defeat',80,3,False)
    tune(s,'felt',0,'69 74 76/2 73 71/2 .|66/3 62 59/4',77)
    for i,(r,h) in enumerate(sheet('Bm Gm Bm')):
        k=[0,2.51,6][i]
        s.note('felt',k,r,3.23,66,-.17)
        chord(s,'bow',k,h[:3],1.93 if i<2 else 2.97,61,.18)
    s.note('cello',2.57,55,2.52,68,-.34)
    s.note('cello',6,47,2.62,60,-.34)
    s.bounce(2.6,-22.4)
    s=Studio('SceneClose',96,2,False)
    for i,m in enumerate([69,74,76,73,71,66]):
        t=[0,.38,.75,1.5,1.88,2.52][i]
        s.note('harbour',t,m,1.46,62,.3-.1*i)
        s.note('felt',t+.02,m-12,1.36,69,-.34+.1*i)
    chord(s,'tines',2.48,[50,57,61,64],2.32,62,.1,.06)
    s.bounce(2.5,-22)
if __name__=='__main__':
    for fn in (booth,battle,boss,ending,closes):
        if len(sys.argv)==1 or fn.__name__ in sys.argv[1:]: fn()

