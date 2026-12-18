const fs = require("fs"),
  sharp = require("sharp"),
  p = require("path");
let dir = p.join(__dirname, "../预览");
fs.mkdirSync(dir, { recursive: true });
const data = JSON.parse(fs.readFileSync("poses.json")),
  pose = {};
(async () => {
  for (let n of ["together", "follow"]) {
    pose[n] = [];
    for (let i = 0; i < 72; i += 12) {
      const parts = [];
      for (let j = 0; j < 12; j++) {
        const name = n + (i + j);
        let { bones, verts, tris } = data[name];
        let b = Object.fromEntries(bones.map(([k, ...pt]) => [k, pt.map((v) => +v.toFixed(2))]));
        let silk = ["knot", "silk1", "silk2", "silk3", "tip"].map((n) => b[n]);
        pose[n].push([silk, verts.map((x) => +x.toFixed(2)), b.flight[1]]);
        pose.tris = tris;
        parts.push({
          input: "frames/" + name + ".png",
          left: (j % 4) * 800,
          top: Math.floor(j / 4) * 860,
        });
      }
      await sharp({ create: { width: 3200, height: 2580, channels: 4, background: "#00000000" } })
        .composite(parts)
        .webp({ quality: 91, alphaQuality: 100, effort: 3 })
        .toFile(p.join(dir, n + i / 12 + ".webp"));
    }
  }
  fs.writeFileSync(p.join(dir, "poses.js"), "const poses=" + JSON.stringify(pose) + ";");
})();
