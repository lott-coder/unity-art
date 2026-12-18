"""Compact ordinary procs used by BattleMix's established 'Proc' + Vinyl event path at .30."""
from records import *
def names():
    src=ROOTGAME/'Assets/Backbeat/Adventure/Records/Vinyl.cs'
    return {int(b)+1:'Proc'+name for name,b in re.findall(r'(\w+) = 1L? << (\d+)',src.read_text('utf-8-sig')) if int(b)>30}
def make():
    for i,k in names().items():
        d=.162 if i in (36,42,43) else .128
        q=Cue(k,d)
        if i==32:
            q.a(0,steel(.112,924,.04),.61);q.a(.027,bolt(.078,520),.421)
        elif i==33:
            q.a(.003,drag(.117,3280,662,True),.52,pan(.117,.38));q.a(0,steel(.083,741,.026),.41)
        elif i==34:
            q.a(.002,can(.086,616),.48);q.a(.028,grit(.085,8),.327)
        elif i==35:
            q.a(0,wheel(.114,1.29,.154),.616);q.a(.02,airy(.084,2138,446),.334)
        elif i==36:
            q.a(.004,skin(.144,131),.59);q.a(.015,swoop(.115,136,72,.003,.044),.421)
        elif i==37:
            q.a(0,grit(.112,10),.48);q.a(.003,rasp(.097,176,524,.021),.452)
        elif i==38:
            q.a(0,pole(.089,1.28,.65),.593);q.a(.034,grit(.074,7),.281)
        elif i==39:
            q.a(0,harp(.121,784),.614);q.a(.006,drag(.102,559,3522),.302)
        elif i==40:
            q.a(0,harp(.11,659),.588);q.a(.031,pole(.067,.924,.71),.49,.17)
        elif i==41:
            q.a(0,rubber(.072,423,874),.51);dots(q,.009,[587,880],.043,.492,.068)
        elif i==42:
            q.a(0,rind(.153,89),.716);q.a(.02,grit(.112,8),.32)
        elif i==43:
            q.a(.002,skin(.131,142),.557);q.a(.038,live('Drip',76,.102),.438)
        if i==40:q.x*=-1  # Preserve stereo image and release the MComet/whale peak.
        q.x*=env(ts(d),.0002,.026)[:,None]
        finish(q,'常规盘声',press[i]['name']+' · 短版',.312,.531,.036,60)
    close('basic')
if __name__=='__main__':make()
