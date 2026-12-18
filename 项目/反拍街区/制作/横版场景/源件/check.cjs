// Offline exposure and parallax check. Reads real Unity cel rectangles and pivots; never writes to the target.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),crypto=require('crypto')
const root=process.argv[2],dest=path.join(__dirname,'../预览/叠景'),art=root+'/Assets/Resources/Backbeat/Stages/Art/',stages=require('./layers.json').stages,shot=path.join(__dirname,'../../界面/预览/1920x1080-HUD.jpg')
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
 [['Apai_Slide_06',-1.5,-1.7],['Skater_RushWindup_27',-5.6,-1.7],['Skater_Idle_00',4.3,2.9,0,1],['Treble_Idle_00',1.8,.3,0,1]],
 [['Treble_WaveWindup_34',6.1,1.98,0,1],['Apai_Apex_04',-1.6,1.98,2.03],['Treble_Idle_00',3.1,-2.25,0,1],['Skater_Idle_00',-6.4,.18]],
 [['Apai_Idle_08',-2.6,.6],['Bass_HammerWindup_44',.5,.6,0,1],['Treble_Idle_00',6.3,2.1,0,1],['Skater_Idle_00',-6.9,-1.75],['Skater_Idle_09',4.1,-1.1,0,1]],
 [['Apai_Apex_04',-3.6,.1,1.65],['Drop_TrackWindup_49',4.5,.1,0,1]],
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
const dims={street:[1920,1080],wide:[2544,1096],narrow:[1944,1456]}
async function layer(md,u,i){
 let ly=md.layers[i==6?4:i],dx=[.30,.13,0,-.48,.28,.13,-.28][i]*108*(i==4||i==6?(i==4?1-u:1+u):u)
 if(i===5)return cel(ly.name+'_00',ly.px+dx+556,ly.py+320)
 let f=art+ly.name+'.png',key=ly.name+i
 if(!cache[key])cache[key]=await (i==6?sharp(f).flop():sharp(f)).raw().toBuffer({resolveWithObject:true})
 let {data,info}=cache[key]
 return {input:data,raw:info,left:Math.round((i==6?1920-ly.px:ly.px)+dx+556-info.width/2),top:Math.round(ly.py+320-info.height/2)}
}
async function all(){
 hud=await loadHud()
 let results=[],post=[],gg=[]
 for(let [j,md] of stages.entries()){
 let p=await cast(j),ch=await cast(j,true),checks=[]; await draw(1920,1080,p).png().toFile(path.join(dest,md.n+'-Cast.png'))
 for(let u of [-1,0,1]){
 let imgs=await Promise.all([0,1,5,2,3,4,6].map(i=>layer(md,u,i)))
 let {data,info}=await draw(3040,1730,imgs).raw().toBuffer({resolveWithObject:true})
 let pic=sharp(data,{raw:info})
 for(let [w,h] of [dims.wide,dims.narrow]){
 let holes=0
 for(let y=860-h/2;y<860+h/2;y++)for(let x=1516-w/2;x<1516+w/2;x++)if(data[4*(y*3040+x)+3]<255)holes++
 if(holes) throw Error(md.n+' '+holes+' '+u)
 }
 let view=await pic.clone().extract({left:556,top:320,width:1920,height:1080}).png().toBuffer()
 let foot=await sharp(view).extract({left:85,top:550,width:1750,height:369}).raw().toBuffer()
 checks.push(sha(foot))
 if(u!==0||j===3)gg.push({input:await sharp(view).resize(480,270).png().toBuffer(),left:u===1?484:0,top:j*274,u})
 if(u===0){
 let sample=await sharp(view).composite(p).png().toBuffer()
 let test=await sharp(view).composite(ch).png().toBuffer()
 await sharp(test).resize(1280,720).png().toFile(path.join(dest,md.n+'-HUD.png'))
 await sharp(sample).png().toFile(path.join(dest,md.n+'.png'))
 post.push({input:await sharp(test).resize(640,360).png().toBuffer(),top:Math.floor(j/2)*366,left:j%2*646})
 }
 }
 if(new Set(checks).size!==1)throw Error('walkable area changed '+md.n)
 results.push(md.n+'  [-1,0,1] [2544×1096,1944×1456] uncovered=0  floor SHA256='+checks[0]);console.log(results.at(-1))
 }
 await draw(1286,1092,post).png().toFile(path.join(dest,'街面合景.png'))
 await draw(964,1640,gg.filter(g=>g.u).map(({u,...rest})=>rest)).png().toFile(path.join(dest,'左右极限.png'))
 files.add(shot)
 for(let file of files)results.push(sha(fs.readFileSync(file))+' '+file)
 fs.writeFileSync(path.join(dest,'检查.txt'),results.join('\n'))
}
all()

