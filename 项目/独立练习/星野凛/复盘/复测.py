"""从本次三份交付 GLB 只读复测。仅适用于这些无变换的四网格静态文件。"""
import hashlib
import itertools
import json
import struct
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w - z*v, z*u - x*w, x*v - y*u


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def pierces(p, q, target):
    # 线段内点严格穿过三角形内部。跳过端点、边界和共面接触。
    a, b, c = target
    ab, ac, ray = sub(b, a), sub(c, a), sub(q, p)
    h = cross(ray, ac)
    det = dot(ab, h)
    if abs(det) < 1e-18:
        return False
    s = sub(p, a)
    k = cross(s, ab)
    u, v, t = dot(s, h)/det, dot(ray, k)/det, dot(ac, k)/det
    return min(u, v, 1-u-v, t, 1-t) > 1e-7


def intersections(tris):
    # 以位置判共点，避免把沿 UV 缝拆开的相邻三角形算进去。
    boxes = sorted((tuple(map(min, zip(*t))), tuple(map(max, zip(*t))), i)
                   for i, t in tris.items())
    pairs = []
    for pos, (low, high, i) in enumerate(boxes):
        for jpos in range(pos + 1, len(boxes)):
            lo, hi, j = boxes[jpos]
            if lo[0] > high[0]:
                break
            if any(hi[k] < low[k] or lo[k] > high[k] for k in (1, 2)):
                continue
            a, b = tris[i], tris[j]
            if set(a).intersection(b):
                continue
            if any(pierces(p, q, dst) for src, dst in ((a, b), (b, a))
                   for p, q in itertools.combinations(src, 2)):
                pairs.append(sorted((i, j)))
    return sorted(pairs)


def inspect(rel):
    data = (ROOT / rel).read_bytes()
    size, = struct.unpack_from('<I', data, 12)
    doc = json.loads(data[20:20+size])
    assert all(not set(n).intersection(('translation', 'rotation', 'matrix', 'scale'))
               for n in doc['nodes'])

    def read(index):
        a = doc['accessors'][index]
        view = doc['bufferViews'][a['bufferView']]
        fmt = struct.Struct({5123: '<H', 5125: '<I', 5126: '<3f'}[a['componentType']])
        off = 28 + size + view.get('byteOffset', 0) + a.get('byteOffset', 0)
        stride = view.get('byteStride', fmt.size)
        return [fmt.unpack_from(data, off + i*stride) for i in range(a['count'])]

    counts, hands = {}, {}
    for m in doc['meshes']:
        group = counts[m['name']] = dict(triangles=0, split_vertices=0)
        for p in m['primitives']:
            assert p.get('mode', 4) == 4
            group['triangles'] += doc['accessors'][p['indices']]['count'] // 3
            group['split_vertices'] += doc['accessors'][p['attributes']['POSITION']]['count']
            if m['name'] != 'Rin_Uniform' or doc['materials'][p['material']]['name'] != 'Rin / Skin':
                continue
            pts = read(p['attributes']['POSITION'])
            ids = [i for i, in read(p['indices'])]
            for side, sign in [('L', 1), ('R', -1)]:
                tris = {}
                for i in range(0, len(ids), 3):
                    t = tuple(pts[j] for j in ids[i:i+3])
                    if all(.18 < sign*x < .34 and .77 < y < .99 for x, y, z in t):
                        tris[i//3] = t
                assert len(tris) == 3544, '手部选区与归档源件不相符，请重新划定范围'
                pairs = intersections(tris)
                hands[side] = dict(triangles=len(tris), crossing_pairs=len(pairs),
                                   examples_zero_based_in_skin=pairs[:3])
    assert len(hands) == 2
    return dict(sha256=hashlib.sha256(data).hexdigest(), meshes=counts, hands=hands)


if __name__ == '__main__':
    files = ['交付/Rin.glb', 'R02/交付/Rin.glb', 'R02/交付/Rin_Portrait.glb']
    print(json.dumps({f: inspect(f) for f in files}, ensure_ascii=False, indent=2))
