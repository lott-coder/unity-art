"""Read back the fixed-step PlayMode capture without altering project content."""
from pathlib import Path
import os,json,hashlib,sys,csv,numpy as np,subprocess,imageio_ffmpeg
from PIL import Image
base=Path(__file__).resolve().parents[1]
tmp=Path(os.environ['TEMP'])/'cy-living-1224'
src=tmp/'Reel'
proof=base/'核验/待机/Reel';out=base/'预览/待机'
game=Path('D:/やりたい放題/开放都市/Assets')
raw=src/'movie.rgb'
assert raw.stat().st_size==1984*1280*720*3
data=np.memmap(raw,dtype='uint8',mode='r',shape=(1984,720,1280,3))[:,::-1]
for i,n in [(202,'Roam'),(447,'District'),(668,'Time'),(1421,'Controls')]:
 Image.fromarray(data[i]).save(out/(n+'.png'))
for label,ids,box,n in [
 ('缓步',[447+4*k for k in range(16)],(112,76,475,640),4),
 ('调时',[610,623,642,655,723,756,771,803,827,846,888,900,924,940,958],(0,60,493,709),5),
 ('眨眼',[110,113,114,115,116,117,118,119,120,121,122,123],(656,348,940,548),4),
 ('枕臂',[1322,1421,1454,1490,1530,1570],(556,118,1280,666),3)]:
 x,y,u,v=box;w,h=u-x,v-y
 sh=Image.new('RGB',(w*n,h*(len(ids)//n)))
 for k,i in enumerate(ids):
  sh.paste(Image.fromarray(data[i,y:v,x:u]),(k%n*w,k//n*h))
 sh.save(proof/(label+'.png'))
rows=list(csv.DictReader((src/'frames.csv').open()))
a=np.array([float(r['step']) for r in rows])
assert len(rows)==1984 and all(r['timescale']=='0' and r['mode']=='UnscaledTime' for r in rows)
assert np.max(abs(np.diff(a)-1/64))<.0001
assert [rows[j]['minute'] for j in (668,711,800,910)]==['540','600','540','600']
for j,k,box in [(440,608,(516,634,181,473)),(646,749,(635,700,43,169))]:
 y,v,x,u=box
 diff=np.abs(np.diff(data[j:k,y:v,x:u].astype('f'),axis=0)).mean(axis=(1,2,3))
 print(j,k,'legs mean abs delta, min',diff.min(),'max',diff.max())
 print('outliers',np.where(diff<1)[0]+j)
for k in ['topY','wind','hair','hood','lid','near','far','chest','scale','long','short']:
 r=[float(i[k]) for i in rows];print(k,min(r),max(r))
summary={}
for file in (game/'Game/Content/Menu').rglob('*'):
 if file.is_file():summary[file.relative_to(game).as_posix()]=hashlib.sha256(file.read_bytes()).hexdigest()
manifest=next((game/'StreamingAssets/yoo/DefaultPackage').glob('DefaultPackage_*.bytes'))
for asset in (game/'Game/Content').rglob('*.prefab'):
 assert asset.stem.lower().encode() in manifest.read_bytes().lower(),asset
summary[manifest.relative_to(game).as_posix()]=hashlib.sha256(manifest.read_bytes()).hexdigest()
(proof/'文件校验.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
print(manifest)
ff=imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([ff,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','48','-i',str(raw),'-vf','vflip,scale=out_color_matrix=bt709','-colorspace','bt709','-pix_fmt','yuv420p','-c:v','libx264','-threads','6','-crf','15','-preset','veryfast','-movflags','+faststart','-an',str(out/'站前缓行-岑野待机.mp4')],check=True)

