"""Freeze gameplay gains while comparing the original Proc + Vinyl path to the added numeric receipt."""
from audition import *
from basic import names
def test():
    logs=[]
    for i,k in names().items():
        for q,v in [(k,.30),(normal(i),.27)]:
            for g in groups:
                for j,pos in enumerate([8.93,33.86,70.63]):
                    hit=['RBladeFull','RBridgeGun','RBuoy','ABorer','AMeteor','AFracture','MReel','MSteal','MComet','Dodge','MStars3Sweet','RankS'][i-32]
                    t=.106
                    x=full(g,.571,pos+i*.17)
                    seq=[(t,q,v),(t,master(i),.24),(t,hit,.67 if i not in (41,42,43) else .65 if i==42 else .42)]
                    if i!=43:seq.append((t,'RankS',.42))
                    if i in (33,34):seq.append((t,'GunVolley',.26))
                    if i in (34,38):seq.append((t,'Launch',.45))
                    mix(x,seq)
                    alert=[key for key,(_,r,*a) in haz.items() if r==g][j]
                    warn=mix(blank(.571),[(t,'Warn'+alert,.7)])
                    logs.append(dict(id=i,base=q,volume=v,layer=master(i),action=hit,warning=alert,peak=tp(x+warn),**signalmargin(warn,x,t)))
    tab(ROOT/'新增盘双路径.csv',logs)
    print(len(logs),max(logs,key=lambda row:row['peak']),min(logs,key=lambda row:row['mono_1.5_4k']))
if __name__=='__main__':test()
