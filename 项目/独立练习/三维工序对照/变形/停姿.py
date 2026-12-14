"""同一支撑点，关键帧不变，切换阶梯与连续曲线。输出 12 至 13 帧之间的高度。"""
import bpy as b
import csv
from pathlib import Path

out=Path(b.path.abspath('//exports/ring'))
out.mkdir(exist_ok=True,parents=True)
obj=b.data.objects.new('Study.contact',None)
for frame,z in ((0,.2),(12,0),(13,0),(18,.2)):
    obj.location.z=z
    obj.keyframe_insert(data_path='location',index=2,frame=frame)
action=obj.animation_data.action
fc=action.layers[0].strips[0].channelbags[0].fcurves[0]
left,right=fc.keyframe_points[1:3]
assert round(left.co.x)==12 and round(right.co.x)==13
left.handle_right_type=right.handle_left_type='FREE'
rows=[]
for key,interpolation,dy in [('block','CONSTANT',0),('dip','BEZIER',-.016),('flat','BEZIER',0)]:
    left,right=fc.keyframe_points[1:3]
    left.interpolation=interpolation
    # 人工设置两侧切线，模拟本应停住的接触点被前后运动牵引。
    left.handle_right=(12+1/3,dy)
    right.handle_left=(13-1/3,dy)
    fc.update()
    samples=[round(fc.evaluate(12+i/20)*1000,4) for i in range(21)]
    assert samples[0]==samples[-1]==0.
    assert abs(min(samples) - (-12 if key=='dip' else 0))<.001
    rows.append(samples)
    print(key,min(samples),samples[13])
with (out/'停姿.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['frame','stepped_mm','curved_mm','flat_handles_mm'])
    w.writerows(zip([12+i/20 for i in range(21)],*rows))
b.data.objects.remove(obj)
b.data.actions.remove(action)
