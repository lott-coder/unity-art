const fs=require('fs'),path=require('path'),{lib}=require('./walk.cjs'),{runs}=require('./routes.json')
let layers={}
for(let {n,layers:ls,cols,seconds,cells,w,h} of lib){
 let {name,ppu}=ls[5]
 layers[n]={name,w,h,ppu,cols,seconds,cells,file:(n==='Steam'||n==='Beacon'?'源件/烘焙/':'../源件/烘焙/')+name+'.png'}
}
fs.writeFileSync('reel.js','window.Reel='+JSON.stringify({runs,layers})+';\n')

