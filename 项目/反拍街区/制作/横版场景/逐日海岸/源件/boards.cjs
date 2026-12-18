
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

const all=keys.map(x=>x[0]),street=all.slice(0,8)
 const triplet=n=>['00','32','64'].map(s=>n+'-'+s)
 await grid(street.flatMap(triplet),448,252,3,'长街二十四景')
 for(let j of [0,4])await grid(street.slice(j,j+4).flatMap(n=>['08','16','24','40','48','56'].map(s=>n+'-'+s)),352,198,3,'沿街'+j)
 await grid(['Sunpier-cue0','Sunpier-cue40','Sunpier-cue112','Corona-00','CoronaLive-cue32','CoronaLive-00'],528,297,3,'破晓与复明')
 await grid(['Corona-00','CoronaLive-00'],912,513,1,'日冕剧场')
 await grid(['Sunpier-loop0','Market-loop32','Ridge-loop32','Sail-loop64','Surf-loop0','Depot-loop64','Bloom-loop32','Parade-loop0','Corona-loop0'],512,288,3,'海岸九景')
 const fit=k=>'../合景/'+k
 let shots=['Sunpier-SkipWheel','Market-SkipWheel','Ridge-FlagPress','Sail-SkipWheel','Surf-SkipWheel','Depot-FlagPress','Bloom-FlagPress','Parade-FlagPress']
 await grid(shots.flatMap(s=>[fit(s+'Windup'),fit(s+'Active')]),448,252,4,'白昼预警')
 await grid(['RollWindup','RollActive','EclipseWindup','EclipseActive','FlareWindup','FlareActive','EclipseActiveR'].map(n=>fit('Corona-Helio'+n)).concat(fit('CoronaLive-WinActive')),608,342,2,'日轮合景')
 await grid(shots.map((s,k)=>fit(s+(k%3===2?'Windup':'Active'))).concat(fit('Corona-HelioEclipseActive')),512,288,3,'第二城合景')
})()

