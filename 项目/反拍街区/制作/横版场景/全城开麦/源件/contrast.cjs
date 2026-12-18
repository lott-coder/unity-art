// Offline exposure and parallax check. Reads real Unity cel rectangles and pivots; never writes to the target.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),crypto=require('crypto')
const root=process.argv[2],dest=path.join(__dirname,'../预览/叠景'),art=root+'/Assets/Resources/Backbeat/Stages/Art/',stages=require('../../源件/layers.json').stages,shot=path.join(__dirname,'../../../界面/预览/公测/17-战斗HUD.jpg')
fs.mkdirSync(dest,{recursive:true})
let cells={},files=new Set(),sha=b=>crypto.createHash('sha256').update(b).digest('hex')
for(let dir of ['Backbeat/Art/Apai','Backbeat/Art/Mio','Resources/Backbeat/Enemies/Art','Backbeat/Resources/Backbeat/VFX/Art','Resources/Backbeat/Stages/Art']){
 let folder=root+'/Assets/'+dir
 for(let f of fs.readdirSync(folder).filter(x=>x.endsWith('.png.meta'))){
 let file=folder+'/'+f.slice(0,-5),s=fs.readFileSync(file+'.meta','utf8'),ppu=+s.match(/spritePixelsToUnits: ([.\d]+)/)[1]
 for(let r of s.matchAll(/      name: (\S+)\s+rect:\s+serializedVersion: 2\s+x: (\d+)\s+y: (\d+)\s+width: (\d+)\s+height: (\d+)\s+alignment: \d+\s+pivot: \{x: (.+), y: (.+)\}/g)){
 let [x,y,w,h,ax,ay]=r.slice(2).map(Number);cells[r[1]]={file,x,y,w,h,ax,ay,ppu}
 }
 }
}
let cache={}
async function cel(name,X,Y,flip=false,ww,hh){
 let item=cells[name];if(!item)throw Error(name)
 let {file,x,y,w,h,ax,ay,ppu}=item,key=[name,flip,ww,hh].join('_')
 let W=Math.round(ww||w*108/ppu),H=Math.round(hh||h*108/ppu)
 if(!cache[key]){
 let image=sharp(file),meta=await image.metadata()
 let buff=await image.extract({left:x,top:meta.height-h-y,width:w,height:h}).resize(W,H,{fit:'fill'}).png().toBuffer()
 cache[key]=flip?await sharp(buff).flop().png().toBuffer():buff;files.add(file)
 }
 return {input:cache[key],left:Math.round(X-W*(flip?1-ax:ax)),top:Math.round(Y-H*(1-ay))}
}

const tests=[
 ['Harbor-00','Hooker_City_HookWindup','WarnHook',0,6.1,.83,0],
 ['Rink-32','Anchor_City_AnchorHookWindup','WarnAnchorHook',1.7,7.8,.91,1],
 ['Dock-64','Anchor_City_AnchorSlamWindup','WarnAnchorSlam',-.5,5.8,1.82,2],
 ['Overpass-32','Cutter_City_CutWindup','WarnCut',1.55,2.6,1.57,1],
 ['Mirror-64','Twin_City_TwinCutWindup','WarnTwinCut',-1.65,3.5,1.45,0],
 ['Theater-64','Twin_City_TwinWaveWindup','WarnTwinWave',1.7,12.7,.77,2],
 ['Plaza-32','Hooker_City_HookWindup','WarnHook',-.68,6.7,1.09,0],
 ['Summit-64','Zero_City_ZeroRingWindup','WarnZeroRing',.47,15.55,.94,1],
 ['Broadcast-64','','',0,0,0,3]
]
const draw=(width,height,parts)=>sharp({create:{width,height,channels:4,background:'#0d0b1c'}}).composite(parts)
function findKey(base,at){
 let set=Object.keys(cells).filter(n=>n.startsWith(base+'_')&&/^\d+$/.test(n.slice(base.length+1))).sort()
 if(!set.length)throw Error('No sprite '+base)
 return set[Math.floor(at*(set.length-1))]
}
async function overlay(n,en,threat,line,w,h,hero){
 let layers=[]
 const combat=n!=='Broadcast-64'
 let heroes=['Apai_R2_Slide_01',findKey('Mio_Live_BatSwing',.57),'Apai_R2_AirHammer_09',findKey('Mio_Live_Win',.57)]
 let add=async(name,x,y,z,flip,ww,hh)=>layers.push(await cel(name,960+x*108,734.4-y*60.48-z*108,flip,ww,hh))
 let cast=[[heroes[hero],hero===3?0:-2.41,line,hero===2?1.88:0,false]]
 if(combat){
  let pos=threat.includes('Cut')?-2.45:threat.includes('Slam')?2.12:0
  await add(findKey(threat,.75),pos,line,0,true,Math.round(w*108),Math.round(h*108*1.12))
  for(let f of [-1,1])await add(findKey('WallEdge',.44),8.1*f,0,0,f<0,undefined,Math.round(4.3*108))
  cast.push([findKey(en,.88),threat.includes('Slam')?2.1:4.13,line,0,true])
  if(!n.startsWith('Summit'))cast.push([findKey(n.startsWith('Plaza')?'Cutter_City_Idle':'Skater_Idle',.3),-5.45,line<0?2.3:-1.93,0,false])
  if(n.startsWith('Plaza')||n.startsWith('Overpass'))cast.push([findKey('Bass_Idle',.3),6.9,line<0?2.1:-1.7,0,true])
 }
 for(let [,x,y] of cast)await add('Shadow_00',x,y,0,false)
 for(let a of cast.sort((a,b)=>b[2]-a[2]))await add(...a)
 return layers
}
;(async()=>{
 const board=[]
 for(let [i,row] of tests.entries()){
 let src=path.join(dest,'../Unity',row[0]+'.png')
 let parts=await overlay(...row)
 let pic=await sharp(src).composite(parts).png().toBuffer()
 fs.writeFileSync(path.join(dest,row[0]+'.png'),pic)
 board.push({input:await sharp(pic).resize(512,288).png().toBuffer(),left:i%3*518,top:Math.floor(i/3)*294})
 if(i===6){
  const {data,info}=await sharp(shot).resize(1920,1080).ensureAlpha().raw().toBuffer({resolveWithObject:true})
  const rgb=Array.from(data.subarray((540*1920+960)*4,(540*1920+960)*4+3))
  for(let k=0;k<data.length;k+=4){
   let diff=Math.abs(data[k]-rgb[0])+Math.abs(data[k+1]-rgb[1])+Math.abs(data[k+2]-rgb[2])
   data[k+3]=Math.min(Math.max(diff-22,0)*9,255)
  }
  await sharp(pic).composite([{input:data,raw:info}]).resize(1920).png().toFile(path.join(dest,'广场界面压力.png'));files.add(shot)
 }
 }
 await draw(1548,876,board).png().toFile(path.join(dest,'九景对照.png'))
 fs.writeFileSync(path.join(dest,'来源.txt'),[...files].map(n=>sha(fs.readFileSync(n))+'  '+n).join('\n'))
})()

