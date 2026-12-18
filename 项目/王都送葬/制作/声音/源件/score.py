"""The Thirteenth Pallbearer. D, A, C, Bb / A, Eb, D.
One row per harmonic change. All times in quarter notes, 4/4.
"""
from orchestra import *
import sys
# bass, tenor, alto, descant. Cadences keep the second or the fifth exposed.
H={
'd':(38,45,53,62),'o':(38,50,57,64),'s':(38,48,55,63),'f':(41,48,57,65),
'b':(34,41,53,62),'e':(39,46,55,63),'g':(31,43,58,62),'a':(33,45,52,61),
'c':(36,43,52,60),'j':(33,45,55,62),'u':(34,46,57,65),'p':(38,43,58,63),
'r':(31,46,53,62),'m':(33,43,52,60),'w':(38,45,54,62),'i':(36,48,55,63)}
def sing(sc,inst,bar,phrase,v,octave=0):
    bars=sc.line(inst,bar,phrase,v,12*octave)
    assert bars<=4.0001,(phrase,bars)
def bed(sc,i,ch,v,kind):
    b,l,a,h=H[ch];t=i*4
    def add(g,m,mul,d=3.98,dt=0):sc.note(g,t+dt,m,d,v*mul)
    if 'L' in kind:add('cb',b,.85)
    if 'M' in kind:add('vc',l,.78)
    if 'A' in kind:add('va',a,.68)
    if 'H' in kind:add('vn',h+12,.51,3.76,.17)
    if 'T' in kind:add('vn_tr',h+12,.73)
    if 'Z' in kind:add('vc_tr',l,.76)
    if 'O' in kind:add('organ',b,.65);add('organ',l,.43)
    if 'V' in kind:add('vox',a,.83,3.75,.09);add('vox',h,.58,3.68,.17)
    if 'B' in kind:add('tbn',l,.72,3.1);add('tuba',b,.79,3.42)
    if 'R' in kind:add('horn',a,.69,2.59,.43)
def chords(sc,changes,parts,levels):
    names=''.join(changes.split())
    assert len(names)==sc.bars==len(parts)*4==len(levels)*4
    for i,ch in enumerate(names):
        bed(sc,i,ch,levels[i//4]*[1,.91,1.05,.84][i%4],parts[i//4])
    return names
def arpeggio(sc,names,bars,strength):
    for i in bars:
        b,l,a,h=H[names[i]]
        for k,(dt,m) in enumerate([(0,b+12),(.52,l+12),(.99,a+12),(2.53,h+12),(3.03,a+12)]):
            if k==4 and i%2==0:continue
            sc.note('harp',i*4+dt,m,2.58,strength*[1,.68,.74,.59,.42][k])
def march(sc,names,idx,v,fast=False):
    b,l,a,h=H[names[idx]]; t=idx*4
    short=sc.note
    if idx%4==3:
        beats=[0,1,2.5,3,3.5] if fast else [0,1.5,3]
    elif fast:beats=[0,.5,1,1.5,2,2.5,3,3.5] if idx%2==0 else [0,.5,1.5,2,2.5,3.5]
    else:beats=[0,.75,1.5,2.5,3] if idx%2==0 else [0,1.5,2.25,3]
    for dt in beats:
        accent=dt in (0,1.5,3)
        note=[b+12,l,b+12,a,l,b+12,l,a][int(dt*2)]
        short('vc_sp',t+dt,note,.45 if accent else .35,v*(1 if accent else .61))
        if accent:short('cb_sp',t+dt,b,.58,v*(1 if dt==0 else .72))
        if fast:short('va_sp',t+dt,[a,h,a+12,h,a,h+12,h,a][int(dt*2)],.36,v*(.56 if accent else .7))
    for dt in ([0,1.5,3] if fast else [0,2.5] if idx%2==0 else [1.5]):
        if idx%4==3 and dt>1.5:continue
        short('drum',t+dt,36 if dt==0 else 39,1.6,v*(1.1 if dt==0 else .7))
        if dt==0 or fast:short('timp',t+dt,b+12 if dt else b,1,v*.91)
    if idx%4==3:
        for j in range(3 if not fast else 5):
            short('timp',t+3+j*.18,45 if j%2==0 else 50,.49,v*(.34+.10*j))
def arc(sc,i,v):
    sc.note('cymbal',i*4,49,4,v)
    sc.note('drum',i*4,36,3,v)
# Opening half-step sigh never lands on the identical orchestration twice.
M='62/2 57 60 58/3 57 63/2 62/3 0/3'
R='62/1.5 64/.5 65 69 67/2 65 64 62/3 61 62/3 0'
K='69/2 72 70 69/2 67 65 63/1.5 65/.5 63 60 62/3 0'
def Vigil():
    s=Score('Vigil',80,16,True,[(0,'The black sun'),(8,'Burial procession')])
    ch=chords(s,'o b e d  g i b j  d u e p  g e j o',['OZ','MLV','LOAHV','OMV'],[.55,.63,.74,.49])
    sing(s,'vc',0,M,.79,-1);sing(s,'horn',4,'55/3 58 60/3 58 57/2 53 55 57/3 0',.57)
    sing(s,'vn',8,M,.74,1);sing(s,'vc',12,'55/2 53 50 51/3 55 52/3 49 50/3 0',.6)
    arpeggio(s,ch,[1,3,5,6,9,12,14],.37);arc(s,8,.52);s.render(-23)
def Procession():
    s=Score('Procession',72,32,True,[(0,'Cold ash'),(8,'Climb'),(16,'Processional'),(24,'Overlook')])
    ch=chords(s,'o o s d  b g e j  d b i j  g e b a  d b e d  f i g j  p e d c  b g j o',
                 ['O','LA','MZ','LAV','LMH','LAV','OM','A'],[.4,.49,.48,.57,.68,.55,.36,.28])
    sing(s,'vc',1,'50/3 0 45/2 48 46 45/3 0 0/4',.52)
    sing(s,'oboe',4,'65/3 0 62/2 58/2 63/3 62 0/4',.63)
    sing(s,'va',8,'62/3 60 58 57 53/2 55/2 51/2 52/3 0',.68)
    sing(s,'horn',12,'43/2 46 50 51/2 50/2 53/2 50 46 45/3 0',.51)
    sing(s,'vc',16,M,.81);sing(s,'oboe',20,'69/3 65 67/2 63 60 58/2 62/2 61/2 0/2',.58)
    sing(s,'vn',24,'70/3 67 63/3 0 65/2 64 62 60/3 0',.41)
    sing(s,'vc',28,'46/2 0/2 43/3 0 45/3 0 0/4',.45)
    arpeggio(s,ch,[0,3,6,9,11,15,17,19,20,22,26,30],.36)
    for i in (8,16,21):s.note('drum',4*i,34,3,.29)
    s.render(-24)
def Warden():
    s=Score('Warden',96,32,True,[(0,'The rope keeper'),(8,'Backswing'),(16,'Oath'),(24,'To heel')])
    ch=chords(s,'d b e d  g e b a  o s g j  b i p a  d u e p  g b i j  d b e d  g p j a',
                 ['LT','LAZ','MV','LT','LOAV','LMH','LTB','LZV'],[.76,.79,.7,.79,.86,.8,.95,.79])
    for i in range(32):
        if i not in (10,11,16,17,18,19,31):march(s,ch,i,.79 if i<24 else .9)
    for i in (0,12,16,24):arc(s,i,.78)
    sing(s,'horn',0,M,.96,-1);sing(s,'tbn',0,'38/1.5 0/2.5 41/1.5 0/2.5 39/2 43 46 45/2 0/2',.82)
    sing(s,'vn',4,'67/3 70 75/2 74/2 72/2 70 69 73/3 0',.83)
    sing(s,'vc',8,'50 57 62/2 60/2 55/2 58/3 55 57/3 0',.81)
    sing(s,'horn',12,'53/2 50 46 48/2 51 55 58/2 55 51 49/3 0',.88)
    sing(s,'vn',16,M,.82,1);sing(s,'tbn',16,M,.71,-1)
    sing(s,'va',20,'58/1.5 62/.5 67/2 65/2 62/2 63/3 60 61/2 0/2',.86)
    sing(s,'horn',24,M,.97);sing(s,'vn',24,K,.81)
    sing(s,'vc',28,'55/2 53 50 51/2 46 43 45 52 55 57 61/2 0/2',.92)
    s.render(-21)
def Unbound():
    s=Score('Unbound',120,40,True,[(0,'Braced'),(8,'Gallows'),(16,'Mercy'),(24,'Pursuit'),(32,'Still standing')])
    ch=chords(s,'d e p a  d b e d  g b i j  d s p a  b u f c  g e j a  d g b j  e p j a  d b e d  g e j a',
                 ['LTB','LAV','LMH','BZT','OAV','LMV','LT','LZAB','LHVB','LZT'],[.88,.78,.82,.88,.69,.72,.85,.9,.93,.81])
    for i in range(40):
        if 16<=i<=19:continue
        march(s,ch,i,.87 if i<16 or i>=24 else .68,not 20<=i<24)
    for i in (0,8,16,24,32):arc(s,i,.91 if i!=16 else .62)
    sing(s,'horn',0,'50/2 57 58 55 51 46/2 50 55 58/2 57/2 52 49',.98)
    sing(s,'vn',4,K,.93);sing(s,'horn',4,M,.84,-1)
    sing(s,'tbn',8,'43/2 46 50 53/2 50/2 48/2 51 55 52/3 0',.89)
    sing(s,'vn',12,'74 69 72 70 69 67 63/2 70/2 67 63 64 61 57/2',.84)
    sing(s,'vc',16,'50/2 53 58 57/2 53 50 53/3 57 55/3 0',.89)
    sing(s,'vn',16,'74/3 77 81/3 77 72/2 69/2 67/3 0',.82)
    sing(s,'horn',20,'55/3 58 63/2 62/2 57/2 55 52 49/2 0/2',.88)
    sing(s,'vn',24,R,.90,1);sing(s,'tbn',24,'38 0 45/2 43/2 46 50 53/2 46/2 45/3 0',.86)
    sing(s,'horn',28,'51/1.5 55/.5 58 63 62/2 58/2 57 52 55 57 61/3 0',.91)
    sing(s,'vn',32,M,.99,1);sing(s,'horn',32,M,.99)
    sing(s,'vc',36,'55 58 62/2 63 62 58 55 57/2 52 49 45/2 0/2',.98)
    for i in (7,15,23,31,39):s.note('cymbal',i*4+1,49,2.58,.41)
    s.render(-21)
def Crossing():
    s=Score('Crossing',80,24,True,[(0,'A bell lying on its side'),(8,'Walk the tower'),(16,'Other shore')])
    ch=chords(s,'o o e d  b g i j  d b e d  f c g j  b e p d  g e j o',['A','OM','LOV','LMH','AV','O'],[.28,.51,.64,.67,.48,.32])
    sing(s,'harp',0,M,.62);sing(s,'vc',4,'46/3 50 55/2 53/2 51/3 48 45/3 0',.73)
    sing(s,'oboe',8,M,.89);sing(s,'vn',12,'69/2 72/2 76/3 72 70/2 67/2 69/3 0',.69)
    sing(s,'vc',16,'58/2 53 50 51/3 55 50/2 46/2 45/3 0',.69)
    sing(s,'va',20,'58/3 55 63/3 62 57/3 0 0/4',.51)
    arpeggio(s,ch,[4,6,8,11,13,16,19,22],.36)
    s.render(-24)
def Gate():
    s=Score('Gate',72,14,False,[(0,'Last candle'),(4,'Who carries the city'),(8,'An open door')])
    ch='dbedgibajdww'
    for i,c in enumerate(ch):bed(s,i,c,[.51,.52,.55,.57,.68,.71,.79,.78,.88,.76,.55,.33][i],['LO','LAV','LMHOV'][i//4])
    sing(s,'horn',0,M,.8,-1);sing(s,'vc',0,M,.51)
    sing(s,'vn',4,'67/3 70 72/2 75 72 70/2 69 65 64 67 69/2',.79)
    sing(s,'horn',8,'57/3 55 53/3 52 54/4 50/3 0',.8)
    sing(s,'vn',8,'73/2 76/2 74/3 69 66/4 62/3 0',.73)
    arpeggio(s,ch,[0,3,4,6,7,9,10,11],.42)
    arc(s,9,.72);s.note('organ',44,38,5,.40)
    s.render(-21.5)
if __name__=='__main__':
    for fun in (Vigil,Procession,Warden,Unbound,Crossing,Gate):
        if not [p for p in sys.argv[1:] if p[0]!='-'] or fun.__name__ in sys.argv:fun()
