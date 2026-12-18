// 旷野里的耳廓狐。以每片的转轴为原点，用 SVG 留下可改轮廓。
const fs = require("fs"),
  p = require("path"),
  sharp = require("sharp");
const base = p.join(__dirname, ".."),
  work = p.join(__dirname, "分件"),
  dest = p.join(base, "Spine");
for (let d of [work, dest, p.join(dest, "images")]) fs.mkdirSync(d, { recursive: true });
const ink = "#302538",
  orange = "#EF8036",
  light = "#FFBA56",
  cream = "#FFF0CB",
  rust = "#B84430",
  cold = "#124657",
  teal = "#298081",
  red = "#DE3942",
  gold = "#FFCE61";
const path = (d, f, stroke = ink, w = 3.5) =>
  `<path d="${d}" fill="${f}" stroke="${stroke}" stroke-width="${w}"/>`;
const color = (d, f) => path(d, f, "none", 0);
const line = (d, c = ink, w = 3) => path(d, "none", c, w);
const dot = (x, y, r, c, b = "none", w = 0) =>
  `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${b}" stroke-width="${w}"/>`;
const ellipse = (x, y, rx, ry, c, b = "none", w = 0) =>
  `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}" stroke="${b}" stroke-width="${w}"/>`;
const star = (x, y, s, c) =>
  color(
    `M${x} ${y - s}l${s * 0.28} ${s * 0.68} ${s * 0.65} ${s * 0.32} -${s * 0.65} ${s * 0.32} -${s * 0.28} ${s * 0.68} -${s * 0.28} -${s * 0.68} -${s * 0.65} -${s * 0.32} ${s * 0.65} -${s * 0.32}Z`,
    c,
  );
const art = {};
function part(name, w, h, x, y, s) {
  art[name] = {
    w,
    h,
    x: w / 2 - x,
    y: y - h / 2,
    svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${w * 3}" height="${h * 3}" viewBox="${-x} ${-y} ${w} ${h}" stroke-linecap="round" stroke-linejoin="round">${s}</svg>`,
  };
}
part(
  "plume",
  142,
  94,
  123,
  67,
  path(
    "M7 10Q-18 27 -58 17Q-93 11 -108 -17L-101 -14Q-116 -32 -117 -60Q-103 -49 -84 -51L-89 -56Q-62 -58 -43 -38C-28 -21 -27 -8 -3 -9Q18 -8 7 10Z",
    orange,
  ) +
    color(
      "M-110 -29Q-81 12 -54 -3Q-38 -8 -26 -12Q-8 -7 7 -8L6 8Q-17 25 -57 15Q-89 10 -103 -13L-96 -10Z",
      "#CB4C30",
    ) +
    color(
      "M-114 -56Q-104 -47 -79 -49L-84 -54Q-70 -54 -59 -47Q-72 -37 -73 -22L-64 -28Q-73 -14 -65 -7L-75 -7L-66 11Q-89 8 -103 -13L-96 -10Q-110 -27 -114 -56",
      cream,
    ) +
    color(
      "M-113 -45Q-91 -25 -73 -22L-64 -28Q-73 -14 -65 -7L-75 -7L-66 11Q-89 8 -103 -13L-96 -10Q-110 -27 -113 -45",
      "#E3B491",
    ) +
    line("M-60 -40Q-43 -32 -38 -19", light, 5) +
    line("M-52 -40L-49 -38", cream, 3),
);
for (const near of [true, false]) {
  let n = near ? "near" : "far",
    suit = near ? teal : "#185461",
    skin = near ? orange : "#C75232",
    dark = near ? "#344158" : "#282D44";
  part(
    n + "Thigh",
    56,
    36,
    14,
    18,
    path("M-10 -5Q-10 -16 5 -15L29 -12C44 -11 45 9 31 12L6 14Q-12 16 -10 -5Z", dark) +
      color("M-6 -6Q6 -16 17 -11L31 -9L28 -4L4 0Z", near ? "#52607C" : "#3A4660"),
  );
  part(
    n + "Shin",
    54,
    30,
    12,
    15,
    path("M-8 -1Q-7 -13 4 -12L31 -10Q42 -9 38 9L2 12Q-8 12 -8 -1Z", dark) +
      path("M11 -12L27 -12L29 12L14 12Z", skin, ink, 2.6) +
      line("M16 -8L17 7", near ? light : "#F59436", 2.7),
  );
  part(
    n + "Boot",
    53,
    34,
    17,
    18,
    path(
      "M-13 6L-12 -9Q-3 -13 10 -10L14 -4C26 -6 32 0 31 8Q29 12 21 12L-7 12Q-13 12 -13 6Z",
      near ? "#75413D" : "#4D3440",
      ink,
      3,
    ) +
      color("M7 4Q13 -6 23 -1Q30 1 29 6L15 8Z", near ? "#BE643F" : "#935045") +
      path("M-12 6L30 6L30 10Q29 12 23 12H-9Q-13 12 -12 6Z", near ? "#F5B762" : "#BC794F", ink, 2) +
      line("M-10 -6L6 -7", near ? gold : "#D49052", 3) +
      line("M16 -2L17 1", cream, 2),
  );
  part(
    n + "Arm",
    48,
    76,
    24,
    17,
    path("M-13 -6Q0 -21 13 -6Q19 10 17 26Q13 39 -13 35Q-21 17 -13 -6Z", suit) +
      color("M-12 0Q-10 -6 -5 -6Q-9 9 0 22L-12 25Q-16 14 -12 0", near ? "#52B7A0" : "#236F75") +
      path("M-12 33Q-18 42 -8 51Q7 57 11 49L15 40L10 32Z", near ? "#864339" : "#5B3336") +
      path("M-17 27Q0 23 16 26L15 36Q1 40 -16 37Z", near ? "#F3AD49" : "#BE6940", ink, 3) +
      line("M-11 30L3 29", cream, 2.5) +
      line("M3 48Q3 42 9 43", ink, 2),
  );
  part(
    n + "Ear",
    84,
    96,
    58,
    75,
    path("M-15 12Q-42 -6 -49 -58Q-50 -75 -37 -67Q-2 -52 19 -7Q23 15 -15 12Z", skin, ink, 4) +
      color(
        "M-46 -58Q-47 -69 -39 -65Q-27 -60 -17 -51L-22 -43L-30 -48L-30 -37L-43 -40Z",
        near ? "#4D3542" : "#382940",
      ) +
      path("M-13 5Q-32 -15 -38 -52Q-6 -30 6 -3Z", near ? "#AB3E3E" : "#813341", ink, 2.6) +
      color(
        "M-12 -4L-25 -15L-17 -14L-26 -31L-10 -23L-10 -31L2 -14L8 -4Z",
        near ? "#F3937C" : "#DF7B59",
      ) +
      line("M-13 -44Q-3 -32 2 -24", near ? light : "#E9823A", 3),
  );
}
part(
  "coat",
  100,
  100,
  49,
  76,
  path(
    "M-16 -61Q15 -68 28 -48Q38 -32 39 -5L43 5L36 10Q3 19 -34 10L-41 11L-36 -5Q-44 -42 -16 -61Z",
    teal,
    ink,
    4,
  ) +
    color("M-32 -42Q-32 -11 -11 -5L35 -10L40 4Q9 18 -36 8L-33 0Q-42 -28 -32 -42Z", cold) +
    path("M7 -46L24 -46L31 9L17 12Z", "#55B8A0", cold, 2.5) +
    line("M15 -41L23 7", gold, 3) +
    line("M-32 -1Q-1 6 36 -3", ink, 3) +
    path("M-29 -51Q-11 -32 35 -21L36 -12Q-19 -24 -34 -42Z", "#8F4D3F", ink, 2.5) +
    dot(12, -24, 5, gold, ink, 2) +
    star(3, -10, 5, cream),
);
part(
  "satchel",
  55,
  54,
  22,
  12,
  path("M-17 -4L19 -7L25 29Q12 37 -15 34Z", "#A95230") +
    path("M-18 -4L22 -8L23 9Q0 22 -18 11Z", "#D57A34", ink, 3) +
    line("M-11 0L16 -3", gold, 2) +
    path("M-2 10L7 9L8 22L-1 22Z", gold, ink, 2) +
    dot(3, 17, 1.8, ink),
);
part(
  "collar",
  98,
  42,
  50,
  21,
  path("M-40 -11Q-6 -4 36 -13Q46 -9 40 1L44 7Q27 22 -30 11Q-47 8 -43 -4Z", red) +
    color("M-40 -2Q-4 7 38 -3L41 6Q20 19 -30 9Z", "#9C243E") +
    line("M-20 -5Q4 -2 30 -8", "#FF9054", 4) +
    dot(-28, 2, 9, gold, ink, 2.6) +
    star(-28, 2, 7, ink),
);
part(
  "ribbon",
  168,
  38,
  164,
  19,
  path("M0 -10L-160 -15L-146 0L-160 15L0 10Z", red, ink, 3.6) +
    color("M-3 0L-143 2L-155 13L-3 8Z", "#A1213B") +
    line("M-4 -7L-146 -11", "#FF8C4A", 3) +
    path("M-132 -13L-121 -12L-129 12L-140 12Z", "#FFCA65", "none", 0) +
    line("M-113 -10L-120 10", gold, 2) +
    star(-93, 0, 7, cream),
);
part(
  "head",
  158,
  120,
  74,
  104,
  path(
    "M-51 -36Q-61 -79 -22 -91L-26 -98L-9 -94L-3 -101L4 -93Q44 -90 53 -54L58 -39L77 -33Q72 -7 25 1Q-4 8 -37 -6L-34 -11L-59 -12L-51 -19L-69 -26Z",
    orange,
    ink,
    4,
  ) +
    color("M-43 -59Q-18 -89 17 -84Q42 -79 51 -50L54 -39L23 -33L-16 -47Z", light) +
    color(
      "M-52 -52Q-40 -29 -22 -31L-12 -37L2 -10L-34 -9L-29 -14L-54 -14L-47 -20L-63 -26L-49 -34Z",
      "#C4512B",
    ) +
    color(
      "M-49 -33L-22 -30L-32 -38Q-1 -36 10 -22Q27 -30 41 -28L47 -38L57 -37L74 -32Q69 -11 24 -1Q-11 8 -45 -19L-36 -20Z",
      cream,
    ) +
    color("M-35 -19Q9 4 52 -14Q25 5 -3 0Q-20 -4 -35 -19", "#EBBA93") +
    path("M63 -36Q79 -41 78 -33L72 -26Q63 -24 63 -36Z", ink, ink, 2) +
    line("M50 -18Q57 -14 63 -20", ink, 2.6) +
    line("M7 -58Q16 -65 25 -62", ink, 4) +
    ellipse(-1, -26, 8, 3, "#F48D62") +
    dot(-24, -25, 1.7, rust) +
    dot(-17, -22, 1.4, rust) +
    path("M-52 -57Q-20 -84 47 -75L53 -64Q5 -74 -52 -43Z", "#473246", ink, 3) +
    line("M-47 -54L-18 -67", gold, 2),
);
part(
  "open",
  34,
  41,
  17,
  20,
  ellipse(0, 0, 11.8, 15.2, ink) +
    ellipse(3, 1, 7.7, 11.6, "#286165") +
    ellipse(3, -2, 6.2, 8.5, ink) +
    dot(6, -7, 4.3, "#FFFDF1") +
    dot(-3, 7, 2.2, "#FFE792") +
    line("M-11 -6L-15 -10", ink, 3),
);
part("closed", 34, 41, 17, 20, line("M-11 4Q-1 11 10 3", ink, 4.4) + line("M-9 5L-14 4", ink, 3));
part(
  "flightglass",
  107,
  56,
  46,
  29,
  path("M-22 2L44 -13L47 1L-21 14Z", gold) +
    ellipse(38, -6, 16, 17, "#AB6135", ink, 3) +
    ellipse(41, -7, 11, 12, cold, ink, 2) +
    line("M41 -15L47 -10", "#8EFAE1", 3) +
    ellipse(-6, 1, 26, 22, "#B35930", ink, 4) +
    ellipse(-6, -2, 23, 20, gold, ink, 3) +
    ellipse(-6, -2, 17, 15, cold, ink, 2) +
    color("M-21 -4Q-11 -20 6 -11L-5 4L-18 7Z", "#37A7A9") +
    line("M-13 -4L-7 -10M-7 0L2 -9", cream, 3) +
    dot(2, 5, 2, "#78D7C1") +
    path("M-39 -6L-30 -7L-28 7L-38 9Z", gold, ink, 2),
);
module.exports = { art, dest };
if (require.main === module)
  (async () => {
    const boxes = [],
      W = 1536,
      gap = 12;
    let x = gap,
      y = gap,
      row = 0;
    for (const [name, a] of Object.entries(art).sort((a, b) => b[1].h - a[1].h)) {
      const svg = Buffer.from(a.svg);
      fs.writeFileSync(p.join(work, name + ".svg"), svg);
      const input = await sharp(svg).png().toBuffer();
      fs.writeFileSync(p.join(dest, "images", name + ".png"), input);
      let w = a.w * 3,
        h = a.h * 3;
      if (x + w > W - gap) {
        y += row + gap;
        x = gap;
        row = 0;
      }
      boxes.push({ name, input, left: x, top: y, w, h });
      row = Math.max(row, h);
      x += gap + w;
    }
    const H = Math.ceil((y + row + gap) / 4) * 4;
    await sharp({ create: { width: W, height: H, channels: 4, background: "#00000000" } })
      .composite(boxes.map(({ input, left, top }) => ({ input, left, top })))
      .png()
      .toFile(p.join(dest, "Fennec.png"));
    fs.writeFileSync(
      p.join(dest, "Fennec.atlas.txt"),
      [
        "Fennec.png",
        "size: " + W + ", " + H,
        "filter: Linear, Linear",
        "pma: false",
        ...boxes.map((b) => b.name + "\n  bounds: " + [b.left, b.top, b.w, b.h].join(", ")),
      ].join("\n") + "\n",
    );
  })();
