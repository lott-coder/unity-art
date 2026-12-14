from preview import temp
from pathlib import Path
from survey import *
from clay import V,rot,Y,X,Z,mix
import valley as v
import json
folder=temp/'Reel';folder.mkdir(exist_ok=True)
fps=24
def prep():
 cuts=[];n=0
 for i,name in enumerate(names):
  v.init(i);r=v.r
  frames=[]
  def take(shot,seconds,fn):
   nonlocal n
   count=int(seconds*fps)
   cuts.append([n,count,i,shot])
   for j in range(count):
    t=j/(count-1);p,q,f=fn(t*.38+.62*t*t*(3-2*t))
    frames.append([str(n).zfill(5),list(p),list(q),f,n/fps])
    n+=1
  def orbit(t):
   angle=[.92-.46*t,.93-.45*t,.5-.61*t][i]
   d=[10.79,12.36,10.422][i]-.66*t
   center=v.spot+Y*[2.49,2.33,2.18][i]
   return center+rot(v.ang-angle)@V([0,[2.31,3.31,5.18][i],-d]),center,49
  def walk(t):
   z=[3.61,12,2][i]+[6.94,6,9.6][i]*t
   p=V(r.pos(z));q=V(r.pos(z+7.89))
   d=(q-p)*[1,0,1];d=d/np.linalg.norm(d)
   return p+Y*3.91-5.56*d,p+Y*1.41+d*1.3,54
  def bridge(t):
   a=V(r.pos(58))+Y*2.921;b=V(r.side(58))
   return a+X*r.s*(t*7.42-.335)-Z*(1-t)*1.85,b+Y*.861,47
  def back(t):
   a=V(r.pos(114));p=a+V([-1.34,3.061,7.11])
   return p-X*t*.561+(1-t)*Z*3.152,a+V([3.37,1.214,0]),47
  def salute(t):
   q=V(r.pos(156))+Y*[3.15,5.419,3.97][i]
   return q+V([4.52*t-2.26,1.184+1.376*t,-14.25+2.84*t]),q,46
  if i==0:take('花桥过冰',3.75,walk)
  take(['水轮重启','作坊晾纸','杏根抱星'][i],4.5,orbit)
  if i==1:take('晾线坡',3.0,walk)
  if i==2:take('观星阶',3.0,walk)
  take(['旧纤绳','筝尾下的旧物','倒悬杏枝'][i],3.25,bridge)
  if i==0:take('歇脚茶亭',3.5,back)
  if i!=0:take(['','悬筝迎风','登顶回春'][i],3.75,salute)
  if i==2:take('星池春影',3.25,lambda t:(v.spot+V([1.91-2.48*t,5.01,-4.67]),v.spot+Y*.53+Z*.28,51))
  (folder/(name+'.json')).write_text(json.dumps(frames))
 (folder/'manifest.json').write_text(json.dumps(cuts,ensure_ascii=False),'utf8')
 s=Path('Proof.cs').read_text('utf8')
 s=s[:s.index('var path=')]+'var path=temp+"Reel/";\n'+s[s.index('var report='):]
 s=s.replace('var report=new List<string>();','EditorApplication.delayCall+=()=>{ try{var report=new List<string>();').replace('1280,720','960,540')
 s=s.replace('System.IO.File.ReadAllLines(temp+"proof.txt")','new[]{"Xingxibu +","Fengzhengya +","Dongxingtai +"}')
 s=s.replace('foreach(var row in data["cameras"])','foreach(var row in Newtonsoft.Json.Linq.JArray.Parse(System.IO.File.ReadAllText(path+file+".json")))')
 s=s.replace('if(args1.Length>1 && !args1.Contains(id))continue;','foreach(var motion in instance.GetComponentsInChildren<Animation>())motion.clip.SampleAnimation(motion.gameObject,(float)row[4]%motion.clip.length);')
 s=s.replace('path+file+(spring?"_Spring_":opened?"_Open_":"_")+id','path+id')
 s=s.replace('return report;','System.IO.File.WriteAllLines(path+"done.txt",report);} catch(Exception ex){ System.IO.File.WriteAllText(path+"failed.txt",ex.ToString());} };return "Capture queued";')
 Path('Reel.cs').write_text(s,'utf8')
 print(n)
if __name__=='__main__':prep()
