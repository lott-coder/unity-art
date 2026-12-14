"""Two equal-length bones, orthographic section. Python 3.9+, optional Pillow for --image."""

import argparse
import csv
from math import cos, sin, radians, dist
from pathlib import Path

HERE = Path(__file__).resolve().parent
RADIUS, SIDES = 30, 12  # millimetres, vertices per circular ring
UNIFORM = tuple(range(-120, 121, 30))
CASES = {
    "A": (UNIFORM, 30),
    "B": (UNIFORM, 60),
    "C": ((-120, -60, -40, -20, 0, 20, 40, 60, 120), 60),
    "D": (tuple(range(-120, 121, 20)), 60),
}


def section(x, y, angle, span):
    """LBS in the bending plane. Rotation leaves the depth component unchanged."""
    a = radians(angle / 2)
    w = min(1, max(0, (x / span + 1) / 2))
    # Mix two rotations about the same origin, -a and +a.
    return (cos(a) * x - (2*w-1) * sin(a) * y,
            cos(a) * y + (2*w-1) * sin(a) * x)


def measure(name, angle):
    xs, span = CASES[name]
    inner = [section(x, RADIUS, angle, span) for x in xs]
    reverse = sum(max(a[0] - b[0], 0) for a, b in zip(inner, inner[1:]))
    thickness = dist(section(0, RADIUS, angle, span), section(0, -RADIUS, angle, span))
    # Compare the same material point on each straight chord and its continuous LBS curve.
    worst = 0
    for y in (-RADIUS, RADIUS):
        for start, end in zip(xs, xs[1:]):
            p, q = section(start, y, angle, span), section(end, y, angle, span)
            for x in range(start, end + 1):
                t = (x - start) / (end - start)
                chord = tuple(a + (b-a) * t for a, b in zip(p, q))
                worst = max(worst, dist(chord, section(x, y, angle, span)))
    vertices = len(xs) * SIDES
    influences = vertices + SIDES * sum(abs(x) < span for x in xs)
    return dict(case=name, angle_deg=angle, half_blend_mm=span, rings=len(xs),
                vertices=vertices, triangles=2 * SIDES * (len(xs)-1),
                nonzero_weights=influences, inner_backtrack_mm=round(reverse, 4),
                max_chord_error_mm=round(worst, 4), centre_thickness_mm=round(thickness, 4))


def check(data):
    for name in CASES:
        rest = data[name, 0]
        assert rest["inner_backtrack_mm"] == rest["max_chord_error_mm"] == 0
        assert rest["centre_thickness_mm"] == 2 * RADIUS
        assert data[name, 120]["centre_thickness_mm"] == RADIUS
    a, b, c, d = (data[n, 120] for n in CASES)
    assert a["inner_backtrack_mm"] > 0 and b["inner_backtrack_mm"] == 0
    assert c["vertices"] == b["vertices"] < d["vertices"]
    assert c["nonzero_weights"] > b["nonzero_weights"]
    assert c["max_chord_error_mm"] == d["max_chord_error_mm"] < b["max_chord_error_mm"]


def draw(data, regular, bold):
    from PIL import Image, ImageDraw, ImageFont
    k = 2
    image = Image.new("RGB", (1560*k, 970*k), "#F0F2EF")
    canvas = ImageDraw.Draw(image)
    ink, subtle, teal, red = "#162E38", "#516973", "#0B7468", "#B94324"

    def text(x, y, label, size, colour=ink, weight=False):
        f = ImageFont.truetype(bold if weight else regular, size*k)
        canvas.text((x*k, y*k), label, fill=colour, font=f, anchor="lt")

    text(48, 36, "弯到 120°，先查权重还是加环线？", 43, weight=True)
    text(49, 108, "两骨线性混合蒙皮    /    侧面正交投影    /    圆筒长 240 mm，直径 60 mm，每圈 12 点", 23, subtle)
    titles = ("窄过渡，内侧折返", "只放宽权重过渡", "把直段的环移到弯处", "全段等距加密")
    layouts = ("等距 30 mm  ·  过渡 ±30 mm", "等距 30 mm  ·  过渡 ±60 mm",
               "弯处 20 mm  ·  过渡 ±60 mm", "等距 20 mm  ·  过渡 ±60 mm")
    for i, (key, (xs, span)) in enumerate(CASES.items()):
        row = data[key, 120]
        x0, y0 = 45 + i%2*748, 162 + i//2*342
        canvas.rounded_rectangle((x0*k, y0*k, (x0+722)*k, (y0+319)*k), 22*k, fill="#FFFFFF")

        def point(x, radial):
            u, v = section(x, radial, 120, span)
            return ((x0+177+u*1.72)*k, (y0+251-v*1.72)*k)

        # The projected front half consists of six strips of the 12-sided tube.
        shades = ("#678E92", "#92B8B5", "#B3D2CC", "#C7DFD7", "#A9CFC6", "#84B6AE")
        for band in range(6):
            a, b = (-RADIUS*cos(radians(j*30)) for j in (band, band+1))
            for u, v in zip(xs, xs[1:]):
                canvas.polygon([point(u, a), point(v, a), point(v, b), point(u, b)], fill=shades[band])
        for x in xs:
            canvas.line([point(x, -RADIUS), point(x, RADIUS)], fill="#326D70", width=2*k)
        for y in (-RADIUS, RADIUS):
            for a, b in zip(xs, xs[1:]):
                u, v = point(a, y), point(b, y)
                colour = red if u[0] > v[0] else ink
                canvas.line([u, v], fill=colour, width=(5 if colour == red else 2)*k)
                for x, z in (u, v):
                    canvas.ellipse((x-3*k, z-3*k, x+3*k, z+3*k), fill=colour)
        x = x0+359
        text(x, y0+36, f"{key}    {titles[i]}", 26, red if i==0 else teal, True)
        text(x, y0+81, layouts[i], 20, subtle)
        text(x, y0+134, f'内侧折返    {row["inner_backtrack_mm"]:.2f} mm', 23, red if i==0 else ink)
        text(x, y0+172, f'弦线误差    {row["max_chord_error_mm"]:.2f} mm', 23, ink)
        text(x, y0+227, f'{row["vertices"]} 顶点    {row["triangles"]} 三角面', 21, subtle)
        text(x, y0+261, f'{row["nonzero_weights"]} 个非零权重', 21, subtle)
    text(49, 863, "四组中心厚度均从 60 降到 30 mm。消除内侧折返后，仍要检查弯处是否过薄。", 25, ink, True)
    text(49, 917, "红线为内侧折返段。弦线误差按各自权重下的连续曲线计算。计数仅描述试件，未测游戏帧耗时。", 21, subtle)
    image.resize((1560, 970), Image.Resampling.LANCZOS).save(HERE / "弯曲对照.png")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--image", action="store_true")
    p.add_argument("--font", default="msyh.ttc")
    p.add_argument("--bold", default="msyhbd.ttc")
    args = p.parse_args()
    data = {(n, a): measure(n, a) for a in (0, 60, 90, 120) for n in CASES}
    check(data)
    with (HERE / "bend.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data["A", 0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data.values())
    if args.image:
        draw(data, args.font, args.bold)


if __name__ == "__main__":
    main()
