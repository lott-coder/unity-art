"""只在鸣夏工作副本运行。取骨点，不改源动作。"""
import bpy
import csv
from mathutils import Vector
from pathlib import Path

a = bpy.data.objects['Mingxia']
s = bpy.context.scene
old = a.animation_data.action, s.frame_current, s.frame_subframe
names = ['Hips', 'Chest', 'Neck', 'Head'] + [k+'_'+side for side in ('L', 'R')
         for k in ('Thigh', 'Knee', 'Foot', 'Arm', 'Elbow', 'Hand')]
try:
    with (Path(bpy.path.abspath('//exports'))/'pose.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['clip', 't']+[k+'_'+v for k in names+['Toe_L','Toe_R'] for v in ('left','up','forward')])
        for n in ('ArcRun', 'ArcWalk'):
            act = bpy.data.actions[n]
            a.animation_data.action = act
            first, last = map(int, act.frame_range)
            for i in range((last-first)*4+1):
                s.frame_set(first+i//4, subframe=(i%4)/4)
                obj = a.evaluated_get(bpy.context.evaluated_depsgraph_get())
                row = []
                for k in names:
                    p = obj.matrix_world @ obj.pose.bones[k].head
                    row.extend((p.x, p.z, -p.y))
                for side in ('L','R'):
                    p = obj.matrix_world @ obj.pose.bones['Foot_'+side].matrix @ Vector((0,-.14,-.065))
                    row.extend((p.x,p.z,-p.y))
                writer.writerow([n, i/120]+[round(x,7) for x in row])
finally:
    a.animation_data.action = old[0]
    s.frame_set(old[1], subframe=old[2])
print('pose.csv', s.render.fps, old[0].name)
