"""After the first release bake, retime only Mio's four side branches.
Existing sprite names remain stable even when their exposure frame changes.
"""
from upper import *
first={11:11,12:14,13:17,14:20,17:24,20:27,24:31,27:34,30:36,31:34,33:20,35:14,37:37}
second={13:18,16:22,20:25,24:29,28:32,29:25,31:18,33:16}
adjust={
 'BatJabLive':(10,first),'BatDashLive':(10,first),
 'BatSweepLive':(10,{11:12,12:14,**second}),
 'BatBeatLive':(11,{12:13,**second})}
for k,(cap,change) in adjust.items():
 n,lp,orig=book[M,k]
 frames={t:q for t,q in orig.items() if t<=cap}
 for t,i in change.items():frames[t]=orig[15 if i==16 and k=='BatBeatLive' else i]
 if k=='BatSweepLive':frames[33]=orig[16]
 if k=='BatBeatLive':frames[33]=orig[15]
 book[M,k]=n,lp,dict(sorted(frames.items()))
def update(out):
 lines=[]
 for line in (here/'timings.tsv').read_text().splitlines():
  w,key,end,lp,*args=line.split('\t')
  if key in adjust:
   cap,remap=adjust[key]
   prior={int(t):tag for t,tag in [arg.split('=') for arg in args]}
   assert 35 not in prior and (key in ['BatSweepLive','BatBeatLive'] or 11 in prior)
   seq={t:q for t,q in prior.items() if t<=cap}
   for t,i in remap.items():seq[t]=prior[15 if i==16 and key=='BatBeatLive' else i]
   line='\t'.join([w,key,end,lp]+[f'{t}={q}' for t,q in sorted(seq.items())])
  lines.append(line)
 for d in (here,out):(d/'timings.tsv').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':update(Path(sys.argv[1]))

