"""Physical transients and reactive prompts for the touring edition. No user or third-party samples."""
from solar import *
from foley import rubber
from foley7 import arm,choirs
from stage5 import ribs
from publish import PREFIX,digest,meta,uid
import json,csv
ROOTGAME=Path('D:/やりたい放題/2D肉鸽')
AUDIOS=ROOTGAME/PREFIX
cfg=ROOTGAME/'Assets/Resources/Backbeat/Config'
def load(k):
    p=A/(k+'.wav')
    return sf.read(p if p.exists() else AUDIOS/p.name,always_2d=True)[0]
made={}
def done(q,tag,name,level=.49,hot=1.85,wet=.058,slot=.45,lo=47,store=True):
    y=q.print(level,hot,wet,slot,lo,True)
    if store:
        save(A/(q.key+'.wav'),y)
        made[q.key]=(tag,name)
    return y
def label(part):
    (DAY/'源件'/(part+'.json')).write_text(json.dumps(made,ensure_ascii=False,indent=2),encoding='utf8')
def bell(q,seq,k='Chime',blink=.126,vol=.52):
    for i,(at,m) in enumerate(seq):
        q.a(at,voice(k,m,blink),vol,.23*(-1)**i)
def steel(d,h,damp=.093):
    t=ts(d)
    x=sum(np.sin(phase(h*u*(1+.014*np.exp(-t/.017))))*g*dec(t,damp*f,.00024,.016) for u,g,f in [(1,.68,1.14),(1.927,.43,.81),(2.632,.24,1.17),(3.946,.32,.35),(6.131,.19,.47)])
    return np.tanh(1.34*(x+.56*rasp(d,4224,10241,.0045)))
def bolt(d,h=447):
    return np.tanh(1.3*(shell(d,h,.007)+rasp(d,2741,8572,.006)*.75+transient(d,193,.013)*.36))
def can(d,h,focus=.4):
    t=ts(d)
    y=rasp(d,383,4411,.021)+.74*rasp(d,6230,11530,.008)+.58*shell(d,h,.017)
    y+=.72*transient(d,h*.56,.027)+focus*rasp(d,104,466,.043)
    return np.tanh(y*1.45)*env(t,.00017,.015)
def blade(q,at,d,h,side,up=False,heavy=False):
    pan=np.linspace(-.6,.6,n(d))*side
    q.a(at,steel(d,h,.112 if heavy else .061),.31 if not heavy else .413,side*.38)
    q.a(at+.002,rasp(.067,1308,7035,.009),.421,-.21*side)
    q.a(at+.004,drag(d,330 if up else 5091,5400 if up else 335,True),.48,pan)
    q.a(at+.011,swoop(d*.82,326 if up else 1531,1585 if up else 302,.004,.035,.77),.21,.19*side)
    if heavy:q.a(at+.027,shell(d*.83,h*.33,.058),.19,-.29*side)
def roundshot(q,at,h,side,g=1):
    q.a(at,can(.102,h),.691*g,.31*side)
    q.a(at+.003,rasp(.093,280,1194,.019),.394*g,-.08*side)
    q.a(at+.017,bolt(.061,h*1.74),.35*g,-.35*side)
    q.a(at+.005,swoop(.061,h*2.99,h*.52,.002,.018,.42),.37*g,.19*side)
def exchange():
    for k,label0 in [('ToGun','换枪 · 退刃扣机'),('ToBlade','换刀 · 收枪拔刃')]:
        gun=k=='ToGun';d=.136 if gun else .185
        q=Cue(k,d)
        if gun:
            q.a(0,drag(.073,3229,561,True),.48,np.linspace(.5,-.46,n(.073)))
            for j,(at,h) in enumerate([(0,801),(.038,514)]):
                q.a(at,bolt(.064,h),.86,(-1)**j*.41)
                q.a(at+.002,note(.071,h*.7,.027,.18),.48)
        else:
            q.a(0,bolt(.043,294),.56,-.36)
            q.a(.006,steel(.164,1363,.087),.416,.27)
            q.a(.001,drag(.143,416,4329),.641,np.linspace(-.58,.61,n(.143)))
            q.a(.006,swoop(.128,551,1776,.009,.028,1.73),.456,.21)
        done(q,'换武',label0,.423,1.71,.039,.319,130)
    for k,d,h,z,name in [('BladeWind',.082,550,4281,'短刃风'),('BladeWide',.187,296,3871,'踏斩风'),('BladeDown',.138,3990,337,'坠斩风')]:
        q=Cue(k,d);q.a(0,drag(d,h,z),.77,np.linspace(-.61,.62,n(d)));q.a(.003,airy(d,h*.77,z*.88,0,1.7),.41)
        q.a(d*.38,rasp(d*.6,5673,10377,.023),.21,.44)
        done(q,'换武',name,.316,1.57,.037,.45,156)
    for k in ['GunShot','GunVolley']:
        long=k=='GunVolley';q=Cue(k,.183 if long else .107)
        roundshot(q,0,536,1)
        if long:roundshot(q,.055,419,-1,.93)
        done(q,'换武','双枪齐发' if long else '枪口点射',.396,1.92,.041,.533,137)
    for weapon in ('Blade','Gun'):
        gun=weapon=='Gun';side=-1 if gun else 1
        for act,d,name in [('Step',.085,'步'),('Jump',.157,'跳'),('Slide',.202,'滑'),('Hurt',.243,'受击'),('Catch' if gun else 'Sheath',.143,'收势')]:
            q=Cue(weapon+act,d)
            if act=='Step':q.a(0,smack(.076,177,.013,.1),.87);q.a(.01,rasp(.064,187,912,.022),.47)
            elif act=='Jump':q.a(0,swoop(d,147,541,.032,.057),.64);q.a(.01,rubber(.093,755,1067),.38,-.31)
            elif act=='Slide':q.a(0,drag(d,663,3793),.62,np.linspace(-.47,.52,n(d)));q.a(.008,rubber(.17,812,362),.36,-.27)
            elif act=='Hurt':
                q.a(0,smack(.139,108,.028,.84),1.2);q.a(.006,rind(.227,87),.96)
                q.a(.019,rasp(.126,410,3219,.021),.38)
            else:q.a(0,drag(d*.84,4178,288,True),.59,np.linspace(.62,-.31,n(d*.84)))
            loud=.54 if act in ('Catch','Sheath') else .207
            if gun:
                q.a(.008,bolt(.043,417),loud,-.4);q.a(.032,bolt(.052,758),loud*.77,.27)
            else:q.a(.011,steel(d*.81,973,.021),loud,.38);q.a(.019,bolt(.047,287),loud*.68,-.31)
            done(q,'凌身法',('双枪' if gun else '长刀')+name,.491 if act=='Hurt' else .321,1.91,.044,.59,42 if act=='Hurt' else 88)
def contacts():
    for i,(move,name,f,d) in enumerate([('J','首击',159,.104),('JJ','返击',124,.126),('Lift','上挑',92,.237),('U','重击',64,.318),('Dash','滑入',114,.172),('AirJ','空中一',177,.103),('AirJJ','空中二',141,.136),('AirU','空中重击',74,.279),('LU','滑步重击',84,.268),('Return','换武实打',91,.234)]):
        side=1 if i in (0,2,4,6,8) else -1;heavy=i in (3,7,8)
        for wp in ['Blade','Gun']:
            gun=wp=='Gun';key=wp+move;q=Cue(key,d)
            q.a(0,smack(min(d,.129),f,.028 if heavy else .018,.55),.817)
            q.a(.003,rind(d-.004,f*.84,1.36),.99 if heavy else .579)
            if gun:
                # The barrel report lives in Swing. Here only the point of impact.
                for j,at in enumerate([0,.044,.094] if move=='LU' else [0,.039] if i in (3,6,7,9) else [0]):
                    q.a(at+.001,rasp(.056,3502,11516,.006),.394,side*.24*(-1)**j)
                    q.a(at+.002,can(.091,f*2.19+j*87,.11),.47 if not j else .327,-side*.33*(-1)**j)
                    if j:q.a(at,smack(.078,f+j*30,.014,.42),.459)
                if heavy:q.a(.018,drag(d*.82,3319,221,True),.393,np.linspace(-.58,.6,n(d*.82)))
                if move in ('Lift','Return'):q.a(.011,swoop(.191,200,874,.017,.047),.391)
            else:
                blade(q,0,d*.88,969+(i*133)%512,side,move in ('Lift','Return','AirJJ'),heavy)
                if move=='LU':
                    q.a(.073,drag(.166,804,3985),.336,np.linspace(.65,-.61,n(.166)))
                    q.a(.096,steel(.132,719),.207,-.43)
            if move=='AirU':q.a(.011,swoop(.192,383,56,.003,.071),.511)
            if heavy:q.a(.027,transient(.187,69,.073),.693)
            if move in ('Dash','LU'):q.a(.012,rubber(.091,479,951),.206,-.22)
            done(q,'凌双枪' if gun else '凌长刀',('双枪' if gun else '长刀')+name,.556 if not heavy else .587,2.37,.074,.517,39)
    for k,name,f,d,act in [('RinLow','低踢',108,.168,'kick'),('RinKJ','顶膝',139,.144,'knee'),('RinBreak','破阵跟踢',73,.257,'break'),
            ('RinScoop','低捞',96,.192,'up'),('RinSlam','落踵',88,.196,'down'),('RinBounce','踏地',72,.232,'down'),
            ('DriveAlt','倒钩',92,.314,'up'),('RinAlt','穿云',79,.328,'slash'),('BatDrop','落星',68,.293,'down'),
            ('BatSpin','回旋',101,.272,'up'),('BatAlt','线驱',72,.32,'line')]:
        q=Cue(k,d)
        q.a(0,smack(.119,f,.025,.679),1.01)
        q.a(.004,rind(d*.97,f*.84,1.33),.937 if d>.218 else .712)
        q.a(.009,drag(d*.83,3220,461,True),.435,np.linspace(-.52,.58,n(d*.83)))
        if k.startswith('Bat'):
            q.a(0,pole(.111,1.116 if k=='BatSpin' else .976,.87),1.213)
            q.a(.006,rasp(.073,5234,11690,.011),.31,.21)
        if act=='slash':
            blade(q,0,.16,1173,-1,True,True);blade(q,.109,.202,813,1,False,False)
        if act=='up':
            q.a(.021,swoop(d*.78,173,914,.017,.071,1.26),.48,-.23)
            q.a(.006,rubber(.104,718,1289),.317,.186)
            if k=='DriveAlt':q.a(.071,airy(.202,285,3477),.399,np.linspace(.41,-.46,n(.202)))
        if act=='down':
            q.a(.016,swoop(d*.8,394,54,.003,.072,.52),.619)
            q.a(.025,grit(.142,18),.26,-.34)
        if act=='line':q.a(.012,swoop(.237,760,350,.012,.093),.39,np.linspace(-.73,.73,n(.237)))
        if act=='break':q.a(.018,smack(.142,94,.036,.63),.59,.231)
        if act=='knee':q.a(.021,bolt(.067,358),.235,.21)
        done(q,'新招',name,.576 if d<.25 else .60,2.549,.086,.51,36)

def heavy(k,bat=False,sweet=False,weight=1,write=True):
    special=k in ('Ninth2','NinthSweet');d=.47 if special else .413 if bat else .406
    q=Cue(k,d)
    q.a(0,smack(.147,86 if bat else 94,.036,.837),.993)
    q.a(.002,rasp(.098,643,1322,.028),.423,-.19)
    q.a(.003,rasp(.073,4735,11912,.008),.423 if sweet else .271,.26)
    if bat:
        q.a(0,pole(.11,1.044 if sweet else .898,1 if sweet else .58),1.272)
        q.a(.008,shell(.125,323,.021),.25,.19)
    else:q.a(.013,smack(.158,151 if not sweet else 114,.034,.558),.61,-.15)
    # Hold the weight during 5 or 7 impact frames. Release only the follow-through after that instant.
    hold=(7 if bat else 5)/60
    q.a(.004,rind(d-.012,58 if not sweet else 51,1.48),weight*1.103)
    q.a(.024,transient(.256,62 if bat else 57,.089,1.625),weight*.934)
    q.a(.043,rasp(.179,130,472,.059),.336)
    q.a(hold-.014,drag(.217,2450,204,True),.437,np.linspace(-.48,.56,n(.217)))
    q.a(hold,rasp(.165,259,871,.047),.271)
    if sweet:
        q.a(.014,note(.163,1287,.041,.027,.082),.147,.328)
        q.a(hold,.56*airy(.233,710,6364),.263,-.36)
    if special:
        q.a(hold,steel(.26,733,.063),.167,-.43)
        q.a(.047,voice('Chime',81,.315),.132,.438)
        if sweet:bell(q,[(.074,84),(.108,89)],'Chime',.239,.149)
    tags={'HammerFull':'落槌 · 五帧','DriveFull':'过载强击','BatFull':'满蓄棒 · 七帧','BatFullSweet':'满蓄正拍','Ninth2':'九局挥出','NinthSweet':'九局正拍全垒'}
    return done(q,'九局下半' if special else '重击',tags[k],.593 if not sweet else .615,2.61,.093,.54,32,write)
def timing():
    for k,label0,seq,d,p in [('Beat2Prep','续拍准备',[(0,70),(.042,74)],.121,.264),('Beat2Open','续拍窗口',[(0,77),(.033,82),(.072,86)],.182,.363),
            ('Beat2Close','续拍收起',[(0,69)],.057,.191),('Beat2Sweet','续拍正中',[(0,82),(.043,89),(.072,94)],.181,.399),
            ('NinthOpen','九局开窗',[(0,72),(.042,77),(.092,84)],.214,.39),('NinthLock','锁定正拍',[(0,77),(.023,84),(.052,89)],.204,.437),
            ('NinthClose','失拍收起',[(0,69),(.026,65)],.077,.206)]:
        q=Cue(k,d)
        bell(q,seq,'Drip' if 'Prep' in k or 'Close' in k else 'Chime',.155,.674)
        q.a(0,rasp(.04,4526,9372,.004),.183)
        if 'Lock' in k:q.a(.014,pole(.082,1.23,1),.19,-.17)
        done(q,'跟拍',label0,p,1.54,.042,.221,211)
def finishers():
    # No contact baked into the O gestures, including the last whip.
    q=Cue('BeatCircle',62/60)
    q.a(0,wheel(.198,.24,1.53),.42)
    for j,frame in enumerate((8,15,22,29)):
        s=(-1)**j
        q.a((frame-6)/60,airy(.113,476,3879),.342,np.linspace(.76*s,0,n(.113)))
    q.a(30/60,swoop(.218,742,118,.053,.046),.254)
    q.a(32/60,drag(.229,2705,265),.358,np.linspace(-.26,.26,n(.229)))
    q.a(50/60,dust(.167),.093)
    done(q,'街区合围','原地起舞',.384,1.46,.073,.49,106)
    for i in range(1,6):
        d=.101 if i<=3 else .172 if i==4 else .263
        q=Cue('Circle'+str(i),d);s=(-1)**i
        if i<5:
            q.a(0,smack(d,152-i*13,.019,.714),.95,s*.361)
            q.a(.003,transient(d,92+i*8,.038),.624)
            q.a(.006,drag(d-.01,3161,379,True),.44,np.linspace(s*.61,0,n(d-.01)))
            q.a(.008,note(.079,659+i*141,.018),.217,-s*.17)
        else:
            q.a(0,smack(.141,71,.034,.99),.93);q.a(.004,rind(.242,53,1.53),1.24)
            q.a(.008,swoop(.191,432,59,.004,.071,.56),.72)
            for s in (-1,1):q.a(.017,grit(.209,21),.253,.53*s)
            q.a(.099,swoop(.148,107,435,.012,.068),.255)
        done(q,'街区合围',('左夹','右夹','左收','右收','本体压地')[i-1],.518 if i<5 else .606,2.39,.063,.53,38)
    q=Cue('MioNinth',80/60)
    q.a(.016,drag(.158,212,2420),.53,np.linspace(-.41,.49,n(.158)))
    q.a(.22,airy(.286,261,1538),.184,-.33)
    q.a(.248,wheel(.215,.994,.014),.206,.27)
    # Opening, lock and timeout are reactive events, never tied to this bed.
    q.a(48/60,drag(.166,429,3976),.586,np.linspace(.68,-.54,n(.166)))
    q.a(61/60,airy(.27,1524,322),.184,.27)
    done(q,'九局下半','踏垒颠棒',.343,1.58,.042,.567,127)
    q=Cue('Ninth1',.289)
    q.a(0,pole(.094,1.133,.67),1.12);q.a(.002,smack(.11,118),.749);q.a(.012,rind(.224,87),.692)
    q.a(.019,swoop(.221,219,964,.015,.067),.411);q.a(.01,drag(.183,371,2273),.429,np.linspace(-.32,.44,n(.183)))
    done(q,'九局下半','颠起',.571,2.43,.086,.481,38)
    q=Cue('RinDuet',54/60)
    for j in range(2):q.a(.019*j,bolt(.071,691-j*243),.56,.39*(-1)**j)
    for j,f in enumerate((6,12,18)):
        q.a((f-1)/60,rasp(.059,1396,7833,.01),.337,.374*(-1)**j)
        q.a((f-1)/60,bolt(.064,648+j*112),.263)
    q.a(20/60,steel(.195,1248,.071),.226,-.27)
    q.a(23/60,drag(.199,413,3692),.572,np.linspace(-.63,.68,n(.199)))
    q.a(43/60,wheel(.15,1.048,.063),.231,.31)
    done(q,'刀枪协奏','拔枪转刃',.354,1.6,.052,.535,111)
    for j in range(4):
        q=Cue('Duet'+str(j+1),[.089,.091,.174,.304][j])
        if j<3:
            roundshot(q,0,373+j*59,(-1)**j)
            q.a(.002,smack(.083,158-17*j,.017,.439),.687)
            q.a(.009,note(.076,[784,932,1175][j],.028,.04),.247,-.27*(-1)**j)
        else:
            blade(q,0,.26,918,-1,False,True)
            q.a(.009,smack(.119,81,.033,.678),.932);q.a(.017,rind(.272,56,1.61),1.22)
            for v,h in enumerate((784,932,1175)):
                q.a(.037+.019*v,steel(.186,h,.036),.147,(-1)**v*.41)
        done(q,'刀枪协奏',['标记一','标记二','标记三','穿身斩爆'][j],.497 if j<3 else .61,2.46,.063,.53,38)
def main():
    exchange();contacts();timing();finishers()
    for k,b,s in [('HammerFull',False,False),('DriveFull',False,True),('BatFull',True,False),('BatFullSweet',True,True),('Ninth2',True,False),('NinthSweet',True,True)]:heavy(k,b,s)
    label('stunt');print(len(made))
if __name__=='__main__':main()
