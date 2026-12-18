"""Test coincident muzzle, body, disc and danger sounds after Cue.Discharge was introduced."""
from show import *
def check():
    clips=[]
    for i,(k,muzzle,v,gifts) in enumerate([('GunJ','GunShot',.58,[]),('GunJJ','GunShot',.58,[]),
        ('GunLift','GunShot',.58,['Launch']),('GunU','GunVolley',.65,['ProcSheath']),('GunDash','GunShot',.58,[]),
        ('GunAirJ','GunShot',.58,[]),('GunAirJJ','GunShot',.58,[]),('GunAirU','GunVolley',.65,[]),
        ('GunLU','GunVolley',.58,['ProcStreetSweep']),('GunReturn','GunVolley',.58,['ProcQuickClip','ProcTracer','Launch'])]):
        for h in moves:
            for pos in (0,1,2):
                bg=along('Helio' if h.startswith('Helio') else ['Skyrail','Dawn','Carnival'][pos],.4,[0,14.598,77.263][pos]+i*.71)
                at=.097
                if k=='GunReturn':mix(bg,[(at-4/60,'ToGun',.44)])
                mix(bg,[(at,k,v),(at,'RankS',.42)]+[(at,t,.45 if t=='Launch' else .3) for t in gifts])
                pre=mix(blank(.4),[(at,'Warn'+h,.70)])
                muzzle_sig=mix(blank(.4),[(at,muzzle,1)])
                for gain in [.26,.22,.18]:
                    y=bg+muzzle_sig*gain
                    clips.append(dict(key=k,warning=h,pos=pos,muzzle=muzzle,gain=gain,peak=tp(y+pre),**signalmargin(pre,y,at)))
    csvout('枪口同帧',clips)
    for gain in [.26,.22,.18]:
        a=[q for q in clips if q['gain']==gain]
        print(gain,len(a),max(a,key=lambda r:r['peak']),min(r['mono_1.5_4k'] for r in a))
if __name__=='__main__':check()
