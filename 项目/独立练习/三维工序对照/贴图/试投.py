"""在 Blender 独立副本中运行。模拟平行投射，输出 CSV 和耗时。
尺寸单位 mm。确定性的连续起伏用于试验，非软件烘焙器的输出。
"""
from pathlib import Path
import math, time, csv, statistics
from mathutils.bvhtree import BVHTree
import bpy

out = Path(bpy.path.abspath('//exports/ring'))
out.mkdir(exist_ok=True, parents=True)
width,height = 384,192

def relief(x,y):
    radius = math.hypot(x-32,y-16)
    return .2 + 4.8*math.exp(-((radius-9)/1.8)**2) + .28*(1+math.cos(6*radius))

def surface(extra):
    verts = [(i/2,j/2,relief(i/2,j/2)) for j in range(65) for i in range(129)]
    quads = [(a,a+1,a+130,a+129) for j in range(64) for i in range(128) for a in [129*j+i]]
    if extra:
        k=len(verts)
        verts.extend([(28,9,3),(36,9,3),(36,23,3),(28,23,3)])
        quads.append(tuple(range(k,k+4)))
    return BVHTree.FromPolygons(verts,quads)

single, pair=surface(False),surface(True)
def sample(tree, start, crop):
    xs,ys=(range(96,288),range(48,144)) if crop else (range(width),range(height))
    labels=bytearray()
    for j in ys:
        for i in xs:
            hit=tree.ray_cast(((i+.5)/6,(j+.5)/6,start),(0,0,-1),start+.1)
            idx=hit[2]
            labels.append(0 if idx is None else (2 if idx==8192 else 1))
    return labels

def summary():
    rows=[]
    for name,source,z in [('low',single,2),('high',single,6),('overlap',pair,6)]:
        runs={False:[],True:[]}
        received={}
        for trial in range(8):
            for crop in ((False,True) if trial%2 else (True,False)):
                t0=time.perf_counter()
                labels=sample(source,z,crop)
                dt=(time.perf_counter()-t0)*1000
                if trial: runs[crop].append(dt)
                if crop in received: assert received[crop]==labels
                received[crop]=labels
        full,small=received[False],received[True]
        assert small==bytearray(full[y*width+x] for y in range(48,144) for x in range(96,288))
        # 上下边故意裁过浮雕。局部一致不等于缺陷都落在窗口内。
        if name=='low': assert full.count(0)>small.count(0)>0
        if name=='high': assert not full.count(0) and not full.count(2)
        if name=='overlap': assert full.count(2)==small.count(2)>0
        for crop,vals in runs.items():
            data=received[crop]
            rows.append([name,z,'local' if crop else 'full',len(data),data.count(0),data.count(2),round(statistics.median(vals),3),*map(lambda x:round(x,3),vals)])
        print(name,rows[-2][:7],rows[-1][:7])
    with (out/'试投.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['case','height_mm','region','rays','miss','foreign','median_ms',*[f't{i}_ms' for i in range(1,8)]])
        w.writerows(rows)
summary()
