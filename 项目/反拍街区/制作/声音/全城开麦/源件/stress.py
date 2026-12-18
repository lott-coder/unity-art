"""Fixed combinations of plausible independent sources. Does not model a runtime limiter."""
from probe import *
from reel import combos
def sweep():
    cases=[]
    sources=[('Hook','Cut'),('Hook','Wave'),('Cut','Rush'),('Hammer','Hook'),('AnchorSlam','Cut'),('AnchorHook','Wave'),('TwinCut','Hook'),('TwinWave','Cut'),('ZeroRush','Hook'),('ZeroRing','Cut'),('ZeroCut','Wave'),('ZeroReturn','Rush')]
    for i,(k,j) in enumerate(sources):
        name=['Tide','Merge','Sky','Merge','Anchor','Anchor','Twin','Twin','Zero','Zero','Zero','Zero'][i]
        bg=bed(name,.58,[4,6.7,11.33,4.11,11.41,15.46][i%6])
        for gap in (0,.037,.123):
            s=mix(blank(.58),[(.027,'Warn'+k,.78)])
            t=mix(blank(.58),[(.027+gap,'Warn'+j,.78)])
            for strike,level in [('Hammer',.67),('DriveO3',.62),('BatPerfect',.63),('BatO3',.62)]:
                for offset in (-.013,.013,.049):
                    at=.027+gap+offset
                    main=mix(bg.copy(),[(at,strike,level),(at,'ProcAmplifier',.19),(at,'ProcBarricade',.19),(at,'RankS',.42)])
                    v=s+t+main
                    a=signalmargin(s,main,.027)['mono_1.5_4k']
                    b=signalmargin(t,main,.027+gap)['mono_1.5_4k']
                    cases.append(dict(first=k,second=j,gap=gap,hit=strike,offset=offset,peak=tp(v),warn1_vs_nonwarning=a,warn2_vs_nonwarning=b))
    write('双预警压力',cases)
    print(len(cases),'over',sum(x['peak']>0 for x in cases),'max',max(cases,key=lambda r:r['peak']),'min',min(min(x['warn1_vs_nonwarning'],x['warn2_vs_nonwarning']) for x in cases))
    for scale in [.95,.9,.85,.8,.75,.7]:
        print(scale,max(x['peak'] for x in cases)+dB(scale))
if __name__=='__main__':sweep()
def real():
    rows=[]
    for i,(group,k) in enumerate([('Tide','Hook'),('Sky','Cut'),('Anchor','AnchorHook'),('Anchor','AnchorSlam'),('Twin','TwinCut'),('Twin','TwinWave'),('Merge','Cut'),('Merge','Hook'),('Zero','ZeroRush'),('Zero','ZeroRing'),('Zero','ZeroCut'),('Zero','ZeroReturn')]):
        for j,(strike,level,extras) in enumerate([('Hammer',.67,['ProcAmplifier']),('DriveCharge',.63,['ProcOverload','ProcAmplifier']),('BatPerfect',.63,['ProcAmplifier','ProcSustain']),('BatBeat',.61,['ProcSustain','ProcAmplifier']),('BatJab',.55,['ProcAmplifier']),('BatReturn',.58,['ProcReturnTicket','ProcLowCut','ProcAmplifier']),('BatO3',.62,[]),('DriveO3',.62,[]) ]):
            bg=bed(group,.32,(i*5.98+j*.76)%70)
            s=mix(blank(.32),[(.028,'Warn'+k,.78)])
            for offset in (-.013,0,.013,.049):
                at=.028+offset
                main=mix(bg.copy(),[(at,strike,level),(at,'RankS',.42)]+[(at,p,.27/np.sqrt(len(extras))) for p in extras])
                v=s+main
                rows.append(dict(where=group,warn=k,hit=strike,offset=offset,peak=tp(v),**signalmargin(s,main,.028)))
    write('多时差复查',rows)
    print(len(rows),'over',sum(r['peak']>0 for r in rows),'max',max(rows,key=lambda r:r['peak']),'min',min(r['mono_1.5_4k'] for r in rows))
if __name__=='__main__':real()
