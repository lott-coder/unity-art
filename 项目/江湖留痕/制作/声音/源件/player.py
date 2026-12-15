"""Offline library player with measured envelopes and relative file links."""
from audit import *
p=ROOT/'试听'; items=[]
groups={
'试听样带':'灯照归人 过渡口·全景 五面潮群战 群战连追 五人同拍对照 五次叠放与一次合并 掌中声 动作与提示',
'水巷与江面':'Day 白昼·橹过窄巷 Night 灯市·隔水唱灯 Wreck 半沉船·隔舱 Call 浅滩呼救 Oar 船工援护',
'游历与群战':'Travel 水上人家 Battle 五面潮',
'三盏灯与旧案':'Lamp1 第一盏 Lamp2 第二盏 Lamp 第三盏 Hidden 守密·一舟 Reunion 团聚·家灯 Victory 战后收势',
'身法与交锋':'Jump 腾跃 Land 轻落 Light 追月 Light2 连追 Light3 穿云 Heavy 横澜 Switch 换招 Touch 触点一 Touch2 触点二 Touch3 触点三 Hurt 受创 Break 破势 Warning 来招 Gather 小满聚敌 Finish 回风 Step 足音一 Step2 足音二 Step3 足音三',
'时辰与墨迹':'ToDay 天明 ToNight 入夜 Discover 发现奇遇 Learn 墨滴领悟 Menu 确认 Back 返回'}
for j,(group,s) in enumerate(groups.items()):
    v=s.split()
    for key,label in zip(v[::2],v[1::2]):
        f=(lib if j else p)/(key+'.wav')
        z,sr=sf.read(f,dtype='float32')
        peaks=np.array([np.max(abs(a)) for a in np.array_split(z,142)])
        items.append([group,key,label,os.path.relpath(f,p).replace(chr(92),'/'),round(len(z)/sr,3),key in loops,list(map(int,100*sqrt(peaks/peaks.max())))])
assert len(items)==41 and len({v[3] for v in items})==41
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>隔水听灯 · 江湖留痕</title>
<style>
*{box-sizing:border-box}body{background:radial-gradient(ellipse at 15% 8%,#193037,#09181f 51%);color:#ebdfc9;max-width:1120px;margin:0 auto;padding:52px 30px 90px;font:15px/1.55 'Microsoft Yahei',sans-serif;min-height:100vh}
header{display:flex;justify-content:space-between;align-items:center}small,footer{color:#a8b7b2;letter-spacing:.12em}h1,h2,h3{font-family:STKaiti,KaiTi,serif;font-weight:400}
h1{font-size:clamp(38px,6vw,70px);letter-spacing:.18em;margin:7px 0 15px}header svg{width:42%}
section{position:sticky;top:6px;z-index:2;background:#122832;border:1px solid #577375;border-radius:8px;padding:20px 26px;box-shadow:0 12px 40px #06172090}
#head{display:flex;align-items:center;gap:18px;flex-wrap:wrap}h2{margin:0;font-size:26px;color:#ffc98a}#seek{display:flex;align-items:center;gap:2px;height:50px;cursor:pointer;margin:10px 0}i{flex:1;background:#6b928f;border-radius:2px;min-height:2px}i.a{background:#ffb760}
button{font:inherit;background:none;color:inherit;border:1px solid #48646b;border-radius:5px;cursor:pointer;padding:8px 13px;text-align:left}
button:hover,button.on{border-color:#f5ac67;color:#ffd19e;background:#54392747}button strong{display:block;font-weight:400}button span{font-size:12px;color:#abc2bf;display:block;font-family:monospace;margin-top:3px}
audio{height:35px;width:100%;filter:sepia(.35)}a{color:#efb378;margin-left:auto}h3{letter-spacing:.08em;font-size:24px;border-bottom:1px solid #55707880;padding-bottom:7px;margin-bottom:12px}
.row{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr))}footer{margin-top:38px;font-size:12px}
@media(max-width:600px){body{padding:22px 13px}section{padding:10px 13px}#head{gap:5px}h2{font-size:19px}#seek{height:28px;gap:1px}.row{grid-template-columns:repeat(2,1fr)}small{letter-spacing:0}header svg{display:none}}
</style>
<header><div><small>江湖留痕　/　栖灯渡　·　原声</small><h1>隔水听灯</h1></div>
<svg viewBox="0 0 420 140" fill="none" aria-hidden="true"><defs><radialGradient id="sun"><stop stop-color="#fcaa4b" stop-opacity=".36"/><stop offset="1" stop-color="#d68b52" stop-opacity="0"/></radialGradient>
<g id="lamp"><circle r="44" fill="url(#sun)"/><path d="M0 -86V-12M0 11v9" stroke="#ab9468"/><rect x="-7" y="-10" width="14" height="20" rx="5" fill="#ffbf62"/><path d="M-6 -10H6M-6 10H6" stroke="#e27744" stroke-width="3"/></g></defs>
<path d="M2 97L39 92 71 96 122 91 170 94 231 93 263 96 341 91 401 96M17 107H147M205 106H302M321 105h80M78 120H189M234 117H354" stroke="#567d81"/>
<path d="M61 75Q148 98 238 76L208 93H94Z" fill="#08161b" stroke="#a9ac8d"/><path d="M106 83Q125 30 166 65L179 84M206 63L39 104" stroke="#ae976e" stroke-width="2"/>
<use href="#lamp" x="246" y="30"/><use href="#lamp" x="301" y="55"/><use href="#lamp" x="363" y="37"/><path d="M229 100h32m32 0h17m39-1h28m-148 10h25m35 2h28m40 0h11m-75 12h15" stroke="#e3904b" opacity=".74"/></svg></header>
<section><div id="head"><h2 id="now"></h2><small id="info"></small><a id="file">打开原音 ↗</a></div><div id="seek"></div><audio controls preload="metadata"></audio></section>
<main></main><footer>游戏原音 37 条　·　48 kHz 立体声　/　样带为离线混音。循环件自动整段重播，浏览器的接缝表现取决于解码器。</footer>
<script>
const data=ITEMS,el=s=>document.querySelector(s),a=el('audio'),w=el('#seek')
let row,group,buttons=[]
function select(i,start=true){
 const [g,k,label,src,d,loop,peaks]=data[i]
 buttons.forEach((b,j)=>b.classList.toggle('on',j===i))
 el('#now').textContent=label
 el('#info').textContent=k+'   ·   '+d+' s'+(loop?'　↻ 循环':'')
 a.src=el('#file').href=src
 a.loop=loop
 w.innerHTML=peaks.map(n=>'<i style="height:'+n+'%"></i>').join('')
 if(start)a.play().catch(()=>{el('#info').textContent='请从本机工作区打开此页并检查文件位置'})
}
a.ontimeupdate=()=>[...w.children].forEach((v,i)=>v.classList.toggle('a',i/w.children.length<a.currentTime/a.duration))
w.onclick=e=>{if(a.duration)a.currentTime=(e.clientX-w.getBoundingClientRect().left)/w.clientWidth*a.duration}
data.forEach(([g,k,label,src,d,loop],i)=>{
 if(group!==g){group=g;let h=document.createElement('h3');h.textContent=g;el('main').append(h);row=document.createElement('div');row.className='row';el('main').append(row)}
 const b=document.createElement('button');b.innerHTML='<strong>'+label+'</strong><span>'+(loop?'↻ ':'')+(i<4?'':k+' · ')+d+' s</span>';b.onclick=()=>select(i);row.append(b);buttons.push(b)
})
select(0,false)
</script></html>"""
(p/'隔水听灯.html').write_text(html.replace('ITEMS',json.dumps(items,ensure_ascii=False)),encoding='utf8')

