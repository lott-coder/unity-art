"""Mixer gain snapshot. Synthetic test inputs, not output captured from a Unity player."""
from probe import *
def rerun():
    rows=[]
    for i,(group,k) in enumerate([('Tide','Hook'),('Sky','Cut'),('Anchor','AnchorHook'),('Anchor','AnchorSlam'),('Twin','TwinCut'),('Twin','TwinWave'),('Merge','Cut'),('Merge','Hook'),('Zero','ZeroRush'),('Zero','ZeroRing'),('Zero','ZeroCut'),('Zero','ZeroReturn')]):
        for j,(strike,level,extras) in enumerate([('Hammer',.67,['ProcAmplifier']),('DriveCharge',.67,['ProcAmplifier','ProcOverload']),('BatPerfect',.67,['ProcAmplifier']),('BatBeat',.58,['ProcSustain','ProcAmplifier','Launch']),('BatJab',.58,['ProcAmplifier']),('BatReturn',.58,['ProcReturnTicket','ProcLowCut','ProcAmplifier','Launch']),('BatO3',.58,[]),('DriveO3',.58,[])]):
            bg=bed(group,.32,(i*5.98+j*.76)%70)
            s=mix(blank(.32),[(.028,'Warn'+k,.78)])
            for offset in (-.013,0,.013,.049):
                at=.028+offset
                main=mix(bg.copy(),[(at,strike,level),(at,'RankS',.42)]+[(at,p,.45 if p=='Launch' else .30) for p in extras])
                v=s+main
                rows.append(dict(where=group,warn=k,hit=strike,offset=offset,peak=tp(v),**signalmargin(s,main,.028)))
    write('程序电平模拟',rows)
    print(len(rows),'over',sum(r['peak']>0 for r in rows),'max',max(rows,key=lambda r:r['peak']),'min',min(r['mono_1.5_4k'] for r in rows))
if __name__=='__main__':rerun()

