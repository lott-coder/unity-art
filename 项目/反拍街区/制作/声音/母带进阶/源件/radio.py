"""Build the mastering radio player from the studio template and the verified export, offline."""
from audition import *
from basic import names
from desk import encode
from concurrent.futures import ThreadPoolExecutor
from base64 import b64encode
tracks='母带进阶 双台等响 三轨接缝 两场追拍与打断 四位巡查 六种终场 大招的锁定与落空 弥音两拍与新终场 凌的蓄锋与收势 十八种接触 工坊与升盘 四十三张对照 鲸跃与箱震对照 五盘并发'.split()
def pack(k):
    f=(D if k in tracks else AUDIOS)/(k+'.wav')
    return encode(f) if sf.info(f).duration>3 else b64encode(f.read_bytes()).decode()
def app():
    m=read(ROOT/'动作试听.json')
    labels={'试听剪辑':[(k,k) for k in tracks]}
    sets={k:[v[0],v[2],len(v[3])*8] for k,v in groups.items()}
    discs=rows(ROOT/'唱片分声.csv')
    short=names()
    for row in discs:row['compact']=short.get(int(row['index']),row['normal'])
    for k,(cat,title) in desc.items():
        labels.setdefault(cat,[]).append((k,title))
    keys=sorted(set(desc)|{k for v in m.values() for _,k,_ in v}|set(tracks)|{q['normal'] for q in discs})
    s=(ROOT.parent/'全城开麦/源件/city.html').read_text('utf8')
    s=s.replace("全城开麦 • 巡演","母带进阶").replace('全城开麦','母带进阶').replace('ON AIR × CITY LIVE','SIDE C × MASTER CUT').replace('90 秒巡演混剪','76 秒双台混剪').replace('地下电台','海岸电台').replace('切换战区','分线决战').replace('按动作试听','叠听动作')
    s=s.replace('--acid:#d3fc39;--sky:#64eddb','--acid:#ffe643;--sky:#63e9dd').replace('#618313','#218f87')
    s=s.replace('</style>','''
.poster{background:linear-gradient(128deg,#76ffdf 10%,#55ded9 60%,#148eaa)}
.poster h1{background:#ffe643;padding:0 12px 3px 5px;line-height:1.2}
#marks{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;margin-top:7px}
#marks button{font-size:13px;border:0;border-bottom:2px solid #404955;background:#191e26;color:#f6efe1;padding:7px}
#marks button:before{content:attr(data-ts);display:block;font:12px Consolas,monospace;color:#93b2c8;margin-bottom:3px}
#marks button:hover,#marks button.active{color:var(--acid);border-color:var(--acid)}
#marks button.active:before{color:var(--acid)}
#mono{font-size:12px;padding:5px 9px;min-height:32px}
@media(max-width:830px){#marks{grid-template-columns:repeat(5,1fr)}}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}#marks button{padding:6px 3px}#message{max-width:33%}.deck select{max-width:65%}header nav{justify-content:space-between;width:100%} #volume{width:110px}}
#mode{margin:12px 0;gap:6px}#mode button{font-size:13px;padding:6px 10px;min-height:34px}
#press{display:grid;grid-template-columns:repeat(auto-fit,minmax(107px,1fr));gap:5px}
#press button{font-size:13px;text-align:left;padding:6px 10px}
#press button:before{content:attr(data-id);font:12px Consolas,monospace;margin-right:8px;color:var(--sky)}
#press .active:before{color:inherit}
#discInfo{color:var(--sky)}.disk:before{content:'C'}
@media(max-width:520px){#press{grid-template-columns:repeat(3,1fr)}#press button{font-size:12px;padding:5px 4px}#press button:before{margin-right:4px;font-size:11px}.poster h1{font-size:38px}}
</style>''')
    s=s.replace('<article><h2><i>02','<nav id=marks aria-label="混剪分段"></nav><article><h2><i>02')
    s=s.replace('<button id=stop>','<button id=mono aria-pressed=false>单声道</button><button id=stop>')
    s=re.sub(r'可叠在战斗曲上试听。.*?</p>','点选可叠在配乐上。弥音首拍 14–30 帧，续拍 13–28 帧。三垒连杀第 24–38 帧，星港本垒第 26–39 帧可再按 O。破势示例会截停追招预警。</p>',s)
    s=re.sub(r'<footer>.*?</footer>','<footer>反拍街区　/　短声为原版 WAV，长曲为压缩试听。混剪串联两条互斥路线，每局只打一座分线擂台。动作示例按 60 行动帧编排。Esc 全停。</footer>',s)
    s=re.sub('const tips=.*',"""const tips={'试听剪辑':'双台等响每曲 12 秒。四十三张对照每组先基础后满级。鲸跃与箱震各有调整前后两段，每段 1.25 秒。五盘并发先直叠，再按组数衰减。','决战配乐':'这里可独听六个分轨。第一格可选场地后切换热度。','预告':'鲸弦的涡心接鲸跃，霆翼的翼幕接掠空。间隔 20 行动帧后独立预警。','满级招牌':'只听额外的一层。上方唱片区可随时叠听基础声。','蓄锋':'只在已学会蓄锋时，按住地面 U 第 32 行动帧蓄满。'}""",s)
    s=s.replace('const end=Math.max(','''if(title.endsWith('中破势')){
   const v=fx[3],cut=t+a.at(-1)[0]
   v.g.gain.setValueAtTime(a[3][2],cut-.004);v.g.gain.linearRampToValueAtTime(0,cut);v.s.stop(cut)
 }
 const end=Math.max(''')
    s=s.replace('<article><h2><i>03</i>独听与对照','''<article><h2><i>03</i>唱片触发　/　43 张</h2>
<nav id=mode aria-label="切换唱片试听"><button>基础</button><button class=active>满级叠听</button><button>仅招牌</button><button>原键短版</button></nav>
<p id=discInfo aria-live=polite>选择唱片切换模式。32–43 号另有原键短版，其余沿用原声。</p><div id=press></div></article>
<article><h2><i>04</i>独听与对照''')
    s=s.replace('document.onkeydown=',"""const discs=___PRESS___
let lastDisc=-1,mode=1
async function listenDisc(i){
 if(!playing?.loop)stop();cancelFx();init();let now=epoch
 const row=discs[i],opts=mode===3?[[row.compact,.30]]:[[row.normal,.27],[row.tier3,.24]].filter((v,j)=>mode===1||mode===j*2)
 lastDisc=i;mark('press',$('press').children[i])
 $('discInfo').textContent=row.name+'　/　'+row.identity+'　·　'+row.gesture
 try{
 const bufs=await Promise.all(opts.map(([k])=>sound(k)))
 if(now!==epoch)return
 const start=ctx.currentTime+.021
 fx=bufs.map((b,j)=>spawn(b,start,opts[j][1]))
 say(row.name+' · '+$('mode').children[mode].textContent)
 const len=Math.max(...bufs.map(b=>b.duration))
 setTimeout(()=>{if(epoch===now){fx=[];say(playing?.title||'等待落针')}},(len+.062)*1000)
 }catch(e){if(now===epoch)err(e)}
}
discs.forEach((row,i)=>button('press',row.name,()=>listenDisc(i)).dataset.id=row.index.padStart(2,'0'))
Array.from($('mode').children).forEach((b,i)=>b.onclick=()=>{mode=i;mark('mode',b);if(lastDisc>=0)listenDisc(lastDisc)})
document.onkeydown=""")
    s=s.replace("turn++;cancelFx();","turn++;mark('marks',null);cancelFx();").replace("say('播放完毕')","mark('marks',null);say('播放完毕')")
    s=s.replace("if(!bar.matches", """if(playing.title==='母带进阶'){let i=cues.findLastIndex(([s])=>s<=t);if(i!==-1&&!$('marks').children[i].classList.contains('active'))mark('marks',$('marks').children[i])}
 if(!bar.matches""")
    s=s.replace("document.onkeydown=",'''const cues=___CUES___
for(const [at,label] of cues)button('marks',label,async btn=>{
 stop();init();mark('marks',btn);const current=turn;say('读取混剪…')
 try{const b=await sound('母带进阶');if(current===turn)begin('母带进阶',[b],false,at)}catch(e){if(current===turn)err(e)}
}).dataset.ts=fmt(at)
$('mono').onclick=()=>{
 init();const m=$('mono'),yes=m.getAttribute('aria-pressed')!=='true'
 m.classList.toggle('active',yes);m.setAttribute('aria-pressed',String(yes))
 master.channelCountMode='explicit';master.channelCount=yes?1:2
}
document.onkeydown=''')
    s=s.replace("const b=await unpack(k);","const b=await (k==='母带进阶'?sound(k):unpack(k));")
    with ThreadPoolExecutor(3) as pool:bank=dict(zip(keys,pool.map(pack,keys)))
    for tag,q in [('LABELS',labels),('MOVES',m),('SETS',sets),('CUES',cues),('PRESS',discs),('BANK',bank)]:
        s=s.replace('___'+tag+'___',json.dumps(q,ensure_ascii=False,separators=(',',':')))
    (ROOT/'母带进阶试听台.html').write_text(s,encoding='utf8')
    print('clips',len(bank),'actions',len(m),'categories',len(labels))
if __name__=='__main__':app()
