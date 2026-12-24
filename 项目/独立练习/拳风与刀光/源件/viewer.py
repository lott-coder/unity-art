"""Build a local flipbook viewer. It only composites the delivered frames."""
from pathlib import Path
import csv,json
P=Path(__file__).resolve().parents[1]
def records(name):
    with (P/'透明帧'/(name+'.csv')).open(encoding='ascii') as stream:return list(csv.reader(stream))[1:]
poses=[[float(n) for n in row] for row in records('Poses')]
boxes={r[0]:[int(r[1]),int(r[2])] for r in records('Sprites')}
page="""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>拳风与刀光 · 分层播放</title>
<style>
:root{color-scheme:dark;--muted:#aab4ca;--ink:#e8eef9;--ice:#8fe4ef;--line:#2c3953}
*{box-sizing:border-box}body{margin:0;background:#080d19;color:var(--ink);font:14px/1.5 "Microsoft YaHei UI",system-ui,sans-serif}
main{max-width:min(1400px,calc((100vh - 202px)*1.7778));min-width:min(740px,100%);margin:0 auto;padding:10px 18px}
header,footer,.row,nav,section{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
header,footer,section{justify-content:space-between}header{padding:5px 0 13px}
header strong{letter-spacing:.11em;font-size:16px}a{color:var(--ice);text-decoration:none}a:hover{text-decoration:underline}small,footer{font-size:12px;color:var(--muted)}.screen{position:relative}
canvas{width:100%;height:auto;display:block;background:#101729 url("拳风与刀光.png") no-repeat center / contain;outline:1px solid #36425a;border-radius:5px}
button,select{color:var(--ink);background:#131d32;border:1px solid var(--line);border-radius:6px;min-height:34px;font:inherit;padding:5px 12px;cursor:pointer}
button:hover,select:hover,button:focus-visible{border-color:var(--ice)}
button[aria-pressed=true]{border-color:#70a8b5;background:#12354a;color:#aff4f9}
#go{color:#162032;background:#f9dca6;border-color:#f9dca6;font-weight:bold;min-width:78px}
input{accent-color:var(--ice);cursor:pointer;margin:0}#seek{width:100%;margin:13px 0 10px}
output{font:14px Consolas,monospace;color:#dfebff;letter-spacing:.03em}
label{display:flex;align-items:center;gap:6px;color:#cedbeb;cursor:pointer}
section{margin-bottom:10px}footer{border-top:1px solid #24304a;padding-top:10px}#status{color:#ecce90}
@media(max-width:800px){main{padding:9px 11px;min-width:100%}button,select{padding:5px 8px}.row,nav{gap:8px}footer{font-size:11px}}
</style></head>
<body><main>
<header><div class="row"><strong>拳风与刀光</strong><small>分层回放　/　60 帧</small></div><nav><a href="拳风与刀光.mp4">Unity 样片 ↗</a>　<a href="验证/实时刀尖.mp4">实时拖尾实录 ↗</a></nav></header>
<div class="screen"><canvas width="1920" height="1080" aria-label="左侧拳风，右侧弯刀下劈和反挑"></canvas></div>
<input type="range" min="0" max="119" value="29" step="1" id="seek" aria-label="帧位置">
<section><div class="row"><button id="go">播放</button><button id="prev" aria-label="上一帧">‹</button><button id="next" aria-label="下一帧">›</button><select id="speed" aria-label="速度"><option value="1">原速</option><option value=".5">½ 倍速</option><option value=".25">¼ 倍速</option></select><output id="count">029 / 119</output></div>
<nav><button id="down">下劈</button><button id="up">反挑</button><button id="end">停发后</button></nav></section>
<section><nav id="modes"><button aria-pressed="true">合景</button><button aria-pressed="false">仅特效</button><button aria-pressed="false">关特效</button></nav>
<div class="row"><label><input type="checkbox" id="star" checked>刀尖星芒</label><label><input type="checkbox" id="marks">标出刃根与刀尖</label><label><input type="checkbox" id="light">浅色底</label></div></section>
<footer><span id="status">正在读取透明帧</span><span>空格播放或暂停　← → 逐帧　·　离线合成</span></footer>
</main><script>
const poses=POSE_DATA, boxes=BOX_DATA, pics={}, c=document.querySelector('canvas').getContext('2d');
const el=id=>document.getElementById(id),modes=[...el('modes').children], pad=i=>String(i).padStart(3,'0');
let f=29,mode=0,playing=false,start=0,anchor=0,ready=false;
function art(name,dx=0){if(pics[name])c.drawImage(pics[name],boxes[name][0]+dx,boxes[name][1])}
function prop(name,x,y,deg,zoom,ox,oy){c.save();c.translate(x,y);c.rotate(deg*Math.PI/180);c.scale(zoom,zoom);c.drawImage(pics[name],-ox,-oy);c.restore()}
function show(v){
 if(!ready)return;f=(v+120)%120;
 const [i,ax,ay,ad,bx,by,bd,hx,hy,tx,ty,s]=poses[f],key=pad(f);
 if(el('light').checked){c.fillStyle='#e2e5ed';c.fillRect(0,0,1920,1080)}else art('Stage');
 if(mode!==2){art('Air'+key);art('Arc'+key,960)}
 if(mode!==1){prop('Fist',ax,ay,ad,.5,1610,320);prop('Saber',bx+960,by,bd,.5,292,144)}
 if(mode!==2){art('Curl'+key);if(el('star').checked&&s)prop('Glint',tx+960,ty,bd,s,90,90)}
 if(el('marks').checked){
  c.save();c.translate(960,0);c.lineWidth=3;c.setLineDash([7,7]);c.strokeStyle='#ff5580';c.beginPath();c.moveTo(hx,hy);c.lineTo(tx,ty);c.stroke();c.setLineDash([]);
  for(const [x,y] of [[hx,hy],[tx,ty]]){c.beginPath();c.arc(x,y,13,0,Math.PI*2);c.strokeStyle='#1a0e22';c.lineWidth=7;c.stroke();c.strokeStyle='#ffce57';c.lineWidth=3;c.stroke()}
  c.restore()
 }
 el('seek').value=f;el('count').textContent=key+' / 119';
 el('status').textContent=f<19?'起势':f===19||f===69?'记录起点':f<=34?'下劈　·　跟随刀尖':f<=45?'停发　·　余迹消散':f<69?'换向':f<=84?'反挑　·　跟随刀尖':f<=94?'停发　·　余迹消散':'回收';
}
function jump(n){playing=false;el('go').textContent='播放';show(n)}
function advance(now){if(!playing)return;const n=(anchor+Math.floor((now-start)*.06*Number(el('speed').value)))%120;if(n!==f)show(n);requestAnimationFrame(advance)}
function play(){if(!ready)return;if(playing)return jump(f);anchor=f;start=performance.now();playing=true;el('go').textContent='暂停';requestAnimationFrame(advance)}
el('go').onclick=play;el('seek').oninput=e=>jump(Number(e.target.value));el('prev').onclick=()=>jump(f-1);el('next').onclick=()=>jump(f+1);
el('down').onclick=()=>jump(29);el('up').onclick=()=>jump(78);el('end').onclick=()=>jump(f>=60?87:37);
el('speed').onchange=()=>{anchor=f;start=performance.now()};
for(const s of ['marks','star','light'])el(s).onchange=()=>show(f);
modes.forEach((b,j)=>b.onclick=()=>{mode=j;modes.forEach((x,k)=>x.setAttribute('aria-pressed',j===k));show(f)});
window.onkeydown=e=>{if(e.target.tagName==='SELECT')return;if(e.code==='Space'){e.preventDefault();play()}if(['ArrowLeft','ArrowRight'].includes(e.code)){e.preventDefault();jump(f+(e.code==='ArrowLeft'?-1:1))}};
Promise.all(Object.keys(boxes).map(key=>new Promise((resolve,reject)=>{const pic=new Image();pics[key]=pic;pic.onload=resolve;pic.onerror=()=>reject(key);pic.src='透明帧/'+(key.match(/[0-9]$/)?key.slice(0,-3)+'/':'')+key+'.png'}))).then(()=>{ready=true;show(29)}).catch(key=>el('status').textContent='未找到 '+key+'，请保留同级透明帧文件夹');
</script></body></html>"""
(P/'逐帧查看.html').write_text(page.replace('POSE_DATA',json.dumps(poses,separators=(',',':'))).replace('BOX_DATA',json.dumps(boxes,separators=(',',':'))),encoding='utf-8')
