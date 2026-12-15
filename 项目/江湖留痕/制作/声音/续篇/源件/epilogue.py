"""One light, two replies. Equal duration. The last lamp is written at 17.6s."""
from routes import *
from ferry import phrase

def end_music(lanterns):
    key='EndLanterns' if lanterns else 'EndLetters'
    b=Band(key,75,28)
    x=b.buf
    lamp=base('Lamp')
    add(x,0,lamp,.296/rms(lamp))
    b.note('cloud',.37,50,3.62,.115,-.08)
    b.note('cloud',.68,57,3.55,.077,.379)
    if lanterns:
        # Call across the water, deck answers in a slightly wider register.
        add(x,2.746,paddle(.798,1),.137,-.51)
        line(b,'xiao',4,ask,.411,-.287)
        line(b,'qin',4,[(0,50,1.9),(.84,57,1.17),(1.49,62,1.68),(2.344,69,1.56),(3.5,65,1.97),(5.06,62,1.75)],.293,.359)
        for at,r in [(4,38),(8,43),(12,41),(16,38)]:chord(b,at,r,.425)
        for at in (4,7,8,9.5,12,13.5,16):
            b.note('drum',at,36 if at%4==0 else 41,1.324,.305 if at%4==0 else .168)
        line(b,'hu',8,[(.03,57,1.38,-.673),(1.5,60,.78),(2.43,62,1.39),(4,65,1.078,-1.12),(5.5,67,.438),(6,69,1.48,-.87)],.223,.185)
        brushes(b,9.312,[53,55,57,60,62,65],.174)
        add(x,8.029,phrase(False),.322,.258)
        add(x,8.078,phrase(False,.046,12.019),.166,-.29)
        line(b,'qin',10,answer,.394,-.167)
        line(b,'xiao',14.02,[(0,69,.43),(.52,72,.45),(1,74,1.49,-1.34),(2.47,72,.41),(3,69,.875),(4,67,.83),(5,65,.47),(6,62,1.81)],.335,.189)
        for i,note in enumerate([62,69,74,79,81,86]):
            at=15.82+i*.245
            b.note('jade',at,note,2.68,.129,-.64+i*.267)
            b.note('qin',at+.054,note-12,1.92,.252,-.56+i*.23)
        b.note('gong',16,50,4,.196,.06)
        add(x,14.394,drop(714,.18),.183,.423)
        add(x,15.927,paddle(.889,.92),.137,.28)
    else:
        # The gust opens the letters. A second instrument finishes each half-line.
        add(x,2.946,sheet(.498),.227,-.37)
        add(x,3.42,sheet(.249),.134,.192)
        add(x,4.32,bell(4.038,587.33),.054,.39)
        line(b,'qin',4,ridgeA,.496,-.21)
        line(b,'hu',6.48,[(0,55,.479),(.56,53,.53),(1,50,1.68,-.45),(3.54,50,1.63)],.239,.273)
        b.note('ruan',4,38,3.63,.427,.04)
        b.note('ruan',8,36,3.16,.321,-.014)
        b.note('cloud',4.14,57,3.66,.106,.266)
        b.note('cloud',8,55,3.37,.109,-.354)
        line(b,'xiao',12,[(0,69,.63),(.758,72,.224),(1,74,1.324,-.647)],.323,-.22)
        line(b,'qin',12,[(2.5,67,.4),(3,69,.91),(4.48,65,.51),(5,62,2.78,.647)],.538,.23)
        b.note('ruan',12,41,3.24,.353,-.07)
        b.note('ruan',16,38,3.8,.462,-.078)
        line(b,'hu',16,[(0,57,1.78,-1.31),(2,53,.433),(2.483,50,2.49,-.417)],.287,-.216)
        add(x,15.872,sheet(.59),.208,-.34)
        add(x,16.239,wood(381),.219,.07)
    # 归. One final shared low D, with the lamp's first A above it.
    b.note('ruan',22,38,4.26,.547,.01)
    b.note('qin',22,62,3.34,.5,-.109)
    b.note('jade',22.069,81,3.813,.137,.392)
    b.note('cloud',20,50,4.505,.107,.136)
    add(x,17.546,silk(.297,1217),.187,-.06)
    b.finish(-21.2,-7.7,2.57,.289 if lanterns else .258)
if __name__=='__main__':end_music(False);end_music(True)


