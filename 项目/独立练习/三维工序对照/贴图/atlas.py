"""python atlas.py 复算表格并自检。附加 --draw 用 Pillow 重绘图例。"""

from math import floor, hypot
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
PAD = (0, 2, 4, 8, 12, 16)
MIPS = range(5)


def density(size, delta_uv, metres):
    """经过材质缩放、未折回重复区间的直线 UV 跨度。"""
    return hypot(size[0] * delta_uv[0], size[1] * delta_uv[1]) / metres


def sample(row, x, level):
    """像素中心为 i+0.5。各行相同，二维盒滤与双线性采样可沿水平轴精确计算。"""
    for _ in range(level):
        row = [(a+b)*.5 for a,b in zip(row[::2], row[1::2])]
        x *= .5
    i = floor(x-.5)
    t = x-.5-i
    assert 0 <= i < len(row)-1
    return (1-t)*row[i] + t*row[i+1]


def measure(pad, mip, shift, blank=False, width=256):
    # p 是每侧扩色宽度。空带对照将相同位置的 2p 列改成纯黑。
    seam = width//2 + shift
    x = seam - pad - .5
    edge = seam + pad if blank else seam
    b = sample([int(i >= edge) for i in range(width)], x, mip)
    black = 0.
    if blank:
        black = sample([int(seam-pad <= i < edge) for i in range(width)], x, mip)
    # 与按两块滤波窗直接计算覆盖长度的结果交叉核对。
    s = 2**mip
    j = floor(x/s-.5)
    t = x/s-.5-j
    frac = lambda i: min(1., max(0., (i+1)-edge/s))
    assert b == (1-t)*frac(j) + t*frac(j+1)
    return b, black


def compare_trim():
    """八块等宽构件，保持 UV 像素跨度。无独有花纹时检验共用条带。"""
    # 两端各 8 px 扩色。每行相同，所以仅计算一行。
    unit = [int((i//16)%2) for i in range(256)]
    atlas = unit*8
    count = 0
    for level in MIPS:
        for i in range(8,248):
            expected = sample(unit,i+.5,level)
            for j in range(8):
                assert expected == sample(atlas,j*256+i+.5,level)
                count += 1
    # 末块单独改 16 列，强行共用原条带会抹掉该处记号。
    atlas[-128:-112] = [1]*16
    assert sum(a != b for a,b in zip(unit*8,atlas)) == 16
    return count


def compare():
    data = {}
    lines = ["每侧扩色_px,Mip级,对齐邻色比例,最大邻色比例,首次取最大值的偏移_px,128方格有效面积比例"]
    for p in PAD:
        for m in MIPS:
            values = []
            for offset in range(2**m):
                a = measure(p,m,offset)
                assert a == measure(p,m,offset,width=1024)  # 裁区两端与各级滤波窗对齐
                values.append(a[0])
            worst = max(values)
            data[p,m] = worst
            lines.append(f"{p},{m},{values[0]},{worst},{values.index(worst)},{((128-2*p)/128)**2}")
    assert [density((2048,2048), (u,0), 2) for u in (1,.5,.25)] == [1024,512,256]
    assert density((1024,512), (.375,1), 2) == 320
    assert measure(4,3,0,True) == (0.,.46875)
    assert measure(4,3,0) == (0.,0.)
    assert measure(4,3,4) == (.21875,0.)
    assert data[8,3] == .046875 and data[12,3] == 0 and data[12,4] == .12890625
    (OUT/"采样.csv").write_text("\n".join(lines)+"\n",encoding="utf-8-sig")
    return data


if __name__ == "__main__":
    results = compare()
    print("通过 4 个 UV 跨度算例、186 组全宽与局部对照、空带与扩色对照。")
    print(f"共用条带与逐块存放的重复纹样有 {compare_trim()} 处采样一致，另测了单块改色。")
    if "--draw" in sys.argv:
        from diagram import draw
        draw(OUT, PAD, results, measure, sample)
