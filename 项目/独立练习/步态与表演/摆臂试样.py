"""独立 Blender 副本的动作研究。创建临时双臂试样，读回姿态后恢复。"""
import bpy
import csv
from math import sin, cos, radians, pi
from mathutils import Vector, Quaternion
from pathlib import Path

s = bpy.context.scene
a = bpy.data.objects['Mingxia']
out = Path(bpy.path.abspath('//exports/Gait'))
out.mkdir(exist_ok=True)
names = ['Hips','Chest','Neck','Head'] + [k+'_'+side for side in ('L','R')
         for k in ('Thigh','Knee','Foot','Arm','Elbow','Hand')]

# 以角色左脚在前为第一拍。每组为上臂前后、上臂向外、前臂前后、前臂向外。
# 角度以垂直向下为零。前臂另排转折，并在前摆时向中线收。
poses = {
    'ArcRun': [
        [-54,-30,-4,13,8,-14,-42,-57],
        [10,11,13,16,18,16,13,10],
        [46,59,90,119,126,96,53,37],
        [6,1,-10,-22,-26,-19,-6,4]],
    'ArcWalk': [
        [-21,-17,-7,6,13,10,-2,-16],
        [8,8,9,11,12,11,10,9],
        [5,6,17,35,49,45,29,12],
        [6,4,2,-3,-7,-6,-2,3]]}


def curve(values, t):
    f = (t%1)*len(values)
    i, u = int(f), f-int(f)
    v0,v1,v2,v3 = [values[(i+j)%len(values)] for j in (-1,0,1,2)]
    return v1 + .5*u*((v2-v0)+u*((2*v0-5*v1+4*v2-v3)+u*(3*(v1-v2)+v3-v0)))


def aim(b, tip, pitch, side, sign):
    v = a.data.bones[tip].head_local-a.data.bones[b].head_local
    u,h = radians(pitch), radians(side)
    goal = Vector((sign*sin(h), -cos(h)*sin(u), -cos(h)*cos(u)))
    # 当前骨架静止朝向为单位矩阵。绕横轴抬臂之后只做小角度校正。
    assert a.data.bones[b].matrix_local.to_quaternion().angle < 1e-5
    lift = Quaternion((1,0,0), -u)
    return (lift@v).rotation_difference(goal)@lift


def revise(source, candidate, count):
    channels = candidate.layers[0].strips[0].channelbags[0].fcurves
    last = {}
    for i in range(count+1):
        s.frame_set(i+1)
        for sign, side in ((1,'L'),(-1,'R')):
            t = i/count + (.5 if sign<0 else 0)
            alpha, spread, beta, cross = [curve(row,t) for row in poses[source.name]]
            shoulder, elbow, wrist = [key+'_'+side for key in ('Arm','Elbow','Hand')]
            u = aim(shoulder, elbow, alpha, spread, sign)
            v = aim(elbow, wrist, beta, cross, sign)
            parent = a.pose.bones[shoulder].parent.matrix.to_quaternion()
            for bone,q in [(shoulder,parent.inverted()@u),(elbow,u.inverted()@v)]:
                if bone in last and last[bone].dot(q)<0:
                    q.negate()
                last[bone] = q.copy()
                for j in range(4):
                    fc = channels.find(a.pose.bones[bone].path_from_id('rotation_quaternion'),index=j)
                    assert len(fc.keyframe_points)==count+1 and fc.keyframe_points[i].co.x == i+1
                    fc.keyframe_points[i].co.y = q[j]
    for fc in channels:
        if fc.data_path in [a.pose.bones[k].path_from_id('rotation_quaternion') for k in last]:
            fc.update()


def push(source,candidate,count):
    """第二项对照。保留试样双臂，重排骨盆升降和腿的蹬伸、折叠与回收。"""
    assert source.name=='ArcRun' and count==16
    revise(source,candidate,count)
    channels=candidate.layers[0].strips[0].channelbags[0].fcurves
    # 沿前进方向的踝位置、高度与脚尖俯角。每 16 帧一圈。
    forward=[.315,.235,.122,.009,-.104,-.217,-.335,-.434,-.461,-.421,-.310,-.173,-.036,.099,.23,.309]
    height=[.122,.090,.090,.090,.090,.105,.156,.208,.288,.381,.430,.423,.379,.299,.214,.165]
    pitch=[-5,-2,0,0,0,6,29,48,61,68,64,52,34,15,0,-7]
    last={}
    def set_key(bone,name,idx,frame,value):
        fc=channels.find(bone.path_from_id(name),index=idx)
        point=fc.keyframe_points[frame]
        assert point.co.x==frame+1
        point.co.y=value

    for i in range(count+1):
        s.frame_set(i+1)
        hips=a.pose.bones['Hips']
        dz=.822-.041*cos((i-3)*pi/4)-hips.head.z
        set_key(hips,'location',2,i,hips.location.z+dz)
        for side,sign in [('L',1),('R',-1)]:
            j=(i+(8 if sign<0 else 0))%16
            thigh,knee,foot=[a.pose.bones[b+'_'+side] for b in ('Thigh','Knee','Foot')]
            root=thigh.head+Vector((0,0,dz))
            goal=Vector((sign*.10,-forward[j],height[j]))
            line=goal-root
            direction=line.normalized()
            pole=Vector((sign*.12,-1,0))
            bend=(pole-direction*direction.dot(pole)).normalized()
            u=knee.bone.head_local-thigh.bone.head_local
            v=foot.bone.head_local-knee.bone.head_local
            assert line.length<u.length+v.length
            offset=(line.length_squared+u.length_squared-v.length_squared)/(2*line.length)
            mid=root+direction*offset+bend*(u.length_squared-offset**2)**.5
            upper=u.rotation_difference(mid-root)
            lower=v.rotation_difference(goal-mid)
            shoe=Quaternion((0,0,1),radians(sign*8))@Quaternion((1,0,0),radians(pitch[j]))
            for bone,q in [(thigh,hips.matrix.to_quaternion().inverted()@upper),
                           (knee,upper.inverted()@lower),(foot,lower.inverted()@shoe)]:
                if bone.name in last and last[bone.name].dot(q)<0:
                    q.negate()
                last[bone.name]=q.copy()
                for idx in range(4):
                    set_key(bone,'rotation_quaternion',idx,i,q[idx])
    for fc in channels:
        fc.update()


def study(second=False):
    start = a.animation_data.action, s.frame_current, s.frame_subframe
    try:
        with (out/('push.csv' if second else 'trial.csv')).open('w', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['clip','t']+[k+'_'+v for k in names+['Toe_L','Toe_R'] for v in ('left','up','forward')])
            for clip in (['ArcRun'] if second else poses):
                source = bpy.data.actions[clip]
                a.animation_data.action = source
                count = int(source.frame_range.y)-1
                candidate = source.copy()
                try:
                    (push if second else revise)(source, candidate, count)
                    a.animation_data.action = candidate
                    for i in range(count*4+1):
                        s.frame_set(i//4+1,subframe=i%4/4)
                        ob = a.evaluated_get(bpy.context.evaluated_depsgraph_get())
                        row=[]
                        for name in names:
                            p=ob.matrix_world @ ob.pose.bones[name].head
                            row.extend((p.x,p.z,-p.y))
                        for side in ('L','R'):
                            p=ob.matrix_world @ ob.pose.bones['Foot_'+side].matrix @ Vector((0,-.14,-.065))
                            row.extend((p.x,p.z,-p.y))
                        writer.writerow([clip,i/120]+[round(v,7) for v in row])
                finally:
                    a.animation_data.action = start[0]
                    bpy.data.actions.remove(candidate)
    finally:
        a.animation_data.action=start[0]
        s.frame_set(start[1],subframe=start[2])


if __name__=='__main__':
    study()
    study(True)
