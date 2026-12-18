// Read-only audit of the delivered game and studio inputs. Prints a report to stdout.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const project=path.resolve(process.argv[2]),stage=path.resolve(__dirname,'../..'),proof=path.resolve(__dirname,'../预览')
const assets=path.join(project,'Assets'),short=path.join(assets,'Resources','Backbeat')
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'').trim().split(/\r?\n/)
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex')
function compare(file,base,n){
 const files=read(file).filter(x=>/^[a-f0-9]{64}  /i.test(x))
 assert.equal(files.length,n)
 const paths=files.map(row=>{
  const p=path.resolve(base,row.slice(66))
  assert.equal(sha(p),row.slice(0,64).toLowerCase(),p)
  return p
 })
 assert.equal(new Set(paths).size,n)
 console.log(path.relative(stage,file)+'  '+n+' SHA256 OK')
 return paths
}
console.log('Target '+project)
let latest
for(let [folder,n] of [['',100],['第二版',74],['全城开麦',174],['第五关决战',56],['零号天井',72]]){
 latest=compare(path.join(stage,folder,'预览/Unity/成品SHA256.txt'),path.join(short,folder?'Streets':'Stages'),n)
}
compare(path.join(proof,'合景原件.txt'),project,196)
const ui=read(path.join(proof,'顶栏原件.txt')).slice(2)
for(let row of ui)assert.equal(sha(row.slice(66)),row.slice(0,64))
console.log(ui.length+' HUD/pose image references OK (offline overlay)')
const id=p=>fs.readFileSync(p,'utf8').match(/^guid: ([a-f0-9]{32})/m)[1]
const guids=new Map()
for(const meta of latest.filter(f=>f.endsWith('.meta'))) guids.set(id(meta),meta)
assert.equal(guids.size,36)
let located=0
for(let entry of fs.readdirSync(assets,{recursive:true})){
 if(!entry.endsWith('.meta'))continue
 const p=path.join(assets,entry),record=fs.readFileSync(p,'utf8').match(/^guid: ([a-f0-9]{32})/m)
 if(record&&guids.has(record[1])){
  assert.equal(guids.get(record[1]),p)
  located++
 }
}
assert.equal(located,36)
console.log('36 unique new GUIDs in Assets')
const png=latest.filter(f=>f.endsWith('.png'));assert.equal(png.length,25)
for(let f of png){
 const base=path.basename(f)
 assert.equal(sha(path.join(__dirname,'烘焙',base)),sha(f),base)
 assert.ok(fs.statSync(path.join(__dirname,'分层',base.replace('.png','.svg'))).size>32,base)
}
console.log('25 matching PNGs and corresponding editable SVG files')
const kit=require('./kit.json')
for(let [i,entry] of kit.runs.entries()){
 const roots=[...new Set(entry.parts.map(o=>o.layer))].sort()
 assert.deepEqual(roots,kit.layers.map(o=>o.name).sort())
 const curves=entry.parts.flatMap(o=>o.keys)
 assert.equal(Math.max(...curves.map(a=>a.f)),[30,78,92][i])
 assert.ok(entry.parts.every(o=>o.sort>=-200&&o.sort<=-150))
 if(i<2)assert.ok(!entry.parts.some(o=>['Output','FloorLive','Fans','OnAir','Sunrise','Uptown','Harbor','Downtown','Console'].includes(o.id)))
 console.log(entry.n+'  '+entry.parts.length+' renderers, 7 layers, '+entry.ticks+' ticks. Live-only pieces isolated.')
}
const mp=path.join(proof,'零号天井.mp4')
assert.ok(read(path.join(proof,'Unity','验收摘录.txt')).some(s=>s.toLowerCase().includes(sha(mp))))
console.log('MP4 matches captured digest')
