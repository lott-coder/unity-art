const fs=require('node:fs'),path=require('node:path'),hash=require('node:crypto'),assert=require('node:assert/strict')
const [g,t]=process.argv.slice(2),back='Assets/Resources/Backbeat/',fx='Assets/Backbeat/Resources/Backbeat/VFX/'
assert.equal(fs.readFileSync(path.join(t,'owner.txt'),'utf8').trim(),'Gate70d8-20261217')
assert.notEqual(path.resolve(g),path.resolve(t))
let known=new Map(),list=new Set()
function collect(f){
 for (let entry of fs.readdirSync(f,{withFileTypes:true})){
 const file=path.join(f,entry.name)
 if(entry.isDirectory())collect(file)
 else if(/\.meta$/.test(file)){let v=fs.readFileSync(file,'utf8').match(/^guid: (\w+)/m);if(v)known.set(v[1],path.relative(g,file.slice(0,-5)))}
 }
}
collect(path.join(g,'Assets'))
function add(f){
 f=path.normalize(f)
 if(list.has(f))return
 assert.ok(/\.(anim|prefab|mat|shader|png)$/.test(f),f)
 list.add(f);list.add(f+'.meta')
 if(f.endsWith('.png'))return
 for(let [,id] of fs.readFileSync(path.join(g,f),'utf8').matchAll(/guid: ([0-9a-f]{32})/g)){
 if(/^0000000000000000/.test(id))continue
 if(!known.has(id))throw Error(f+' '+id)
 add(known.get(id))
 }
}
for (let n of ['WallEdge','Shadow','SurgeSpout','PrismBeam']) add(fx+n+'.prefab')
for(let [boss,moves] of [['Prism',['PrismPair','PrismRow','PrismColumn']],['Surge',['SurgeFlood','SurgeRoll']]]){
 add(back+'Enemies/'+boss+'.prefab')
 for(let key of moves){
  for(let ph of ['Active','Windup'])add(back+'Enemies/Motion/'+boss+'_'+key+ph+'.anim')
  for(let ph of ['Warn','Fire'])add(fx+ph+key+'.prefab')
 }
 for(let s of ['Break','Rebound'])add(back+'Enemies/Motion/'+boss+'_'+s+'.anim')
}
for(let n of ['Apai','Mio'])add(back+'Hero/'+n+'.prefab')
for(let n of ['AirHammer','Slide','Run','Jab'])add(back+'Hero/Motion/'+n+'.anim')
for(let n of ['BatSwing','Run','BatSlide'])add(back+'Hero/MioMotion/'+n+'.anim')
let log=[]
for(let f of [...list].sort()){
 const to=path.join(t,f),from=path.join(g,f);assert.ok(to.startsWith(t+'\\Assets\\'))
 fs.mkdirSync(path.dirname(to),{recursive:true});fs.copyFileSync(from,to)
 log.push(hash.createHash('sha256').update(fs.readFileSync(to)).digest('hex')+'  '+f)
}
fs.writeFileSync('../预览/合景原件.txt',log.join('\n')+'\n')
console.log(log.length)
