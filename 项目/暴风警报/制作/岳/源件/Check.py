from Motion import *
def ground():
 for name,seq in clips.items():
  summary={}
  for f,q in enumerate(seq):
   pts,n=bake(q)
   vals=pts[src.cols[:,3]!=0,1];idx=np.argmin(vals)
   if vals[idx]<-.3:
    key=names[int(src.weights[idx,0])]
    if key not in summary or vals[idx]<summary[key][0]:summary[key]=(float(round(vals[idx],2)),f)
  if summary:print(name,summary)
if __name__=='__main__':
 model();mesh();base();attacks();ground()
