const fs=require('fs'),sharp=require('sharp'),hash=require('crypto'),p='../预览/',img='../../../界面/预览/公测/17-战斗HUD.jpg'
;(async()=>{
 const {data,info}=await sharp(img).resize(1920,1080).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 const rgb=Array.from(data.subarray((540*1920+960)*4,(540*1920+960)*4+3))
 for(let k=0;k<data.length;k+=4){
 let diff=Math.abs(data[k]-rgb[0])+Math.abs(data[k+1]-rgb[1])+Math.abs(data[k+2]-rgb[2])
 data[k+3]=Math.min(Math.max(diff-22,0)*9,255)
 }
 let tiles=[]
 for(let [i,key] of ['WarnSurgeFlood','FirePrismRow'].entries()){
  let a=await sharp(p+'合景/'+key+'.png').composite([{input:data,raw:info}]).png().toBuffer()
  tiles.push({input:await sharp(a).resize(816).png().toBuffer(),left:i*822,top:0})
 }
 await sharp({create:{width:1638,height:459,channels:3,background:'#0a081c'}}).composite(tiles).png().toFile(p+'界面遮挡.png')
 fs.writeFileSync(p+'界面原件.txt',hash.createHash('sha256').update(fs.readFileSync(img)).digest('hex')+'  '+img+'\n')
 let before=[]
 for(let [i,key] of ['改前/Sluice-loop','Unity/Sluice-frame130'].entries()){
 let q=await sharp(p+key+'.png').resize(1920,1080).png().toBuffer()
 before.push({left:i*689,top:0,input:await sharp(q).extract({left:36,top:51,width:683,height:462}).png().toBuffer()})
 }
 await sharp({create:{width:1372,height:462,channels:3,background:'#080814'}}).composite(before).png().toFile(p+'闸窗修订.png')
})()
