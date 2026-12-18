// 仅用于评估，在工作区外安装匹配版本的官方运行库，通过环境变量指定位置。
const s = require("@esotericsoftware/spine-core"),
  fs = require("fs"),
  P = require("path"),
  assert = require("assert/strict");
const root = P.join(__dirname, ".."),
  file = P.join(root, "Spine", "Fennec."),
  json = JSON.parse(fs.readFileSync(file + "json"));
const atlas = new s.TextureAtlas(fs.readFileSync(file + "atlas.txt", "utf8"));
const data = new s.SkeletonJson(new s.AtlasAttachmentLoader(atlas)).readSkeletonData(json);
const anim = (n) => data.findAnimation(n),
  newRig = () => new s.Skeleton(data),
  round = (v) => Math.round(v * 1e6) / 1e6;
let sk = newRig(),
  sl = sk.findSlot("silk"),
  mesh = sl.getAttachment(),
  ii = mesh.triangles,
  csv = ["time,clip,footL,footR,hipsY,flightY,tipX,tipY,tipLocalY,closed"],
  dif = 0,
  worst = 0,
  skid = 0,
  reflect = 0;
function pose(n, t, flip = 1) {
  sk.setToSetupPose();
  sk.scaleX = flip;
  anim(n).apply(sk, 0, t, false, [], 1, s.MixBlend.setup, s.MixDirection.mixIn);
  sk.updateWorldTransform(s.Physics.update);
  let v = [];
  mesh.computeWorldVertices(sl, 0, mesh.worldVerticesLength, v, 0, 2);
  let a = {};
  for (let b of sk.bones) a[b.data.name] = [b.worldX, b.worldY];
  return { v, a };
}
function area(v, i) {
  let a = 2 * ii[i],
    b = 2 * ii[i + 1],
    c = 2 * ii[i + 2];
  return (v[b] - v[a]) * (v[c + 1] - v[a + 1]) - (v[b + 1] - v[a + 1]) * (v[c] - v[a]);
}
let ref = pose("together", 0).v,
  ratio = 1,
  maxRatio = 1,
  delta = 0,
  maxAt = 0;
const close = {};
for (let n of ["idle", "together", "follow"]) {
  let z = pose(n, 0),
    e = pose(n, anim(n).duration);
  close[n] = round(
    Math.max(
      ...z.v.map((x, i) => Math.abs(x - e.v[i])),
      ...Object.keys(z.a).map((b) => Math.hypot(...z.a[b].map((x, i) => x - e.a[b][i]))),
    ),
  );
}
for (let i = 0; i <= 288; i++) {
  let t = i / 120,
    base = pose("together", t);
  for (let n of ["together", "follow"]) {
    let mirror = pose(n, t, -1),
      { v, a } = pose(n, t),
      b = (k) => sk.findBone(k);
    for (let j = 0; j < v.length; j++)
      reflect = Math.max(reflect, Math.abs(v[j] - mirror.v[j] * (j % 2 ? 1 : -1)));
    for (let j = 0; j < ii.length; j += 3) {
      let r = area(v, j) / area(ref, j);
      ratio = Math.min(ratio, r);
      maxRatio = Math.max(maxRatio, r);
    }
    for (let k of Object.keys(a))
      if (!/^(silk|tip)/.test(k))
        dif = Math.max(dif, Math.hypot(...a[k].map((x, j) => x - base.a[k][j])));
    for (let part of ["near", "far"]) {
      let sh = b(part + "Shin"),
        q = a[part + "Target"],
        ex = sh.worldX + sh.a * sh.data.length,
        ey = sh.worldY + sh.c * sh.data.length;
      worst = Math.max(worst, Math.hypot(ex - q[0], ey - q[1]));
      if (i <= 86 || i >= 173)
        skid = Math.max(skid, Math.hypot(q[0] - (part === "near" ? -25 : 25), q[1] - 13));
    }
    let d = Math.hypot(...a.tip.map((x, j) => x - base.a.tip[j]));
    if (d > delta) {
      delta = d;
      maxAt = t;
    }
    csv.push(
      [
        round(t),
        n,
        ...[
          a.nearTarget[1] - 13,
          a.farTarget[1] - 13,
          a.hips[1],
          a.flight[1],
          ...a.tip,
          a.tip[1] - a.knot[1],
        ].map(round),
        sk.findSlot("eye").getAttachment().name === "closed" ? 1 : 0,
      ].join(","),
    );
  }
}
function play(rate, cut, threshold) {
  const sp = newRig(),
    state = new s.AnimationState(new s.AnimationStateData(data)),
    events = [];
  state.addListener({ event: (e, v) => events.push([v.data.name, round(v.time)]) });
  const entry = state.setAnimation(0, "follow", false);
  entry.eventThreshold = threshold;
  state.apply(sp);
  for (let j = 1; j <= rate * 3; j++) {
    if (j === Math.round(rate * cut) + 1) {
      state.setAnimation(0, "idle", true).mixDuration = 0.2;
    }
    state.update(1 / rate);
    state.apply(sp);
    sp.updateWorldTransform(s.Physics.update);
  }
  return { rate, cut, threshold, events, flightAtEnd: round(sp.findBone("flight").y) };
}
const tests = [];
for (let fps of [30, 60, 120])
  for (let [time, weight] of [
    [2.4, 0],
    [1.4, 0],
    [1.4, 1],
  ])
    tests.push(play(fps, time, weight));
function clear(how) {
  let sk = newRig(),
    st = new s.AnimationState(new s.AnimationStateData(data));
  st.setAnimation(0, "follow", false);
  st.update(1.08);
  st.apply(sk);
  let altitude = sk.findBone("flight").y;
  if (how === "clear") st.clearTrack(0);
  else st.setEmptyAnimation(0, 0.2);
  for (let i = 0; i < 20; i++) {
    st.update(1 / 60);
    st.apply(sk);
  }
  return [round(altitude), round(sk.findBone("flight").y)];
}
const results = {
  bones: data.bones.length,
  slots: data.slots.length,
  ik: data.ikConstraints.length,
  meshPoints: mesh.worldVerticesLength / 2,
  triangles: ii.length / 3,
  setupDifference: close,
  minAreaRatio: round(ratio),
  maxAreaRatio: round(maxRatio),
  maxNonScarfOriginDiff: round(dif),
  maxReflectionError: round(reflect),
  maxIKError: round(worst),
  maxPlantedAnchorError: round(skid),
  tipDelta: round(delta),
  time: round(maxAt),
  clear: clear("clear"),
  empty: clear("empty"),
  tests,
};
console.log(JSON.stringify(results));
if (process.argv.includes("--save")) {
  let out = P.join(root, "复验");
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(P.join(out, "逐点.csv"), csv.join("\n") + "\n");
  fs.writeFileSync(P.join(out, "回读.json"), JSON.stringify(results, null, 2));
}
assert.ok(dif < 1e-4 && reflect < 1e-4 && ratio > 0 && skid < 1e-4);
assert.ok(
  tests.every(
    (v) => v.events.length === (v.cut === 1.4 && !v.threshold ? 1 : 2) && Math.abs(v.flightAtEnd) < 1e-4,
  ),
);
