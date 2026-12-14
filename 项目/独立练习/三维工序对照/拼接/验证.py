"""二维拼接与布置对照，单位为毫米，坐标向右、向下。仅在本目录写出结果。"""
import csv
from math import hypot
from pathlib import Path
from random import Random
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
SIDE = 2000
# 格心、局部正向。每个相邻边只检查一次。
PLANS = {
    "直铺": [(-1, 0, 0), (0, 0, 0), (1, 0, 0)],
    "L 转角": [(-1, -1, 0), (0, -1, 0), (1, -1, 1), (1, 0, 1), (1, 1, 1)],
    "T 分岔": [(-1, -1, 0), (1, -1, 0), (0, -1, 1), (0, 0, 1), (0, 1, 1)],
    "闭环": [(-1, -1, 0), (0, -1, 0), (1, -1, 1), (1, 0, 1),
           (1, 1, 2), (0, 1, 2), (-1, 1, 3), (-1, 0, 3)],
}
DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))
ROADS = ((-6000, -650, 6000, 650), (-650, 0, 650, 2400))
TARGET = 18


def assembly(plan, offset):
    centers = {}
    for x, y, turn in plan:
        u, v = DIRECTIONS[turn]
        centers[x, y] = x * SIDE + u * offset, y * SIDE + v * offset
    seams = []
    for (x, y), (a, b) in centers.items():
        for u, v in DIRECTIONS[:2]:
            if (x + u, y + v) in centers:
                c, d = centers[x + u, y + v]
                dx, dy = u * SIDE // 2, v * SIDE // 2
                first, second = (a + dx, b + dy), (c - dx, d - dy)
                seams.append((first, second, hypot(first[0]-second[0], first[1]-second[1])))
    return centers, seams


def clearance(x, y):
    return min(hypot(max(l-x, x-r, 0), max(t-y, y-b, 0)) for l, t, r, b in ROADS)


def distribute(seed, full, attempts=128):
    rng = Random(seed)
    plants = []
    for count in range(1, attempts + 1):
        radius = rng.randint(240, 480)
        x = rng.randint(-6000 + radius, 6000 - radius)
        y = rng.randint(-2400 + radius, 2400 - radius)
        distance = clearance(x, y)
        if distance <= 0 or (full and distance < radius):
            continue
        if any(hypot(x-a, y-b) < radius+r for a, b, r in plants):
            continue
        plants.append((x, y, radius))
        if len(plants) == TARGET:
            break
    return count, plants, sum(clearance(x, y) < r for x, y, r in plants)


def measure():
    with (HERE / "测量.csv").open("w", newline="", encoding="utf-8-sig") as out:
        table = csv.writer(out)
        table.writerow(["对照", "布局或种子", "偏移mm", "接口数", "错位数", "最大接口偏差mm",
                        "最大格心偏差mm", "候选检查数", "保留株数", "侵入净空株数", "限48次保留株数"])
        for name, plan in PLANS.items():
            for offset in (220, 0):
                centers, seams = assembly(plan, offset)
                miss = sum(e > 0 for _, _, e in seams)
                anchor = max(hypot(a-x*SIDE, b-y*SIDE) for (x, y), (a, b) in centers.items())
                assert anchor == offset
                assert miss == ({"直铺": 0, "L 转角": 1, "T 分岔": 2, "闭环": 4}[name] if offset else 0)
                table.writerow(["拼接", name, offset, len(seams), miss,
                                round(max(e for _, _, e in seams), 2), anchor, "", "", "", ""])
        for full in (False, True):
            label = "冠幅" if full else "根部"
            runs = [distribute(seed, full) for seed in range(32)]
            for seed, (count, plants, hits) in enumerate(runs):
                assert len(plants) == TARGET and (not full or hits == 0)
                limited = distribute(seed, full, 48)[1]
                assert plants[:len(limited)] == limited
                table.writerow([label, seed, "", "", "", "", "", count, len(plants), hits, len(limited)])
            print(label, "平均候选", mean(c for c, _, _ in runs),
                  "侵入总数", sum(h for _, _, h in runs),
                  "最少保留", min(len(p) for _, p, _ in runs),
                  "首组", runs[0][0], len(runs[0][1]), runs[0][2])


def figure():
    """可选插图。只用已经测量的平面坐标，抗锯齿仅影响图示。"""
    from PIL import Image, ImageDraw, ImageFont
    from functools import lru_cache
    ink, green, red, paper = "#183B40", "#127060", "#BF402C", "#F9F7EF"
    scale = 2
    img = Image.new("RGB", (1440*scale, 1200*scale), paper)
    draw = ImageDraw.Draw(img)

    @lru_cache(None)
    def font(size, bold):
        return ImageFont.truetype("msyhbd.ttc" if bold else "msyh.ttc", size*scale)

    def label(x, y, phrase, size=22, color=ink, bold=False, anchor="lm"):
        draw.text((scale*x, scale*y), phrase, fill=color, font=font(size, bold), anchor=anchor)

    def rect(x, y, w, h, fill, outline=None):
        draw.rectangle((x*scale, y*scale, (x+w)*scale, (y+h)*scale), fill, outline, width=scale)

    def stroke(points, color, width=1):
        draw.line([(x*scale, y*scale) for x, y in points], color, width*scale)

    def dot(x, y, r, fill, edge=None):
        draw.ellipse(((x-r)*scale, (y-r)*scale, (x+r)*scale, (y+r)*scale), fill, edge, width=scale*2)

    label(45, 51, "01    直铺看不出的偏移，转个角就露出来", 35, ink, True)
    label(45, 109, "同一块 2 米方板。箭头标局部朝向，十字标目标格心，红线连接相邻板各自的接口中点。")
    stroke([(45, 144), (1395, 144)], ink, 2)
    label(46, 284, "局部偏移", 24, ink, True)
    label(46, 324, "220 mm", 22, red, True)
    label(46, 544, "中心对齐", 24, ink, True)
    label(46, 584, "0 mm", 22, green, True)
    for col, (name, plan) in enumerate(PLANS.items()):
        cx = 342 + col*300
        label(cx, 178, name, 24, ink, True, "mm")
        for cy, shift in ((302, 220), (563, 0)):
            centers, seams = assembly(plan, shift)
            def project(pt):
                return cx+pt[0]*0.03, cy+pt[1]*0.03
            for x, y, _ in plan:
                rect(cx+60*x-30, cy+60*y-30, 60, 60, "#DFDAD0")
            for x, y, turn in plan:
                a, b = project(centers[x, y])
                u, v = DIRECTIONS[turn]
                rect(a-30, b-30, 60, 60, "#A4CBC3", ink)
                stroke([(a-14*u,b-14*v),(a+15*u,b+15*v)],green,2)
                stroke([(a+9*u-5*v,b+9*v+5*u),(a+15*u,b+15*v),
                        (a+9*u+5*v,b+9*v-5*u)],green,2)
            for x, y, _ in plan:
                a, b = cx+60*x, cy+60*y
                stroke([(a-4,b),(a+4,b)],ink,2)
                stroke([(a,b-4),(a,b+4)],ink,2)
            for one, two, gap in seams:
                if gap:
                    stroke([project(one), project(two)], red, 4)
                    for pt in (one, two):
                        dot(*project(pt), 3.5, red)
            miss = sum(e > 0 for _, _, e in seams)
            label(cx, cy+118, f"{miss} / {len(seams)} 处错位", 21, red if miss else green, True, "mm")
    stroke([(45, 722), (1395, 722)], ink, 2)
    label(45, 774, "02    根在路外，枝叶仍会压进通道", 35, ink, True)
    label(1395, 778, "俯视    /    12 × 4.8 米    /    种子 0", 21, ink, False, "rm")
    for full, cx in ((False, 370), (True, 1070)):
        n, plants, hits = distribute(0, full)
        cy = 986
        k = 0.054
        title = "按整株占地避让" if full else "只看根部位置"
        label(cx-324, 829, title, 23, ink, True)
        label(cx+324, 829, f"检查 {n} 处    /    侵入 {hits} 株", 21, green if full else red, True, "rm")
        rect(cx-6000*k, cy-2400*k, 12000*k, 4800*k, "#D9E5D6")
        for l, t, r, b in ROADS:
            rect(cx+l*k, cy+t*k, (r-l)*k, (b-t)*k, "#EFD7AC")
        for x,y,r in plants:
            conflict = clearance(x,y) < r
            a,b,rad = cx+x*k, cy+y*k, r*k
            dot(a,b,rad,"#F7A681" if conflict else "#8AC2AA",red if conflict else green)
            dot(a-rad*0.24,b-rad*0.24,rad*0.46,"#FFD1AE" if conflict else "#B4DCC1")
            dot(a,b,2.5,ink)
    label(45, 1156, "每边都保留 18 株。黑点为根，圆为冠幅，沙色为净空带。只测平面占地，未测镜头或实际碰撞。", 21)
    img.resize((1440, 1200), Image.Resampling.LANCZOS).save(HERE / "拼接与净空.png")


if __name__ == "__main__":
    measure()
    if "--plot" in sys.argv:
        figure()
