"""Overload probes. Fixed geometry, probe one variable per take."""
from audition import *
def check():
    results={}
    for mode,count in [('three',3),('shared',3)]:
        table=[]
        for i,w in enumerate(['Rush','Hammer','Wave','Track','Quake','Second']):
            a=blank(.32);put(a,.013,load('Warn'+w),.78)
            b=bed(.32,i>=3,[4,6.7,11.33,4.11,11.41,15.46][i])
            for k in ['Hammer','Break','Scoop','DropBreak']:
                u=b.copy();g=.30 if mode=='three' else .30/np.sqrt(count)
                mix(u,[(.026,k,.67 if k=='Hammer' else .58),(.026,'ProcEcho',g),(.026,'ProcBreak',g),(.026,'ProcAir',g),(.026,'RankS',.42)])
                table.append(dict(warning=w,contact=k,peak=tp(a+u),**signalmargin(a,u,.013)))
        results[mode]=table
        print(mode,len(table),max(x['peak'] for x in table),min(x['mono_1.5_4k'] for x in table))
    # Isolate the scoop movement and the new heavy attack in the same final mix.
    a,b=blank(1.84),blank(1.84)
    same=bed(1.84,False,2.56)
    mix(same,[(.042,'Jab',.58),(.238,'Elbow',.58),(.356,'SwingHammer',.42),(.589,'ProcAir',.3),(.589,'RankS',.42),
        (.857,'Slide',.48),(.98,'SwingRush',.38),(1.08,'RushPunch',.58),(1.29,'Jab2',.58)])
    warn=blank(1.84);mix(warn,[(.576,'WarnHammer',.78),(.576+49/60,'FireHammer',.52)])
    original=sf.read(V2/'调整前/Hammer.wav')[0];current=load('Hammer')
    put(a,.589,original,.67);put(b,.589,current,.67)
    results['ab']=[signalmargin(warn,same+y,.576) for y in [a,b]]
    window=env(ts(1.84),.013,.095)[:,None]
    saveclip('低音墙预告前后',roll([(same+warn+y)*window for y in [a,b]]))
    (V2/'三组同时触发.json').write_text(json.dumps(results,indent=2),encoding='utf8')
if __name__=='__main__':check()
