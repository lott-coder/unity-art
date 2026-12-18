"""43 bespoke level-III embellishments, twelve new ordinary receipts, and the mastering room."""
from stage import *
press=catalog('press')
old='Echo Echo Echo Air Air Air Break Break Break Overload Breakwater SlideBase Retune Sustain LowCut ReturnTicket Soundboard Amplifier Afterglow EncoreShow Barricade Backbeat KickDrum ChainScore Outfield RoundDance StreetSweep Scar Tracer QuickClip Sheath'.split()
def normal(i):return 'Proc'+(old[i-1] if i<32 else str(i))
def master(i):return 'Master'+str(i)
# Musical and mechanical gestures follow the table's finisher names. No long tails on frequent triggers.
heads=[
'两次不同半径的鼓圈','左右折线短切','唱针逆滑后卡槽','四级玻璃爬音','双次短弹向上','高低叠风掠过',
'箱体破裂后铜管冲出','左右一正一反搓盘','双折电流与错拍开关','火头低鸣转高噪','水浪由窄到宽','鞋底磨砂加细棘轮',
'琴键滑出回头弧线','两条差五度的错开弦','单根低弦横弹','撕票后压孔两次','木板与金属互敲','一次两层发散泛波',
'尾音倒卷后散开','脚掌踏起两颗高音','三块不同质地的短裂','两条绷弦反向交叉','鼓皮中心下沉并回弹','三声等分应答',
'木棒甜点接两侧人群','内外两道旋刃','左右交叉三次扫射','两道留影反切','高低五束短散点','两段换匣与放气',
'横竖两次裂甲扣锁','刀鸣与枪机同时亮起','单次旋刃回到中心','破片多侧分叉','唱针绕行向内抽空',
'贴地低波沿两端扩散','地层错开再断裂','三簇火星远近交错','冲刺余音在高处成环','弹回三次逐次缩短',
'橡胶擦过再回卷','沉击之后短促的泛音圈','两下心音接亮音']
def dots(q,at,frequencies,step=.035,g=.43,d=.079,side=.39):
    for j,h in enumerate(frequencies):q.a(at+step*j,note(d,h,.031,.01,.17),g,.8*side*(-1)**j)
def addon(i):
    title=press[i]['name'];label=press[i]['finisher']
    duration=[.224,.16,.199,.182,.204,.187,.225,.26,.161,.256,.241,.219,.18,.209,.182,.19,.196,.118,.251,.218,.211,.157,.223,.188,.281,.213,.188,.17,.171,.149,.181,.233,.173,.183,.165,.239,.22,.253,.188,.237,.15,.272,.26][i-1]
    q=Cue(master(i),duration)
    def sl(at,d,h,z,s=.54,g=.49):q.a(at,drag(d,h,z,True),g,pan(d,s))
    def two(a,d,x,y):q.a(a,swoop(d,x,y,.002,.027),.38,pan(d,.47))
    if i==1:
        for j in range(2):
            q.a(j*.067,skin(.145,174-53*j),.62,.34*(-1)**j);two(j*.067,.134,344+126*j,166)
    elif i==2:
        sl(0,.074,484,3441);sl(.062,.094,3341,436,-.68);q.a(.061,bolt(.046,554),.42)
    elif i==3:
        q.a(.001,wheel(.172,-1.51,-.037),.71);q.a(.111,bolt(.071,366),.614)
    elif i==4:gliss(q,0,[72,76,81,88],.031,.565,'Chime',.084)
    elif i==5:
        for j in range(2):
            q.a(.091*j,rubber(.098,182+j*81,476+j*182),.62);two(.091*j,.087,192+77*j,579+257*j)
    elif i==6:
        for s in (-1,1):q.a(.018+s*.014,airy(.147,1332+s*311,4427+s*1154,62),.61,pan(.147,.69*s))
    elif i==7:
        q.a(0,grit(.119,14),.533);q.a(.016,circuit(.196,185),.77)
        q.a(.011,rasp(.063,316,794,.032),.438)
    elif i==8:
        for j in range(2):q.a(j*.082,wheel(.164,1.67*(-1)**j,-.48*(-1)**j),.56,.442*(-1)**j)
    elif i==9:
        q.a(.002,arc(.145,257),.66);q.a(.074,bolt(.069,593),.563);sl(.009,.117,663,3873)
    elif i==10:
        q.a(0,swoop(.191,312,74,.006,.098),.741);q.a(.028,airy(.219,332,5212,31),.382)
        q.a(.005,rasp(.122,891,5319,.063),.523)
    elif i==11:
        q.a(.001,foam(.219,1378),.736,pan(.219));two(.022,.193,341,137)
    elif i==12:
        q.a(.012,rubber(.133,471,127),.47);q.a(.003,grit(.204,24),.54);sl(0,.205,4571,582,-.6)
    elif i==13:
        gliss(q,0,[67,74,81,74,67],.022,.47,'Refract',.087)
        two(.004,.114,232,962)
    elif i==14:
        for j in range(2):q.a(j*.031,harp(.172,523*(1+.5*j)),.631,.351*(-1)**j)
    elif i==15:
        q.a(.001,harp(.172,196),.682,pan(.172,-.624));sl(.018,.138,714,143,.6,.359)
    elif i==16:
        sl(.003,.088,1364,6612,-.53)
        for j in range(2):q.a(.059+j*.054,bolt(.061,779+j*173),.462,.352*(-1)**j)
    elif i==17:
        q.a(0,pole(.102,1.14,.44),.859);q.a(.07,steel(.117,945,.052),.638)
    elif i==18:
        q.a(.002,note(.104,392,.046,.064,.361),.572);q.a(.027,live('Drip',79,.079),.483,-.244)
    elif i==19:
        q.a(.001,live('Chime',72,.157)[::-1],.634);q.a(.118,airy(.129,1361,3843),.312)
        q.a(.106,live('StringsEP',77,.14),.319)
    elif i==20:
        q.a(0,rubber(.091,332,1013),.61);dots(q,.05,[988,1480],.067,.491,.098)
    elif i==21:
        for j in range(3):
            q.a(.044*j,smack(.113,219-47*j,.016,.83),.473,.46*(-1)**j)
            q.a(.044*j,grit(.112,9),.352)
    elif i==22:
        sl(0,.132,3286,551,.64);sl(.019,.127,551,3286,-.64);q.a(.019,harp(.121,370),.486)
    elif i==23:
        q.a(.003,skin(.209,105),.773);q.a(.066,transient(.14,137,.041),.487)
    elif i==24:
        for j in range(3):
            q.a(j*.048,pole(.081,1+j*.19,.62),.338);q.a(j*.048,harp(.087,[523,659,784][j]),.521)
    elif i==25:
        q.a(0,pole(.117,1.23,1),.651)
        for j in range(5):q.a(.043+j*.008,live('Vox',62+3*j,.192),.217,-.64+j*.32)
        q.a(.029,rasp(.196,716,1735,.108),.289)
    elif i==26:
        for j in range(2):blade(q,.067*j,.134,1209-411*j,(-1)**j,j==0)
    elif i==27:
        for j in range(6):
            q.a(.023*j,can(.063,418+57*j),.437,.59*(-1)**j)
    elif i==28:
        for j in range(2):sl(j*.073,.088,4291,538,.57*(-1)**j);q.a(j*.073,steel(.089,1096-139*j,.027),.423)
    elif i==29:
        for j in range(5):q.a(.023*j,swoop(.069,1711-j*214,421+j*119,.001,.034),.534,-.64+.32*j)
    elif i==30:
        for j in range(2):q.a(.04*j,bolt(.073,353+j*461),.72,.27*(-1)**j)
        q.a(.038,rasp(.1,5438,11452,.048),.384)
    elif i==31:
        q.a(.003,steel(.163,712),.551);sl(.002,.081,3712,577);sl(.072,.102,596,3816,-.61);q.a(.064,bolt(.079,463),.541)
    elif i==32:
        q.a(.003,steel(.216,1388,.094),.621,-.319);q.a(.004,can(.132,553),.501,.342)
        gliss(q,.049,[69,81],.062,.466,'Chime',.115)
    elif i==33:
        sl(.002,.102,714,4726);sl(.082,.085,4726,714,-.56)
        q.a(.053,steel(.111,812,.031),.336)
    elif i==34:
        q.a(.002,grit(.169,33),.634)
        for j in range(4):q.a(.024*j,steel(.103,1027+j*319,.029),.341,-.57+.38*j)
    elif i==35:
        q.a(.003,wheel(.152,-.17,1.81),.557);sl(.008,.142,498,3460,.686)
    elif i==36:
        q.a(.002,rind(.225,71,1.25),.737)
        for s in (-1,1):q.a(.022,swoop(.21,283,72,.002,.039,.493),.52,np.linspace(0,.617*s,n(.21)))
    elif i==37:
        q.a(.001,grit(.152,19),.556);q.a(.043,smack(.146,97,.034,.8),.624);q.a(.076,rasp(.134,227,997,.053),.43)
    elif i==38:
        for j in range(3):
            q.a(.061*j,grit(.119,15),.475,-.52+j*.52);q.a(.062*j,live('Drip',72+j*5,.108),.451)
    elif i==39:
        q.a(0,airy(.171,556,5233),.446,pan(.171));q.a(.006,harp(.173,784),.51)
        q.a(.054,harp(.126,787),.336,.331)
    elif i==40:
        for j,at in enumerate([0,.094,.156]):
            q.a(at,harp(.077,658+j*162),.61-.111*j,.411*(-1)**j);q.a(at,pole(.071,.95+j*.18,.88),.31)
    elif i==41:
        q.a(.001,rubber(.133,967,227),.49);q.a(.043,wheel(.102,-.163,1.72),.536);dots(q,.057,[587,880],.022,.383,.059)
    elif i==42:
        q.a(.002,smack(.114,84,.03,.66),.666);q.a(.048,rind(.216,67,1.34),.715)
        gliss(q,.071,[60,67,72],.032,.233,'Pan',.119)
    elif i==43:
        for j,h in enumerate([132,181]):q.a(.096*j,skin(.141,h),.634)
        gliss(q,.09,[76,81],.059,.48,'Drip',.104)
    # Reverse both channels together to reduce alignment with the click in the original Proc transient.
    if i in (18,20):q.x*=-1
    finish(q,'满级招牌',str(i)+' '+title+' · '+label,.341 if i in (18,23,24,30,42) else .386,.637,.043,48)

def proc(i):
    q=Cue(normal(i),.146 if i not in (36,42,43) else .189)
    if i==32:q.a(0,steel(.137,922,.067),.58);q.a(.026,bolt(.09,518),.51)
    elif i==33:q.a(.001,drag(.133,4761,673,True),.61,pan(.133));q.a(.02,steel(.112,738),.43)
    elif i==34:q.a(0,can(.118,619),.42);q.a(.019,grit(.121,13),.57)
    elif i==35:q.a(0,wheel(.137,1.53,.132),.49);q.a(.012,airy(.113,3746,615),.418)
    elif i==36:q.a(0,skin(.176,128),.536);q.a(.026,swoop(.138,143,63,.001,.047),.42)
    elif i==37:q.a(0,grit(.132,17),.576);q.a(.01,rasp(.118,174,636,.029),.46)
    elif i==38:q.a(.001,pole(.098,1.29,.89),.519);q.a(.025,grit(.116,14),.387)
    elif i==39:q.a(0,harp(.134,784),.641);q.a(.001,drag(.101,429,4281),.36)
    elif i==40:q.a(.001,harp(.113,659),.631);q.a(.044,pole(.084,.926,.86),.482,.24)
    elif i==41:q.a(.001,rubber(.083,387,813),.393);dots(q,.014,[587,880],.051,.583,.073)
    elif i==42:q.a(.001,rind(.181,87),.743);q.a(.013,grit(.152,15),.378)
    elif i==43:q.a(.001,skin(.172,137),.563);q.a(.043,live('Drip',76,.118),.487)
    finish(q,'新盘触发',press[i]['name'],.359,.563,.041,58)
def roomfx():
    for k,title in [('Apai','阿拍'),('Mio','弥音'),('Rin','凌')]:
        q=Cue('Tree'+k,.427)
        q.a(.002,wheel(.127,.51,1.43),.342)
        if k=='Apai':
            q.a(.004,skin(.131,146),.591);q.a(.113,skin(.173,89),.624)
            gliss(q,.021,[60,67,72],.081,.342,'Relay')
        if k=='Mio':
            for j in range(3):q.a(.092*j,pole(.128,.81+.15*j,.61),.337)
            gliss(q,.023,[65,69,77],.088,.451,'Harp')
        if k=='Rin':
            q.a(.005,steel(.171,1031),.471);q.a(.075,bolt(.081,361),.58);q.a(.11,bolt(.082,624),.459)
            gliss(q,.062,[62,69,74],.069,.343,'Breaker')
        finish(q,'工坊',title+'的树',.407,.172,.114,83)
    for k,name,d,pitches,inst in [
        ('TreeCombo','连段线',.145,[67,72],'Chop'),('TreePower','压场线',.166,[55,48],'Gate'),('TreeFinal','终场线',.167,[72,79],'Chime'),
        ('TreeNode','换格',.064,[72],'Palm'),('TreeUnlock','买下节点',.352,[60,67,72],'Harp'),
        ('TreeLevel','属性升二级',.291,[67,72,76],'Refract'),('TreeMax','属性满级',.422,[67,72,76,79],'Chime'),
        ('TreeEquip','装上替招',.211,[60,72],'Relay'),('TreeRestore','恢复原招',.211,[72,60],'Relay'),
        ('TreeUltimate','解锁全屏终场',.641,[60,63,67,72,79],'Horn'),
        ('DiscPreview','预览下级',.112,[74,77],'Palm'),('DiscLevel','唱片升二级',.396,[65,72,77],'Pan'),
        ('DiscMax','唱片满级',.561,[65,72,77,81,84],'Pan')]:
        q=Cue(k,d);inc=.59*d/len(pitches)
        q.a(.001,bolt(min(.089,d-.002),538 if 'Tree' in k else 416),.308)
        gliss(q,.009,pitches,inc,.56,inst,min(.218,d*.485),.31)
        if k in ('TreeEquip','TreeRestore'):
            q.a(.028,drag(.149,377,2678,k=='TreeRestore'),.293,pan(.149,.461 if k=='TreeEquip' else -.461))
            q.a(.119,bolt(.082,418),.611)
        if k in ('TreeUltimate','TreeMax','DiscMax'):
            q.a(.017,skin(.319,119),.439);q.a(.183,grit(.161,14),.176)
            gliss(q,d*.41,[72,79,84],d*.084,.214,'Chime',d*.327)
        if k.startswith('Disc'):q.a(.002,wheel(d*.85,.53,1.31),.326)
        finish(q,'工坊' if k.startswith('Tree') else '唱片升级',name,.274 if d<.12 else .437,.169,.069,74)
def make():
    rows=[]
    for i in range(1,44):
        if i>=32:proc(i)
        addon(i)
        rows.append(dict(index=i,name=press[i]['name'],normal=normal(i),tier3=master(i),identity=press[i]['finisher'],gesture=heads[i-1]))
    tab(ROOT/'唱片分声.csv',rows)
    roomfx();close('records')
if __name__=='__main__':make()
