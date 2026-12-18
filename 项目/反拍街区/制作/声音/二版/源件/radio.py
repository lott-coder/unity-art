from second import *
from desk import groups,encode
import json,re
add={
'落槌与追击':('SwingHammer Hammer HammerBlock HammerArmor SwingAirHammer AirHammer SwingRush RushPunch SwingScoop Scoop GoRight',
    '压身挥空 落槌打实 落槌被防 落槌被扛 空槌挥风 空槌命中 抢拍挥风 抢拍冲拳 抄底挥风 抄底上踢 向右放行'),
'唱片':('Needle GetEcho ProcEcho GetAir ProcAir GetBreak ProcBreak',
    '落针 反拍入手 反拍触发 空连入手 空连触发 破防入手 破防触发'),
'空间换页':('OnAir OpenDeck RouteIn RouteOut StageIn PageIn PageOut UnfoldWin UnfoldLoss Skip',
    '电台亮相 开场选片 走向分岔 回到选片 登场 查看招式 回到暂停 夺台展开 掉线展开 快进')}
reels=[
('落槌开播','第二版 · 落槌开播','00:04 落针　00:06 落槌　00:10 抄底　00:12 放行　00:20 双拍　00:25 夺台'),
('拳脚前后','首版和第二版 · 等响度对照','前 4 秒是首版，后 4 秒为第二版。比较短拳、扫腿、空踢、护住、硬扛和破防。'),
('落槌与滑步','落槌与滑步追击','先听地面 U 挥空和命中，再听空中 U、打盾和硬扛。第 4 秒起 JJU 追身，抄底后空中重锤。'),
('三组入手与触发','听唱片 · 三组呼应','每组 2.8 秒，依次是反拍、空连、破防。先入手，再听实际触发短音，最后叠加命中。'),
('唱盘翻面','入场、转页与离场','标题开播、进选片、分路折返、落针、进战、子页往返、放行、清场及两种结算展开。'),
('快进与折返','快进与反向','开场跳过、查看招式后立即折返、唱片快进、进入和离开分岔。'),
('两种结算','夺回广播与掉线','保留原声曲，叠加结算翻面和盖章。4.3 秒起切换为失败。'),
('满层六种预警','满层音乐 · 六场预警','每 1.84 秒一组，落槌叠加升阶和唱片。依次听冲撞、重砸、音波、整轨、拍地和第二拍。'),
('四人同拍对照','四人同拍 · 聚合对照','每段 2.52 秒。先重复四份，再保留同招一次。两段整体等比例衰减，避免超峰。')]
extra="""<div class="bar"><span class="flag">NEW　/　02</span> <button id="miss">U　挥空</button><button id="strike">U　打实</button><button id="pursuit">JJU → 抢拍</button><button id="scoop">抄底 → 空 U</button>
<label><input id="risk" type="checkbox"> 同拍预告</label></div>
<div class="bar"><span>落针 → 入手 → 实战</span><button data-group="Echo">反拍</button><button data-group="Air">空连</button><button data-group="Break">破防</button></div>"""
js="""
function sample(seq,contact){stopFx();if($('#risk').checked)seq.push([contact,'WarnHammer',.78]);trigger(seq)}
$('#miss').onclick=()=>sample([[0,'SwingHammer',.42]],.22);
$('#strike').onclick=()=>sample([[0,'SwingHammer',.42],[14/60,'Hammer',.67]],.22);
$('#pursuit').onclick=()=>sample([[0,'Swing',.38],[5/60,'Jab',.58],[.202,'Swing',.38],[.302,'Elbow',.58],[.48,'SwingHammer',.42],[.48+14/60,'Hammer',.67],[1.02,'Slide',.48],[1.123,'SwingRush',.38],[1.223,'RushPunch',.58]],.70);
$('#scoop').onclick=()=>sample([[0,'Slide',.48],[.1,'SwingScoop',.38],[.1+7/60,'Scoop',.58],[.1+7/60,'Launch',.45],[.415,'Jump',.54],[.67,'SwingAirHammer',.42],[.82,'AirHammer',.67]],.807);
all('[data-group]').forEach(b=>b.onclick=()=>{const k=b.dataset.group;sample([[0,'Needle',.45],[.44,'Get'+k,.45],[1.39,'Proc'+k,.3],[2.04,k==='Air'?'Scoop':k==='Echo'?'Pincer':'Break',.58],[2.04,'Proc'+k,.3]],2.027)});
"""
def main():
    g={k:list(zip(a.split(),b.split(),strict=True)) for k,(a,b) in {**add,**groups}.items()}
    # Reuse the original recordings. Only fetch from our own local first edition.
    html=(V2.parent/'反拍电台.html').read_text('utf8')
    bank=json.loads(html.split('bank=',1)[1].split(',groups=',1)[0])
    tracks={k:bank[k] for k in [p.stem for p in WAV.glob('*.wav')] if not (OUT/(k+'.wav')).exists()}
    for f in sorted(OUT.glob('*.wav')):tracks[f.stem]=encode(f)
    assert set(tracks)==set('Street Heat Hype Drop DropHeat DropDouble'.split())|{k for items in g.values() for k,name in items}
    for k,_,_ in reels:tracks[k]=encode(AUD/(k+'.wav'))
    s=(V2.parent/'源件'/'console.html').read_text('utf8')
    s=s.replace('午夜试播　/　NIGHT SHIFT','落槌开播　/　SIDE B').replace('反拍街区 · 反拍电台','反拍街区 · 第二版试听').replace('85 条原创声音','113 条原创声音').replace('75 条事件音','103 条事件音').replace('原始 WAV 与 MIDI 分见「母版」和「总谱」','新增及返修见二版母版，未变更曲目沿用首版总谱')
    s=s.replace('先听一局','第二版对照试听').replace('叠加音效','按动作试听').replace('<div class="flex" id="categories">',extra+'<div class="flex" id="categories">')
    s=s.replace('</style>',""".bar{display:flex;align-items:center;gap:7px;flex-wrap:wrap;padding:10px 0;border-top:1px dashed #50565c;color:var(--teal);font:700 13px Consolas,"Microsoft Yahei",sans-serif}.bar button{color:#efefe5}.bar .flag{background:var(--teal);color:#131719;padding:5px 9px;transform:rotate(-3deg)}.bar #strike{background:var(--acid);color:#111}.bar label{color:var(--red);margin-left:12px}.bar input{width:auto}.bar+#categories{margin-top:12px}#categories{border-top:1px dashed #444;padding-top:14px}.disc:after{content:"B";left:46%}header{padding-bottom:17px}h1{font-size:clamp(48px,10.5vw,102px)}@media(max-width:680px){h1{font-size:13vw}.bar{gap:5px}.bar label{margin:0}.bar button{padding:6px 8px}} </style>""")
    s=s.replace("function fxGain(k){return k.startsWith('Warn')", """function fxGain(k){if(k.startsWith('Proc'))return .30;if(k==='Hammer'||k==='AirHammer')return .67;if(k==='OnAir')return .34;if(k.startsWith('Unfold'))return .37;if(['OpenDeck','PageIn','PageOut','RouteIn','RouteOut','StageIn','Needle','Skip','GetEcho','GetAir','GetBreak'].includes(k))return .45;return k.startsWith('Warn')""")
    s=s.replace('</script>',js+'</script>').replace('__GROUPS__',json.dumps(g,ensure_ascii=False)).replace('__REEL__',json.dumps(reels,ensure_ascii=False)).replace('__BANK__',json.dumps(tracks,ensure_ascii=False,separators=(',',':')))
    (V2/'落槌试听台.html').write_text(s,encoding='utf8')
    print(len(tracks),len(s))
if __name__=='__main__':main()
