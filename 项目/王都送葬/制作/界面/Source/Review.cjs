const {chromium}=require("playwright-core"),fs=require("fs"),{pathToFileURL}=require('url'),path=require("path")
;(async()=>{
 const b=await chromium.launch({executablePath:"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",headless:true})
 const p=await b.newPage({viewport:{width:1680,height:1260}})
 await p.goto(pathToFileURL(path.resolve("../Proof/Checks.txt")).href)
 const proof=pathToFileURL(path.resolve("../Proof")).href+"/"
 const src=pathToFileURL(path.resolve(process.argv[2])).href+"/"
 async function sheet(out,names,base=proof){
 await p.setContent('<style>body{background:black;margin:0;display:grid;grid-template-columns:repeat(3,560px)}img{width:560px;height:315px;object-fit:contain}</style>'+names.map(i=>'<img src="'+base+i+'.jpg">').join(''))
 await p.evaluate(()=>Promise.all(Array.from(document.images,a=>a.decode())))
 await p.screenshot({path:"../Proof/"+out+".jpg",clip:{x:0,y:0,width:1680,height:Math.ceil(names.length/3)*315},quality:92})
 }
 await sheet("Overview",["Title","Pause","Settings","Rest","Growth","Arts","HUD","Enemy720","Death","Offering","Commit","Seal"])
 await sheet("Ritual",["R001","R016","R033","R039","R049","R080","R086","R110","R135","R151","R165","R197"],src)
 await sheet("Other",["Title43","TitleWide","Coffin","Inscription","Chapter","Chain","Prompt720","Hover","Pressed","Disabled","Cinema","Confirm"])
 let seen=await p.evaluate(async files=>Promise.all(files.map(async uri=>{
  const v=document.createElement('video');document.body.appendChild(v);v.muted=true;v.src=uri;await v.play()
  return new Promise(res=>{v.onended=()=>res([v.duration,v.getVideoPlaybackQuality().totalVideoFrames])})
 })),[proof+"Tide.mp4",proof+"Rites.mp4"])
 console.log(seen);await b.close()
})().catch(e=>{console.error(e);process.exit(1)})

