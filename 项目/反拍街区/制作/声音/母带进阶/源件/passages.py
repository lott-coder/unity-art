"""Simulate full sequences and participant-only holds at two positions on each score."""
from audition import *
def play():
    sheet=catalog('action');res=[];stops=[]
    for k,(name,points,d) in acts.items():
        for wp in (['Blade','Gun'] if k.startswith('R') else ['']):
            for sweet in ([True,False] if k in windows else [False]):
                for pause in [False,True]:
                    held=[sheet[k+str(i)]['stop'] for i in range(1,len(points)+1)]
                    def wall(t):return (t+sum(v for at,v in zip(points,held) if at<t and pause))/60
                    seq=[(wall(round(t*60)),q,v) for t,q,v in final(k,sweet,wp)]
                    expected=[(wall(t),k+str(i)) for i,t in enumerate(points,1)]
                    for t,p in expected:assert any(a==t and q.startswith(p) for a,q,v in seq)
                    assert abs(seq[-1][0]+len(snd(seq[-1][1]))/R-wall(d))<.00003
                    assert all(not any(q.startswith(k+str(j)) for j in range(1,6)) for _,q,_ in final(k,sweet,wp,True))
                    stops.append(dict(move=k,weapon=wp,perfect=sweet,pause=pause,hits=' '.join(str(round(t*60)) for t,_ in expected),release=round(seq[-1][0]*60),end=round(wall(d)*60)))
                    last=wall(points[-1])
                    seq+=add(last,receipt(42))+[(last,'RankS',.42),(last,'Launch',.45)]
                    for g in groups:
                        for pos in (13.22,47.981):
                            bg=full(g,2.5,pos)
                            x=mix(bg,add(.08,seq))
                            for danger in [k0 for k0,(_,r,*a) in haz.items() if r==g]:
                                for at in [points[0],points[-1]]:
                                    t=wall(at)+.08;y=mix(blank(2.5),[(t,'Warn'+danger,.7)])
                                    res.append(dict(move=k,weapon=wp,perfect=sweet,pause=pause,phase=at,pos=pos,danger=danger,peak=tp(x+y),**signalmargin(y,x,t)))
    tab(ROOT/'整招叠听.csv',res);tab(ROOT/'局部停帧.csv',stops)
    print('all',len(res),'max',max(res,key=lambda r:r['peak']),'min',min(res,key=lambda r:r['mono_1.5_4k']))
def impact_sweep():
    sheet=catalog('action')
    out=[]
    routes={'AFracture':37,'ABorer':35,'AQuake':10,'AMeteor':36,'MReel':38,'MSteal':39,'MArc':14,'MArcFull':14,'MComet':40,'RBuoy':34,
            'RChaseBlade':18,'RChaseGun':18,'RBridgeBlade':33,'RBridgeGun':33,'RSiegeBlade':31,'RSiegeGun':31,'RGunFull':32,'RBladeFull':32}
    for j,(k,i) in enumerate(routes.items()):
        for sweet in ([True,False] if k=='MArcFull' else [False]):
            t=moves[k][1]/60+.06
            seq=add(.06,[(s,q,.67 if q in desc and sheet[k]['heavy'] else v) for s,q,v in form(k,sweet)])
            seq+=add(t,receipt(i))+[(t,'RankS',.42)]
            if k in ('MArcFull','RBuoy','MReel','AQuake'):seq+=[(t,'Launch',.45)]
            for g in groups:
                for pos in (11.2,27.8,51.2):
                    x=mix(full(g,.825,pos+j*.449),seq)
                    for key in [q for q,(_,r,*a) in haz.items() if r==g]:
                        y=mix(blank(.825),[(t,'Warn'+key,.7)])
                        out.append(dict(move=k,perfect=sweet,pos=pos,disc=i,danger=key,peak=tp(x+y),**signalmargin(y,x,t)))
    tab(ROOT/'替招同拍.csv',out)
    print('all',len(out),'max',max(out,key=lambda r:r['peak']),'min',min(out,key=lambda r:r['mono_1.5_4k']))
if __name__=='__main__':impact_sweep();play()
