"""Print an offline broadcast, cancellation probes and the self-contained listening desk."""
from check7 import *
import base64
from desk import encode as ogg
def encode(p):
    return base64.b64encode(p.read_bytes()).decode() if sf.info(p).frames<=48000*3 else ogg(p)
import pyloudnorm as pyln
moves={r['id']:(r['windup'],r['active']) for r in config('hazard') if r['id'].startswith('Zero')}
moves['ZeroReturn']=moves['ZeroRush']
rules={r['id']:r['value'] for r in config('mix')}
def shift(t,seq):return [(t+at,k,v) for at,k,v in seq]
def attack(k,hit=False):
    rel=moves[k][0]/60
    seq=[(0,'Warn'+k,.70),(rel,'Fire'+k,.48)]
    if hit:seq.append((rel,k+'Hit' if k in ev else 'CrownHit',.50))
    elif k in ev:seq.append((sum(moves[k])/60,'ZeroEvade',.31))
    return seq
def pair(first='ZeroMute',contact=False):
    gap=sum(moves[first])/60
    rev=first=='ZeroRush'
    cue,delay,last=('ZeroGap','ReverseDelay','ZeroReturn') if rev else ('ZeroCrashGap','ZeroFollow','ZeroCrash')
    return attack(first)+[(gap,cue,.48)]+shift(gap+rules[delay]/60,attack(last,contact))
def cut(k,frame,down=False):
    at=frame/60
    return [(0,k,.48 if k.endswith('Gap') else .70)]+([(at,'Hammer',.67),(at,'CrownDown',.49)] if down else [(at,'CrownBreak',.58)])
def actions():
    return {'禁区 · 走进安全带':attack('ZeroMute'),'禁区 · 命中':attack('ZeroMute',True),'崩拍 · 跳过':attack('ZeroCrash'),'崩拍 · 命中':attack('ZeroCrash',True),'静音柱 · 命中':attack('ZeroCut',True),
        '封场接崩拍':pair(),'穿线再回冲':pair('ZeroRush'),'禁区中破势':cut('WarnZeroMute',27),'间隔中破势':cut('ZeroCrashGap',9),'崩拍中落败':cut('WarnZeroCrash',19,True),
        '打中绝响':[(0,'Jab',.58),(0,'CrownHurt',.24),(.23,'Elbow',.58),(.23,'CrownHurt',.24),(.576,'Hammer',.67),(.576,'CrownHurt',.24)],
        '绝响硬扛':[(0,'HammerArmor',.54)],'破势后弹墙':[(0,'CrownBreak',.58),(.39,'BatPerfect',.67),(.39,'CrownHurt',.24),(.73,'FlyWall',.5)],
        '二形态起手':[(0,'CrownIntro',.39)]+shift(1/60,pair()),'崩拍被打断':cut('WarnZeroCrash',19)}
def interrupt(seq,d=1.54):
    at=seq[1][0]
    x=blank(d);src=small(seq[0][1])[:n(at)].copy()
    src*=env(ts(at),.00001,.004)[:,None]
    put(x,0,src,seq[0][2]);assert not x[n(at):].any()
    return mix(x,seq[1:])
def store(label,x):
    scale=min(1,.838/abs(x).max());save(P7/(label+'.wav'),x*scale)
    print(label,len(x)/R,round(dB(abs(x).max()),2),'gain',scale,flush=True)
def scorepart(y,k,at,end,heat,peak):
    start=at+.14
    t=ts(end-start)
    music=blank(end-start)
    for j,layer in enumerate(layers):
        vol=np.ones_like(t) if j==0 else np.clip((t+start-(heat if j==1 else peak))/1.35,0,1)
        music+=sf.read((W7 if k in sets else base)/(k+layer+'.wav'),frames=len(t))[0]*vol[:,None]*.54
    put(y,start,music*env(t,.0001,.006)[:,None])
def reel():
    y=blank(75)
    a,z,c,win=10,25.4,26.7,46.2
    assert n(c-z)==800*rules['ZeroShift']
    scorepart(y,'Ascent',0,a,3.52,6.2);scorepart(y,'Zero',a,z,14.43,16.04);scorepart(y,'Crown',c,win,c,c)
    seq=[(0,'Summit',.35),(0,'WaveStart',.48),(2.805,'Jab',.58),(3.079,'Elbow',.58),(3.52,'Lift',.58),(4.01,'AirRight',.58),(4.493,'AirSlam',.58),(4.629,'Bounce',.54),
        (6.20,'RankS',.42),(8.28,'GoRight',.46),(a,'ZeroCourt',.49),(a,'ZeroIntro',.45),(12.27,'Jump',.54),(13.13,'Land',.54),
        (14.43,'BatBeat',.58),(14.43,'Launch',.45),(16.04,'ZeroPhase',.46),(18.085,'Slide',.48),(19.78,'Slide',.48),
        (21.164,'ZeroBreak',.58),(21.681,'Hammer',.67),(22.146,'FlyWall',.50),(24.884,'ChargeRelease',.33),
        (z,'BatPerfect',.67),(z,'ZeroMorph',.57),(c,'CrownIntro',.39),(c+2.197,'Jump',.54),(c+2.818,'Land',.54),
        (32.684,'Slide',.48),(39.785,'BatReturn',.58),(39.785,'CrownHurt',.24),(39.785,'ProcReturnTicket',.3),
        (43.65,'CrownBreak',.58),(44.13,'DriveCharge',.67),(44.13,'CrownHurt',.24),(44.619,'FlyWall',.50),
        (win-23/60,'Hammer',.67),(win-23/60,'CrownDown',.49),(win,'CityLive',.72),(win+162/60+.32,'UnfoldWin',.37)]
    seq+=shift(11.6,attack('ZeroRing'))+shift(17.38,pair('ZeroRush'))+shift(c+1/60,pair())
    seq+=shift(29.86,actions()['打中绝响'])+shift(31.95,attack('ZeroCut'))+shift(34.32,pair('ZeroRush'))+shift(40.5,pair(contact=True))
    mix(y,seq)
    seq+=shift(37.61,cut('WarnZeroMute',27));put(y,37.61,interrupt(cut('WarnZeroMute',27)))
    assert len([1 for t,k,_ in seq if k=='CityLive'])==1 and all(t>=win for t,k,_ in seq if k in ['UnfoldWin','CityLive','Win','Clear'])
    report('混剪时点',dict(music=[['Ascent',0.14,a],['Zero',a+.14,z],['Crown',c+.14,win]],events=sorted(seq),cuts=[[38.06,'WarnZeroMute']]))
    store('天井夺台',y);store('破壳换拍',y[n(22.70):n(29.70)]*env(ts(7),.04,.091)[:,None])
    store('终局复播',y[n(45.60):]*env(ts(29.4),.04,.09)[:,None])
def checks():
    x=blank(6.2);mix(x,pair()+shift(3.1,pair(contact=True)))
    store('禁区接崩拍',x)
    q=blank(5.6)
    for i,label in enumerate(['禁区中破势','间隔中破势','崩拍被打断','崩拍中落败']):
        put(q,1.39*i,interrupt(actions()[label],1.39))
    store('四处打断',q)
    at=.212;d=1.436
    bg=bed('Crown',d,.79+4*.41+.04-at)
    mix(bg,[(at,k,v) for k,v in [('BatReturn',.58),('RankS',.42),('CrownHurt',.24),('ProcReturnTicket',.3),('ProcLowCut',.3),('ProcAmplifier',.3),('Launch',.45)]])
    ab=[]
    for p in [P7/'修订前',W7]:
        w=blank(d);put(w,at,sf.read(p/'WarnZeroCrash.wav')[0],.70)
        ab.append((w+bg)*env(ts(d),.023,.093)[:,None])
    store('崩拍泛音前后',np.concatenate(ab))
    store('崩拍单声道前后',np.repeat(np.concatenate(ab).mean(1)[:,None],2,axis=1))
    parts=[];levels={};meter=pyln.Meter(48000)
    for k in ('Surge','Prism','Ascent','Zero','Crown'):
        a=bed(k,9,0)*env(ts(9),.004,.157)[:,None];lv=meter.integrated_loudness(a);a*=db(-20-lv)
        levels[k]=dict(raw=lv,adjusted=meter.integrated_loudness(a),peak=tp(a))
        parts.append(a)
    report('等响对照',levels);store('五段等响',np.concatenate(parts))
    morph=small('ZeroMorph')
    report('换形读数',[dict(fromF=start,untilF=end,full=dB(rms(x)),low=dB(rms(flt(x,35,120)))) for start,end in [(0,15),(15,30),(30,45),(45,68),(68,78)] for x in [morph[start*800:end*800]]])
    rows=[]
    for k in ('ZeroMute','ZeroCrash'):
        w=mix(blank(.81),[(0,'Warn'+k,.70)])
        for g in (0,.14):
            for name,seq in [('new',[(0,'CrownIntro',.39)]),('heavy',[(0,'BatPerfect',.67),(0,'CrownHurt',.24),(0,'RankS',.42)]),('busy',[(0,'CrownIntro',.39),(0,'DriveCharge',.67),(0,'CrownHurt',.24),(0,'RankS',.42),(0,'ProcOverload',.30)])]:
                y=blank(.81);put(y,g,bed('Crown',.81));mix(y,seq)
                rows.append(dict(key=k,scene=name,dsp=g,peak=tp(y+w),**signalmargin(w,y,0)))
    write('起手同场',rows)
    tail=[]
    for t in (0,4,9,14,24,36):
        for stamp in (0,3.02):
            x=blank(5)
            mix(x,[(0,'CrownDown',.49),(0,'BatPerfect',.67),(t/60,'CityLive',.72),(t/60+stamp,'UnfoldWin',.37)])
            tail.append(dict(winFrame=t,stampDelay=stamp,peak=tp(x)))
    write('落败同场',tail)
    print('peak & min',max(r['peak'] for r in rows),min(r['mono_1.5_4k'] for r in rows),'outro',max(r['peak'] for r in tail))
    air=blank(.64);put(air,0,small('ZeroEvade'),.31)
    arm=blank(.64);put(arm,0,small('ZeroCrashGap'),.48)
    w=blank(.64);put(w,.30,small('WarnZeroCrash'),.70)
    gap=air+arm
    assert not gap[n(.3):].any()
    assert not any('Hit' in key for _,key,_ in pair())
    assert [n(t) for t,k,g in pair() if k.startswith(('Warn','Fire'))]==[800*f for f in (0,72,100,148)]
    assert all('ZeroEvade' not in [k for t,k,g in attack(key,True)] for key in ev)
    report('闪过与间隔',dict(air_ms=len(small('ZeroEvade'))/48,gap_ms=len(small('ZeroCrashGap'))/48,
        silentBeforeWarnMs=(n(.30)-len(small('ZeroCrashGap')))/48,bothPeak=tp(gap),monoRmsDelta=dB(rms(air.mean(1)))-dB(rms(arm.mean(1))),
        residualSamples=int(np.count_nonzero(gap[n(.30):])),warnMargin=signalmargin(w,gap+bed('Crown',.64,.84),.3)))
    report('试听事件',actions())
if __name__=='__main__' and 'render' in sys.argv:reel();checks()
def app():
    labels={'试听剪辑':[(k,k) for k in ['天井夺台','破壳换拍','禁区接崩拍','四处打断','终局复播','五段等响','变身退底对照','受击叠声对照','崩拍泛音前后','崩拍单声道前后']],
        '破壳与复播':[('ZeroCourt','零号天井'),('ZeroIntro','静默登场'),('ZeroMorph','装置破壳'),('CrownIntro','绝响登场'),('CrownDown','绝响落败'),('CityLive','原版复播终曲'),('UnfoldWin','胜利压印')],
        '新威胁':[('WarnZeroMute','禁区预告'),('FireZeroMute','高幕落下'),('ZeroMuteHit','禁区实打'),('ZeroCrashGap','接续间隔'),('WarnZeroCrash','崩拍预告'),('FireZeroCrash','地面冲击'),('ZeroCrashHit','崩拍实打'),('ZeroEvade','安全闪过')],
        '绝响反馈':[('CrownHurt','装置受击'),('CrownBreak','破势散架'),('CrownHit','其他招实打')]}
    info={'Ascent':['总台攀升',115.2,48],'Zero':['静默 ZERO',125,64],'Crown':['绝响 ZERO',144,72]}
    m=actions()
    cuts={k:v[1][0] for k,v in m.items() if k in ['禁区中破势','间隔中破势','崩拍中落败','崩拍被打断']}
    clips={k for v in list(labels.values())[1:] for k,_ in v}|{k+l for k in info for l in layers}|{k for seq in m.values() for _,k,_ in seq}
    assert keys<=clips
    bank={k:encode(base/(k+'.wav')) for k in sorted(clips)}
    bank.update({k:encode(P7/(k+'.wav')) for k,_ in labels['试听剪辑']})
    s=(D7.parent/'源件/city.html').read_text('utf8')
    s=s.replace('全城开麦','零号天井').replace('90 秒巡演混剪','75 秒终战混剪').replace('ON AIR × CITY LIVE','07 / ZERO × ZERO').replace('零号天井 • 巡演','天井夺台').replace("solo('零号天井'","solo('天井夺台'")
    s=s.replace('反拍街区　地下电台','反拍街区　天穹总台').replace('切换战区','切换终战配乐').replace('按动作试听','预告、出手与中断')
    s=re.sub(r'可叠在战斗曲上试听。.*?</p>','选择满层后点动作。禁区用高音拉开天幕，崩拍听四声下行。两次预警独立起拍，避开整招才响一声掠风。破势或落败可提前截断预告。</p>',s)
    s=re.sub(r'<footer>.*?</footer>','<footer>第七关 · 短声原版，长曲压缩试听。事件按 60 行动帧编排。音乐可自由叠听，单独测试落败中断不切底曲。完整换曲与结算请听终战混剪。Esc 全停。</footer>',s)
    s=re.sub('const tips=.*',"""const tips={'试听剪辑':'10 秒抵达天井，25.4 秒破壳，26.7 秒绝响起手，46.2 秒全城复播。等响依次为怒潮、折光、攀升、静默与绝响，每段 9 秒。','破壳与复播':'装置破壳共 78 帧。第二条生命耗尽才有落败与复播，压印随胜利页揭晓。','新威胁':'禁区预告 72 帧，释放 10 帧。间隔 18 帧，再给崩拍 48 帧独立预告，释放 10 帧。','绝响反馈':'装置受击和破势对应绝响。其他招实打对应主角受到静音柱或冲刺伤害。'}""",s)
    s=s.replace('const end=Math.max(','''const cuts=___CUTS___
 if(title in cuts){
    const first=fx[0],cut=t+cuts[title]
    first.g.gain.setValueAtTime(a[0][2],cut-.004);first.g.gain.linearRampToValueAtTime(0,cut);first.s.stop(cut)
 }
 const end=Math.max(''')
    s=s.replace('--acid:#d3fc39;--sky:#64eddb','--acid:#cef842;--sky:#5df2ee').replace("content:'B';","content:'Ø';")
    s=s.replace('</style>','''.poster h1{background:var(--acid);padding-right:12px;line-height:1.21}
#markers{display:flex;gap:6px;flex-wrap:wrap;margin-top:9px}#markers button{font-size:12px;border:0;border-bottom:2px solid #404955;flex-grow:1;background:#191e26;color:#e1e4f2;min-height:32px;padding:6px 10px}#markers button:hover,#markers button.active{border-color:var(--sky);color:var(--sky)}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}#markers button{padding:6px 4px}#message{max-width:34%}.deck select{max-width:65%}}
</style>''')
    s=s.replace('<article><h2><i>02','<nav id=markers aria-label="混剪分段"></nav><article><h2><i>02')
    s=s.replace("document.onkeydown=",'''const cues=[[0,"攀升"],[10,"抵达天井"],[24.6,"破壳"],[26.7,"禁区接崩拍"],[37.61,"破势"],[45.6,"复播"]]
for(const [at,label] of cues)button('markers',fmt(at)+'  '+label,async btn=>{
 stop();init();mark('markers',btn);const current=turn
 try{const b=await sound('天井夺台');if(current===turn)begin('天井夺台',[b],false,at)}catch(e){if(current===turn)err(e)}
})
document.onkeydown=''')
    s=s.replace("turn++;cancelFx();","turn++;mark('markers',null);cancelFx();").replace("say('播放完毕')","mark('markers',null);say('播放完毕')")
    s=s.replace("if(!bar.matches", """if(playing.title==='天井夺台'){let i=cues.findLastIndex(([s])=>s<=t);if(i!==-1&&!$('markers').children[i].classList.contains('active'))mark('markers',$('markers').children[i])}
 if(!bar.matches""")
    for tag,q in [('BANK',bank),('LABELS',labels),('MOVES',m),('SETS',info),('CUTS',cuts)]:
        s=s.replace('___'+tag+'___',json.dumps(q,ensure_ascii=False,separators=(',',':')))
    (D7/'零号天井试听台.html').write_text(s,encoding='utf8')
    print('clips',len(bank),len(m))
if __name__=='__main__' and 'app' in sys.argv:app()
