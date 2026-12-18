"""Build the daytime radio player from the studio template and the verified export, offline."""
from verify import *
from desk import encode
from concurrent.futures import ThreadPoolExecutor
from base64 import b64encode
tracks='逐日海岸 穿云跨城 凌刀枪换向 弥音两拍 三人终场 重击等响 十张专属盘 成长和出场 开场与打断 预告与追加 日轮终场 九城等响 九处接缝 逐日与旗手修订 双警错位 夜城新敌'.split()
def pack(k):
    f=(P if k in tracks else AUDIOS)/(k+'.wav')
    return encode(f) if sf.info(f).duration>3 else b64encode(f.read_bytes()).decode()
def app():
    m=json.loads((DAY/'动作试听.json').read_text('utf8'))
    desc=registry()
    labels={'试听剪辑':[(k,k) for k in tracks],'配乐':[('DayFM','白昼地图'),('SunLive','阳光复归')]}
    sets={k:[names[i],v[0],len(v[1])*8] for i,(k,v) in enumerate(list(tunes.items())[:9])}
    for k,(cat,title) in desc.items():
        if cat!='配乐':labels.setdefault(cat,[]).append((k,title))
    labels['跟拍']=[('BeatPrep','首拍准备'),('BeatOpen','首拍窗口'),('BeatClose','首拍收起'),('BeatSweet','首拍正中')]+labels['跟拍']
    cues=[[0,'穿云'],[4,'栈桥'],[11,'市集'],[18,'山道'],[25,'船坞'],[32,'浪池'],[39,'车库'],[46,'花田'],[53,'大道'],[61,'日轮'],[76.8,'放晴']]
    assert set(desc)=={k for items in list(labels.values())[1:] for k,_ in items if k in desc}|{k+l for k in sets for l in layers}
    keys=sorted(set(desc)|{k for v in m.values() for _,k,_ in v}|set(tracks))
    s=(DAY.parent/'全城开麦/源件/city.html').read_text('utf8')
    s=s.replace("全城开麦 • 巡演","逐日海岸").replace('全城开麦','逐日海岸').replace('ON AIR × CITY LIVE','SIDE B × SUNRISE').replace('90 秒巡演混剪','111 秒海岸混剪').replace('地下电台','海岸电台').replace('切换战区','白昼九地').replace('按动作试听','叠听动作')
    s=s.replace('--acid:#d3fc39;--sky:#64eddb','--acid:#ffbc3b;--sky:#64d8ff').replace('#618313','#a73214')
    s=s.replace('</style>','''
.poster{background:linear-gradient(139deg,#ffdf77 4%,#ffb431 55%,#ff6735)}
.poster h1{background:#ffbd3e;padding:0 12px 3px 5px;line-height:1.2}
#marks{display:grid;grid-template-columns:repeat(11,minmax(0,1fr));gap:4px;margin-top:7px}
#marks button{font-size:13px;border:0;border-bottom:2px solid #404955;background:#191e26;color:#f6efe1;padding:7px}
#marks button:before{content:attr(data-ts);display:block;font:12px Consolas,monospace;color:#93b2c8;margin-bottom:3px}
#marks button:hover,#marks button.active{color:var(--acid);border-color:var(--acid)}
#marks button.active:before{color:var(--acid)}
#mono{font-size:12px;padding:5px 9px;min-height:32px}
@media(max-width:830px){#marks{grid-template-columns:repeat(6,1fr)}}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}#marks button{padding:6px 3px}#message{max-width:33%}.deck select{max-width:65%}header nav{justify-content:space-between;width:100%} #volume{width:110px}}
</style>''')
    s=s.replace('<article><h2><i>02','<nav id=marks aria-label="混剪分段"></nav><article><h2><i>02')
    s=s.replace('<button id=stop>','<button id=mono aria-pressed=false>单声道</button><button id=stop>')
    s=re.sub(r'可叠在战斗曲上试听。.*?</p>','先选战区与热度，再叠加一段动作。弥音首拍 14–30 帧，续拍 13–28 帧。两端都能按，局部停帧不计时。末行可对比压末帧和自然收窗。</p>',s)
    s=re.sub(r'<footer>.*?</footer>','<footer>逐日海岸　/　短声使用原版 WAV，长曲为压缩试听。混剪横跨四条路线与三位角色。示例以每秒 60 行动帧编排，战斗输入与音乐速度无关。Esc 全停。</footer>',s)
    s=re.sub('const tips=.*',"""const tips={'试听剪辑':'九城等响每段 7 秒，接缝每段 2.5 秒。重击依次听落槌、蓄棒、正拍棒，每对先旧后新。双警错位依次为去轮单发、同帧叠切光、切光晚 42 毫秒。夜城新敌每 2.1 秒换一处旧场地。','配乐':'选上方战区可以试听三层配器。日轮散开后才听到阳光复归。','专属唱片':'只在实际触发时播放，入手与稀有装片沿用原声。','跟拍':'J 或 LJ 实际起手后 14–30 帧按 K，横扫或挑月实际起手后 13–28 帧再按 K 或 J。九局下半单独在 34–51 帧内再按 O。','独立预告':'飞轮去回各一次。逐日换排，合蚀找光缝，日珥跳起。','换武':'退刃扣机与收枪拔刃用于空切和命中换武。打中后另有对应武器的实打反馈。'}""",s)
    s=s.replace('const end=Math.max(','''if(title==='追加中破势'){
   const i=a.findIndex(row=>row[1]==='WarnHelioFlare'),v=fx[i],cut=t+1.92
   v.g.gain.setValueAtTime(a[i][2],cut-.004);v.g.gain.linearRampToValueAtTime(0,cut);v.s.stop(cut)
 }
 const end=Math.max(''')
    s=s.replace("turn++;cancelFx();","turn++;mark('marks',null);cancelFx();").replace("say('播放完毕')","mark('marks',null);say('播放完毕')")
    s=s.replace("if(!bar.matches", """if(playing.title==='逐日海岸'){let i=cues.findLastIndex(([s])=>s<=t);if(i!==-1&&!$('marks').children[i].classList.contains('active'))mark('marks',$('marks').children[i])}
 if(!bar.matches""")
    s=s.replace("document.onkeydown=",'''const cues=___CUES___
for(const [at,label] of cues)button('marks',label,async btn=>{
 stop();init();mark('marks',btn);const current=turn;say('读取混剪…')
 try{const b=await sound('逐日海岸');if(current===turn)begin('逐日海岸',[b],false,at)}catch(e){if(current===turn)err(e)}
}).dataset.ts=fmt(at)
$('mono').onclick=()=>{
 init();const m=$('mono'),yes=m.getAttribute('aria-pressed')!=='true'
 m.classList.toggle('active',yes);m.setAttribute('aria-pressed',String(yes))
 master.channelCountMode='explicit';master.channelCount=yes?1:2
}
document.onkeydown=''')
    s=s.replace("const b=await unpack(k);","const b=await (k==='逐日海岸'?sound(k):unpack(k));")
    with ThreadPoolExecutor(3) as pool:bank=dict(zip(keys,pool.map(pack,keys)))
    for tag,q in [('LABELS',labels),('MOVES',m),('SETS',sets),('CUES',cues),('BANK',bank)]:
        s=s.replace('___'+tag+'___',json.dumps(q,ensure_ascii=False,separators=(',',':')))
    (DAY/'逐日海岸试听台.html').write_text(s,encoding='utf8')
    print('clips',len(bank),'actions',len(m),'categories',len(labels))
if __name__=='__main__':app()
