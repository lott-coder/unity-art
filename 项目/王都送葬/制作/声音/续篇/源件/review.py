"""Reproducible previews. All played events stay outside the Unity build."""
from chapter import *
import json
PRE=ROOT/'试听';PRE.mkdir(exist_ok=True)
def flat(n):return np.zeros((sec(n),2))
def overlay(y,rows):
    for t,k,g,*p in rows:place(y,t,sample(k),g,p[0] if p else 0)
def cut(y,t,k,g,at,d,a=.33,b=.47):
    place(y,t,taper(sample(k)[sec(at):sec(at+d)],a,b),g)
def save(k,y,g=-2):
    y=taper(y,.014,.135)*db(g)
    q=round(float(dB(peak(sg.resample_poly(y,4,1,axis=0)))),2)
    print(k,len(y)/S,q,flush=True)
    assert q<-.92
    sf.write(PRE/(k+'.wav'),y,S,subtype='PCM_16')
def relative(x,bg,at,d):
    s=slice(sec(at),sec(at+d));a=x[s].mean(1);b=bg[s].mean(1)
    return [round(float(dB(rms(c)/rms(d))),2) for c,d in [(a,b),(lp(hp(a,1400),4500),lp(hp(b,1400),4500))]]
def water(after=True,high=False):
    y=flat(5.4)
    cut(y,0,'Ferryman',.49,43.91,5.4,.041,.68)
    y*=env(T(5.4),0,1,.48,1,.56,.43,3.026,.43,3.4,1)[:,None]
    cut(y,0,'Underflow',.59,2.17,5.4,.07,.7)
    overlay(y,[(.56,'RiverOmen',.88),(.68,'SwordDraw',.26),(.83,'SwordAir',.29),(.97,'Glance1',.39),
               (1.096,'OarLift',.68,.14),(1.837,'Block',.62),(2.178,'Wade1' if not high else 'Walk1',.39),
               (2.54,'Guard',.33),(3.18,'EnemyAir',.51,.14),(3.34,'Block',.64),(3.824,'KnifeAir',.45),(3.904,'Break',.74)])
    if not high:overlay(y,[(2.76,'BorrowShort',.83)])
    surge=sample('HighWater') if high else sample('Surge') if after else sf.read(ROOT/'对照/未让位.wav')[0]
    place(y,2.76,surge,.67 if high else .65)
    threat=flat(5.4);overlay(threat,[(2.87,'OarChase',.79,.14)])
    return taper(y+threat,.022,.27),relative(threat,y,2.87,.234)
def duel(who):
    y=flat(6.15)
    cut(y,0,'Eclipse',.48,56.096,6.15,.05,.66)
    y*=env(T(6.15),0,1,.39,1,.49,.47,3.012,.47,3.49,1)[:,None]
    cut(y,0,'SunChamber',.58,8.83,6.15)
    overlay(y,[(.49,'Omen',.85),(1.188,'Boot2',.43,.18),(2.006,'OathBrace',.57,.21),
               (2.69,'Quake',.48),(2.426,'Guard',.38)])
    player=flat(6.15);enemy=flat(6.15)
    if who in ('both','player'):overlay(player,[(2.69,'BorrowShort' if who=='both' else 'Borrow',.87)])
    if who in ('both','enemy'):
        overlay(enemy,[(2.69,'OathBorrow',.85,.17),(3.754,'OathThreat',.73,.17),
                       (4.444,'OathCrash',.61,.12)])
        overlay(y,[(4.161,'Evade2',.52,-.19)])
    else:overlay(y,[(2.79,'OathLose',.38,.13),(3.78,'Press',.57),(4.57,'Slam',.65),(4.57,'Spend',.53)])
    data={}
    if who=='both':
        data={'player':relative(player,y+enemy,2.69,.11),'enemy':relative(enemy,y+player,2.801,.28),
              'heavy':relative(enemy,y+player,3.754,.32)}
    return taper(y+player+enemy,.012,.27),data
def compare():
    wet,a=water(False);low,b=water();high,_=water(True,True)
    save('浪中追击',np.vstack([wet,flat(.6),low,flat(.6),high]),-3)
    me,_=duel('player');you,_=duel('enemy');both,d=duel('both')
    save('谁借了这一步',np.vstack([me,flat(.35),you,flat(.35),both]),-3)
    peaks={}
    for k in ['EndStay','EndSea']:
        x=sample(k)
        peaks[k]=[round(float(dB(rms(x[sec(t):sec(t+1)]))),2) for t in [12.65,14.12,19.35,27]]
    data={'wave':{'before':a,'after':b},'duel':d,'endings':peaks}
    print(data,flush=True)
    (ROOT/'对照/测量.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    save('两种归处',np.vstack([sample('EndStay'),flat(.8),sample('EndSea')]),0)
    save('十处回环',np.vstack([taper(np.vstack([sample(k)[-sec(2):],sample(k)[:sec(2)]]),.22,.28) for k in SONGS[1:6]+BEDS2]),1)
    return low,both
def passage(low,both):
    y=flat(92)
    cut(y,0,'GateBreath',.76,0,11.9,.06,1.31)
    cut(y,7,'GraveRiver',.71,24.31,14.54,1.67,.84)
    cut(y,4.65,'Underflow',.67,0,17.03,2,.74)
    overlay(y,[(.186,'Light',.61),(6.22,'Walk1',.47),(6.94,'Walk2',.47),(7.48,'Wade1',.46),
        (8.13,'Wade2',.47),(8.78,'Wade3',.48),(9.44,'Coffins',.61,-.36),(11.78,'RiverOmen',.85),
        (13.41,'Walk3',.37),(13.98,'HighWater',.64),(16.05,'Wade4',.49),(16.46,'FordRoll',.59),
        (18.584,'OarLift',.61,.23),(19.35,'OarHit',.58,.2),(20.25,'KnifeAir',.42),(20.33,'Glance2',.61)])
    place(y,21.11,low)
    overlay(y,[(26.19,'FerrymanDown',.71),(29.16,'Sluice',.72),(30.28,'Ebb',.74),(34.88,'ChannelOpen',.65),
               (36.71,'Walk1',.46),(37.31,'Walk4',.49),(37.98,'Walk3',.48)])
    cut(y,26.19,'Underflow',.52,9,6,.19,1.8)
    cut(y,34.21,'DryChannel',.65,1,6,1.24,.7)
    cut(y,39.26,'SunChamber',.6,1,19.09)
    cut(y,40.67,'Noonday',.53,0,11.31,.086,.77)
    overlay(y,[(39.21,'OathMeet',.58),(41.58,'OathStar',.7,.33),(42.62,'OathPass',.71,.14),(42.94,'OathKnife',.61,-.13),
               (43.06,'Parry',.76),(44.19,'StarSnap',.68,.4),(44.46,'OathBurst',.63,.38),(45.18,'OathPass',.71,-.21),
               (45.55,'OathKnife',.62),(45.69,'Block',.63),(46.61,'SwordAir',.53),(46.75,'SwordHit',.64),
               (48.43,'Star',.63),(49.67,'Burst',.71),(50.44,'OathDraw',.69,.24)])
    cut(y,51.49,'Eclipse',.51,0,5.89,.089,.327)
    overlay(y,[(53.721,'EnemyAir',.59),(53.894,'Block',.73),(54.82,'Evade2',.56),(55.763,'Heave',.54)])
    place(y,57,both)
    overlay(y,[(63.13,'OathFall',.76)])
    cut(y,66.72,'LastChoice',.79,0,7.69,1.15,1.06)
    cut(y,74,'EndStay',.84,12.23,7.9,.08,.62)
    cut(y,82,'EndSea',.87,15.31,10,.23,.81)
    save('从墓河到日棺',y,-2.45)
if __name__=='__main__':passage(*compare())
