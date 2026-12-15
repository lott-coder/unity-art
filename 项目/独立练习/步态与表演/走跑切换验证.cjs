// 离线复查 Three.js r170 的 Xbot 走切跑。用法见 knowledge/工作台/外部工程拆解.md。
// 只取髋位移轨道，保留完整片长。测混合时序，不评价全身姿势或脚底接触。
const fs = require('node:fs')
const path = require('node:path')
const { createHash } = require('node:crypto')
const assert = require('node:assert/strict')

function verified(file, expected) {
  const data = fs.readFileSync(file)
  assert.equal(createHash('sha256').update(data).digest('hex'), expected, file)
  return data
}

const folder = path.resolve(process.argv[2] || '.')
const library = path.join(folder, 'three.cjs')
verified(library, 'f41a071cca3809c22b09736cbddaa6898ae69be95aa9540c8b72def74925379c')
const THREE = require(library)
const glb = verified(path.join(folder, 'Xbot.glb'), '002f8d269de68e5dce3d25195caf390d1aa359bbfaae3fcf4c8dc78ec36c3ba5')
const end = 20 + glb.readUInt32LE(12)
const doc = JSON.parse(glb.toString('utf8', 20, end))
const bin = end + 8

function floats(index, width) {
  const a = doc.accessors[index]
  const v = doc.bufferViews[a.bufferView]
  assert.equal(a.componentType, 5126)
  assert.equal(v.byteStride || width * 4, width * 4)
  const start = glb.byteOffset + bin + (v.byteOffset || 0) + (a.byteOffset || 0)
  return new Float32Array(glb.buffer, start, a.count * width)
}

function clip(name) {
  const anim = doc.animations.find(a => a.name === name)
  const hips = anim.channels.find(c => c.target.path === 'translation' &&
    doc.nodes[c.target.node].name === 'mixamorig:Hips')
  const s = anim.samplers[hips.sampler]
  assert.equal(s.interpolation || 'LINEAR', 'LINEAR')
  const track = new THREE.VectorKeyframeTrack('.position', floats(s.input, 1), floats(s.output, 3))
  const duration = Math.max(...anim.samplers.map(k => doc.accessors[k.input].max[0]))
  assert.ok(Math.abs(track.times.at(-1) - duration) < 1e-6)
  return new THREE.AnimationClip(name, duration, [track])
}

const walk = clip('walk')
const run = clip('run')
const step = 1 / 120
const fade = 0.35

// 比较示例的循环边界切换与立即切换。每次从稳定行走开始，只发一次请求。
function measure(phase, waitForLoop) {
  const hips = new THREE.Object3D()
  const mixer = new THREE.AnimationMixer(hips)
  const from = mixer.clipAction(walk).play()
  const to = mixer.clipAction(run).setEffectiveWeight(0).play()
  mixer.update(walk.duration * phase)
  const request = mixer.time
  let start, half
  function transition(event) {
    if (event && event.action !== from) return
    mixer.removeEventListener('loop', transition)
    start = mixer.time
    to.setEffectiveWeight(1)
    to.time = 0
    from.crossFadeTo(to, fade, true)
  }
  if (waitForLoop) mixer.addEventListener('loop', transition)
  else transition()
  while (mixer.time - request < 2) {
    mixer.update(step)
    const w = to.getEffectiveWeight()
    if (w >= 0.5 && half === undefined) half = mixer.time
    if (w < 1 - 1e-6) continue
    const wait = start - request
    const expected = waitForLoop ? (1 - phase) * walk.duration : 0
    assert.ok(Math.abs(wait - expected) < step + 1e-6)
    assert.ok(Math.abs(mixer.time - start - fade) < step + 1e-6)
    assert.ok(hips.position.toArray().every(Number.isFinite))
    const ms = t => Math.round((t - request) * 1000)
    return { phase, waitForLoop, startMs: ms(start), halfMs: ms(half), fullMs: ms(mixer.time) }
  }
  throw Error('跑步权重未达到 1')
}

console.log('walk', walk.duration, 'run', run.duration)
console.table([0.25, 0.75].flatMap(phase => [true, false].map(wait => measure(phase, wait))))
