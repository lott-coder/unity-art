const fs = require("fs"),
  path = require("path"),
  pw = require("playwright"),
  sharp = require("sharp");
const p = path.join(__dirname, "../Spine/Fennec."),
  calc = process.argv.includes("full");
(async () => {
  const b = await pw.chromium.launch({
    channel: "msedge",
    headless: true,
    args: ["--enable-unsafe-swiftshader"],
  });
  try {
    let page = await b.newPage();
    page.on("console", (v) => {
      if (v.type() === "error") console.error(v.text());
    });
    await page.addScriptTag({
      path: path.join(
        path.dirname(require.resolve("@esotericsoftware/spine-webgl")),
        "iife/spine-webgl.min.js",
      ),
    });
    await page.evaluate(
      async ([json, text, png]) => {
        const cn = document.createElement("canvas");
        cn.width = 800;
        cn.height = 860;
        const gl = cn.getContext("webgl", {
          alpha: true,
          preserveDrawingBuffer: true,
          antialias: true,
          premultipliedAlpha: true,
        });
        const scene = new spine.SceneRenderer(cn, gl);
        scene.camera.setViewport(400, 430);
        scene.camera.position.set(-47, 195, 0);
        let img = new Image();
        img.src = "data:image/png;base64," + png;
        await img.decode();
        let atlas = new spine.TextureAtlas(text);
        atlas.pages[0].setTexture(new spine.GLTexture(gl, img));
        let data = new spine.SkeletonJson(new spine.AtlasAttachmentLoader(atlas)).readSkeletonData(json);
        const sk = new spine.Skeleton(data);
        window.pic = (name, time) => {
          sk.setToSetupPose();
          data
            .findAnimation(name)
            .apply(sk, 0, time, false, [], 1, spine.MixBlend.setup, spine.MixDirection.mixIn);
          sk.updateWorldTransform(spine.Physics.update);
          gl.clearColor(0, 0, 0, 0);
          gl.clear(gl.COLOR_BUFFER_BIT);
          scene.begin();
          scene.drawSkeleton(sk, false);
          scene.end();
          const list = sk.bones.map((k) => [k.data.name, k.worldX, k.worldY]);
          const sl = sk.findSlot("silk"),
            m = sl.getAttachment(),
            verts = [];
          m.computeWorldVertices(sl, 0, m.worldVerticesLength, verts, 0, 2);
          return [cn.toDataURL().split(",")[1], list, verts, Array.from(m.triangles)];
        };
      },
      [
        fs.readFileSync(p + "json", "utf8"),
        fs.readFileSync(p + "atlas.txt", "utf8"),
        fs.readFileSync(p + "png", "base64"),
      ],
    );
    let frames = calc ? Array.from({ length: 72 }, (_, i) => i) : [0, 16, 23, 32, 42, 47];
    let files = [],
      positions = {};
    fs.mkdirSync("frames", { recursive: true });
    for (let name of calc ? ["together", "follow"] : ["follow"])
      for (let i of frames) {
        let [png, bones, verts, tris] = await page.evaluate(
          ([n, i]) => window.pic(n, i / 30),
          [name, i],
        );
        const file = "frames/" + name + i + ".png",
          raw = Buffer.from(png, "base64");
        fs.writeFileSync(file, raw);
        positions[name + i] = { bones, verts, tris };
        if (!calc)
          files.push({
            input: await sharp(raw).resize(400, 430).png().toBuffer(),
            left: (files.length % 3) * 400,
            top: Math.floor(files.length / 3) * 430,
          });
      }
    if (!calc)
      await sharp({ create: { width: 1200, height: 860, channels: 4, background: "#b9d9cf" } })
        .composite(files)
        .png()
        .toFile("survey.png");
    else fs.writeFileSync("poses.json", JSON.stringify(positions));
  } finally {
    await b.close();
  }
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
