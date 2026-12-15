"""构建工作台离线动作查看器。正式工程不依赖本文件。"""
from stage import *
import base64
titles=dict(Idle='待机',Walk='走',Run='跑',Talk='应答',Hit='受击',Down='败退',Jump='跃檐',Turn='换向',Dash='穿行',Gather='聚敌',Hang='托灯 · 空手',Lamp='提灯',Oar='送桨',Seek='寻访',Wind='蓄势',WindStep='踏浪蓄势',Attack='落势',AttackStep='踏浪落势',Break='破势',ReadySword='持剑',ReadySaber='持刀',Sword1='追月 · 一',Sword2='追月 · 二',Sword3='穿云',Saber1='横澜 · 一',Saber2='横澜 · 二',Saber3='分江',ToSword='转锋',ToSaber='折潮',Ultimate='回风')
titles.update(Spear='长枪冲阵',Dagger='匕首回身',ReadySpear='持枪',ReadyDagger='持匕',WindStep='借风步',WaterStep='掠水步',Learn='拜师',Teach='授艺',Wait='等信',Receive='收信',Deliver='递信',Pushed='退开',Reunion='认亲',Sing='唱曲',FinalWind='终章蓄势',FinalAttack='终章出手',TurnLamp='翻灯')
pictures={c:base64.b64encode((u/('Assets/Resources/QiduAfter/'+c+'.png')).read_bytes()).decode() for c in names}
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>两地与灯会 · 人物动作</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{background:#101a23;color:#eadfc8;margin:auto;padding:26px clamp(12px,4vw,60px);max-width:1270px;font:16px/1.45 "Microsoft YaHei",sans-serif}
header{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap;padding:0 0 18px;border-bottom:1px solid #655748}
h1{font:44px KaiTi,serif;margin:0}header span{color:#d8ac6d;font:19px SimSun,serif;letter-spacing:.17em}
small,footer{color:#a4b5b7;font-size:14px}header small{margin-left:auto}
button,select{font:inherit;cursor:pointer;color:#e3dac5;border:1px solid #43545b;background:#172933;padding:7px 14px;border-radius:4px}
button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid #c4f3dd}button:hover,select:hover{border-color:#bd9962}
button[aria-pressed=true],button#play{background:#86dcc0;color:#0e2026;border-color:transparent}
nav,#anim,#ui,.line{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
nav{margin:22px 0 16px}main{display:grid;grid-template-columns:minmax(0,1fr) 258px;gap:20px}
#screen{position:relative;overflow:hidden;border:1px solid #44515a;display:grid;place-items:center;border-radius:5px;background:radial-gradient(ellipse at 45% 70%,#44545e,#222b3a)}
canvas{display:block;width:100%;max-height:54vh;object-fit:contain;image-rendering:pixelated}
aside{padding:15px 0 4px}h2{font:24px KaiTi,serif;margin:0 0 10px;color:#e5be87}
#code{color:#8bdac6;font-family:Consolas,monospace;font-size:14px;overflow-wrap:anywhere}#details{color:#c3c6bb;padding:8px 0 15px}#anim button{font-size:14px;padding:6px 11px}
#ui{margin:16px 0 12px}#bar{flex:1;min-width:110px}input{accent-color:#7fd5be}label{display:flex;align-items:center;gap:6px;color:#aebcba}
footer{margin-top:20px;padding-top:14px;border-top:1px solid #37444b}.line{gap:16px}
@media(max-width:820px){main{grid-template-columns:1fr;gap:0}aside{padding-top:6px}header small{margin-left:0}h1{font-size:36px}canvas{max-height:42vh}}
</style><header><h1>两地与灯会</h1><span>江湖留痕 · 人物动作谱</span><small>续章　/　十组人物资源　/　离线回放</small></header>
<nav id="cast"></nav><main><div><div id="screen"><canvas id="stage" width="880" height="520"></canvas></div>
<div id="ui"><button id="play">暂停</button><button id="prev" aria-label="上一帧">◀</button><input id="bar" type="range" aria-label="帧序" min="0" max="7" value="0"><button id="next" aria-label="下一帧">▶</button><output id="pos"></output></div>
<div class="line"><label>朝向<select id="face"><option>南</option><option selected>东南</option><option>东</option><option>东北</option><option>北</option><option>西北</option><option>西</option><option>西南</option></select></label><label>速度<select id="speed"><option value=".25">¼</option><option value=".5">½</option><option value="1" selected>原速</option></select></label>
<label>底色<select id="mat"><option>灯下</option><option>日光</option><option>深夜</option></select></label><label><input id="marks" type="checkbox">挂点</label></div></div>
<aside><h2 id="title"></h2><div id="code"></div><div id="details"></div><div id="anim"></div></aside></main>
<footer>空格播放或暂停，方向键左右逐帧。单次动作会在收势稍停后重播。浅青标出脚底，米白标出头、胸与双手，朱色标出手中物件末端。位移和灯光由游戏接入后提供。</footer>
<script>
const db=DATA, png=IMAGES, titles=TITLES, $=id=>document.getElementById(id);
const map=Object.fromEntries(db.actors.flatMap(a=>a.frames.map(f=>[f.name,f]))),img={};
const ctx=$('stage').getContext('2d');ctx.imageSmoothingEnabled=false;
let actor,clip,t=0,run=true,prev=performance.now(),last='';
for(const id in png){img[id]=new Image();img[id].src='data:image/png;base64,'+png[id];img[id].onload=()=>{last='';draw()}}
function tab(id,text,active,fn){let b=document.createElement('button');b.innerText=text;b.setAttribute('aria-pressed',String(active));b.onclick=fn;$(id).append(b)}
function choose(a,p){actor=a;clip=p;t=0;$('bar').max=p.count-1;$('title').textContent=a.label+' · '+titles[p.name];$('cast').replaceChildren();$('anim').replaceChildren();
for(let b of db.actors)tab('cast',b.label,a==b,()=>choose(b,b.actions[0]));
for(let b of a.actions)tab('anim',titles[b.name],p==b,()=>choose(a,b));
$('details').textContent=p.count+' 帧  ·  '+Math.round(p.seconds*1000)+' ms  ·  '+(p.loop?'循环':'单次')+(p.accent.length?'　重拍 '+p.accent.join(' / '):'');draw()}
function draw(){let side=$('face').selectedIndex,dir=['S','SE','E','NE','N','NE','E','SE'][side],flip=side>4;
let k=Math.max(0,Math.min(clip.count-1,Math.floor(t*clip.count/clip.seconds+1e-6))),key=[actor.id,clip.name,dir,String(k).padStart(2,'0')].join('_'),tag=key+flip+$('marks').checked;
if(tag==last)return;last=tag;let item=map[key],pic=img[actor.id];$('code').textContent=key+(flip?'  ↔':'');$('bar').value=k;$('pos').value=String(k).padStart(2,'0')+' / '+String(clip.count-1).padStart(2,'0');
if(!pic.naturalWidth)return;ctx.clearRect(0,0,880,520);ctx.save();ctx.translate(440,362);ctx.scale(flip?-4.5:4.5,4.5);let [x,y,w,h]=item.rect,[px,py]=item.pivot;
ctx.fillStyle='#14122366';ctx.beginPath();ctx.ellipse(0,0,12,3.4,0,0,7);ctx.fill();ctx.drawImage(pic,x,y,w,h,-px,py-h,w,h);
if($('marks').checked){for(let [n,[x,y]] of Object.entries({root:[0,0],...item.points})){ctx.fillStyle=n=='root'?'#53ffe2':['tip','butt','lamp','book','fan','letter'].includes(n)?'#ff5632':'#fff4c5';ctx.fillRect(x-1,-y-.2,2,.4);ctx.fillRect(x-.2,-y-1,.4,2)}}ctx.restore()}
function toggle(b){run=b;$('play').innerText=b?'暂停':'播放'}
function seek(n){toggle(false);t=((n+clip.count)%clip.count)*clip.seconds/clip.count;draw()}
$('play').onclick=()=>toggle(!run);$('prev').onclick=()=>seek(+$('bar').value-1);$('next').onclick=()=>seek(+$('bar').value+1);$('bar').oninput=()=>seek(+$('bar').value);
$('face').onchange=draw;$('marks').onchange=draw;$('mat').onchange=()=>{$('screen').style.background=['','#dcc7a2','#1d2234'][$('mat').selectedIndex]};
document.onkeydown=e=>{if(e.target.tagName=='SELECT')return;if([' ','ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();if(e.key==' ')toggle(!run);else seek(+$('bar').value+(e.key=='ArrowLeft'?-1:1))}};
function loop(now){let dt=Math.max(0,now-prev)*.001;prev=now;if(run){t=(t+dt*+$('speed').value)%(clip.seconds+(clip.loop?0:.42));draw()}requestAnimationFrame(loop)}
choose(db.actors[0],db.actors[0].actions.find(a=>a.name=='Spear'));requestAnimationFrame(loop)
</script></html>"""
out=html.replace('DATA',json.dumps(spec,ensure_ascii=False,separators=(',',':'))).replace('TITLES',json.dumps(titles,ensure_ascii=False)).replace('IMAGES',json.dumps(pictures))
(directory/'人物动作谱.html').write_text(out,encoding='utf-8')
