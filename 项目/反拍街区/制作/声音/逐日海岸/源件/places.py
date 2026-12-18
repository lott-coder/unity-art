"""Switch on the coastal transmitters: place signatures, record triggers and the fan club desk."""
from stunt import *
def gull(d,k):
    t=ts(d)
    p=phase(interp(t,0,649,.091,989,.193,966,d,724)*k*(1+.012*np.sin(54*t)))
    return (np.sin(p+.33*np.sin(1.98*p))+.071*noise(t,1421,3519))*env(t,.054,.167)
def train(q,t,g=1):
    for i in range(7):
        at=t+.122*i
        q.a(at,bolt(.092,223+34*(i%2)),.24*g,-.54+.17*i)
        q.a(at+.033,smack(.083,135,.013,.26),.212*g,-.53+.17*i)
    q.a(t,airy(.971,178,712,16,.96),.327*g,np.linspace(-.61,.64,n(.971)))
def sea(q,t,d,g=.22):
    for s in (-1,1):q.a(t,airy(d,337,3472,.73,1.46),g,.47*s)
def places():
    for i,k in enumerate(stages):
        q=Cue(k,1.362 if i!=8 else 1.133)
        if i==0:
            sea(q,0,1.326,.126);train(q,.047,.81)
            bell(q,[(.094,69),(.217,76),(.38,77)],'StringsEP',.528,.38)
            q.a(.53,gull(.42,1.14),.114,.568)
            q.a(.704,airy(.527,1831,4391,0,1.19),.157,-.37)
        elif i==1:
            for j in range(8):
                q.a(j*.123,voice('Vox',53+[0,4,7,2][j%4],.171),.153,.57*(-1)**j)
            for j,at in enumerate((.063,.242,.513,.659)):
                q.a(at,airy(.229,340,2369,23),.237,.385*(-1)**j)
                q.a(at+.039,ribs(.132),.143,-.31)
            bell(q,[(.517,77),(.624,72),(.759,70),(.962,65)],'MarketReed',.219,.28)
        elif i==2:
            for j in range(4):
                q.a(.039+j*.27,airy(.39,1201,195),.317,np.linspace(-.69,.61,n(.39)))
                q.a(.059+j*.27,drag(.293,2391,362,True),.193,.26)
            q.a(.109,swoop(.992,87,126,.154,.244),.32)
            bell(q,[(.446,68),(.647,75),(.814,77)],'Breeze',.317,.238)
        elif i==3:
            sea(q,0,1.346,.271)
            q.a(.08,gull(.391,1.05),.164,-.483)
            for j in range(3):
                q.a(.139+j*.29,bolt(.15,454+j*69),.194,.36)
                q.a(.219+j*.29,airy(.251,471,3132,19),.284,.36*(-1)**j)
            bell(q,[(.459,60),(.583,65),(.773,69)],'Pan',.356,.457)
        elif i==4:
            sea(q,.031,1.173,.176)
            q.a(.012,drag(.54,1904,313),.255,np.linspace(-.58,.61,n(.54)))
            for j in range(25):
                t=.348+j*.026
                q.a(t,swoop(rand(.053,.164),rand(423,971),rand(1398,2314),.004,.051,1.39),.098,rand(-.64,.64))
            bell(q,[(.062,72),(.167,76),(.277,79),(.412,84)],'Drip',.256,.428)
        elif i==5:
            train(q,.021,1.12);q.a(.143,swoop(.894,158,615,.162,.218,1.76),.338)
            q.a(.238,steel(.693,288,.152),.284,-.247)
            for j in range(2):q.a(.58+j*.252,drag(.261,3744,466,True),.425,(-1)**j*.51)
            bell(q,[(.062,66),(.129,73)],'Neon',.227,.429)
        elif i==6:
            for j,m in enumerate((61,68,73,77,80,85,89)):
                q.a(.061+j*.092,voice('Chime',m,.486),.274,-.59+.19*j)
                q.a(.121+j*.092,ribs(.157),.114,.42*(-1)**j)
            q.a(.011,airy(1.271,1727,5624,1.51),.119,.193)
            q.a(.62,gull(.403,1.81),.071,-.47)
        elif i==7:
            for s in [-1,1]:
                q.a(.012,airy(1.26,546,1287,7),.167,s*.46)
                for j in range(7):
                    q.a(.057+j*.128,voice('Vox',rand(51,67),.237),.119,s*.61)
            for j,m in enumerate((60,65,69,70,72)):
                q.a([0,.112,.288,.54,.726][j],voice('Horn',m,.315),.297,.25*(-1)**j)
            for at in [.043,.269,.501,.728,.891]:q.a(at,skin(.209,93),.367)
        else:
            q.a(.004,swoop(.857,187,53,.02,.277,.73),.56)
            for s in (-1,1):q.a(.041,drag(.641,983,4567),.172,np.linspace(s*.463,0,n(.641)))
            for j,m in enumerate((69,65,60,53)):q.a(.046+j*.153,voice('Chime',m,.37),.263,(-1)**j*.37)
            q.a(.486,steel(.448,251,.111),.23)
        done(q,'白昼地点',names[i],.391 if k=='Corona' else .438,1.62,.147,.444,42)
def transition():
    q=Cue('CrossCity',1.62)
    q.a(0,wheel(.352,.997,.126),.323,-.263)
    q.a(.032,tuner(.517),.293)
    q.a(.173,swoop(.722,170,603,.126,.223,1.87),.292)
    for s in (-1,1):q.a(.212,airy(.935,186,5762,0,2.17),.256,np.linspace(.018,.786,n(.935))*s)
    for j,m in enumerate((60,56,58,65,69,72,77)):
        q.a(.114+j*.148,voice('StringsEP' if j<3 else 'Chime',m,.421),.347,.29*(-1)**j)
    q.a(.813,gull(.421,1.17),.112,.478)
    sea(q,.673,.91,.126)
    q.a(.73,skin(.48,67),.37)
    done(q,'界面','穿过云海',.531,1.81,.162,.297,39)
    # The first 230 ms belong to the portrait relay. The cover turns at +335 ms.
    from second import paper
    q=Cue('CastGo',.67)
    q.a(.001,transient(.103,195,.019),.509);q.a(.002,bolt(.077,376),.373)
    q.a(.027,wheel(.169,-1.733,.122),.501,np.linspace(.54,-.41,n(.169)))
    q.a(.094,drag(.202,250,1830),.421,-.31);q.a(.172,paper(.115),.284,.38)
    q.a(.335,rind(.239,65),.926);q.a(.335,bolt(.083,508),.242)
    q.a(.363,drag(.137,703,4283,True),.343,.31)
    for j,m in enumerate((60,65,68)):
        at=.413+j*.044
        q.a(at,voice('Chop',m,.132),.386,.41*(j-1));q.a(at,paper(.043),.257,.37*(j-1))
    q.a(.493,dust(.158),.394)
    done(q,'界面','确认出场',.521,1.98,.096,.346,38)
    q=Cue('ChooseRin',.287)
    q.a(0,drag(.146,519,3923),.411,-.341);q.a(.019,steel(.231,1175),.376,-.27)
    q.a(.101,bolt(.093,519),.479,.47);q.a(.149,bolt(.09,678),.481,.36)
    bell(q,[(0,65),(.097,72),(.151,77)],'Palm',.117,.463)
    done(q,'界面','凌 · 选人',.42,1.72,.08,.271,76)
    for k,nm,d,tone,inst in [
        ('GrowthOpen','成长室',.469,[53,60,65,69],'StringsEP'),('GrowthBuy','升级成功',.414,[65,69,72,77],'Palm'),
        ('GrowthEquip','成长选择',.174,[65,72],'Chime'),('GrowthTicket','票券入账',.261,[77,84,89],'Drip'),
        ('MoveLearn','习得替招',.542,[60,65,72,77,84],'Horn'),('MoveEquip','换上替招',.216,[65,77,81],'Chime'),
        ('MoveRestore','切回原招',.203,[81,77,65],'Chime'),('DifficultyStep','改变难度',.126,[58,65],'Pan'),
        ('DifficultyUnlock','难度开放',.795,[53,60,65,69,72,77],'Stab')]:
        q=Cue(k,d)
        for j,p in enumerate(tone):
            t=d*.581*j/(len(tone)-1)
            q.a(t,voice(inst,p,d*.484),.514,-.33+.66*j/(len(tone)-1))
        q.a(.001,bolt(min(.097,d),414),.348,-.13)
        if d>.3:q.a(.052,rind(.226,85),.473);q.a(.083,wheel(d*.47,.932,-.354),.153,.217)
        if 'Unlock' in k or 'Learn' in k:
            q.a(.18,airy(d-.246,591,4312),.187,.34);q.a(.074,steel(.272,684),.124,.28)
        done(q,'界面',nm,.436 if d>.26 else .364,1.63,.083,.271,52)
discs='Backbeat KickDrum ChainScore Outfield RoundDance StreetSweep Scar Tracer QuickClip Sheath'.split()
def records():
    labels='背拍 底鼓 连谱 界外 轮舞 扫街 残刃 曳光 快匣 收鞘'.split()
    for i,(k,a) in enumerate(zip(discs,[[72,65,72],[53,41],[77,82,89],[72,77,81,84],[65,72,68],[70,67,65],[68,77],[70,77,82],[65,72,77],[77,65,53]])):
        q=Cue('Proc'+k,.204 if i not in (1,3,9) else .272)
        bell(q,[(j*.033,m) for j,m in enumerate(a)],'Palm' if i<2 else 'Drip' if i<4 else 'Chime',.118,.422)
        if i==0:q.a(.003,wheel(.168,-1.15,.112),.314,np.linspace(.54,-.07,n(.168)))
        if i==1:q.a(.002,skin(.231,69),.652);q.a(.029,swoop(.194,156,48,.008,.061),.428)
        if i==2:q.a(.003,pole(.078,1.317,1),.26,-.28)
        if i==3:
            for s in (-1,1):q.a(.014,drag(.217,486,3759),.227,np.linspace(.029,.71,n(.217))*s)
        if i in (4,6):
            q.a(.002,steel(.172,861 if i==4 else 1131,.044),.251,-.28)
            q.a(.011,drag(.155,3370,311,True),.34,np.linspace(.66,-.49,n(.155)))
        if i in (5,7):
            for j in range(3):q.a(.032*j,can(.068,576-j*84,.016),.193,(-1)**j*.39)
        if i==8:
            for j in range(2):q.a(.042*j,bolt(.072,379+j*279),.398,(-1)**j*.33)
        if i==9:q.a(.004,shell(.221,431,.027),.337);q.a(.008,rind(.217,84),.573)
        done(q,'专属唱片',labels[i],.322,1.67,.061,.563,53)
if __name__=='__main__':
    places();records();transition();label('places');print(len(made))
