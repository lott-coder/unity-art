// Static, read-only checks against the current game. Writes the studio report only.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict')
const d=path.resolve(process.argv[2]),read=f=>fs.readFileSync(path.join(d,f),'utf8').replace(/^\uFEFF/,'')
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(path.join(d,f))).digest('hex')
const content='Assets/Resources/Backbeat/',cfg=k=>JSON.parse(read(content+'Config/'+k+'.json'))
const tour=cfg('tbtour'),stops=[...cfg('tbsegment'),...cfg('tbvenue')],ranks=cfg('tbdifficulty'),spawn=cfg('tblineup')
const {runs,details}=require('./routes.json'),art=require('./streets.json')
const log=['Read-only tour and asset check. '+d],lines=[]
assert.equal(tour.length,24)
assert.deepEqual(ranks.map(r=>r.id),[1,2,3,4,5])
const next=r=>[r.nextA,r.nextB].filter(s=>s!==-1)
assert.deepEqual(tour.slice(15).map(next),[[16,17],[18,19],[20,21],[22],[22],[22],[22],[23],[]])
assert.deepEqual(next(tour[12]),[15])
let points=id=>stops.filter(q=>q.stage===id).sort((a,b)=>a.order-b.order)
for(let i=0;i<10;i++){
 let run=runs[i],id=i+15,v=tour[id]
 if(i<9){
  assert.deepEqual([v.scene,v.name,...points(id).map(s=>s.landmark)],art[i])
  assert.deepEqual(points(id).map(s=>s.centerX),i<8?[0,32,64]:[0])
  assert.equal(run.n,v.scene)
 }else assert.equal(run.n,'CoronaLive')
 const file=content+'Streets/'+run.n+'.prefab',prefab=read(file)
 for(let node of ['Ground','Rim','Sky','Streetwall','Ambient','WingL','WingR'])assert.ok(prefab.includes('m_Name: '+node),node)
 assert.equal((prefab.match(/^Animator:/gm)||[]).length,run.live.length+Number(i===0||i===9))
 log.push((i<9?id:'23 live')+' / '+art[i].join(' / ')+' / '+hash(file))
}
assert.deepEqual(spawn.filter(s=>s.segment===2401).map(s=>s.enemy),[14])
for(let [k,len] of [['SC_Arrival',112],['CoronaLive',96]]){
 let a=read(content+'Streets/Motion/'+k+'.anim')
 assert(Math.abs(+a.match(/m_StopTime: ([\d.]+)/)[1]*60-len)<.01&&a.includes('m_LoopTime: 0'))
}
function visit(id,start,full){
 let trail=start.concat(id),children=!full&&id===12?[]:next(tour[id])
 if(!children.length)return [trail]
 assert(!start.includes(id))
 return children.flatMap(i=>visit(i,trail,full))
}
for(let full of [false,true]){
 let paths=visit(0,[],full)
 assert.equal(paths.length,full?32:8)
 for(let trail of paths){
  assert.equal(trail.length,full?14:9)
  assert.deepEqual(trail.flatMap(i=>points(i).map(r=>r.point)),Array.from({length:full?36:23},(_,k)=>k+1))
 }
 log.push('Configuration, rank '+(full?'2-5':'1')+' / '+paths.length+' paths / '+paths[0].length+' stops / '+(full?36:23)+' encounters')
}
for(let list of visit(15,[],true))log.push(list.map(i=>tour[i].scene).join(' > '))
const source=read('Assets/Backbeat/Battle/StageView.cs')
log.push('StageView: CoronaLive string present '+source.includes('CoronaLive')+' / Broadcast string present '+source.includes('Broadcast'))
const inputs=['tbtour','tbvenue','tbsegment','tblineup','tbdifficulty','tbrival','tbhazard','tbmix'].map(s=>content+'Config/'+s+'.json').concat(['Adventure/AdventureRun','Adventure/Encounter','Adventure/StreetProgress','Battle/BattleRound','Battle/StageView','Battle/StreetBattle','Battle/BackbeatStage','Battle/SunHazards','Battle/SunReleaseView','Config/TourCatalog'].map(s=>'Assets/Backbeat/'+s+'.cs'))
for(let f of inputs){
 let p=read(f).split('\n').flatMap((l,i)=>/Sunpier|Corona|HasCoast|CityStops|Sky"|Streetwall"|Ambient"|Rim"|CameraX|\.Stop\?\.Scene|\.speed = value|void Backdrop|void Pan|Broadcast"|InZeroCourt|ZeroCourtLive|bool won|bool Final|Stage.Summit|TriggerX =>|HalfStreet =|Foot\(Vector2|orthographicSize|Helio|\"scene\"|\"landmark\"|\"segment\": 2401|WheelRadius|SunRadius|4.8f|HelioSafe|FlagDrop|EclipseHalf|EclipseShift|FlagHalf|\"name\": \"破晓\"/.test(l)?[i+1]:[])
 lines.push(hash(f)+'  '+f+'  L'+p.join(','))
}
console.log(log.slice(-7).join('\n'))
fs.writeFileSync(path.resolve(__dirname,'../预览/工程核对.txt'),[...log,'',...lines].join('\n')+'\n')

