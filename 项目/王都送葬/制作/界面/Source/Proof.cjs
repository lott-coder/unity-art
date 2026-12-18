const {chromium}=require("playwright-core"),fs=require("fs"),{pathToFileURL}=require('url'),path=require("path")
;(async()=>{
 const b=await chromium.launch({executablePath:"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",headless:true})
 const p=await b.newPage({viewport:{width:1440,height:810}})
 await p.goto(pathToFileURL(path.resolve("../../../../../示例/夜巡电台.html")).href)
 await p.locator("canvas").focus();await p.keyboard.press("ArrowDown")
 for(let [k,t] of [["Enter",187],["",350],["Escape",360]]){if(k)await p.keyboard.press(k);await p.waitForTimeout(t);await p.locator("canvas").screenshot({path:"../Proof/Radio"+t+".jpg",quality:80})}
 await p.goto(pathToFileURL(path.resolve("Plate.txt")).href)
 await p.setContent('<style>@font-face{font-family:sc;src:url("SerifSC.ttf")}body{margin:0;color:#e6d8bb;font-family:sc;background:#151416}section{display:inline-block;width:720px;height:405px;position:relative;text-align:center;vertical-align:top;background:url("BlackSea.png") center/cover}main{width:320px;position:absolute;left:0;top:80px}h1{font-weight:600;font-size:49px;letter-spacing:7px;margin:14px 0}i{font-size:11px;font-style:normal;letter-spacing:6px}span{display:block;line-height:31px;font-size:15px}span:first-of-type{color:white;background:linear-gradient(90deg,transparent,#95714490,transparent)}section+section{background-image:linear-gradient(#0005,#0008),url("BlackSea.png")}section+section main{left:200px;top:115px}</style>'+('<section><main><i>第 一 章 · 悬 钟 教 区</i><h1>王都送葬</h1><span>继续旅程</span><span>新游戏</span><span>设置</span><span>退出游戏</span></main></section>').repeat(2))
 await p.evaluate(()=>document.fonts.ready)
 await p.screenshot({path:"../Proof/Layouts.jpg",clip:{x:0,y:0,width:1440,height:405},quality:95})
 await b.close()
})().catch(e=>{console.error(e);process.exit(1)})
