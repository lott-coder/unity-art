"""The sun lies in a boat. New chamber score with five loopable movements.
Numbers are sounding MIDI pitches. Slash separates quarter-note lengths."""
from chapter import *
def gate():
    s=Score('GateBreath',80,4,False,[(0,'The wick catches'),(2,'Breathe')])
    s.line('vc',0,'50/3 45 48 46 45/2 51/1.5 50/2.5',.55)
    s.line('harp',0,'62/2 69 74 72 70 69/2 63 62/3',.46)
    s.note('organ',0,38,7.72,.35);s.note('va',4,53,6.8,.27)
    s.render(-24)
def river():
    s=Score('GraveRiver',72,24,True,[(0,'Oak under water'),(8,'Names on the lids'),(16,'The lock')])
    h=chords(s,'s d b j   o g e o   b m g j   p e i a   d b i j   p g s d',
        ['OZ','LM','AV','LT','OR','A'],[.35,.48,.53,.6,.51,.37])
    # A three-beat figure slides across the bar line like the waterline on the coffin lids
    for i in [0,8,16]:
        for j in range(9):
            beat=4*i+3*j
            b,l,a,k=H[h[beat//4]]
            for d,m,v in [(0,l+12,.42),(.75,a+12,.26),(2,b+12,.31)]:
                s.note('harp',beat+d,m,1.95,v*(1-.024*j))
    sing(s,'vc',0,'0/2 50/3 45 48 46 45/2 39/2 38/3 0',.61)
    sing(s,'oboe',4,'0 69 67 64 62/3 0 63/3 58 57/2 0/2',.49)
    sing(s,'vc',8,'53/2 50/2 52/3 48 46/2 43 46 45/3 0',.70)
    sing(s,'va',12,'55/2 58/2 63/3 62 60/2 55/2 61/3 0',.68)
    sing(s,'vn',16,'74/3 69 72/2 70/2 67/3 63 64/3 0',.49)
    sing(s,'vc',20,'50/2 51/2 46 43/3 48/2 0/2 45/3 0',.47)
    s.render(-24.3)
def ferry():
    s=Score('Ferryman',90,24,True,[(0,'Boat hook'),(8,'Under the arch'),(16,'Dry stone')])
    h=chords(s,'d g e j  d b p a  o i r j  p e b j  d f i g  e p a a',
             ['LZ','MAR','OV','MT','LB','LZV'],[.66,.75,.63,.71,.82,.71])
    for i,ch in enumerate(h):
        b,l,a,k=H[ch];t=i*4
        if 8<=i<=11:continue
        # weight at 1, answer late in 3. No exact ostinato doubling the actual gameplay pulse
        for dt,m,v in [(0,b+12,.83),(.5,l,.51),(1,l,.42),(2.5,a,.68),(3,l,.52)]:
            if i%4==3 and dt>=2:continue
            s.note('vc_sp',t+dt,m,.47,v)
            if i%2==0:s.note('va_sp',t+dt+.25,a if dt<2 else k,.32,v*.59)
        for dt in ([0,2.5] if i%2==0 else [1.5]):
            s.note('cb_sp',t+dt,b,.75,.72)
            s.note('timp',t+dt,b+12,1.28,.60)
        if i%2==0:s.note('drum',t,35,2,.69)
    sing(s,'horn',0,'50/2 45 50 55/2 53/2 51 50 46/2 45/3 0',.85)
    sing(s,'vn',4,'69/3 65 70/3 65 67/2 63/2 64 61/2 0',.66)
    sing(s,'vc',8,'50/3 57 55/2 51/2 53/2 50/2 52/3 0',.76)
    sing(s,'horn',12,'46/2 50 55 51/3 55 58/2 53/2 52/3 0',.78)
    sing(s,'vn',16,'74/1.5 69/.5 72 70 69/3 65 63/2 60 63 62/3 0',.79)
    sing(s,'tbn',20,'39/3 46 43/2 46/2 45/2 52 49 45/3 0',.76)
    arc(s,16,.67);s.render(-22)
def double(sc,h,heavy):
    for i,ch in enumerate(h):
        b,l,a,k=H[ch];t=i*4
        if (heavy and 16<=i<20) or (not heavy and 12<=i<16):continue
        # stage I two short cross accents / stage II long down-stroke, three rapid replies
        if heavy:
            patt=[0,.5,1,1.5,2,2.75,3,3.5] if i%2==0 else [0,.75,1,1.5,2.5,3,3.5]
        else:patt=[0,.75,1,2,2.75,3] if i%2==0 else [.5,1,1.75,2.5,3,3.5]
        for j,dt in enumerate(patt):
            if i%4==3 and dt>=2.5:continue
            accent=dt in [0,1.5,2.5,3]
            vel=(.84 if accent else .51)*(.76 if not heavy else 1)
            pitch=[b+12,l,a,l,a,b+12,l,a][j]
            sc.note('vc_sp',t+dt,pitch,.47 if accent else .3,vel)
            if not heavy or i>=20:sc.note('va_sp',t+dt+(0 if heavy else .12),[k,a,k+7,a][j%4],.31,vel*.75)
            if accent:sc.note('cb_sp',t+dt,b,.58,vel)
        for dt in ([0,1.5,3] if heavy and i%2==0 else [0,2.5] if i%2==0 else [1.5]):
            sc.note('drum',t+dt,36 if dt==0 else 40,1.6,.87 if heavy and dt==0 else .51)
            sc.note('timp',t+dt,b if dt==0 else b+12,1.1,.81 if heavy else .57)
        if i%4==3:
            for j in range(5 if heavy else 3):
                sc.note('timp',t+3+j*.19,46 if j%2==0 else 50,.53,.29+j*.096)
def noon():
    s=Score('Noonday',96,32,True,[(0,'Another bearer'),(8,'Reflected light'),(16,'Two oaths'),(24,'Stolen breath')])
    h=chords(s,'o b e d   g i b j   d u g a   p i b a   d b e d   f m g j   b i p e   d g j a',
             ['LM','LZ','LAT','OV','LA','LHR','LZT','MV'],[.73,.76,.84,.64,.8,.77,.82,.76])
    double(s,h,False)
    # violin sings the line, a bar later the horn answers the contour in contrary motion
    sing(s,'vn',0,M,.82,1)
    s.line('horn',1,'50/2 55 52 53/3 55 49/2 50/3 0/3',.72)
    sing(s,'va',4,'62/2 67 65 63/2 60 55 58 60 62 65 64/3 0',.78)
    sing(s,'vc',8,'50/1.5 57/.5 60 58 57/2 53 50 55/2 53 50 49/3 0',.8)
    sing(s,'horn',12,'50/2 46/2 48/2 51 55 53/2 50/2 49/3 0',.72)
    sing(s,'horn',16,M,.88,-1)
    sing(s,'vn',16,'74/2 79 76 77/3 79 73/2 74/3 0/3',.78)
    sing(s,'vc',20,'53/3 57 55/2 52 48 46/2 50/2 52/3 0',.87)
    sing(s,'vn',24,'77/2 74 70 72/2 75/2 74 70 67 63 67/2 63/2',.81)
    sing(s,'horn',28,'50/2 57/2 55/2 58 62 61/2 57/2 52/3 0',.87)
    arpeggio(s,h,[2,5,9,12,14,18,22,27],.44)
    for i in [0,8,16,24]:arc(s,i,.68)
    s.render(-21.8)
def eclipse():
    s=Score('Eclipse',120,40,True,[(0,'Draw the greatsword'),(8,'Twelve shoulders'),(16,'A single man'),(20,'Take the step'),(32,'The oath reversed')])
    h=chords(s,'d b e p  g i b a  d e d a  g b i a  o b e d  d g b j  e p b a  d e g j  d b e d  g p j a',
             ['LTB','LZV','LAB','MHT','O','LB','LAV','LZH','LVBT','LZT'],[.9,.82,.86,.84,.51,.85,.84,.93,.94,.87])
    double(s,h,True)
    for i in [0,8,20,28,32]:arc(s,i,.83)
    sing(s,'horn',0,'50/3 45 48/2 46/2 45/2 51/2 50/3 0',.96)
    sing(s,'vn',4,'67 70 74/2 75/3 72 70 69 65/2 64/3 0',.89)
    sing(s,'horn',8,'50 57 60 58 57 51 50/2 50 57 60 58 57 52 49/2',.9)
    sing(s,'tbn',12,'43/2 50/2 46/3 41 48/2 51/2 49/3 0',.93)
    sing(s,'vc',16,M,.78);arpeggio(s,h,[16,17,18],.4)
    sing(s,'vn',20,'74/2 69 72 70/2 67 70 74/3 77 76/3 0',.84)
    sing(s,'horn',24,'51/2 55 58 62/3 58 57/2 53 50 52/2 49/2',.91)
    sing(s,'va',28,'62 57 60 58 63 58 55 51 55 58 62 67 64/2 61/2',.91)
    sing(s,'vn',32,M,.98,1);sing(s,'horn',32,M,.98)
    sing(s,'vc',36,'55/2 58 62 63/2 58 55 57 55 52 49 45/3 0',.93)
    s.render(-21.6)
def choice():
    s=Score('LastChoice',60,12,True,[(0,'Choose'),(8,'Wait for an answer')])
    h=chords(s,'o d e s  b g p j  d i b o',['A','O','M'],[.31,.36,.29])
    sing(s,'harp',0,M,.53)
    sing(s,'vc',4,'46/3 50 55/2 53/2 51/3 50 45/2 0/2',.48)
    sing(s,'va',8,'62/2 57 60 58/3 57 0/4 0/4',.41)
    s.render(-26)
def ending(stay):
    name='EndStay' if stay else 'EndSea'
    s=Score(name,75,10,False,[(0,'Bell at the sill'),(4,'Stop' if stay else 'Cast off'),(7,'Listen')])
    if stay:
        for i,c in enumerate('doep'):bed(s,i,c,[.51,.48,.40,.25][i],'OMV' if i<2 else 'OM')
        sing(s,'horn',0,M,.72,-1);s.line('vn',2,'75/2 74/4 0/2',.52)
        s.note('cb',14,38,2.9,.48);s.note('organ',14,45,2.1,.29)
        s.note('harp',27,50,3,.23)
    else:
        for i,c in enumerate('dobgfcmw'):bed(s,i,c,[.51,.48,.5,.55,.58,.41,.31,.18][i],'MV' if i<4 else 'AH')
        sing(s,'vc',0,'50/2 45 48 46/3 45 53/2 58/2 55/3 0',.68)
        sing(s,'oboe',4,'65/2 69 72 67/2 64/2 62/2 64/2 66/2 0/2',.61)
        arpeggio(s,'dobgfcmw',[3,4,5,6],.43)
    s.render(-24)
    dest=ROOT/'结局分轨';dest.mkdir(exist_ok=True)
    (OUT/(name+'.wav')).replace(dest/(name+'Music.wav'))
if __name__=='__main__':
    for f in [gate,river,ferry,noon,eclipse,choice]:
        if len(sys.argv)==1 or '--stems' in sys.argv or f.__name__ in sys.argv:f()
    if len(sys.argv)==1 or '--stems' in sys.argv or 'end' in sys.argv:ending(True);ending(False)
