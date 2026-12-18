// 坐标为 Spine 空间，+Y 朝上。原画三倍采样，骨架使用设计尺寸。
const { art, dest } = require("./parts.cjs"),
  fs = require("fs"),
  path = require("path");
const bones = [],
  slots = [],
  ik = [],
  attachments = {};
function bone(name, parent, x = 0, y = 0, rotation = 0, length = 0) {
  bones.push({ name, parent, x, y, rotation, length });
  return name;
}
function slot(name, joint, id = name, others = []) {
  slots.push({ name, bone: joint, attachment: id });
  attachments[name] = {};
  for (let n of [id, ...others]) {
    const { w, h, x, y } = art[n];
    attachments[name][n] = { width: w, height: h, x, y };
  }
}
bone("root");
bone("flight", "root");
bone("hips", "flight", 0, 67);
bone("body", "hips", 0, 0, 0, 45);
bone("head", "body", 5, 57, 0, 49);
bone("nearEar", "head", -26, 69, 0, 61);
bone("farEar", "head", 23, 73, -38, 60);
bone("goggles", "head", -3, 74);
bone("eye", "head", 26, 37);
bone("nearArm", "body", -24, 35, -16, 42);
bone("farArm", "body", 23, 36, 33, 42);
bone("bag", "body", -26, 30, 6);
bone("tail", "hips", -26, -5, 9, 87);
bone("collar", "body", 0, 52);
for (const n of ["far", "near"]) {
  const sign = n === "near" ? -1 : 1;
  bone(n + "Target", "flight", sign * 25, 13);
  bone(n + "Thigh", "hips", sign * 14, 0, -57, 32);
  bone(n + "Shin", n + "Thigh", 32, 0, -56, 33);
  bone(n + "Boot", n + "Target");
  ik.push({
    name: n + "Plant",
    order: ik.length,
    bones: [n + "Thigh", n + "Shin"],
    target: n + "Target",
    bendPositive: false,
  });
}
const chain = [bone("knot", "collar", -24, 4, 180, 40)];
for (let i = 1; i < 4; i++) chain.push(bone("silk" + i, chain[i - 1], 40, 0, 0, 40));
bone("tip", chain[3], 40);
slots.push({ name: "silk", bone: "knot", attachment: "ribbon" });
slot("plume", "tail");
slot("farArm", "farArm");
for (const n of ["far", "near"]) for (let piece of ["Thigh", "Shin", "Boot"]) slot(n + piece, n + piece);
slot("coat", "body");
slot("satchel", "bag");
slot("nearArm", "nearArm");
function ribbon() {
  const uv = [],
    idx = [],
    vertices = [],
    triangles = [],
    edges = [];
  function point(i, j) {
    const u = i / 12,
      v = j / 2,
      x = 164 - u * 168,
      y = v * 38 - 19;
    idx[i * 3 + j] = uv.length / 2;
    uv.push(u, v);
    // 沿布带从领口到末端按段中心分配相邻骨权重，顶点坐标转回每根骨的绑定空间。
    const g = Math.max(0, Math.min(3, x / 40 - 0.5)),
      a = Math.floor(g),
      b = Math.ceil(g);
    vertices.push(a === b ? 1 : 2);
    for (let k = a; k <= b; k++)
      vertices.push(
        bones.findIndex((z) => z.name === chain[k]),
        x - 40 * k,
        y,
        1 - Math.abs(g - k),
      );
  }
  for (let i = 0; i <= 12; i++) point(i, 0);
  point(12, 1);
  for (let i = 12; i >= 0; i--) point(i, 2);
  point(0, 1);
  const hull = uv.length / 2;
  for (let i = 1; i < 12; i++) point(i, 1);
  for (let i = 0; i < 12; i++)
    for (let j = 0; j < 2; j++) {
      let a = i * 3 + j;
      triangles.push(idx[a], idx[a + 1], idx[a + 3], idx[a + 1], idx[a + 4], idx[a + 3]);
    }
  for (let i = 0; i < hull; i++) edges.push(i * 2, ((i + 1) % hull) * 2);
  return { type: "mesh", width: 168, height: 38, uvs: uv, triangles, vertices, hull, edges };
}
attachments.silk = { ribbon: ribbon() };
slot("farEar", "farEar");
slot("nearEar", "nearEar");
slot("collar", "collar");
slot("head", "head");
slot("eye", "eye", "open", ["closed"]);
slot("flightglass", "goggles");
const round = (x) => Math.round(x * 1e5) / 1e5;
const timeline = (frames, fields = ["value"], flow = true) =>
  frames.map((p, i) => {
    let k = { time: p[0] },
      q = frames[i + 1];
    fields.forEach((f, j) => {
      k[f] = p[j + 1];
    });
    if (q && flow) {
      // 按实际时间和值写三次贝塞尔手柄。单调段使用谐均斜率，避免抬脚和耳尖超调。
      let tangent = (l, j) => {
        let a = frames[l - 1],
          b = frames[l],
          c = frames[l + 1];
        if (!a || !c) return 0;
        let d = (b[j] - a[j]) / (b[0] - a[0]),
          e = (c[j] - b[j]) / (c[0] - b[0]);
        return d * e > 0 ? (2 * d * e) / (d + e) : 0;
      };
      let t = (q[0] - p[0]) / 3;
      k.curve = fields.flatMap((_, j) => [
        p[0] + t,
        p[j + 1] + t * tangent(i, j + 1),
        q[0] - t,
        q[j + 1] - t * tangent(i + 1, j + 1),
      ]);
    }
    return k;
  });
const angle = (fs) => ({ rotate: timeline(fs) }),
  move = (fs) => ({ translate: timeline(fs, ["x", "y"]) });
const eyes = (blink) => ({
  eye: {
    attachment: [
      [0, "open"],
      ...blink.flatMap(([a, b]) => [
        [a, "closed"],
        [b, "open"],
      ]),
    ].map(([time, name]) => ({ time, name })),
  },
});
const main = {
  hips: move([
    [0, 0, 0],
    [0.26, 0, 2],
    [0.54, -5, -19],
    [0.72, 2, 8],
    [0.89, 4, 1],
    [1.08, 2, -3],
    [1.29, 2, 0],
    [1.44, 1, 7],
    [1.555, -4, -19],
    [1.8, 1, 3],
    [2.02, 0, -1],
    [2.4, 0, 0],
  ]),
  body: angle([
    [0, 0],
    [0.28, 4],
    [0.55, -23],
    [0.72, 9],
    [1.03, -5],
    [1.32, -6],
    [1.46, -8],
    [1.57, -21],
    [1.82, 5],
    [2.04, -2],
    [2.4, 0],
  ]),
  head: angle([
    [0, 0],
    [0.29, 9],
    [0.5, 12],
    [0.64, 16],
    [0.79, 4],
    [1.01, -4],
    [1.29, -13],
    [1.44, -9],
    [1.6, 3],
    [1.84, 4],
    [2.12, -2],
    [2.4, 0],
  ]),
  nearArm: angle([
    [0, 0],
    [0.31, 8],
    [0.53, 55],
    [0.85, -47],
    [1.06, -56],
    [1.32, -23],
    [1.54, -43],
    [1.83, 24],
    [2.07, -7],
    [2.4, 0],
  ]),
  farArm: angle([
    [0, 0],
    [0.29, 4],
    [0.54, -52],
    [0.85, 65],
    [1.07, 54],
    [1.3, 30],
    [1.42, 45],
    [1.57, 34],
    [1.79, -11],
    [2.09, 3],
    [2.4, 0],
  ]),
  tail: angle([
    [0, 0],
    [0.31, 9],
    [0.58, -14],
    [0.79, 23],
    [1.09, 14],
    [1.43, -17],
    [1.54, -9],
    [1.73, 0],
    [1.98, -5],
    [2.25, 1],
    [2.4, 0],
  ]),
  bag: angle([
    [0, 0],
    [0.55, -3],
    [0.76, -17],
    [1.14, 7],
    [1.42, 15],
    [1.63, -14],
    [1.89, 6],
    [2.19, -2],
    [2.4, 0],
  ]),
  nearEar: angle([
    [0, 0],
    [0.21, 8],
    [0.34, -4],
    [0.59, 24],
    [0.79, 15],
    [1, -8],
    [1.35, 3],
    [1.57, 27],
    [1.78, -12],
    [1.98, 7],
    [2.18, -2],
    [2.4, 0],
  ]),
  farEar: angle([
    [0, 0],
    [0.25, 3],
    [0.31, -8],
    [0.57, 16],
    [0.81, 10],
    [1.05, -5],
    [1.32, -2],
    [1.59, 18],
    [1.82, -8],
    [2.02, 4],
    [2.21, -1],
    [2.4, 0],
  ]),
  goggles: move([
    [0, 0, 0],
    [0.59, 0, -2],
    [0.74, 0, 0],
    [1.42, 0, 2],
    [1.585, 0, -4],
    [1.71, 0, 2],
    [1.89, 0, 0],
    [2.4, 0, 0],
  ]),
  nearTarget: move([
    [0, 0, 0],
    [0.72, 0, 0],
    [0.89, -26, 20],
    [1.13, -16, 25],
    [1.29, -12, 10],
    [1.44, 0, 0],
    [2.4, 0, 0],
  ]),
  farTarget: move([
    [0, 0, 0],
    [0.72, 0, 0],
    [0.9, 9, 13],
    [1.1, 21, 14],
    [1.32, 9, 5],
    [1.44, 0, 0],
    [2.4, 0, 0],
  ]),
  nearBoot: angle([
    [0, 0],
    [0.72, 0],
    [0.92, -51],
    [1.14, -38],
    [1.35, -12],
    [1.44, 0],
    [2.4, 0],
  ]),
  farBoot: angle([
    [0, 0],
    [0.72, 0],
    [0.98, -10],
    [1.23, 20],
    [1.38, 8],
    [1.44, 0],
    [2.4, 0],
  ]),
  // 只在 flight 层产生竖直位移。等加速度，起落两端不用自动缓入。
  flight: {
    translatey: [
      { time: 0, value: 0 },
      { time: 0.72, value: 0, curve: [0.96, 128, 1.2, 128] },
      { time: 1.44, value: 0 },
      { time: 2.4, value: 0 },
    ],
  },
};
function hop(lag) {
  const b = { ...main };
  const swing = [
    [0, -4],
    [0.17, 3],
    [0.38, -8],
    [0.54, 5],
    [0.76, 13],
    [1.02, 3],
    [1.35, -25],
    [1.47, -18],
    [1.61, 17],
    [1.84, -6],
    [2.06, -4],
  ];
  // 对同一段角度曲线做时间偏移，再把各段方向还原为相对父骨的旋转。
  function at(t) {
    t = Math.max(0, t);
    let k = swing.findIndex((e) => e[0] >= t);
    if (k < 0) return -4;
    if (!k) return swing[0][1];
    let [s, a] = swing[k - 1],
      [e, c] = swing[k];
    let u = (t - s) / (e - s);
    return a + (c - a) * u * u * (3 - 2 * u);
  }
  for (let i = 0; i < 4; i++)
    b[chain[i]] = {
      rotate: timeline(
        Array.from({ length: 73 }, (_, n) => {
          let t = n / 30;
          return [t, at(t - i * lag) - (i ? at(t - (i - 1) * lag) : 0)];
        }),
        ["value"],
        false,
      ),
    };
  return {
    slots: eyes([
      [0.49, 0.62],
      [1.515, 1.64],
      [2.12, 2.18],
    ]),
    bones: b,
    events: [
      { time: 0.72, name: "push" },
      { time: 1.44, name: "touch" },
    ],
  };
}
const idle = {
  slots: eyes([[1.03, 1.12]]),
  bones: {
    hips: move([
      [0, 0, 0],
      [0.68, 0, 3],
      [1.6, 0, 0],
    ]),
    head: angle([
      [0, 0],
      [0.83, 4],
      [1.6, 0],
    ]),
    nearEar: angle([
      [0, 0],
      [0.76, -5],
      [1.1, 6],
      [1.6, 0],
    ]),
    tail: angle([
      [0, 0],
      [0.76, 11],
      [1.6, 0],
    ]),
    knot: angle([
      [0, -4],
      [0.8, 4],
      [1.6, -4],
    ]),
    silk1: angle([
      [0, 0],
      [0.4, 5],
      [1.2, -5],
      [1.6, 0],
    ]),
    silk2: angle([
      [0, 0],
      [0.55, 5],
      [1.34, -5],
      [1.6, 0],
    ]),
    silk3: angle([
      [0, 0],
      [0.7, 4],
      [1.45, -4],
      [1.6, 0],
    ]),
  },
};
let data = {
  skeleton: {
    spine: "4.2.22",
    x: -188,
    y: -3.811,
    width: 282.663,
    height: 295.621,
    images: "./images/",
    fps: 30,
  },
  bones,
  slots,
  ik,
  skins: [{ name: "default", attachments }],
  events: { push: {}, touch: {} },
  animations: { idle, together: hop(0), follow: hop(0.098) },
};
data.skeleton.hash = require("node:crypto")
  .createHash("sha256")
  .update(JSON.stringify(data))
  .digest("base64url")
  .slice(0, 11);
fs.writeFileSync(
  path.join(dest, "Fennec.json"),
  JSON.stringify(data, (_, v) => (typeof v === "number" ? round(v) : v), 1) + "\n",
);
