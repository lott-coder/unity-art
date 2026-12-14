"""Blender 5.1，鸣夏独立副本。短时比较一只脚，不保存动作或导出模型。"""
import bpy
import csv
from pathlib import Path
from mathutils import Vector

scene = bpy.context.scene
rig = bpy.data.objects['Mingxia']
boots = bpy.data.objects['MarchBoots']
bones = [rig.pose.bones[n] for n in ('Thigh_L', 'Knee_L', 'Foot_L')]
group = boots.vertex_groups['Foot_L'].index
ids = [v.index for v in boots.data.vertices
       if abs(v.co.z) < .0002 and any(g.group == group and g.weight > .99 for g in v.groups)]
ids.sort(key=lambda j: (boots.data.vertices[j].co.y, j))
assert len(ids) == 48
start = rig.animation_data.action
time = scene.frame_current, scene.frame_subframe
source = bpy.data.actions['ArcRun']
trial = source.copy()
trial.use_fake_user = False


def seek(i):
    scene.frame_set(1 + i // 8, subframe=i % 8 / 8)


def evaluate():
    ev = boots.evaluated_get(bpy.context.evaluated_depsgraph_get())
    sole = [ev.matrix_world @ ev.data.vertices[j].co for j in ids]
    return (-sum(p.y for p in sole[:12]) / 12, min(p.z for p in sole),
            max(p.z for p in sole), *bones[1].head, rig.pose.bones['Hips'].head.z)


def solve(target):
    # 膝关节保留原弯曲侧。两骨长度固定，脚沿用原朝向。
    hip, knee, ankle = [p.head.copy() for p in bones]
    a, b = (knee - hip).length, (ankle - knee).length
    axis = (target - hip).normalized()
    dist = (target - hip).length
    assert abs(a - b) < dist < a + b
    pole = (knee - hip) - axis * axis.dot(knee - hip)
    u = (a*a - b*b + dist*dist) / (2 * dist)
    new_knee = hip + axis*u + pole.normalized() * (a*a - u*u)**.5
    upper, lower, shoe = [p.matrix.to_quaternion() for p in bones]
    rot = [(knee-hip).rotation_difference(new_knee-hip) @ upper,
           (ankle-knee).rotation_difference(target-new_knee) @ lower, shoe]
    # 转回本地旋转，保留原片段四元数符号连续性。
    result = []
    for i, p in enumerate(bones):
        parent = rot[i-1] if i else p.parent.matrix.to_quaternion()
        rest = p.parent.bone.matrix_local.inverted() @ p.bone.matrix_local
        q = rest.to_quaternion().inverted() @ parent.inverted() @ rot[i]
        q.normalize()
        if q.dot(p.rotation_quaternion) < 0:
            q.negate()
        result.append(q)
    return result


try:
    rig.animation_data.action = source
    original = []
    for i in range(41):
        seek(i)
        original.append(evaluate())
    delta = original[0][0] - original[-1][0]
    curves = trial.layers[0].strips[0].channelbags[0].fcurves
    for i in range(2, 40, 2):
        seek(i)
        fwd, bottom, top = original[i][:3]
        # 只比较原稿首尾相容的匀速。固定原水平起终点和每一拍的横向位置。
        target = bones[-1].head + Vector((0, fwd - original[0][0] + delta*i/40, -(top+bottom)/2))
        for p, rot in zip(bones, solve(target)):
            for j in range(4):
                c = curves.find(p.path_from_id('rotation_quaternion'), index=j)
                key = c.keyframe_points.insert(1 + i/8, rot[j])
                key.interpolation = c.keyframe_points[0].interpolation
                c.update()
    rig.animation_data.action = trial
    out = Path(bpy.path.abspath('//exports/support.csv'))
    with out.open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['frame', 'A_drift_mm', 'B_drift_mm', 'A_min_mm', 'B_min_mm',
                         'A_max_mm', 'B_max_mm', 'knee_shift_mm', 'hip_shift_mm'])
        for i, a in enumerate(original):
            seek(i)
            b = evaluate()
            baseline = original[0][0] - delta*i/40
            values = [a[0]-baseline, b[0]-baseline, a[1], b[1], a[2], b[2],
                      (Vector(a[3:6])-Vector(b[3:6])).length, b[6]-a[6]]
            writer.writerow([1 + i/8] + [round(1000*x, 5) for x in values])
    print(out, 'speed', delta * 6)
finally:
    rig.animation_data.action = start
    scene.frame_set(time[0], subframe=time[1])
    bpy.data.actions.remove(trial)
