
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('node:assert/strict')
const root=path.resolve(process.argv[2]),read=file=>fs.readFileSync(path.join(root,file),'utf8').replace(/^\uFEFF/,'')
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(path.resolve(root,f))).digest('hex')
const base='Assets/Resources/Backbeat/',cfg=name=>JSON.parse(read(base+'Config/'+name+'.json')),stages=cfg('tbtour'),segments=cfg('tbsegment').concat(cfg('tbvenue')),art=require('./streets.json'),logs=[],used={}
assert.equal(stages.length,13)
for(let row of stages){
 let map=base+'Streets/'+row.scene+'.prefab',src=read(map)
 assert.ok(src.includes('m_Name: '+row.scene+'\n')||src.includes('m_Name: '+row.scene+'\r\n'))
 for(let layer of ['Ground','Sky','Streetwall','WingL','WingR','Rim','Ambient'])assert.ok(src.includes('m_Name: '+layer))
 let points=segments.filter(s=>s.stage===row.id).sort((a,b)=>a.order-b.order)
 assert.deepEqual(points.map(p=>p.centerX),row.id===4?[28]:[0,32,64])
 if(row.id>=5)assert.deepEqual([row.scene,row.name,...points.map(p=>p.landmark)],art[row.id-5])
 logs.push([row.scene,row.name,points.map(p=>p.centerX+' '+p.landmark).join(' / '),sha(map)].join('  '))
 used[row.id]=points.length
}
const options=[]
function visit(i,h){
 assert.ok(!h.includes(i))
 const row=stages.find(r=>r.id===i),next=[row.nextA,row.nextB].filter(k=>k>=0)
 const order=h.concat(i)
 if(!next.length){
  assert.equal(i,12);assert.equal(order.length,8)
  let count=order.reduce((c,k)=>c+used[k],0)
  assert.equal(count,22)
  options.push(order.map(k=>stages.find(r=>r.id===k).scene).join(' > ')+'    '+count)
 } else for(const k of next)visit(k,order)
}
visit(0,[])
assert.equal(new Set(options).size,8)
let end=art[8][0]
logs.push(end+'  '+sha(base+'Streets/'+end+'.prefab'),'','Configured paths only. No gameplay input.',...options,'','Read-only source sampling.')
for(let file of [base+'Config/tbtour.json',base+'Config/tbvenue.json',base+'Config/tbsegment.json','Assets/Backbeat/Adventure/Encounter.cs','Assets/Backbeat/Battle/StageView.cs','Assets/Backbeat/Battle/BattleRound.cs','Assets/Backbeat/Battle/BackbeatStage.cs']){
 let matches=read(file).split('\n').flatMap((line,i)=>/enum Stage |public bool Final|bool won =|HalfStreet =|Foot\(Vector2|Layer\("(Sky|Streetwall|Ambient|Rim)"|pan = round|\.Stop\?\.Scene|"Broadcast"|Backbeat\/Streets\/|CameraX \+|orthographicSize = 5 \*|\.Stop\.Scene|"scene":|"landmark":/.test(line)?[i+1]:[])
 logs.push(sha(file)+'  '+file+'  L'+matches.join(','))
}
fs.writeFileSync('../预览/工程核对.txt',logs.join('\n')+'\n')
console.log(options.join('\n'))

