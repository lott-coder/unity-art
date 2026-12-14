import bpy
from math import *
from mathutils import Vector as V, Matrix,Quaternion as Q,Euler
from pathlib import Path
scene=bpy.context.scene;rig=bpy.data.objects['Qinghe_Rig']
bn={b.name:(b.parent.name if b.parent else None,b.head_local*100)for b in rig.data.bones}
bp={n:V(t) for n,(p,t) in bn.items()}
pb=rig.pose.bones
inv={n:pb[n].bone.matrix_local.to_quaternion().inverted()for n in bn}
width=[1];pi2=2*pi
def key(k):return '.L' if k>0 else '.R'
exec(open(W+'/工序/倒地返修/acting.py',encoding='utf8').read().split('def agenda')[0])
prev={}
scene.frame_set(519)
for n in bn:prev[n]=pb[n].rotation_quaternion.copy()
for f in range(20,36):
 pos,rot=pose(0,'Down',f,35)
 for n,(par,pt) in bn.items():
  if not par:continue
  p=pb[n];r=inv[n]@rot[par].inverted()@rot[n]@inv[n].inverted()
  if r.dot(prev[n])<0:r.negate()
  p.rotation_quaternion=r;prev[n]=r
  p.keyframe_insert('rotation_quaternion',frame=500+f,group=n)
  if n in ['Hips','Mouth','Token','PalmBud','FinalSeed','Tea','Brow.R','Brow.L']:
   p.location=(inv[n]@(rot[par].inverted()@(pos[n]-pos[par])-(bp[n]-bp[par])))*.01
   p.keyframe_insert('location',frame=500+f,group=n)
scene.frame_set(535)
