"""《逆晓列车》/ original six-cue score.
A line contains eight bars. A token is MIDI pitch : number of eighths.
A bare pitch lasts an eighth. 'x' is a rest. Dots are allowed in durations.
"""
from band import *
H={
'C':(37,[56,59,61,64,68]), # C#m7
'A':(33,[52,57,59,61,68]), # Amaj9
'E':(40,[52,56,59,64,66]), # Eadd9
'B':(35,[54,59,63,66,71]),
'G':(32,[51,56,59,63,66]), # G#m7
'F':(30,[52,54,57,61,66]), # F#m7
'Bs':(35,[54,57,59,64,66]),
'G7':(32,[51,56,60,63,66]),
'D':(38,[54,57,62,64,69]), # Dadd9
'Am':(33,[52,57,60,64,69]),
'Es':(32,[52,56,59,64,68]),
'Cs':(35,[52,56,59,61,68]),
'F7':(30,[52,54,58,61,66]),
'As':(35,[52,57,59,61,64]),
'Em':(40,[52,55,59,64,66]),
'P':(37,[49,56,61,68]), # open C# pedal
'E0':(28,[52,56,59,64,68])
}
# Explicit melodic phrases. No pitch selection is random.
call  = '71 76:2 78 80:3 78 | 76:3 73 71:2 68:2 | 71:2 76 78 80 83:2 80 | 78:4 x 75 76 78'
cab_a = 'x:2 68:2 71 73:2 71 | 66:3 64 63:2 x:2 | 64:2 68 71 73:2 76:2 | 71:5 x:3'
cab_b = 'x 68 71 76:2 78 80:2 | 78:2 75:3 71 68:2 | 73:3 76 71:2 68:2 | 66:2 64 63:3 x:2'
cab_c = '64:3 66 68:2 71:2 | 75:3 73 71:2 68:2 | 69:2 68 66 64:2 61:2 | 63:5 x 59:2'
cab_d = 'x:2 64 68 71:2 76:2 | 75:2 78:2 76 75:2 71 | 73:3 69 68:2 66:2 | 64:4 x:2 71:2'
cab_e = '73 76:2 80 81:2 80:2 | 78:4 75:2 71:2 | 73:2 71:2 68:2 64:2 | 66:6 x:2'
cab_f = 'x:2 68:2 71:2 73:2 | 71:3 68 66:2 63:2 | 61:2 64:2 66:2 69:2 | 68:4 x:4'
cab_g = '69:3 68 66 64:3 | 66:2 63:2 59:4 | 64:5 66 68 71 | 64:5 x:3'

harbor_a='80:2 78 76 78 80:2 83 | 81:3 80 78 76:2 73 | 71 76:2 78 80:2 83:2 | 78:3 76 75:2 x 71'
harbor_b='x 68 71 73:2 76 73 71 | 73:3 68 64:2 68:2 | x 71 68:2 64 66 68 71 | 66:3 63 59:2 x:2'
harbor_c='61 64 68:2 71:2 73 76 | 75:2 73 71 68:3 66 | 64:2 66:2 69 68 66 64 | 63:3 60 63 68:2 x'
harbor_d='69:3 71 73:2 76:2 | 78:3 75 71:2 75:2 | 80:2 78:2 75:2 71:2 | 73:4 71:2 68:2'
harbor_e='69:2 73 78 81:2 80:2 | 78:2 76 73 71:3 69 | 71 73 76 78 81:2 80:2 | 78:2 75:2 x 71 75 78'
harbor_f='81:3 80 76:2 73:2 | 78:2 76 75 71:2 75 78 | 80:3 78 75 71:2 68 | 73:4 76 78 80:2'
harbor_g='81 80:2 78 76:2 73 76 | 78:3 80 83:2 81:2 | 80:2 76 71 73:2 76:2 | 75:3 73 71:2 68:2'
harbor_h='73:3 76 80 78 76 73 | 71:3 68 66 64 66 68 | 69:2 73 76 78:3 76 | 75:2 71:2 x:2 71 75'
harbor_i='76:3 78 80:2 83:2 | 85:3 83 80:2 76:2 | 78:2 76 75 71:2 75:2 | 80:4 x 68 71 73'
harbor_j='x:2 61 64 68:2 71:2 | 73 71:2 68 66:2 64:2 | x:2 64 68 71:3 76 | 75:2 71:2 66:2 x:2'
harbor_k='69:2 68 66 64 66 69:2 | 71:2 75:2 78:2 76:2 | 73:2 71 68 64:2 61:2 | 63:3 68 72:2 x:2'

sky_a='x 76 80 83:2 85 83 80 | 78:3 75 76 78:2 75 | 71:2 75 78 80:2 83:2 | 85:3 83 80:3 78'
sky_b='81:2 80 78:2 76 73:2 | 71 76:2 80 83:2 80:2 | 78 81:2 80 78:2 73:2 | 75:3 71 75 78:2 x'
sky_c='68 71:2 73 76:3 71 | 66:2 71:2 75 76 78:2 | 76 73:2 71 68 71 73 76 | 78:2 76:2 73:3 x'
sky_d='69 73:2 76 81:2 80:2 | 78:3 75 71 68:2 66 | 64:3 66 69:2 73:2 | 71:3 75 78:2 x:2'
sky_e='73:2 76:2 80:2 83:2 | 81:3 80 78:2 76:2 | 75:2 71 68 71:2 75:2 | 73:6 71:2'
sky_f='69:3 71 73 76 78:2 | 80:2 83 81 80 76:3 | 73:2 76 81 85:2 81:2 | 83:4 x:2 78 80'
sky_g='81:2 80 76 73 76 80:2 | 78:2 75 71 75:2 78 81 | 80:3 83 87:2 83:2 | 85:4 83:2 80:2'
sky_h='81:3 80 78 76:2 73 | 76:2 80:2 83:3 80 | 81 80 78:2 73:2 76:2 | 78:5 x 71 75'
sky_i='76:3 78 80 83:2 80 | 78:3 76 75:2 71:2 | 73:2 76 80 85:2 83:2 | 81:3 80 76:2 x:2'
sky_j='x:2 73 76 78:2 81:2 | 80:2 76 73 71 73:3 | 66:2 69 73 76:3 73 | 71:4 x:4'
sky_k='64 68:2 71 73 76:2 80 | 78:2 75:2 71:2 68:2 | 73:3 71 68 64:3 | 66:2 71 75 78:2 x:2'


sun_a='73:2 x 73 80:2 78 76 | 74:2 73 69 66:3 x | 73:2 76 73 80 78 76 73 | 75:3 71 68:2 71:2'
sun_b='76:2 73:2 69 73:2 76 | 78 76 74:2 69 74 78:2 | 76:2 73 71 68:2 73:2 | 72:3 68 63:2 x:2'
sun_c='61:2 68 61 71:2 68:2 | 64:2 61 64 69:2 68 64 | 61:2 68 73 71 68:2 61 | 62:3 66 69:3 x'
sun_d='73:3 71 68:2 64:2 | 63 66 71:2 75:3 71 | 73:2 69 66 64 69:3 | 68:2 63:2 60:2 x 68'
sun_e='69:2 73:2 76:2 80:2 | 78:3 76 75:2 71:2 | 68:2 71 75 78:2 80:2 | 76:4 73:2 71:2'
sun_f='69:3 71 74 78 81:2 | 80 78:2 76 71 76 80:2 | 81:2 78:2 76 73 69:2 | 72:2 75:2 80:2 x:2'
sun_g='80:3 76 73 76 80:2 | 81:3 80 76:2 73:2 | 83:2 80 78 76 78:2 80 | 78:4 75:2 71:2'
sun_h='76:2 80:2 83:2 85:2 | 86:3 85 81:2 78:2 | 80:2 76:2 73 71:2 68 | 72:5 x:2 68'
sun_i='69:2 73 76 80 81:2 80 | 78:3 75 71 75 78:2 | 80:2 83 80 76:2 71:2 | 73:6 x:2'
sun_j='61 68:2 73 71:2 68:2 | 62 69:2 74 73:2 69:2 | 64 68:2 71 73:2 76:2 | 75:3 71 68:3 x'
sun_k='73:2 76 73 69 73 76:2 | 74:3 69 66:2 62:2 | 61:2 64 68 71 73:2 68 | 72:3 68 x:4'

boss_a='61:2 61 68 61:2 x 61 | 62:2 69:2 66:2 62:2 | 61:2 68 71 73:2 68:2 | 60:3 63 68:3 x'
boss_b='73:2 73 80 73:2 x 73 | 74:2 81:2 78:2 74:2 | 76 75 73:2 71:2 68:2 | 72:4 x 63 68 72'
boss_c='73:2 80 76 73 71 68:2 | 69:2 76 73 69 68 64:2 | 61 64 68 71 73 76 80:2 | 78:3 75 71:2 x 75'
boss_d='76 73 69:2 66 69 73:2 | 74:2 78 81 78 74 69:2 | 68:2 71 73 76 73:2 71 | 72:2 75:2 80:3 x'
boss_e='69:3 73 76:4 | 75:3 71 66:2 71:2 | 68:2 71 75 78:2 75:2 | 73:5 x 68 71'
boss_f='74:3 78 81:2 78:2 | 80:2 76:2 73:3 71 | 69:3 73 78:2 81:2 | 80:2 75:2 72:2 x:2'
boss_g='85:3 83 80:2 76:2 | 81:2 80 76 73:2 69:2 | 71 76:2 78 80 83:2 80 | 78:4 75:2 71:2'
boss_h='73:2 78 81 85:2 81:2 | 86:2 85 81 78:2 74:2 | 73 76:2 80 83:2 80:2 | 84:3 80 75:2 72:2'
boss_i='85:2 80 76 73 76 80:2 | 83:2 78 75 71 75 78:2 | 81:3 80 76:2 73:2 | 78:4 x 71 75 78'
boss_j='61 x 61 68 71 x 73:2 | 62 x 62 69 74:2 69:2 | 61:2 68 73 80:2 76:2 | 72:4 x 68 72 75'
boss_k='81:2 81 80 76 73:2 76 | 78:3 75 71 75 78:2 | 80:2 83 87 83:2 80:2 | 85:3 83 80:2 76:2'
boss_l='81:2 78:2 76 73:2 69 | 74:2 78:2 81 78:2 74 | 73:2 76 80 85:3 83 | 84:4 x:2 80 84'
boss_m='85:2 83 80 76:2 73:2 | 74 78 81 86 85 81 78:2 | 80:2 76:2 73 76 80:2 | 75:3 78 83:2 78:2'
boss_n='76:2 73:2 69 73:2 76 | 78:2 74:2 69:2 66:2 | 68 71 73 76 80:2 76:2 | 72:2 68:2 x:4'

rise_a='71:2 76:3 78 80:2 | 78:3 75 71:4 | 73:3 71 68:2 64:2 | 69:4 x:4'
rise_b='66:2 69:2 73:2 76:2 | 75:3 73 71:2 68:2 | 69:2 73:2 76:3 80 | 78:6 x:2'
rise_c='76:3 78 80:2 83:2 | 85:3 83 80:2 76:2 | 78:2 76 75 71:2 75:2 | 80:6 x:2'
rise_d='81:3 80 78:2 76:2 | 78:3 75 71:2 75:2 | 76:4 80:2 83:2 | 88:6 x:2'
rise_e='80:3 78 76:2 71:2 | 73:4 76:4 | 78:4 75:4 | 76:6 x:2'
rise_f='71:2 76:2 78:4 | 80:4 83:4 | 88:6 x:2 | x:8'

def pair(a,b):return (a+' | '+b).split('|')
# Eight-bar blocks: harmony, top line, instrument, intensity, accompaniment
scores={
'Cab':[
 ('E B C A E B A B',pair(cab_a,cab_b),'Keys',1,'home'),
 ('C A E B F G A B',pair(cab_c,cab_d),'Flute',2,'home'),
 ('C A E B A B C B',pair(call,cab_e),'Keys',2,'home'),
 ('C G F G A B E E',pair(cab_f,cab_g),'Flute',1,'home')],
'NightHarbor':[
 ('C A E B C A E B',pair(call,harbor_a),'Solo',4,'night'),
 ('C A E B C G F G7',pair(harbor_b,harbor_c),'Keys',3,'night'),
 ('A B G C F A Bs B',pair(harbor_d,harbor_e),'Violin',3,'rise'),
 ('A B G C A B E G',pair(harbor_f,harbor_g),'Solo',5,'night'),
 ('C A E B C A B G',pair(harbor_h,harbor_i),'Violin',4,'night'),
 ('C A E B F B C G7',pair(harbor_j,harbor_k),'Keys',3,'pulse')],
'CloudSea':[
 ('A B G C F E F B',pair(sky_a,sky_b),'Flute',4,'sky'),
 ('E B C A A G F B',pair(sky_c,sky_d),'Keys',3,'sky'),
 ('C A G C F E A B',pair(sky_e,sky_f),'Violin',3,'rise'),
 ('A B G C F E F B',pair(sky_g,sky_h),'Solo',5,'sky'),
 ('E B C A C A E B',pair(sky_i,call),'Violin',4,'sky'),
 ('F C F B E B C B',pair(sky_j,sky_k),'Flute',2,'pulse')],
'Corona':[
 ('P D C B A D C G7',pair(sun_a,sun_b),'Horn',4,'fire'),
 ('P A C D C B F G7',pair(sun_c,sun_d),'Solo',3,'fire'),
 ('A B G C D E F G7',pair(sun_e,sun_f),'Violin',4,'rise'),
 ('C A E B C D C G7',pair(sun_g,sun_h),'Solo',5,'fire'),
 ('C A E B A B E C',pair(call,sun_i),'Violin',5,'fire'),
 ('P D E B A D C G7',pair(sun_j,sun_k),'Horn',3,'pulse')],
'Boss':[
 ('P D P G7 C D C G7',pair(boss_a,boss_b),'Horn',4,'boss'),
 ('C A C B F D C G7',pair(boss_c,boss_d),'Solo',5,'boss'),
 ('A B G C D C F G7',pair(boss_e,boss_f),'Violin',3,'rise'),
 ('C A E B F D C G7',pair(boss_g,boss_h),'Solo',5,'boss'),
 ('C B A B P D P G7',pair(boss_i,boss_j),'Keys',3,'pulse'),
 ('A B G C F D C G7',pair(boss_k,boss_l),'Violin',5,'boss'),
 ('C A E B C D C B',pair(call,boss_m),'Solo',5,'boss'),
 ('C D C G7 A D C G7',pair(boss_b,boss_n),'Horn',4,'boss')],
'Sunrise':[
 ('E B C A F G A B',pair(rise_a,rise_b),'Keys',1,'sun'),
 ('E A B G F B E E',pair(rise_c,rise_d),'Violin',2,'sun'),
 ('E A B E A E E E',pair(rise_e,rise_f),'Keys',1,'sun')]
}
def pitches(data):
    offset=0
    for token in data.split():
        dur=float(token.split(':')[1])/2 if ':' in token else .5
        if not token.startswith('x'): yield offset,int(token.split(':')[0]),dur
        offset+=dur
    assert offset==4, data


def rhythm(s,bar,style,power):
    n=s.note
    x=4*bar
    b=bar%8
    r=s.sequencer
    if s.title=='Sunrise' and bar>=20:return
    # Bogie pairs. A softer opposite axle answers slightly off-grid.
    gain=[0,.139,.183,.243,.272,.283][power]
    if style=='sun':gain*=.75
    for t in [0,2]:
        for a,g,pan,m in [(0,1,-.31,75),(.309,.59,.43,76),(1,.75,.28,75),(1.318,.49,-.47,76)]:
            n('Kit',x+t+a,m,.25,gain*g,pan)
    if power<2 or style=='sun':return
    def kit(p,m,v,pan=0):n('Kit',x+p,m,.25,v,pan)
    if power==2:
        kit(.004,36,.51)
        kit(2,38,.139)
        if b%2:kit(3.5,36,.32)
        for t in (.5,1.5,2.5,3.5):kit(t,42,.056,.41)
        return
    fill=(b==7 or (b==3 and power==5))
    intro=b==0 or (b==4 and power>=4)
    if intro:kit(0,49,.222,-.46 if b==0 else .46)
    kk={
    'sky':([0,1,2,3],[0,1,2,2.75,3.5]),
    'night':([0,.75,2,2.5],[0,1.5,1.75,2.5,3.5]),
    'fire':([0,.5,1.5,2,2.75],[0,.5,.75,1.5,2,2.5,3.5]),
    'boss':([0,.25,.75,1.5,2,2.25,2.75,3.5],[0,.5,1.25,1.5,2,2.75,3.5,3.75]),
    'rise':([0,1.5,2.5],[0,.75,1.5,2.5,3.5]),
    'pulse':([0,.75,1.5,2.75],[0,.75,2.5,3.5])}[style][bar%2]
    if style=='rise' and b>=4:kk=[0,1,2,3]
    for p in kk:
        if fill and p>2.5:continue
        v=1.28 if p%1==0 else (1.02 if p%1==.5 else .836)
        kit(p,36,v)
    half=style=='pulse' or style=='rise' and b<4 or style=='boss' and power<5
    for p in ([2] if half else [1,3]):
        if fill and p>=3:continue
        kit(p+.008,38,.91 if half else .814,-.047)
    if b%2==1 and not fill:kit(2.749,38,.122,.07)
    if style=='rise' and b>=6:
        for p in [0,.5,1.5,2,2.5,3.5]:
            kit(p,38,.182+.086*p)
    for j in range(8):
        p=.5*j
        if fill and p>=2.5: break
        shift=.009 if j%2 else 0
        offhat=j%2 and style=='sky'
        bell=power==5 and style!='sky'
        m=51 if bell else 46 if (offhat or j==7 and b%2==0) else 42
        volume={51:.103,46:.124,42:.096}[m]
        kit(p+shift,m,volume*r.uniform(.9,1.11)*(.72 if j%2 and not offhat else 1),.389 if bell else -.34)
        if j in (3,6) and b%2 and not half:kit(p+.248,42,.045,-.325)
    if fill:
        fills=[[(2.5,38,.39),(2.75,38,.31),(3,48,.62),(3.25,45,.55),(3.5,41,.82)],
               [(2.5,48,.64),(2.75,45,.45),(3,38,.86),(3.5,38,.48),(3.75,38,.63)],
               [(2.25,38,.34),(2.5,38,.59),(2.75,48,.46),(3,45,.6),(3.5,41,.74)]]
        for p,m,v in fills[(bar//4)%3]:kit(p,m,v,{48:-.32,45:.16,41:.41}.get(m,0))
    if b==7 and (power>3 or style=='rise'):kit(0,55,.144,.01)
def arrange(s,bar,chord,melody,voice,power,style):
    n=s.note
    b=bar%8
    x=bar*4
    root,notes=H[chord]
    dark=style in ('boss','fire')
    dest=s.title=='Sunrise'
    quiet=style in ('home','sun')
    last=dest and bar>=22
    if dest and bar==23:return
    rhythm(s,bar,style,power)
    # Keep the three-note platform chime legible as a recurring call.
    if b==0 or b==4 and not quiet:
        for at,m,g in [(0,71,.67),(.75,76,.64),(1.25,78,.56)]:
            n('Bell',x+at,m,1.69,g*(.89 if quiet else 1.07 if b==0 else .66),-.263)
            if not quiet:
                n('Bell',x+at+.018,m+12,1.23,g*(.54 if b==0 else .36),.29)
    elif b==7 and not dest:
        n('Bell',x+2,71,1.6,.49,.34)
        n('Bell',x+2.75,78,1.2,.46,.15)
    if dest and bar==20:
        for j,m in enumerate([71,76,78,80,83,88]):
            n('Bell',x+j*1.5,m,2.21,.376,-.45+.18*j)
    # Topline and selected instrumental doublings.
    for t,m,d in pitches(melody):
        gain={'Solo':1,'Horn':1.54,'Violin':1.19,'Keys':1.08 if quiet else 1.55,'Flute':.93 if quiet else 1.21}[voice]
        amp=gain*(.83 if d<=.5 else 1)*s.sequencer.uniform(.939,1.035)
        n(voice,x+t,m,d*.922 if not last else 3.81,amp,.012)
        if power>=4 and (d>=.92 or power==5):
            n('Violin' if voice in ('Solo','Horn') else 'Horn',x+t+.016,m-12,d*.86,.527,-.19)
        if power==5 and t%1==0:
            n('Keys',x+t+.012,m,d*.97,.41,.28)
        if dest and 8<=bar<16 and d>=1:n('Keys',x+t+.016,m-12,d*.96,.57,.34)
    # Sustains are split across the stage; lower voices lead independently.
    chordlen=6.35 if last else 3.83
    for i,m in enumerate(notes[:4]):
        padvoice='Glass' if power<=2 else 'Strings'
        n(padvoice,x+.016*i,m,chordlen,.66 if power<=2 else .51,(-.82,.74,-.41,.39)[i])
        if dest and bar>=7 and bar<21:
            n('Strings',x+.021*i,m-12,3.71,.516,(-.42,.37,-.66,.74)[i])
    if quiet:
        n('Keys',x,root,4.4 if last else 2.64,.76,-.137)
        n('Keys',x+.035,root+12,3.92 if last else 2.81,.47,.18)
        for k in range(1,4):n('Keys',x+.073*k,notes[k],4.78 if last else 2,.35,.31)
        if last:return
        if b%2==1:n('Keys',x+2.506,notes[1],1,.27,-.46)
        if dest and bar>=20:return
        if power==2:
            n('Bass',x,root,1.68,.52)
            n('Bass',x+2.5,root+12,1,.27)
    else:
        # Bass gets an independent syncopated line and a pickup into each second bar.
        pattern={
          'night':[0,.5,.75,1.5,2,2.5,3,3.5],'pulse':[0,.75,1.5,2.5,3.5],
          'sky':[0,.5,1,1.5,2,2.5,3,3.5], 'rise':[0,1.5,2,2.5,3.5],
          'fire':[0,.5,1,1.5,2,2.75,3,3.5], 'boss':[0,.25,.75,1,1.5,2,2.25,2.75,3,3.5]}[style]
        for j,t in enumerate(pattern):
            length=(pattern+[4])[j+1]-t
            high=(t==1.5 or t==3.5 and b%2==1 or style=='sky' and t%1==.5)
            m=root+12 if high else root
            if t==3.5 and b%4==2 and chord not in ('Es','Cs','As'):m=root+7
            n('Bass',x+t,m,length*.846,.68 if high else .857)
        # Rhythm guitars, independent left/right picking and muting lengths.
        if (power>=4 and style!='rise') or dark:
            hits=([(0,.398),(.75,.44),(1.5,.34),(2,.45),(2.75,.29),(3.5,.39)] if dark and b%2==0
              else [(0,1.33),(1.5,.34),(2,.89),(3,.33),(3.5,.39)] if dark
              else [(0,1.3),(1.5,.27),(2,1.18),(3.5,.31)] if style!='sky' else [(0,1.81),(2.475,1.22)])
            for j,(t,d) in enumerate(hits):
                if b==7 and t>2:continue
                for pan in [-.82,.82]:
                    n('Drive',x+t+(.017 if pan>0 else .004),root+12,d,(.68 if d>.5 else .56)*(.74 if style=='sky' else 1.2 if dark else 1),pan)
        if dark or style=='rise' and b>3:
            for i,t in enumerate([0,.75,1.5,2.5,3.5] if dark else [.5,1.5,2.5,3.5]):
                n('Spicc',x+t,notes[(0,1,2,1,0)[i]]-12,.34,.69,-.61)
                n('Spicc',x+t+.013,notes[(2,3,2,3,3)[i]],.306,.45,.64)
        if power==5 or style=='rise' and b>=4:
            for p,m in enumerate(notes[1:4]):
                n('Horn',x+.043+p*.012,m,1.69 if b%2==0 else 1.1,.468,[-.48,.233,.552][p])
        if voice!='Keys' and (power==3 or style=='sky'):
            for t in [0,1.5,2.5]:
                for k,m in enumerate(notes[1:4]):
                    n('Keys',x+t+.012*k,m,.59,.27 if t else .36,.36)
    # Bright offbeats and harp-like responses, varying by eight-bar block.
    if style=='boss' and b%4 in [0,1,2]:
        for t in (0,.75,1.5,2.5):
            n('Kit',x+t,41 if t in (0,1.5) else 45,.25,.402,-.46 if t<1 else .43)
    if style=='fire' and b%2==1:
        for t in (.5,1.25,1.75,2.5):
            n('Kit',x+t,76,.25,.22,.47)
    if style in ('home','sun','sky','pulse','night','rise') or b%4>=2:
        if style=='sky' and b%2==0: grid=.25
        else:grid=.5
        for j in range(round(4/grid)):
            if (j%2==0 and quiet and b%2==0) or (j%2==1 and style=='sun'):continue
            idx=([0,2,3,2,4,3,2,1],[1,3,0,2,3,4,3,2],[2,1,2,3,1,2,4,3])[(bar//2)%3][j%8]
            note=notes[min(idx,len(notes)-1)]+(12 if style in ('sky','pulse') or b>=4 else 0)
            vol=.293 if quiet else .365
            n('Arp',x+j*grid,note,.343,vol*(.83 if j%2 else 1),.473*sin(j*1.32))
def make(title):
    parts=scores[title]
    s=Session(title,len(parts)*8,loop=title!='Sunrise')
    for i,(changes,phrase,v,p,st) in enumerate(parts):
        s.markers.append((8*i,f'{i+1} {v} / {st}'))
        for b,(chord,melody) in enumerate(zip(changes.split(),phrase,strict=True)):
            arrange(s,8*i+b,chord,melody,v,p,st)
    return s
if __name__=='__main__':
    for title in sys.argv[1:] or scores:
        R.bit_generator.state=np.random.default_rng(956+sum(map(ord,title))).bit_generator.state
        sample.cache_clear()
        make(title).bounce()

