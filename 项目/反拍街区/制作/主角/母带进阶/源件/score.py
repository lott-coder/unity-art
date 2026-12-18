"""Mastering follow-ups. Original layered drawings, all poses on a single 60 Hz clock."""
import sys,math,json,hashlib,zipfile,os
from pathlib import Path
here=Path(__file__).resolve().parent
home=here.parent
prior=home.parent/'上线准备'/'源件'
sys.path.insert(0,str(prior))
import pulse as v
from pulse import A,M,Rin,ap,e,g,mod,raster,Image,game
rec={};strikes={}
def put(w,k,n,h,frames):
 assert (w,k) not in rec and min(frames)==0 and max(frames)<n,(k,frames.keys())
 if type(h)==int:h=(h,)
 assert all(t in frames for t in h),(k,h,frames.keys())
 rec[w,k]=(n,False,dict(sorted(frames.items())))
 strikes[w,k]=h
def get(w,k,t):
 return g.at(rec[w,k][2],t)
def old(w,k,t):
 return v.get(w,k,t)
def lift(po,height):
 return ('custom',height,po)
def art(w,q):
 if w==Rin and type(q)==tuple:
  return v.svg(v.layers(q[2]),1,(-416,-688+q[1],832,944)),(416,688)
 if w==A:
  z,po=(q[1],q[2]) if type(q)==tuple else (0,q)
  src=ap.draw(po)
  if not z and not po.get('ext') and po.get('Ascale',1)<=1.7:return src,(256,320)
  if not z and not po.get('ext'):return v.source(w,q)
  import re
  src=re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"',f'width="768" height="800" viewBox="-384 {-576+z} 768 800"',src,count=1)
  return src,(384,576)
 return v.source(w,q)
def tagged(q,n):
 return lift(q,n)

