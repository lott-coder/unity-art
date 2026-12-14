"""在 Sophia 绑定姿势对眼片做遮挡试验。不保存图像、网格或纹理。"""
import numpy as np
from PIL import Image


def samples(mesh, slot, atlas, closed):
    # 固定 UV 取样点。两格分别用色图 alpha 选择有效点。
    xyz = mesh.attr('POSITION', slot).astype(float)
    uv = mesh.attr('TEXCOORD_0', slot).astype(float)
    indices = mesh.read(mesh.parts[slot]['indices']).reshape(-1, 3)
    h, w = atlas.shape
    yy, xx = np.mgrid[1:h//2:3, 1:w:3]
    keep = atlas[yy+int(closed)*(h//2), xx] >= 128
    grid = np.column_stack(((xx[keep]+.5)/w, (yy[keep]+.5)*2/h))
    points = np.zeros((len(grid), 3))
    hit = np.zeros(len(grid), dtype=bool)
    for tri in indices:
        space = np.column_stack((uv[tri], np.ones(3)))
        if abs(np.linalg.det(space)) < 1e-10:
            continue
        bary = np.c_[grid, np.ones(len(grid))] @ np.linalg.inv(space)
        inside = (bary >= -1e-8).all(axis=1)
        points[inside] = bary[inside] @ xyz[tri]
        hit |= inside
    return points[hit], grid[hit]


def uv_fit(uv, xyz, grid, cells):
    """用原顶点拟合等分 UV 三角网格，只返回采样点的近似位置。"""
    def basis(data):
        coord = np.clip((data-uv.min(0))/np.ptp(uv, axis=0), 0, 1)*cells
        index = np.minimum(coord.astype(int), cells-1)
        x, y = (coord-index).T
        left = index[:, 1]*(cells+1)+index[:, 0]
        weights = np.zeros((len(data), (cells+1)**2))
        rows = np.arange(len(data))
        weights[rows, left] = 1-np.maximum(x, y)
        weights[rows, left+1] = np.maximum(x-y, 0)
        weights[rows, left+cells+1] = np.maximum(y-x, 0)
        weights[rows, left+cells+2] = np.minimum(x, y)
        return weights

    controls, _, rank, _ = np.linalg.lstsq(basis(uv), xyz, rcond=None)
    assert rank == len(controls)
    return basis(grid) @ controls


def visible(points, body, deg):
    # 朝向 +Z 的正交观察者绕竖轴转动。将主体所有三角面视为双面不透明。
    a = np.radians(deg)
    axes = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    q, tri = points @ axes, body @ axes
    lo, hi = tri.min(axis=1), tri.max(axis=1)
    blocked = np.zeros(len(q), dtype=bool)
    for k, p in enumerate(q):
        cand = (lo[:, :2] <= p[:2]).all(axis=1) & (hi >= p).all(axis=1)
        a, b, c = tri[cand].transpose(1, 0, 2)
        u, v = b-a, c-a
        det = u[:, 0]*v[:, 1] - u[:, 1]*v[:, 0]
        ok = abs(det) > 1e-12
        x, y = (p-a)[:, :2].T
        r = (x*v[:, 1] - y*v[:, 0])[ok] / det[ok]
        s = (u[:, 0]*y - u[:, 1]*x)[ok] / det[ok]
        front = a[ok, 2] + r*u[ok, 2] + s*v[ok, 2] > p[2] + 1e-6
        blocked[k] = np.any((r >= 0) & (s >= 0) & (r+s <= 1) & front)
    return np.mean(~blocked)


def experiment(mesh, path):
    atlas = np.asarray(Image.open(path).convert('RGBA'))[:, :, 3]
    faces = mesh.read(mesh.parts[0]['indices']).reshape(-1, 3)
    body = mesh.attr('POSITION').astype(float)[faces]
    xyz = mesh.attr('POSITION', 1).astype(float)
    center = xyz.mean(axis=0)
    normal = np.linalg.svd(xyz-center, full_matrices=False)[2][-1]
    normal *= np.sign(normal[2])
    shift = ((xyz-center) @ normal).max()
    uv = mesh.attr('TEXCOORD_0', 1)
    margin = np.percentile((xyz - uv_fit(uv, xyz, uv, 4)) @ normal, 95)
    row = []
    for closed in (False, True):
        p, grid = samples(mesh, 1, atlas, closed)
        flat = p - ((p-center) @ normal)[:, None]*normal
        outer = flat + shift*normal
        fitted = uv_fit(uv, xyz, grid, 4)
        variants = [p, flat, outer, fitted, fitted+margin*normal]
        bounds = np.concatenate(variants)[:, 1]
        area = body[(body[:, :, 1].max(axis=1) >= bounds.min())
                    & (body[:, :, 1].min(axis=1) <= bounds.max())]
        for angle in (-45, 0, 45, 75):
            a = np.radians(angle)
            delta = np.array(variants) - p
            shift_xy = np.hypot(delta[..., 0]*np.cos(a)-delta[..., 2]*np.sin(a), delta[..., 1])
            row.append(dict(state='closed' if closed else 'open', yaw=angle, samples=len(p),
                            p95_px=np.round(np.percentile(shift_xy, 95, axis=1) * 360 /
                                            np.ptp(mesh.attr('POSITION')[:, 1]), 3).tolist(),
                            visible_pct=[round(100*visible(test, area, angle), 2)
                                         for test in variants]))
    return dict(outward=round(float(shift), 6), margin=round(float(margin), 6), rows=row)
