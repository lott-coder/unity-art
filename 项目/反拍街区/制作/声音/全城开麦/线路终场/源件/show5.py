"""Local station reel and mixer; chained examples are explicit lists of callbacks."""
from check5 import *
from desk import encode
from functools import lru_cache
host={'Surge':'怒潮','Prism':'折光'}
names=dict(zip(ev,['破堤鼓','回灌','双曝','横裁','纵裁']))
cue={'Intro':'登场','Hit':'实打','Break':'破势','Gap':'假停','Phase':'半血','Down':'落败'}
levels={'Intro':.45,'Hit':.5,'Break':.58,'Gap':.48,'Phase':.46,'Down':.49}
def shift(t,seq):return [(t+at,k,v) for at,k,v in seq]
def attack(k,hit=False):
    release=ev[k][0]/60
    row=[(0,'Warn'+k,.7),(release,'Fire'+k,.48)]
    if hit:row.append((release+(21/60 if k=='SurgeRoll' else .004),('Surge' if k.startswith('Surge') else 'Prism')+'Hit',.50))
    return row
def second(nm):
    first,last=('SurgeRoll','SurgeFlood') if nm=='Surge' else ('PrismRow','PrismColumn')
    rules={r['id']:r['value'] for r in config('mix')}
    active=ev[first][1]
    if nm=='Surge':
        # Example locks at the spawn position, the second wave exits before the maximum.
        pos=next(r['x'] for r in config('lineup') if r['segment']==1401)
        active=min(active,int(np.ceil((8.1+abs(pos)+rules['RollHalf'])*60/rules['RollSpeed'])))
    gap=(ev[first][0]+active)/60
    return attack(first)+[(gap,nm+'Gap',.48)]+shift(gap+rules['GateFollow']/60,attack(last))
def broken(g,down=False):
    k='SurgeFlood' if g=='Surge' else 'PrismPair'
    return [(0,'Warn'+k,.7),(.291,'Hammer',.67),(.291,g+'Down',.49)] if down else [(0,'Warn'+k,.7),(.291,g+'Break',.58),(.562,'BatCharge',.67),(.927,'FlyWall',.5)]
def build_actions():
    m={names[k]+' · 闪过':attack(k) for k in ev}
    m.update({names[k]+' · 打实':attack(k,True) for k in ev})
    m.update({'低浪接回灌':second('Surge'),'横裁接纵裁':second('Prism'),'怒潮破势弹墙':broken('Surge'),'折光破势弹墙':broken('Prism'),'落败收招':broken('Prism',True)})
    return m
def interrupted(d,seq):
    # The actual warning voice is interruptible. Manual test applies a 4 ms release.
    x=blank(d)
    for at,k,g in seq:
        y=small(k)
        if k.startswith('Warn') and len(seq)>1 and seq[1][1].endswith(('Hammer','Break')):
            y=y[:n(seq[1][0])];y=y*env(ts(len(y)/R),.00001,.004)[:,None]
        put(x,at,y,g)
    return x
def store(label,x):
    scale=min(1,.846/abs(x).max());save(P5/(label+'.wav'),x*scale)
    print(label,len(x)/R,round(dB(abs(x).max()),2),'gain',scale)
def show():
    y=blank(48)
    marks={}
    for i,g in enumerate(scores):
        at=i*24;dur=23.78
        t=ts(dur)
        z=blank(dur)
        for j,layer in enumerate(layers):
            vol=.54 if j==0 else .54*np.clip((t-(3.11 if j==1 else 9.77))/1.35,0,1)
            z+=sf.read(W5/(g+layer+'.wav'),frames=n(dur))[0]*np.broadcast_to(vol,t.shape)[:,None]
        z*=interp(t,0,0,.025,1,21.92,1,22.43,0)[:,None]
        seq=[(0,'Sluice' if not i else 'Spire',.35),(.063,g+'Intro',.45),(4.48,'Jab',.58),(4.67,'Elbow',.58),(4.87,'HammerArmor',.54),
             (8.36,'Hammer',.67),(8.72,'ProcAmplifier',.3),(9.77,g+'Phase',.46),
             (17.93,'BatJab',.55),(18.21,'BatBack',.58),(18.53,'BatBeat',.58),(18.53,'Launch',.45),(18.53,'ProcSustain',.3),
             (21.87,'BatPerfect',.67),(21.87,g+'Down',.49),(22.82,'Clear',.47)]
        if i==0:
            seq+=shift(1.65,attack('SurgeRoll',True))+shift(6.33,attack('SurgeFlood'))+shift(10.81,second(g))
        else:
            seq+=shift(1.65,attack('PrismPair',True))+shift(6.33,attack('PrismRow'))+shift(10.81,second(g))
        marks[g]=sorted(seq+shift(15.22,broken(g)))
        mix(z,seq)
        put(z,15.22,interrupted(1.63,broken(g)))
        put(y,at,z*env(t,.0001,.112)[:,None])
    store('两线决战',y)
    report('混剪时点',marks)
    x=blank(10)
    for i,k in enumerate(ev):mix(x,shift(i*2,attack(k)))
    store('五招预告与释放',x)
    x=blank(6.94);mix(x,second('Surge')+shift(3.83,second('Prism')))
    store('两种追加',x)
    x=blank(5.86)
    for i,g in enumerate(scores):
        put(x,i*2.93,interrupted(1.421,broken(g)))
        put(x,i*2.93+1.47,interrupted(1.405,broken(g,True)))
    store('破势与打断',x)
    parts=[]
    for k,j,i,offset,atk,gain,ext in [('SurgeRoll',4,0,0,'BatReturn',.58,['ProcReturnTicket','ProcLowCut','ProcAmplifier','Launch']),
                                        ('SurgeFlood',0,1,58.68,'Hammer',.67,['ProcAmplifier'])]:
        bg=bed('Surge',1.58,offset+i*.79+j*.41-.149)
        at=.189 if k=='SurgeRoll' else .176
        mix(bg,[(at,atk,gain),(at,'RankS',.42)]+[(at,e,.45 if e=='Launch' else .30) for e in ext])
        for p in (P5/'修订前',W5):
            q=bg.copy();put(q,.189,sf.read(p/('Warn'+k+'.wav'))[0],.7)
            parts.append(q*env(ts(1.58),.021,.127)[:,None])
    store('怒潮预告前后',np.concatenate(parts))
    report('试听事件',build_actions())
def app():
    labels={'试听剪辑':[(k,k) for k in ['两线决战','五招预告与释放','两种追加','破势与打断','怒潮预告前后']],
        '危险':[(p+k,names[k]+s) for k in ev for p,s in [('Warn','预告'),('Fire','出手')]],
        '怒潮':[('Sluice','泄洪音闸')]+[('Surge'+k,v) for k,v in cue.items()],
        '折光':[('Spire','云上棱塔')]+[('Prism'+k,v) for k,v in cue.items()]}
    assert keys==set(k for group in list(labels.values())[1:] for k,_ in group)|set(beds)
    info={k:[label+' '+k.upper(),*scores[k]] for k,label in host.items()}
    m=build_actions()
    bank={k:encode(W5/(k+'.wav')) for k in sorted(keys)}
    bank.update({k:encode(P5/(k+'.wav')) for k,_ in labels['试听剪辑']})
    originals={k for seq in m.values() for _,k,_ in seq}-keys
    for k in originals:
        bank[k]=encode(base/(k+'.wav'))
    s=(HERE.parent/'源件/city.html').read_text('utf8')
    s=s.replace('全城开麦','两线决战').replace('90 秒巡演混剪','48 秒决战混剪').replace('ON AIR × CITY LIVE','STAGE 05 / ROUTE BOSS')
    s=s.replace('反拍街区　地下电台','反拍街区　线路终场').replace('切换战区','选择首领').replace('按动作试听','预告、出手与命中')
    s=re.sub(r'可叠在战斗曲上试听。.*?</p>','切换底轨与满层，比较相同预告。闪过只听出手，打实才响受击。半血的第二次预警另起。扇面双曝只结算一次。</p>',s)
    s=re.sub(r'<footer>.*?</footer>','<footer>第五关 · 先怒潮，24 秒切折光。独立片段按 60 行动帧编排。强制打断示例在 291 ms 停止预告。Esc 全停。</footer>',s)
    s=re.sub('const tips=.*',"const tips={'试听剪辑':'两线决战每段 24 秒。10.81 秒接双招，15.22 秒破势，21.87 秒首领落败。怒潮对照依次是破堤鼓前后、回灌前后。','危险':'横裁听三次等高音，纵裁听上行。双曝两次开扇，合拢只有一下。'}",s)
    s=s.replace('全城开麦 • 巡演','两线决战').replace('两线决战 • 巡演','两线决战')
    s=s.replace('const end=Math.max(','''if(title.includes('弹墙')||title==='落败收招'){
     const first=fx[0],cut=t+.291
     first.g.gain.setValueAtTime(.7,cut-.004);first.g.gain.linearRampToValueAtTime(0,cut);first.s.stop(cut)
 }
 const end=Math.max(''')
    s=s.replace('--acid:#d3fc39;--sky:#64eddb','--acid:#b5fc52;--sky:#61eff2')
    for tag,q in [('BANK',bank),('LABELS',labels),('MOVES',m),('SETS',info)]:
        s=s.replace('___'+tag+'___',json.dumps(q,ensure_ascii=False,separators=(',',':')))
    (HERE/'线路终场试听台.html').write_text(s,encoding='utf8')
    print('clips',len(bank),originals)
if __name__=='__main__':show();app()
