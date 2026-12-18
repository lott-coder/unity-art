const fs=require('fs'),sharp=require('sharp'),hash=require('crypto')
const scenes=['Sluice','Spire'],skills=['SurgeRoll','SurgeFlood','PrismPair','PrismRow','PrismColumn']
const root='../预览/',base='Unity/',fit='合景/'
async function grid(items,n,w,h,out){
 let z=[]
 for(let [i,id] of items.entries())z.push({input:await sharp(root+id+'.png').resize(w,h).png().toBuffer(),left:i%n*(w+6),top:Math.floor(i/n)*(h+6)})
 await sharp({create:{width:n*(w+6)-6,height:Math.ceil(items.length/n)*(h+6)-6,channels:3,background:'#080814'}}).composite(z).png().toFile(root+out+'.png')
}
;(async()=>{
 await grid(scenes.map(s=>base+s+'-frame130'),2,800,450,'双景')
 await grid(skills.flatMap(s=>['Warn','Fire'].map(c=>fit+c+s)),2,592,333,'五招对照')
 await grid(scenes.flatMap(s=>['-break','-rebound'].map(c=>fit+s+c)),2,560,315,'边缘')
 await grid(['FireSurgeRoll','WarnPrismPair'].map(s=>fit+s),2,864,486,'对决')
 let log=[]
 for(let s of scenes){
 let main,ground,files=fs.readdirSync(root+base).filter(n=>n.startsWith(s+'-frame')||n===s+'-00.png').sort()
 for(let f of files){
 let rgb=await sharp(root+base+f).removeAlpha().raw().toBuffer()
 let strip=rgb.subarray(550*1920*3,919*1920*3)
 if(!main){main=rgb;ground=strip}
 let count=0,deep=0,top=1080
 for(let i=0;i<rgb.length;i+=3)if(rgb[i]!=main[i]||rgb[i+1]!=main[i+1]||rgb[i+2]!=main[i+2]){count++;deep=Math.floor(i/5760);top=Math.min(top,deep)}
 if(!strip.equals(ground))throw Error(f+' motion on combat floor')
 log.push([f,count,top>deep?'-':top,deep,hash.createHash('sha256').update(strip).digest('hex')].join('\t'))
 }
 }
 fs.writeFileSync(root+'走面对位.tsv','frame\tchanged pixels vs first\tfirst row\tlast row\ty550..918 SHA256\n'+log.join('\n'))
})()
