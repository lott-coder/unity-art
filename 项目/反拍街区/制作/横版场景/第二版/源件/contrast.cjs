// Offline exposure and parallax check. Reads real Unity cel rectangles and pivots; never writes to the target.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),crypto=require('crypto')
const root=process.argv[2],dest=path.join(__dirname,'../预览/叠景'),art=root+'/Assets/Resources/Backbeat/Stages/Art/',stages=require('../../源件/layers.json').stages,shot=path.join(__dirname,'../../../界面/预览/1920x1080-HUD.jpg')
fs.mkdirSync(dest,{recursive:true})
let cells={},files=new Set(),sha=b=>crypto.createHash('sha256').update(b).digest('hex')
for(let dir of ['Backbeat/Art/Apai','Resources/Backbeat/Enemies/Art','Backbeat/Resources/Backbeat/VFX/Art','Resources/Backbeat/Stages/Art']){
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
let positions=[
 [['Apai_Idle_00',-3.6,0],['Skater_RushWindup_27',1.3,0,0,1],['Bass_Idle_00',5.2,2.1,0,1]],
 [['Apai_R2_Slide_01',-1.5,-1.7],['Skater_RushWindup_27',-5.6,-1.7],['Skater_Idle_00',4.3,2.9,0,1],['Treble_Idle_00',1.8,.3,0,1]],
 [['Treble_WaveWindup_34',6.1,1.98,0,1],['Apai_R2_AirHammer_09',-1.6,1.98,2.03],['Treble_Idle_00',3.1,-2.25,0,1],['Skater_Idle_00',-6.4,.18]],
 [['Apai_R2_RushPunch_06',-2.6,.6],['Bass_HammerWindup_44',.5,.6,0,1],['Treble_Idle_00',6.3,2.1,0,1],['Skater_Idle_00',-6.9,-1.75],['Skater_Idle_09',4.1,-1.1,0,1]],
 [['Apai_R2_AirHammer_09',-3.6,.1,1.65],['Drop_TrackWindup_49',4.5,.1,0,1]],
 [['Apai_Win_21',-.36,-1.4]]
]
let hud
async function loadHud(){
 let {data,info}=await sharp(shot).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 for(let i=0;i<data.length;i+=4){
 let r=Math.abs(data[i]-56)+Math.abs(data[i+1]-55)+Math.abs(data[i+2]-89)
 data[i+3]=Math.min(255,Math.max(0,r-24)*9)
 }
 let crop=async (left,top,width,height)=>({input:await sharp(data,{raw:info}).extract({left,top,width,height}).png().toBuffer(),left,top})
 return [await crop(0,0,627,348),await crop(627,0,749,215),await crop(1376,0,544,348),await crop(478,947,960,133)]
}
async function cast(j,withHud=false){
 let group=positions[j].slice().sort((a,b)=>b[2]-a[2]),items=[]
 let add=async(key,x,y,dir,w,h)=>items.push(await cel(key,960+x*108,734.4-y*60.48,dir,w,h))
 for(let [k,x,y] of group)await add('Shadow_00',x,y)
 let warns=[['Rush',1.3-2.03,0,true,5.74,.65],['Rush',-5.6+2.03,-1.7,false,5.74,.65],['Wave',-1.35,1.98,true,14.9,.64],['Hammer',.5-1.16,.6,true,3.08,1.05],['Track',0,.1,true,17.6,.91]]
 if(warns[j]){let [n,x,y,dir,w,h]=warns[j];await add('Warn'+n+'_06',x,y,dir,w*108,h*108*1.12)}
 for(let [k,x,y,z=0,dir] of group)await add(k,x,y+z/.56,dir)
 if(withHud&&j!=5)items.push(...hud.filter((v,i)=>j===4||i!==1))
 return items
}
const draw=(w,h,list)=>sharp({create:{width:w,height:h,channels:4,background:'#00000000'}}).composite(list)

;(async()=>{
 let result=[],full=path.join(dest,'../Unity')
 let src=['Street-00','Alley-32','Platform-64','Roof-64','Radio-28','OnAir-28']
 for(let [j,n] of src.entries()){
 let layer=j?await cast(j):[
 await cel('Shadow_00',704,734),await cel('Shadow_00',911,734),await cel('Skater_Hurt_00',911,734,true),
 await cel('Apai_R2_Hammer_14',704,734),await cel('Hammer_02',891,640)]
 let photo=await sharp(path.join(full,n+'.png')).composite(layer).png().toBuffer()
 fs.writeFileSync(path.join(dest,n+'.png'),photo)
 result.push({input:await sharp(photo).resize(640,360).png().toBuffer(),left:j%2*646,top:Math.floor(j/2)*366})
 }
 await draw(1286,1092,result).png().toFile(path.join(dest,'六景合成.png'))
 fs.writeFileSync(path.join(dest,'来源.txt'),[...files].map(file=>sha(fs.readFileSync(file))+' '+file).join('\n'))
})()

