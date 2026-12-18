
const sharp=require('sharp')
;(async()=>{
 const jobs=[
 ['Rink-24',440,883,276,99,2],['Dock-48',810,87,541,338,1],['Overpass-16',484,58,536,291,1],['Mirror-32',810,64,556,305,1]
 ]
 let results=[],y=0
 for(let [key,left,top,width,height,scale] of jobs){
 for(let [idx,dir] of ['返修前','Unity'].entries()){
 let buf=await sharp('../预览/'+dir+'/'+key+'.png').extract({left,top,width,height}).resize(width*scale,height*scale).png().toBuffer()
 results.push({left:idx*564,top:y,input:buf})
 }
 y+=height*scale+6
 }
 await sharp({create:{width:1120,height:y-6,channels:3,background:'#100d1e'}}).composite(results).png().toFile('../预览/收边与悬挂.png')
})()

