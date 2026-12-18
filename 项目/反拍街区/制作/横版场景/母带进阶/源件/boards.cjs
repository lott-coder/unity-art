const sharp=require('sharp'),fs=require('fs'),assert=require('assert/strict'),{runs}=require('./kit.json')
const dir='../预览/',U=dir+'Unity/'
async function board(keys,n,width,file,ratio=16/9){
 let h=Math.round(width/ratio),tiles=[]
 for(let [i,k] of keys.entries())tiles.push({input:await sharp(dir+k+'.png').resize(width,h,{fit:'fill'}).png().toBuffer(),left:i%n*(width+5),top:Math.floor(i/n)*(h+5)})
 await sharp({create:{width:n*(width+5)-5,height:Math.ceil(keys.length/n)*(h+5)-5,channels:3,background:'#0c101f'}}).composite(tiles).png().toFile(dir+file+'.png')
}
async function main(){
 if(process.argv[2]==='fit'){
 await board(['Idle','Frenzy','Feint','Broken','Down','Out'].flatMap(t=>['合景/Lyra'+t,'合景/Volt'+t]),2,556,'登场至落败')
 let names=['LyraString','VoltDive','LyraWell','VoltRod','LyraBreach','VoltWings']
 for(let state of ['Windup','Active'])await board(names.map(k=>'合景/'+k+state),2,784,'六招'+(state==='Windup'?'预警':'释放'))
 await board(['LyraStringWindup','VoltRodWindup','LyraBreachActive','VoltWingsActive','LyraClear','VoltClear'].map(k=>'合景/'+k),2,720,'双场合景')
 return
 }
 let reports=[]
 let keys=runs.map(r=>'Unity/'+r.n+'-'+r.ticks)
 await board([0,3,1,4,2,5].map(j=>keys[j]),2,812,'舞台六景')
 await board([0,3,1,4,2,5].map(j=>'Unity/'+runs[j].n+'-wide'),2,658,'宽屏',21/9)
 await board([0,3,1,4,2,5].map(j=>'Unity/'+runs[j].n+'-narrow'),2,540,'窄屏',4/3)
 let old,prev
 for(let [i,r] of runs.entries()){
  const png=f=>U+r.n+'-'+f+'.png'
  let first=await sharp(png('align0')).raw().toBuffer()
  if(i%3!==0){assert.ok(first.equals(prev),r.n);reports.push('Aligned 1920 × 1080 ambient F0, previous end = '+r.n+' start')}
  prev=await sharp(png('align'+r.ticks)).raw().toBuffer()
  let list=fs.readdirSync(U).filter(f=>f.match(new RegExp('^'+r.n+'-\\d+\\.png$')))
  if(i%3===0)old=null
  for(let img of list){
   let data=await sharp(U+img).extract({left:0,top:550,width:1920,height:369}).raw().toBuffer()
   if(!old)old=data
   assert.ok(old.equals(data),img)
  }
  reports.push('Y550..918 inclusive all columns identical × '+list.length+' '+list.join(' '))
 }
 fs.writeFileSync(dir+'接缝与走面.txt',reports.join('\n')+'\n')
 console.log(reports.length)
}
main().catch(e=>{console.error(e);process.exitCode=1})

