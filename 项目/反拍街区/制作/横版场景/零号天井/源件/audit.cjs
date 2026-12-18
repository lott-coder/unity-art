const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict')
const root=path.resolve(process.argv[2]),read=file=>fs.readFileSync(path.join(root,file),'utf8').replace(/^\uFEFF/,'')
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(path.resolve(root,f))).digest('hex')
const base='Assets/Resources/Backbeat/',cfg=name=>JSON.parse(read(base+'Config/'+name+'.json')),stages=cfg('tbtour'),segments=cfg('tbsegment').concat(cfg('tbvenue')),lineups=cfg('tblineup'),rivals=cfg('tbrival')
const art=require('../../全城开麦/源件/streets.json').slice(0,8).concat([['Sluice','泄洪音闸','泄洪鼓台'],['Spire','云上棱塔','棱镜舞台']])
art[7][4]='零号天井'
const exits=[[1,2],[3],[3],[4],[5,8],[6,7],[13],[13],[9,10],[14],[14],[12],[],[11],[11]]
const log=[],next=id=>{const r=stages.find(r=>r.id===id);return [r.nextA,r.nextB].filter(n=>n>=0)}
assert.equal(stages.length,15)
assert.equal(new Set(stages.map(r=>r.scene)).size,15)
assert.deepEqual(exits.map((_,i)=>next(i)),exits)
assert.equal(exits.flat().length,18)
let points={}
for(let r of stages){
 let file=base+'Streets/'+r.scene+'.prefab',s=read(file)
 assert.ok(new RegExp('m_Name: '+r.scene+'\\r?\\n').test(s))
 for(let layer of ['Ground','Sky','Streetwall','WingL','WingR','Rim','Ambient'])assert.ok(s.includes('m_Name: '+layer))
 let row=points[r.id]=segments.filter(v=>v.stage===r.id).sort((a,b)=>a.order-b.order)
 assert.deepEqual(row.map(p=>p.centerX),r.id===4?[28]:r.id>=13?[0]:[0,32,64])
 if(r.id>=5)assert.deepEqual([r.scene,r.name,...row.map(p=>p.landmark)],art[r.id-5])
 if(r.id>=13){
  assert.equal(row[0].point,17)
  assert.equal((s.match(/^Animator:/gm)||[]).length,r.id===13?3:5)
  let spawn=lineups.filter(l=>l.segment===row[0].id);assert.equal(spawn.length,1)
  assert.equal(spawn[0].enemy,r.id-3)
  log.push('Gate '+r.id+' single spawn '+rivals.find(v=>v.id===spawn[0].enemy).name+' at X='+spawn[0].x)
 }
 log.push([r.id,'ch.'+r.chapter,r.scene,r.name,row.map(p=>p.centerX+' '+p.landmark).join(' / '),sha(file)].join('  '))
}
assert.deepEqual(points[12].map(r=>[r.id,r.point]),[[1301,21],[1302,22],[1303,23]])
assert.deepEqual(lineups.filter(r=>r.segment===1303).map(r=>r.enemy),[9])
const mix=Object.fromEntries(cfg('tbmix').map(k=>[k.id,k.value]))
assert.deepEqual([mix.ZeroShift,mix.MuteLane,mix.MuteHalf,mix.ZeroCrownHp,mix.ZeroCrownGuard],[78,1.1,.94,700,155])
assert.deepEqual(cfg('tbhazard').filter(z=>z.id==='ZeroMute'||z.id==='ZeroCrash').map(z=>[z.id,z.windup,z.active]),[['ZeroMute',72,10],['ZeroCrash',48,10]])
for(let run of require('./kit.json').runs){
 let name=run.n,pf=base+'Streets/'+name+'.prefab',asset=read(pf),path=base+'Streets/Motion/'+name
 assert.ok(asset.includes('m_Name: '+name))
 for(let layer of ['Ground','Sky','Streetwall','WingL','WingR','Rim','Ambient'])assert.ok(asset.includes('m_Name: '+layer))
 assert.equal((asset.match(/^SpriteRenderer:/gm)||[]).length,run.parts.length)
 assert.ok(Math.abs(parseFloat(read(path+'.anim').match(/m_StopTime: ([.0-9]+)/)[1])*60-run.ticks)<.05)
 assert.ok(read('Assets/Backbeat/Battle/StageView.cs').includes(name))
 log.push('1303 | '+name+' | center X64 | '+run.ticks+' frames | '+sha(pf))
}
let options=[]
function visit(id,h){
 assert.ok(!h.includes(id))
 let order=h.concat(id),r=stages.find(o=>o.id===id)
 assert.equal(r.step,order.length)
 assert.equal(r.chapter,[1,1,2,2,3,4,5,6,7][order.length-1])
 if(!next(id).length){
  assert.equal(id,12);assert.equal(order.length,9)
  let events=order.flatMap(k=>points[k].map(p=>p.point))
  assert.deepEqual(events,Array.from({length:23},(_,i)=>i+1))
  options.push(order.map(k=>stages.find(o=>o.id===k).scene).join(' > ')+'    '+events.length)
 }else for(let n of next(id)) visit(n,order)
}
visit(0,[])
assert.equal(new Set(options).size,8)
log.push('Broadcast '+sha(base+'Streets/Broadcast.prefab'),'','Configuration only. 15 locations, 18 edges, 8 paths. 9 stops and 23 engagements per path.',...options,'','Read-only sources | project '+root)
const list=['tbtour','tbsegment','tbvenue','tblineup','tbrival','tbhazard','tbmix'].map(n=>base+'Config/'+n+'.json').concat(['Adventure/Encounter','Adventure/StreetProgress','Adventure/AdventureRun','Battle/Actors','Config/TourCatalog','Battle/StageView','Battle/ZeroCourtView','Battle/ZeroFinale','Battle/StreetBattle','Battle/BattleRound','Battle/BackbeatStage','Battle/CollisionCombat','Battle/GateHazards','Battle/PublicStageView','Battle/CastView','Battle/Effects'].map(n=>'Assets/Backbeat/'+n+'.cs'))
for(let f of list){
 let lines=read(f).split('\n').flatMap((s,i)=>/role == Role.Dancer|ZeroCourt|ZeroRift|courtCenter|courtClip|ZeroShift|ZeroCrash|ZeroMute|ZeroFollow|ZeroSafe|ZeroCurtain|ZeroCrown|MuteLane|MuteHalf|ZeroForm|1303|enum Stage |DrawTour\(|tour\.Build|Progress\.Open|base\(Role.Dancer|PrepareStreet\(|Stage.(Sluice|Spire)|class TourCatalog|new StreetProgress|LastStep =>|new TourStop|SegmentCount\(int|public bool Final|bool won =|HalfStreet =|float FootMargin|Foot\(Vector2|int Sort\(Actor|Layer\("(Sky|Streetwall|Ambient|Rim)"|pan = round|\.Stop\?\.Scene|"Broadcast"|Backbeat\/Streets\/|CameraX \+|orthographicSize = 5 \*|CameraX = Center|float WallX|\.Stop\.Scene|"scene":|"landmark":|"segment": (1401|1501)|"id": "(Roll|Flood|Pair|Column|Surge|Prism)|危险|case Threat.(Surge|Prism)|GateWarning|SurgeSpout|PrismBeam|WallEdge|fx.Show\(key, at|TryEngage|TriggerX =>|\.speed = value|body.transform.position|SampleAnimation|image.transform.localScale|SURGE|PRISM/.test(s)?[i+1]:[])
 log.push(sha(f)+'  '+f+'  L'+lines.join(','))
}
fs.writeFileSync('../预览/工程核对.txt',log.join('\n')+'\n')
console.log(options.join('\n'))
