// The only production write is adding the validated files by exact whitelist; abort on existing mismatched assets.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const [dir,temp]=process.argv.slice(2),src=__dirname,output=path.resolve(src,'../预览/Unity')
const base='Assets/Resources/Backbeat/Streets',target=path.join(dir,base),read=p=>fs.readFileSync(p,'utf8').trim(),sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex')
const {runs,details,plates}=require('./kit.json')
let report=[]
const line=s=>{report.push(s);console.log(s)}
let paths=[]
for(let r of runs)paths.push(r.n+'.prefab')
for(let f of details)paths.push('Art/'+f.key+'.png')
for(let k of plates)paths.push('Art/MD_'+k.id+'.png')
for(let key of details.map(k=>k.key).concat(runs.map(k=>k.n)))paths.push('Motion/'+key+'.anim','Motion/'+key+'.controller')
assert.equal(new Set(paths).size,61)
let wanted=paths.flatMap(p=>[p,p+'.meta']).sort()
function scan(pkg,at,n){
 const rows=read(pkg).split(/\r?\n/)
 assert.equal(rows.length,n)
 for(let row of rows){let f=path.resolve(at,row.slice(66));assert.equal(sha(f),row.slice(0,64).toLowerCase(),f)}
 line(n+' verified '+pkg)
}
for(let [name,n] of [['',100],['第二版',74],['全城开麦',174],['第五关决战',56],['零号天井',72],['逐日海岸',182]])scan(path.resolve(src,'../../',name,'预览/Unity/成品SHA256.txt'),name?target:path.resolve(target,'../Stages'),n)
const proof=path.resolve(output,'../合景原件.txt');if(fs.existsSync(proof))scan(proof,dir,read(proof).split(/\r?\n/).length)
const listing=path.join(output,'成品SHA256.txt')
if(temp){
 assert.equal(read(path.join(temp,'owner.txt')),'MasterDuet70d8-20261224')
 const from=path.join(temp,base)
 const original=path.join(dir,'Assets')
 let ids=new Map()
 for(let f of paths){
  const id=read(path.join(from,f+'.meta')).match(/^guid: (\w+)/m)[1]
  assert(!ids.has(id));ids.set(id,f)
 }
 for(let f of fs.readdirSync(original,{recursive:true}).filter(f=>f.endsWith('.meta'))){
  const md=path.join(original,f),id=read(md).match(/^guid: (\w+)/m)?.[1]
  if(ids.has(id))assert.equal(md,path.join(target,ids.get(id)+'.meta'))
 }
 line('New GUID preflight '+ids.size)
 for(let f of wanted){
  const a=path.join(from,f),b=path.join(target,f)
  assert(fs.statSync(a).isFile())
  if(fs.existsSync(b))assert.equal(sha(a),sha(b),b)
  if(f.endsWith('.png'))assert.equal(sha(a),sha(path.join(src,'烘焙',path.basename(f))))
 }
 if(process.argv[4]!=='add')return
 for(let f of wanted){
  const b=path.join(target,f)
  if(!fs.existsSync(b))fs.copyFileSync(path.join(from,f),b,fs.constants.COPYFILE_EXCL)
 }
 fs.writeFileSync(listing,wanted.map(f=>sha(path.join(from,f))+'  '+path.normalize(f)).join('\n')+'\n')
}
scan(listing,target,122)
line('Files verified in '+target)
fs.writeFileSync(path.join(output,'交付复核.txt'),report.join('\n')+'\n')

