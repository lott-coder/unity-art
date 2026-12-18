from mio import *
import zipfile
game=Path('D:/やりたい放題/2D肉鸽')
old=rev.parent/'第二版'/'源件'
def pack(images,width):
 rows=[];pages=[]
 for key,(im,ax,ay) in sorted(images.items(),key=lambda kv:-kv[1][0].height):
  w,h=im.size
  for row in rows:
   if row[1]+w<=width-4 and h<=row[3]:break
  else:
   if not pages or pages[-1][0]+h+4>2048:pages.append([4,[]])
   row=[len(pages)-1,4,pages[-1][0],h];rows.append(row);pages[-1][0]+=h+4
  pages[row[0]][1].append([key,row[1],row[2],w,h,ax,ay])
  row[1]+=w+4
 dims=[((max(r[1]+r[3] for r in data)+11)//8*8,(b+7)//8*8,data) for b,data in pages]
 return sum(w*h for w,h,_ in dims),dims
def drawkey(book,po,s=1):return imageof(po,s) if book is mio else ap.draw(po,s)
def make(out):
 rows=[];tape=[];figures=[];tips=[]
 acts=json.loads((game/'Assets/Resources/Backbeat/Config/tbaction.json').read_text(encoding='utf8-sig'.replace('utf8','utf-8')))
 assert {c['id']:(c['strike'],c['link'],c['length']) for c in acts}==contacts
 with zipfile.ZipFile(here/'原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for who,book in [('Apai',apai),('Mio',mio)]:
   cache={};images={}
   if who=='Apai':
    for line in (old/'timings.tsv').read_text().splitlines():
     key,end,lp,*cells=line.split('\t')
     for (t,po),cell in zip(ap.book[key][2],cells):
      assert t==int(cell.split('=')[0])
      cache[ap.draw(po)]=cell.split('=')[1]
    rows+=[['Apai_'+row[0],*row[1:]] for row in (line.split('\t') for line in (old/'sprites.tsv').read_text().splitlines())]
   for key,(end,loop,keys) in book.items():
    row=[who,key,end,int(loop)]
    for t,po in keys:
     source=drawkey(book,po)
     if source not in cache:
      im=raster(source)
      x,y=(384,480) if book is mio else (256,320)
      l,u,r,b=im.getbbox()
      assert min(l,u,im.width-r,im.height-b)>=3,(key,t)
      if b-y>8 and 'Air' not in key and key not in ['BatSlam','BatBounce','BatDive']: print('low',key,t,b-y)
      l=min(l,x-1)-2;r=max(x+1,r)+2;u=min(u,y-1)-2;b=max(y+1,b)+2
      tag=f'{who}_Live_{key}_{t:02}'
      cache[source]=tag
      images[tag]=(im.crop((l,u,r,b)),x-l,b-y)
      z.writestr(tag+'.svg',source)
     row.append(f'{t}={cache[source]}')
     if key in contacts and contacts[key][0]==t:
      tip=''
      if book is mio:
       pt=at(po['w'],((-30 if key in ('BatDash','BatJab') else 10 if key=='BatPress' else 125)*po['depth'],0),po['arc'])
       tip=f'{pt[0]/120:.2f}\t{-pt[1]/120:.2f}'
      tips.append([key,*contacts[key],cache[source],tip])
    tape.append(row)
   total,pages=min((pack(images,w) for w in range(1504,2049,8)),key=lambda v:v[0])
   print(who,len(book),'clips',sum(len(x[2]) for x in book.values()),'keys',len(images),'new poses',len(pages),'pages',total/262144,'MiB')
   for i,(w,h,data) in enumerate(pages):
    atlas=Image.new('RGBA',(w,h));page=who+'_'+str(i+(4 if who=='Apai' else 0))
    for line in data:
     key,x,y,iw,ih,ax,ay=line;atlas.paste(images[key][0],(x,y))
     rows.append([page,key,x,h-y-ih,iw,ih,ax,ay])
    atlas.save(out/(page+'.png'))
    print(page,w,h)
 for name,data in [('sprites',rows),('timings',tape),('contacts',tips)]:
  for d in (here,out):(d/(name+'.tsv')).write_text(''.join('\t'.join(map(str,row))+'\n' for row in data),encoding='utf-8')
if __name__=='__main__':make(Path(sys.argv[1]))

