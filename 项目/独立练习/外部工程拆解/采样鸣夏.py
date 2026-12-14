"""只在鸣夏原稿的独立 Blender 副本内执行。仅导出数值到会话 exports。"""
import bpy
import csv
from pathlib import Path

scene = bpy.context.scene
rig = bpy.data.objects['Mingxia']
boots = bpy.data.objects['MarchBoots']
action = rig.animation_data.action
old_frame = scene.frame_current, scene.frame_subframe
out = Path(bpy.path.abspath('//exports'))
out.mkdir(exist_ok=True)


def sole(side):
    group = boots.vertex_groups['Foot_' + side].index
    ids = [v.index for v in boots.data.vertices
           if abs(v.co.z) < 0.0002 and any(g.group == group and g.weight > .99 for g in v.groups)]
    # 绑定姿势下固定的鞋底前后四分之一区域，后续只取这些顶点。
    ids.sort(key=lambda i: (boots.data.vertices[i].co.y, i))
    assert len(ids) == 48
    return ids[:12], ids[-12:], ids


marks = [sole('L'), sole('R')]
header = ['clip', 'frame', 'time_s', 'hips_z', 'chest_z', 'head_z']
for side in ['L', 'R']:
    header += [side + '_' + key for key in ['toe_z', 'heel_z', 'min_z', 'toe_fwd', 'heel_fwd', 'wrist_fwd']]
try:
    with (out / 'mingxia.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        for clip in ('ArcRun', 'ArcWalk'):
            rig.animation_data.action = bpy.data.actions[clip]
            start, end = map(int, rig.animation_data.action.frame_range)
            for i in range((end - start) * 4 + 1):
                scene.frame_set(start + i // 4, subframe=(i % 4) / 4)
                graph = bpy.context.evaluated_depsgraph_get()
                arm = rig.evaluated_get(graph)
                obj = boots.evaluated_get(graph)
                assert len(obj.data.vertices) == len(boots.data.vertices)

                def joint(name):
                    return arm.matrix_world @ arm.pose.bones[name].head

                row = [start + i / 4, i / 4 * scene.render.fps_base / scene.render.fps]
                row += [joint(k).z for k in ('Hips', 'Chest', 'Head')]
                for (front, rear, ids), side in zip(marks, ('L', 'R')):
                    points = {j: obj.matrix_world @ obj.data.vertices[j].co for j in ids}
                    row += [sum(points[j].z for j in group) / len(group) for group in (front, rear)]
                    row += [min(p.z for p in points.values())]
                    row += [-sum(points[j].y for j in group) / len(group) for group in (front, rear)]
                    row += [-joint('Hand_' + side).y]
                writer.writerow([clip] + [round(x, 7) for x in row])
finally:
    rig.animation_data.action = action
    scene.frame_set(old_frame[0], subframe=old_frame[1])
print(out / 'mingxia.csv')
