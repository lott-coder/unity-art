"""Separate gesture, charge, contact, lock and release cues for the three artists."""
from stage import *
moves={
'AFracture':('裂轨',9,32,'heel',.244,98),'ABorer':('钻拍',6,24,'drill',.139,147),
'AQuake':('拔山',13,40,'rise',.336,67),'AMeteor':('流陨',9,34,'knee',.301,78),
'MReel':('反打',7,30,'hook',.221,123),'MSteal':('抢垒',6,38,'grip',.129,155),
'MArc':('长虹',10,37,'rainbow',.258,97),'MArcFull':('长虹满蓄',7,35,'batup',.379,65),
'MComet':('流星棒',9,34,'batdown',.313,76),
'RBuoy':('浮标',7,30,'gunlift',.211,118),
'RChaseBlade':('逆行 · 刀',6,25,'reverse',.184,135),'RChaseGun':('逆行 · 枪',6,25,'guncross',.174,141),
'RSiegeBlade':('破军 · 刀',12,38,'bladeheavy',.307,63),'RSiegeGun':('破军 · 枪',12,38,'gunheavy',.316,71),
'RBridgeBlade':('断桥 · 刀',9,34,'chop',.226,85),'RBridgeGun':('断桥 · 枪',9,34,'gundown',.201,91),
'RBladeFull':('蓄锋 · 拔斩',8,38,'bladefull',.411,59),'RGunFull':('蓄锋 · 贯穿',8,38,'gunfull',.4,64)}
def impact(k):
    name,f,total,kind,d,h=moves['MArcFull' if k=='MArcSweet' else k]
    sweet=k=='MArcSweet'
    q=Cue(k,d);arm=k[0];power=h<80;short=d<.16
    q.a(0,smack(min(d,.129),h*1.13,.017 if short else .028,.86 if power else .61),.99)
    q.a(.002,rind(d-.009,h*.82,1.48 if power else 1.12),.987 if power else .614)
    if arm=='A':
        if kind=='heel':
            q.a(.004,rubber(.135,339,1360),.52,-.35);q.a(.047,smack(.135,76,.027,.738),.691,.32)
            q.a(.036,drag(.192,552,3859),.441,pan(.192));q.a(.02,grit(.127,13),.342)
        if kind=='drill':
            q.a(.003,drag(.112,3898,611,True),.52,pan(.112,-.54))
            for j in range(3):q.a(.024*j,rasp(.067,531,2911,.008),.353,.236*(-1)**j)
        if kind=='rise':
            q.a(.013,transient(.244,63,.086,1.62),.84);q.a(.043,swoop(.269,129,993,.021,.107,1.46),.4)
            q.a(.086,airy(.229,371,5378),.374,pan(.229));q.a(.001,rasp(.058,523,1471,.013),.512)
        if kind=='knee':
            q.a(.009,swoop(.143,761,89,.003,.059),.511)
            q.a(.018,grit(.167,19),.411,.271);q.a(.117,swoop(.153,157,488,.011,.067),.319)
            q.a(.003,rasp(.169,126,541,.042),.643)
    elif arm=='M':
        q.a(0,pole(.109,1.056 if sweet else {'hook':1.18,'grip':1.25,'rainbow':1.09,'batup':.906,'batdown':.864}[kind],1 if sweet else .569 if power else .21),1.314)
        if kind=='grip':
            q.a(.01,bolt(.067,262),.324);q.a(.004,drag(.103,2419,381),.276,-.282)
        if kind=='hook':
            q.a(.003,drag(.081,4315,516),.442,-.251);q.a(.044,drag(.153,371,3597),.513,pan(.153,-.53))
            q.a(.053,pole(.108,1.28,.44),.441,.254)
        if kind in ('rainbow','batup'):
            q.a(.029,swoop(d-.06,245,1146,.006,.092,1.211),.312)
            q.a(.011,rasp(.113,4269,10828,.013),.577 if sweet else .363)
            if power:
                q.a(.018,transient(.262,57,.098,1.62),1.026)
                q.a(7/60,drag(.248,552,4149),.381,pan(.248,-.47))
            if sweet:gliss(q,.012,[76,81,88],.037,.266,'Chime',.17)
        if kind=='batdown':
            q.a(.001,swoop(.203,1138,69,.002,.037),.432)
            q.a(.071,drag(.194,3814,146),.355,pan(.194));q.a(.124,harp(.163,493),.266)
    elif kind.startswith('gun'):
        if kind=='gunlift':
            for j in range(3):q.a(.037*j,can(.113,311+146*j),.479,-.28+j*.27)
            q.a(.019,swoop(.179,216,819,.012,.04),.39)
        else:
            for s in (-1,1):
                at=.003 if s<0 else .033 if not power else .022
                q.a(at,can(.113 if power else .084,377+84*s),.587,.42*s)
                q.a(at+.004,rasp(.087,4716,9481,.008),.391,-.272*s)
            if power:q.a(.035,transient(.211,67,.067,1.483),.72)
            if kind=='gundown':q.a(.031,drag(.155,5383,142,True),.454,pan(.155))
            if kind=='gunfull':
                q.a(.1,arc(.219,166),.41);q.a(.099,drag(.279,3617,379,True),.449,pan(.279,-.695))
                q.a(.011,steel(.258,511),.328)
    else:
        blade(q,0,.86*d,1221 if kind=='reverse' else 914,-1 if kind=='reverse' else 1,kind=='reverse',power)
        if kind=='chop':q.a(.009,swoop(.178,846,126,.008,.071),.473)
        if power:q.a(.034,transient(.221,57,.084),.763)
        if kind=='bladefull':
            q.a(.1,steel(.281,1208,.153),.314,-.327)
            q.a(.104,drag(.271,611,4652,True),.494,pan(.271,.687))
    finish(q,{'A':'阿拍','M':'弥音','R':'凌'}[arm],name+(' · 正拍' if sweet else ''),.512 if sweet else .6 if power else .505,.56,.067,37 if power else 52,2.36 if power else 1.948)
def charge(bl):
    k='Blade' if bl else 'Gun';label0='纳刀' if bl else '并枪'
    q=Cue(k+'ChargeStart',.473)
    if bl:
        q.a(.001,drag(.294,4171,355,True),.71,pan(.294,-.43));q.a(.039,steel(.251,955),.381)
        q.a(.147,bolt(.093,351),.581);q.a(.185,hum(.253,162),.386)
    else:
        for j in (0,1):
            q.a(j*.048,bolt(.116,463+j*154),.671,(-1)**j*.481)
            q.a(.078,arc(.37,122+j*64),.39,.38*(-1)**j)
        q.a(.102,swoop(.337,208,924,.032,.043,1.8),.45)
    finish(q,'蓄锋',label0+'蓄势',.4,.546,.07)
    q=Cue(k+'ChargeFull',.235)
    if bl:
        q.a(.001,steel(.215,1480),.44);gliss(q,.006,[64,76],.034,.533,'Chime',.173)
    else:
        q.a(.001,arc(.14),.427)
        for s in (-1,1):q.a(.026+s*.021,note(.158,740+s*246,.034),.53,s*.336)
    finish(q,'蓄锋',label0+'蓄满',.395,.31,.05)
    q=Cue(k+'ChargeRelease',.139)
    if bl:
        q.a(0,drag(.127,675,5361),.68,pan(.127));q.a(.011,steel(.107,1026,.033),.532)
    else:
        q.a(.001,arc(.129,245),.86)
        for i in range(2):q.a(.051*i,bolt(.076,633-i*177),.579,(-1)**i*.35)
    finish(q,'蓄锋',label0+'松开',.408,.51)
acts={'ACrush':('双面压片',[12,22,38],58),'AMatrix':('万象分轨',[10,19,28,37,55],76),
'MTriple':('三垒连杀',[10,24,44],66),'MStars':('星港本垒',[10,42,58],80),
'RFlash':('瞬狱回鞘',[7,15,24,39],57),'RGrid':('天幕裁线',[7,14,21,31,51],73)}
windows={'MTriple':(24,38),'MStars':(26,39)}
def gesture(k,weapon=''):
    name,beats,total=acts[k];last=beats[-1];d=(last+2)/60
    q=Cue(k+'Start'+weapon,d)
    if k=='ACrush':
        q.a(0,wheel(.164,.17,1.51),.54)
        for j in range(2):q.a(.068+.157*j,drag(.181,462+j*192,3921,True),.43,pan(.181,.774*(-1)**j))
        q.a(.391,airy(.232,222,3516),.41)
    if k=='AMatrix':
        q.a(.001,rubber(.087,207,983),.54);q.a(.003,transient(.139,115,.042),.411)
        for j,t in enumerate(beats[:4]):
            q.a((t-6)/60,drag(.105,668,3640,True),.485,pan(.105,.716*(-1)**j))
            q.a((t-5)/60,live('Relay',60+[0,3,7,12][j],.087),.174,(-1)**j*.36)
        q.a(.651,wheel(.231,1.61,.05),.473)
    if k=='MTriple':
        q.a(0,rubber(.098,443,1457),.486)
        for i,t in enumerate(beats):q.a((t-7)/60,airy(.124,413,4241),.423,pan(.124,.47*(-1)**i))
        q.a(.216,bolt(.067,237),.21);q.a(.31,rubber(.071,259,461),.27)
    if k=='MStars':
        q.a(0,drag(.158,431,2658),.431,pan(.158));q.a(.184,swoop(.218,294,815,.012,.112,1.24),.306)
        q.a(.534,drag(.168,421,4641,True),.713,pan(.168,-.64))
        q.a(.716,airy(.224,4172,219),.354);gliss(q,.729,[88,84,81,76],.048,.147,'Drip',.106)
    if k[0]=='R':
        if weapon=='Blade':q.a(.001,steel(.119,1376,.063),.46);q.a(0,drag(.095,554,4176),.472)
        else:
            for j in range(2):q.a(.036*j,bolt(.068,719-j*326),.596,.387*(-1)**j)
        for j,t in enumerate(beats[:-1]):
            if k=='RGrid' or j%2==(1 if weapon=='Blade' else 0):q.a((t-1)/60,can(.051,548+71*j),.314,(-1)**j*.418)
            else:q.a((t-4)/60,drag(.091,612,3511,True),.37,pan(.091,-.57))
        q.a((last-16)/60,bolt(.096,379),.314)
        q.a((last-10)/60,drag(.177,324,4844),.533,pan(.177,-.723))
        if k=='RGrid':q.a(.571,arc(.21,203),.194)
    tag=(' · 刀' if weapon=='Blade' else ' · 枪') if weapon else ''
    finish(q,name,'起手'+tag,.366,.66,.066,106)
    duration=(total-last-3)/60;q=Cue(k+'End'+weapon,duration)
    if k=='ACrush':q.a(0,wheel(.221,1.48,.139),.58);q.a(.043,airy(.203,3021,524),.39)
    if k=='AMatrix':
        for s in (-1,1):q.a(0,drag(.235,2117,377,True),.304,np.linspace(s*.64,0,n(.235)))
        gliss(q,.02,[72,67,60],.058,.31,'Relay',.151)
    if k=='MTriple':q.a(0,rubber(.115,689,314),.31);q.a(.057,airy(.24,1385,342),.42)
    if k=='MStars':gliss(q,.001,[65,72,77],.064,.27,'Harp',.16);q.a(.002,airy(.194,3441,618),.479)
    if weapon=='Blade':q.a(0,drag(.17,3617,567),.49);q.a(.141,bolt(.092,352),.395)
    if weapon=='Gun':
        for i in range(2):q.a(.026+i*.047,bolt(.081,361+142*i),.531,.457*(-1)**i)
        q.a(.002,drag(.118,2681,583),.341)
    if k=='RGrid':q.a(.121,arc(.166,131),.194)
    finish(q,name,'收势'+tag,.328,.53,.078,122)

def cuewindow(k):
    name=acts[k][0]
    for ending,d,peak,pitches in [('Open',.164,.359,[74,81]),('Lock',.171,.387,[74,81,86]),('Close',.078,.207,[69,64])]:
        q=Cue(k+ending,d)
        gliss(q,0,[m+(0 if k=='MTriple' else 4) for m in pitches],.021 if ending=='Close' else .034,.656,'Chime' if k=='MTriple' else 'Harp',.101 if ending!='Close' else .05)
        q.a(.002,pole(.061,1.24,.83),.171)
        if ending=='Lock':q.a(.037,note(.127,1397 if k=='MTriple' else 1760,.046),.206)
        finish(q,name,{'Open':'开窗','Lock':'锁定','Close':'收窗'}[ending],peak,.31,.046,147)
def strike(k,i,sweet=False):
    name,beats,total=acts[k];last=i==len(beats)
    full=k in ('AMatrix','MStars','RGrid')
    d=.317 if last and full else .261 if last else min(.197,(beats[i]-beats[i-1]-.85)/60)
    q=Cue(k+str(i)+('Sweet' if sweet else ''),d)
    side=(-1)**i;h=(58 if full else 71) if last else (177-17*i)
    q.a(0,smack(min(.13,d),h,.027 if last else .017,.81 if last else .52),.997,0 if last else .187*side)
    q.a(.003,rind(d-.008,h*.819,1.531 if last else 1.09),.961 if last else .465)
    if k=='ACrush':
        if last:
            for s in (-1,1):q.a(.002,drag(.113,4242,741),.417,np.linspace(.76*s,0,n(.113)))
            q.a(.048,swoop(.187,157,949,.009,.066),.513)
        else:
            q.a(.002,drag(d-.012,3142,577,True),.486,pan(d-.012,side*.656))
            q.a(.03,pole(.064,.79,.63),.211,-side*.211)
    elif k=='AMatrix':
        if last:
            q.a(.009,swoop(.159,451,55,.003,.084),.83)
            q.a(.021,grit(.241,23),.415,-.291)
            for s in [-1,1]:q.a(.098,drag(.194,3005,124,True),.415,np.linspace(0,.691*s,n(.194)))
        else:
            q.a(.003,drag(d-.01,3271,236,True),.481,pan(d-.01,.723*side))
            q.a(.006,live('Relay',[60,63,67,72][i-1],d-.013),.264,-side*.314)
    elif k[0]=='M':
        q.a(.001,pole(.115,.924 if last else 1.112+i*.028,1 if sweet else .41),1.294,side*.131)
        if k=='MTriple':
            q.a(.004,drag(d-.017,4611 if i!=2 else 629,316 if i!=2 else 3871),.399,pan(d-.017,side*.56))
            if not last:q.a(.017,shell(.109,388+i*71,.024),.205)
        else:
            if i==1:q.a(.016,swoop(.145,216,1127,.021,.058),.398)
            elif i==2:
                q.a(.021,airy(.149,817,6111),.461,pan(.149,-.78))
                q.a(.014,transient(.139,86,.06),.757)
            else:
                for j in range(5):
                    q.a(.022+.032*j,pole(.079,1.243-j*.116,.723),.259,.549*(-1)**j)
                q.a(.079,grit(.19,19),.312)
        if sweet:
            q.a(.001,rasp(.124,4631,12181,.014),.586,.21)
            q.a(.013,transient(d-.028,62,.086,1.72),1.067)
            gliss(q,.012,[76,81,88] if k=='MStars' else [74,79,86],.038,.313,'Chime',.124)
    else:
        if last:
            blade(q,.001,d-.017,925,1,False,True)
            if full:
                for j,m in enumerate([74,81,78,86]):q.a(.037+j*.023,steel(.159,freq(m),.053),.244,.58*(-1)**j)
                q.a(.101,arc(.184,132),.305)
            else:q.a(.074,bolt(.114,577),.529)
        elif k=='RGrid' or i==2:
            roundshot(q,0,389+67*i,side,.77);q.a(.004,note(.064,622+(i-1)*209,.018),.205,-side*.36)
        else:blade(q,0,d-.013,947+i*126,side,i==3)
    if last:q.a(.023,transient(.208,58,.069),.792)
    finish(q,name,'第 '+str(i)+' 拍'+(' · 正拍' if sweet else ''),.588 if last else .5,.586,.059,38,2.224)
def make():
    for k in [*moves,'MArcSweet']:impact(k)
    for b in (True,False):charge(b)
    for k,(title,beats,total) in acts.items():
        for wp in (['Blade','Gun'] if k[0]=='R' else ['']):gesture(k,wp)
        if k[0]=='M':cuewindow(k)
        for i in range(1,len(beats)+1):
            strike(k,i)
            if (k=='MTriple' and i==3) or (k=='MStars' and i>1):strike(k,i,True)
    close('perform')
if __name__=='__main__':make()
