// Read-only checks on active content and delivery. No game code.
const fs=require('fs'),p=require('path'),hash=require('crypto'),assert=require('node:assert/strict')
const root=process.argv[2],base='Assets/Resources/Backbeat/',street=base+'Streets/',files=new Set(),report=[]
function read(f){files.add(f);return fs.readFileSync(p.join(root,f),'utf8').replace(/^\uFEFF/,'')}
function cfg(key){return JSON.parse(read(base+'Config/tb'+key+'.json'))}
const sha=f=>hash.createHash('sha256').update(fs.readFileSync(f)).digest('hex')
const tour=cfg('tour'),venues=cfg('venue'),lineup=cfg('lineup'),hazards=cfg('hazard'),mix=cfg('mix'),rivals=cfg('rival')
for(let [i,[step,chapter,scene,a,b=-1]] of [[12,10,'Sail',24],[12,10,'Surf',24],[12,10,'Depot',25],[12,10,'Bloom',25],[14,12,'Parade',23],[15,13,'Corona',-1],[13,11,'TideHall',22],[13,11,'StormDeck',22]].entries()){
 let id=18+i,t=tour.find(t=>t.id===id)
 assert.deepEqual([t.step,t.chapter,t.scene,t.nextA,t.nextB],[step,chapter,scene,a,b])
 report.push(JSON.stringify(t))
 if(id<24)continue
 let stops=venues.filter(v=>v.stage===id);assert.equal(stops.length,1)
 let s=stops[0];assert.deepEqual([s.id,s.centerX,s.order],[(id+1)*100+1,0,1])
 let foe=lineup.filter(e=>e.segment===s.id);assert.equal(foe.length,1);assert.equal(foe[0].enemy,id-5)
 report.push(JSON.stringify(s),JSON.stringify(foe[0]),JSON.stringify(rivals.find(f=>f.id===id-5)))
}
for(let [id,windup,active,width] of [['LyraString',48,56,.94],['LyraWell',62,12,2.24],['LyraBreach',52,12,9],['VoltDive',42,22,.92],['VoltRod',56,12,1.38],['VoltWings',64,12,2.95]]){
 const h=hazards.find(z=>z.id===id)
 assert.deepEqual([h.windup,h.active,h.width],[windup,active,width]);report.push(JSON.stringify(h))
}
assert.equal(mix.find(x=>x.id==='CoastFollow').value,20)
let old=fs.readFileSync('../预览/Unity/成品SHA256.txt','utf8').trim().split(/\r?\n/)
assert.equal(old.length,122)
let bytes=0
const ids=new Map()
for(let f of old){
 const rel=f.slice(66),path=p.join(root,street,rel)
 assert.equal(sha(path),f.slice(0,64),rel)
 if(rel.endsWith('.png')){assert.equal(sha(p.join('烘焙',p.basename(rel))),sha(path));bytes+=fs.statSync(path).size}
 if(rel.endsWith('.meta')){
 let key=fs.readFileSync(path,'utf8').match(/^guid: (\w+)/m)[1];assert.ok(!ids.has(key));ids.set(key,rel)
 }
}
const wing=base+'Stages/Art/Wings.png'
files.add(wing);ids.set(read(wing+'.meta').match(/^guid: (\w+)/m)[1],wing)
for(let line of old){
 let f=line.slice(66)
 if(!/\.(prefab|anim|controller)$/.test(f))continue
 for(let [,id] of fs.readFileSync(p.join(root,street,f),'utf8').matchAll(/guid: (\w+)/g))if(!id.startsWith('000000000000'))assert.ok(ids.has(id),f+' '+id)
}
report.push('New 122 files incl metas, 29 baked PNG '+bytes+' bytes, prefab/clip/controller GUIDs OK')
for(let who of ['Lyra','Volt']){
 let k=base+'Enemies/'+who+'.prefab';report.push(k+' present='+fs.existsSync(p.join(root,k)))
}
for(let name of ['Battle/BackbeatStage','Battle/StageView','Battle/PublicStageView','Battle/CoastHazards','Battle/PublicPatrol','Adventure/Encounter','Battle/SunReleaseView']){
 let file='Assets/Backbeat/'+name+'.cs',lines=read(file).split(/\r?\n/)
 report.push(file)
 for(let [i,l] of lines.entries())if(/TideHall|StormDeck|Lyra|Volt|Backdrop\(|Scene \?\?|int hold =|GetComponentsInChildren<Animator>|CoastFollow/.test(l))report.push((i+1)+'  '+l.trim())
}
for(let f of fs.readdirSync(p.join(root,'Assets/Backbeat/Battle')).filter(k=>k.endsWith('.cs'))){
 let rel='Assets/Backbeat/Battle/'+f
 if(files.has(rel))continue
 let lines=fs.readFileSync(p.join(root,rel),'utf8').split(/\r?\n/)
 for(let [i,l] of lines.entries())if(/TideHall|StormDeck|VoltApron/.test(l)){files.add(rel);report.push(rel+' '+(i+1)+' '+l.trim())}
}
report.push('SHA256 '+root)
for(let f of files)report.push(sha(p.join(root,f))+'  '+f)
fs.writeFileSync('../预览/工程核对.txt',report.join('\n')+'\n')
console.log('inputs, routes, hashes and dependencies clear')
