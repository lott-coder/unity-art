from proof import *
for name,book,labels in [('翻身',mio,['Ultimate']),('反拍',apai,['DriveCharge','DriveRush','Ultimate']),('步法',mio,['Run','In','Hurt','Lose','Win','BatSlide'])]:
 sheet([(f'{k} {t}',book is mio,po) for k in labels for t,po in book[k][2][::(2 if name=='步法' else 1)]],name,7,184,236,.34,211)
for who,book in [('Mio',mio),('Apai',apai)]:
 cache={};print(who,len(book))
 for k,(end,lp,keys) in book.items():
  bad=[]
  for t,po in keys:
   source=imageof(po) if book is mio else ap.draw(po)
   if source not in cache:
    im=raster(source)
    x,y=(384,480) if book is mio else (256,320)
    u,v,g,b=im.getbbox()
    if min(u,v,im.width-g,im.height-b)<3:print('clip',k,t,(u,v,g,b))
    cache[source]=b-y
   if cache[source]>8 and 'Air' not in k and k not in ['BatSlam','BatBounce','BatDive']:bad.append((t,cache[source]))
  if bad:print(k,bad[:8])
 print(len(cache))
