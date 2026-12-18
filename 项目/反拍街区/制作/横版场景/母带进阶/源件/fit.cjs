const fs=require('node:fs'),path=require('node:path'),hash=require('node:crypto'),assert=require('node:assert/strict')
const [g,t]=process.argv.slice(2),back='Assets/Resources/Backbeat/',fx='Assets/Backbeat/Resources/Backbeat/VFX/'
assert.ok(['MasterDuet70d8-20261224'].includes(fs.readFileSync(path.join(t,'owner.txt'),'utf8').trim()))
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

const motions={Lyra:['LyraString','LyraWell','LyraBreach'],Volt:['VoltDive','VoltRod','VoltWings']}
for(let name of ['Shadow','WallEdge','LyraHarp','LyraSplash','LyraTail','VoltBolt','VoltCurtain','VoltSafe','VoltApron','VoltWake'])add(fx+name+'.prefab')
for(let [name,shots] of Object.entries(motions)){
 for(let shot of shots)for(let p of ['Warn','Fire'])add(fx+p+shot+'.prefab')
 const actor=back+'Enemies/'+name+'.prefab'
 const needed=shots.flatMap(s=>['Windup','Active'].map(q=>s+q))
 const prefix=back+'Enemies/Motion/'+name+'_'
 if(fs.existsSync(path.join(g,actor))&&needed.every(s=>fs.existsSync(path.join(g,prefix+s+'.anim')))){
  add(actor);for(let k of [...needed,'Idle','Frenzy','Broken','Down','Out','Feint'])add(prefix+k+'.anim');for(let fxName of ['Break','Phase','Gap','Out'])add(fx+name+fxName+'.prefab')
  console.log(name,'included')
 }else console.log('No matching actor yet',name)
}
for(let [who,motion,items] of [['Apai','Motion',['Run','AirHammer','Win']],['Mio','MioMotion',['Run','BatSlide','Win']],['Rin','RinMotion',['Run','BladeDash','Win']]]){
 add(back+'Hero/'+who+'.prefab')
 for(let n of items)add(back+'Hero/'+motion+'/'+n+'.anim')
}
let log=[]
for(let f of [...list].sort()){
 let to=path.join(t,f),from=path.join(g,f);assert.ok(to.startsWith(t+'\\Assets\\'))
 fs.mkdirSync(path.dirname(to),{recursive:true});fs.copyFileSync(from,to)
 log.push(hash.createHash('sha256').update(fs.readFileSync(to)).digest('hex')+'  '+f)
}
fs.writeFileSync('../预览/合景原件.txt',log.join('\n')+'\n')
console.log(log.length)



