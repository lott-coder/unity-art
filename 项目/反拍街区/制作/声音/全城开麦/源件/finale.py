"""Two distinct station takeovers: a hanging interruption and the last broadcast."""
from score import *
def close(d):
    if d.key=='DropExit':
        # TourRebroadcast is 1.46 s and a fast page swap can occur after 61 ticks.
        # Expose the interrupted ident and unresolved interval before 0.94 s.
        d.drum(0,0,'SubKick',.93);d.drum(0,0,'Snare',.65);d.drum(0,0,'Crash',.156,.41)
        for s,m,l in [(0,72,1.61),(1.87,68,1.26)]:
            d.note(0,s,'Bari',m-12,l,.255,-.16)
            d.note(0,s,'Wire',m,l,.163,.25)
        d.note(0,0,'Reese',29,3.35,.431)
        d.chord(0,0,'Stab',CH[29],3.18,.129)
        d.cut(0,3.12,1.22,1.37,.32,.34);d.cut(0,4.32,.81,-1.54,-.21,.25)
        d.add(.53,tuner(.198),.273,-.17);d.add(.619,dust(.73),.128)
        d.drum(0,5.12,'SubKick',.719)
        d.note(0,5.12,'Reese',36,2.09,.39,0,.059,0,24)
        d.chord(0,5.12,'Keys',[52,58,61,67],1.86,.163)
        for s,m in [(5.12,72),(5.89,73),(6.36,64)]:
            d.note(0,s,'Glass',m,.85,.194,.14,.25)
        t=ts(len(d.buf)/R);fall=interp(t,0,1,.842,1,.976,.029,1.246,.015,1.422,0)
        d.buf*=fall[:,None];d.wet*=.075*fall[:,None]
        return
    # Return the on-air ident in the first 1.5 sec, then answer it in brass and street choir.
    roots=[29,37,32,39,34,32,37,36,29,37,39,29]
    d.swing=.119
    d.add(0,tuner(.39),.23,-.19)
    d.add(0,dust(2),.19,.1)
    for b,m in enumerate(roots):
        ch=CH[m] if b!=11 else [53,57,60,62,67]
        if b<11:
            breakbeat(d,b,.9)
            if b in (3,7):scratch(d,b,.24)
            for s in (3,6,10,15):d.drum(b,s,'Conga',.183,.36)
            for s,p,l in [(0,m,5.23),(6,m+12,1.32),(8,m,2.39),(11,m+7,1.31),(14,m+12,1.58)]:
                d.note(b,s,'Fret',p,l,.36,0,.03,.02)
            for s in (0,6,11):d.chord(b,s,'Keys',ch,4.68,.133,-.21)
            for s in (3,9,14):d.chord(b,s,'Stab',ch,1.31,.095,.21)
            melody=HOOK[[0,2,1,3,5,4,6,7,0,2,3][b]]
            for s,p,l in melody:
                d.note(b,s,'Horn' if b<4 or b>=8 else 'Pan',p,l,.21,-.16,.28)
                d.note(b,s,'Vox',p-12,l,.241,.29,.41,.027)
            if b in (0,4,8):d.drum(b,0,'Crash',.201,-.36)
            if b%2:
                for s,p in [(2,0),(5,1),(9,2),(14,3)]:
                    d.note(b,s,'Glass',ch[p]+12,1.76,.134,.41,.37)
            if b in (4,7,9):d.chord(b,0,'Pad',ch,16,.101)
        else:
            d.drum(b,0,'SubKick',1);d.drum(b,0,'Snare',.72);d.drum(b,0,'Crash',.26,.34)
            d.note(b,0,'Bass',m,10,.452)
            for k,g in [('Horn',.101),('Keys',.157),('Vox',.098)]:d.chord(b,0,k,ch,8.47,g,-.02,.39)
            for s,p in [(0,65),(2,69),(4,72),(6,77)]:
                d.note(b,s,'Pan',p,5,.193,.16,.53)
            d.cut(b,9,1.86,-.71,-.18,.139)
    t=ts(len(d.buf)/R)
    a=interp(t,0,.12,.24,.13,.45,.47,.61,1)
    d.buf=d.buf*a[:,None]+flt(d.buf.mean(1),275,3250)[:,None]*(1-a[:,None])*1.12

