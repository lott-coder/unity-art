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
 await sheet("Overview",["Passage","Ford","Platform","Sluice","Drained","Both720","BellChoice","Sea720","EndSea","Afterword","AfterSea","Confirm"])
 await sheet("Notes",["Note1","Note2","Note3","Note4","Note5","Note6","Note7","Choice43","End43"])
 await sheet("Counterstep",["Player","Opponent","Both540","Ford","Platform","Drained","Stars","Simultaneous","Both720"])
 await sheet("Decision",["B040","B060","B067","B091","B119","B126","B150","B167","B198","B229","B255","B335"],src)
 let seen=await p.evaluate(async files=>Promise.all(files.map(async uri=>{
  const v=document.createElement('video');document.body.replaceChildren(v);v.muted=true;v.controls=false;v.src=uri
  v.width=1280;v.height=720;v.playbackRate=1
  return new Promise((res,rej)=>{v.onended=()=>res([v.duration,v.getVideoPlaybackQuality().totalVideoFrames,v.getVideoPlaybackQuality().droppedVideoFrames]);v.play().catch(rej)})
 })),[proof+"LastBell.mp4"])
 console.log(seen)
 await p.evaluate(async uri=>{
  const v=document.querySelector("video");v.src=uri
  await v.play();return new Promise(res=>{v.onended=()=>res()})
 },pathToFileURL(path.resolve("../../Proof/Rites.mp4")).href)
 await b.close()
})().catch(e=>{console.error(e);process.exit(1)})