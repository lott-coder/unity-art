from audition import *
def run():
    logs={};reel=[]
    for old in [True,False]:
        rows=[]
        for i,w in enumerate(['Rush','Hammer','Wave','Track','Quake','Second']):
            a=blank(.46);put(a,.013,load('Warn'+w),.78)
            b=bed(.46,i>=3,[4,6.7,11.33,4.11,11.41,15.46][i])
            for k in ['Hammer','AirHammer','Scoop','RushPunch','Jab','Sweep']:
                for outcome in ['KO','Interrupt']:
                    u=b.copy()
                    mix(u,[(.026,k,.67 if k in ['Hammer','AirHammer'] else .58),(.026,'ProcBreak',.3),(.026,'RankS',.42)])
                    put(u,.026,load(outcome,old),.43)
                    rows.append(dict(warning=w,hit=k,result=outcome,peak=tp(a+u),**signalmargin(a,u,.013)))
                    if (w,k,outcome) in [('Quake','Hammer','KO'),('Hammer','Scoop','Interrupt')]:
                        reel.append((a+u)*env(ts(.46),.004,.053)[:,None]);reel.append(blank(.2))
        print('original' if old else 'adjusted',len(rows),round(max(t['peak'] for t in rows),3),round(min(t['mono_1.5_4k'] for t in rows),3),sum(t['peak']>0 for t in rows))
        logs['old' if old else 'final']=rows
    saveclip('打断与击倒前后',roll(reel))
    (V2/'结果音同拍.json').write_text(json.dumps(logs,indent=2),encoding='utf8')
if __name__=='__main__':run()
