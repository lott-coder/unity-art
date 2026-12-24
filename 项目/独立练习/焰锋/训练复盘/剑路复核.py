"""离线复查焰锋的取帧与触发依据。只读已交付的采样表，输出 CSV 到标准输出。"""
import csv
from hashlib import sha256
from math import dist
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FPS, TIP, START, STOP = 60, 1.16, 36, 52


def read(name, hashes):
    data = (ROOT / name).read_bytes()
    if sha256(data).hexdigest() != hashes[name]:
        raise ValueError(f"输入版本已变，请先核对 {name}")
    return list(csv.DictReader(data.decode("utf-8-sig").splitlines()))


def tip(row):
    return tuple(float(row["grip" + k]) + TIP * float(row["axis" + k]) for k in "XYZ")


def screen(row, end):
    return tuple(float(row[end + "_" + k]) for k in ("x", "y"))


def audit():
    manifest = (ROOT / "验证/SHA256.txt").read_text(encoding="utf-8-sig")
    hashes = {path: digest for digest, path in (line.split("  ", 1) for line in manifest.splitlines())}
    poses = read("源件/AxisUnity.csv", hashes)[:193:2]
    screen_rows = read("验证/Projection.csv", hashes)
    rig = read("验证/Rig.csv", hashes)[::4]
    pixels = read("验证/Pixels.csv", hashes)
    if len(poses) != 97 or not len(screen_rows) == len(rig) == len(pixels) == 96:
        raise ValueError("需要一圈 96 帧及下一圈首个剑姿")
    for i in range(96):
        if int(poses[i]["halfFrame"]) != i * 2 or any(
            float(rows[i]["pose"]) != i for rows in (screen_rows, rig, pixels)
        ):
            raise ValueError(f"第 {i} 帧未对齐")
    # 第 0 帧没有前一帧记录。速度为上一整帧至当前帧的剑尖弦长除以时间。
    speed = {i: FPS * dist(tip(poses[i - 1]), tip(poses[i])) for i in range(1, 96)}
    # 对于仅按速度 >= 阈值逐帧开关的假设，求出能保留整个窗口的最高阈值。
    limit = min(speed[i] for i in range(START, STOP + 1))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["pose", "inWindow", "tip_mps", "speedOnly", "heel_step_px", "tip_step_px",
                     "verticesInWindow", "maxDelta", "strongWithin15px"])
    for i, row in enumerate(screen_rows):
        change = ["", "", "", ""]
        if i:
            distances = [dist(screen(screen_rows[i - 1], k), screen(row, k)) for k in ("heel", "tip")]
            change = [f"{speed[i]:.6f}", int(speed[i] >= limit), *(f"{v:.3f}" for v in distances)]
        writer.writerow([i, int(START <= i <= STOP), *change, rig[i]["activeVertices"],
                         pixels[i]["maxDelta"], pixels[i]["strongWithin15px"]])


if __name__ == "__main__":
    audit()
