
const sharp=require('sharp'),fs=require('fs'),keys=require('./streets.json'),path=require('path')
async function grid(rows,width,height,n,file){
 let list=[]
 for(let [j,item] of rows.entries()){
 const src=path.join('../预览/Unity',item+'.png')
 list.push({left:j%n*(width+6),top:Math.floor(j/n)*(height+6),input:await sharp(src).resize(width,height).png().toBuffer()})
 }
 await sharp({create:{width:n*(width+6)-6,height:Math.ceil(rows.length/n)*(height+6)-6,channels:3,background:'#0c0a18'}}).composite(list).png().toFile('../预览/'+file+'.png')
}
;(async()=>{
 let all=keys.map(z=>z[0])
 for(let k=0;k<9;k+=3){
 let a=all.slice(k,k+3)
 await grid(a.flatMap(t=>['00','32','64'].map(x=>t+'-'+x)),512,288,3,['潮汐线','天际线','全城开麦'][k/3])
 await grid(a.flatMap(t=>['08','16','24','40','48','56'].map(x=>t+'-'+x)),368,207,3,'过渡'+k)
 }
 await grid(all.flatMap(t=>['00','32','64'].map(x=>t+'-'+x)),416,234,3,'全城二十七景')
 await grid(all.map((t,j)=>t+'-loop'+[0,32,64,32,64,32,32,64,64][j]),464,261,3,'九景')
 await grid(['Summit-loop64','Broadcast-loop64'],840,473,1,'静音与复播')
})()

