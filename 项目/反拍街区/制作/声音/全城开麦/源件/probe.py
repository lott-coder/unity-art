from threat import *
from city import groups,layers,music
from listen import signalmargin,tp
from compare import shape
from functools import lru_cache
import csv,json
def write(name,data):
    with (HOME/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
def jsonout(name,data):
    (HOME/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
def clip(k,d,start=0):
    for folder in (OUT,HOME.parent/'二版'/'母版',WAV):
        p=folder/(k+'.wav')
        if p.exists():break
    return sf.read(p,start=n(start),frames=n(d),always_2d=True)[0]
@lru_cache(None)
def sfx(k):return load(k)
def mix(x,seq):
    for at,k,g in seq:put(x,at,sfx(k) if isinstance(k,str) else k,g)
    return x
def bed(name,d,start=0):
    return sum(clip(name+l,d,start) for l in layers)*.54
def roll(label,x):
    gain=min(1,.834/abs(x).max())
    save(AUD/(label+'.wav'),x*gain)
    print(label,len(x)/R,'peak',round(dB(abs(x).max()),2),'gain',round(gain,4))
def probe():
    rows=[]
    for i,k in enumerate([*calls,'Rush','Hammer','Wave','Track','Quake','Second']):
        bg=bed(['Tide','Sky','Anchor','Anchor','Twin','Twin','Zero','Zero','Zero','Zero','Merge','Merge','Sky','Merge','Tide','Zero'][i],.322,[4,6.7,11.33,18.11,11.41,15.46,1.7,3.84][i%8])
        a=mix(blank(.322),[(.013,'Warn'+k,.78)])
        for impact,gain in [('BatPerfect',.63),('DriveCharge',.63),('BatO3',.62),('DriveO3',.62),('Hammer',.67),('Break',.58),('ZeroBreak',.55)]:
            b=bg.copy()
            mix(b,[(.026,impact,gain),(.026,'ProcSustain',.155),(.026,'ProcBarricade',.155),(.026,'ProcAmplifier',.155),(.026,'RankS',.42)])
            rows.append(dict(warn=k,contact=impact,peak_dBTP=round(float(tp(a+b)),3),**signalmargin(a,b,.013)))
    write('预警并发',rows)
    print('worst',min(rows,key=lambda r:r['mono_1.5_4k']),max(rows,key=lambda r:r['peak_dBTP']))
    for k in calls:
        data=[r for r in rows if r['warn']==k];print(k,round(min(r['mono_1.5_4k'] for r in data),2),round(max(r['peak_dBTP'] for r in data),2))
    for k in ('Jab','BatJab','BatSwing','BatCharge','BatPerfect','BatBeat','BeatOpen','BeatClose'):
        v=shape(load(k));print(k,v['T95_ms'],[round(s,2) for s in v['bands_db']])
if __name__=='__main__':probe()
