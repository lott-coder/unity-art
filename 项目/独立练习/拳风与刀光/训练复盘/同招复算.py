# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==13.0.0"]
# ///
"""在工作台运行 uv run 同招复算.py。只读交付件，标准输出为逐帧 CSV。"""
import csv
import hashlib
import math
import statistics
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "透明帧"
CHECK = ROOT / "验证"


def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"依据已改变，需重查版本和适用范围：{path}")


def read(path, sep=","):
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src, delimiter=sep))


def check_sources():
    manifest = CHECK / "SHA256.txt"
    verify(manifest, "9ca0abb966e6917cc1c12934528f96daacfed7254b2a5d54d30a9de5dd9f31f9")
    files = manifest.read_text(encoding="utf-8").splitlines()
    for item in files:
        digest, name = item.split("  ", 1)
        verify(ROOT / name, digest)
    print(f"练习原件逐一核对 {len(files)} 份", file=sys.stderr)


def check_clock():
    # 旧表与新表的取样集合不同。仅对照同名、同刻、同期望图格的记录。
    folder = ROOT.parents[1] / "反拍街区/制作/战斗特效/全城开麦/预览"
    def table(name, digest):
        path = folder / name
        verify(path, digest)
        raw = read(path, "\t")
        rows = {(r["Key"], r["Tick"], r["Expected"]): r for r in raw}
        if len(rows) != len(raw):
            raise ValueError("发现重复采样")
        return rows

    before = table("ClockBefore.tsv", "c2aadbd2aaca2f4e7a098f419fc49f0fe23b0f213ddc458ce286872841d88cbe")
    after = table("Clock.tsv", "fde64c12df6860a85360d74834ab75586445f64fc91cab57e7211397e2ac6312")
    common = before.keys() & after.keys()
    if not common or any(before[k]["PlayerSeconds"] != after[k]["PlayerSeconds"] for k in common):
        raise ValueError("两次取样时间不可比")
    for label, rows in (("初测", before), ("复测", after)):
        misses = sum(rows[k]["Actual"] != k[2] for k in common)
        print(f"反拍街区 {label} 共同比对项 {len(common)}，错格 {misses}", file=sys.stderr)


def xy(row, key):
    return complex(float(row[key+"X"]), float(row[key+"Y"]))


def air_edge(i, boxes, origin, direction):
    # 出拳定向后，以释放位置为原点沿原方向扫 7 条近轴线。
    # 取后层 Air 的连续实色带，避开前层绕臂笔触、远处散点与低透明泛光。
    name = f"Air{i:03d}"
    if name not in boxes:
        return ""
    box = boxes[name]
    top_left = complex(int(box["left"]), int(box["top"]))
    with Image.open(ART / "Air" / (name + ".png")) as layer:
        alpha = layer.getchannel("A")
    hits = []
    for offset in range(-12, 13, 4):
        run, last = 0, None
        for distance in range(280):
            p = origin + direction * complex(distance, offset) - top_left
            x, y = math.floor(p.real), math.floor(p.imag)
            hit = 0 <= x < alpha.width and 0 <= y < alpha.height and alpha.getpixel((x, y)) >= 128
            run = run + 1 if hit else 0
            if run >= 4:
                last = distance
        if last is not None:
            hits.append(last)
    return statistics.median(hits) if len(hits) >= 4 else ""


def main():
    check_sources()
    check_clock()
    poses = {int(r["frame"]): r for r in read(ART / "Poses.csv")}
    boxes = {r["name"]: r for r in read(ART / "Sprites.csv")}
    edge = {int(r["frame"]): r for r in read(CHECK / "Edge.csv")}
    logs = read(CHECK / "Play.csv")
    errors = {}
    for r in logs:
        i = int(float(r["clipFrame"]))
        errors[i] = max(errors.get(i, 0), abs(xy(r, "tip") - xy(poses[i], "tip")))
    if set(errors) != set(range(120)):
        raise ValueError("原速记录未覆盖整圈")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["frame", "lateTipPx", "currentHeelOldAxisPx", "maxPlayTipPx",
                     "arcNearTip", "arcNearPrevTip", "fistTravelPx", "airFrontPx"])
    for i in range(120):
        pose, prev = poses[i], poses[(i-1) % 120]
        tip = xy(pose, "tip")
        old_tip = xy(prev, "tip")
        moved_tip = xy(pose, "heel") + old_tip - xy(prev, "heel")
        e = edge.get(i, {})
        fist, front = "", ""
        if 29 <= i <= 49 or 79 <= i <= 99:
            # 对应 paint.py 的释放位置，后段气流不再跟随收拳。
            release = poses[29 if i < 60 else 79]
            origin = xy(release, "knuckle")
            a = math.radians(float(release["gloveDeg"]))
            direction = complex(math.cos(a), math.sin(a))
            fist = round(((xy(pose, "knuckle") - origin) / direction).real, 2)
            front = air_edge(i, boxes, origin, direction)
        writer.writerow([i, round(abs(tip-old_tip), 2), round(abs(tip-moved_tip), 2),
                         round(errors[i], 6), e.get("within14px35", ""), e.get("prevTip14px35", ""),
                         fist, front])


if __name__ == "__main__":
    main()
