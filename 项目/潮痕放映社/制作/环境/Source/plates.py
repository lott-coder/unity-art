from pathlib import Path
import sys,cv2,numpy as np
from layout import *
root=Path(sys.argv[1])
mode=sys.argv[2];target=R/('Design' if mode=='rough' else 'Review')
def join(labels,path,w=480):
 tiles=[]
 for i,l in enumerate(labels):
  row=[]
  for id in l:
   src=root/mode/(id+'.png')
   img=cv2.imread(str(src))
   if img is None:raise IOError(src)
   row.append(cv2.resize(img,(w,w*9//16),interpolation=cv2.INTER_AREA))
  tiles.append(np.hstack(row))
 (target/(path+'.jpg')).write_bytes(cv2.imencode('.jpg',np.vstack(tiles),[cv2.IMWRITE_JPEG_QUALITY,95])[1].tobytes())
join([[names[0]+'_Title_Scale',names[0]+'_Prep_Scale',names[0]+'_Title_Scale',names[0]+'_Prep_Scale']]+[[n+'_'+c+'_Scale' for c in ('Main','Side','Low','Close')] for n in names[1:]],mode+'_Scale',400)
if mode!='rough':
 a,b,c,d=names
 join([[a+'_Title',b+'_Main'],[c+'_Main',d+'_Main']],mode+'_Stage',720)
 join([[a+'_Prep',a+'_Title',a+'_Prep']]+[[n+'_'+k for k in ('Side','Low','Intro')] for n in names[1:]],mode+'_Other',480)



