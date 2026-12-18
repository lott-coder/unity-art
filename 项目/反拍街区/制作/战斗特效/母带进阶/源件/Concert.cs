#if UNITY_EDITOR
// Offline visual tests. Uses the production Effects class. Fixture positions are not collision code.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using Backbeat.Battle;

public sealed class Concert:MonoBehaviour{
 static string home=>Path.GetFullPath(Path.Combine(Application.dataPath,".."));
 static string work=>home+"/../";
 static bool Owned=>File.Exists(work+"owner-BBFX-M10-01a27ce3")&&File.ReadAllText(work+"owner-BBFX-M10-01a27ce3").Trim()==home;
 public static void Begin(){if(!Owned)throw new Exception("owner");EditorApplication.isPlaying=true;}
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
 static void Once(){if(Owned&&Application.isBatchMode&&File.Exists(work+"Concert"))new GameObject("Shooting").AddComponent<Concert>();}
 Camera lens;RenderTexture target;Texture2D photo;StreamWriter log,images,events;FileStream movie;
 GameObject scene,cast,layer;Effects fx;
 Dictionary<string,SpriteRenderer> sprites=new Dictionary<string,SpriteRenderer>();
 Dictionary<string,AnimationClip> motion=new Dictionary<string,AnimationClip>();
 List<string> takes=new List<string>(); Dictionary<string,string[]> table=new Dictionary<string,string[]>();
 string take,key,role,stage,dir,mode;int f,n,age,ix=-1,total,pre,warm,active,face;float half;bool old,night;
 string[] roles={"","Skater","Bass","Treble","Drop","Hooker","Cutter","Anchor","Twin","Zero","Surge","Prism","Skip","Flag","Helio","Ink","Axle","Baffle","Kite","Lyra","Volt"};
 void Start(){try{
  vinyl=File.ReadAllLines(work+"vinyl.tsv");mode=File.ReadAllText(work+"Concert").Trim();dir=work+"Review/"+mode+"/";Directory.CreateDirectory(dir);
  Time.captureFramerate=60;Application.targetFrameRate=-1;QualitySettings.vSyncCount=0;
  lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
  transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
  target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32);lens.targetTexture=target;
  photo=new Texture2D(1280,720,TextureFormat.RGB24,false);
  log=new StreamWriter(dir+"OnCamera.tsv");images=new StreamWriter(dir+"Cels.tsv");events=new StreamWriter(dir+"Events.tsv");
  log.WriteLine("Take\tFrame\tAction\tStage\tMiss\tFace\tSprites");images.WriteLine("Take\tFrame\tAge\tKey\tX\tY\tFlip\tOrder\tU\tV\tAlpha");events.WriteLine("Take\tFrame\tAge\tKey\tX\tY\tFace\tProgress\tWidth\tHeight");
  foreach(var ln in File.ReadAllLines(work+"takes.tsv")){var a=ln.Split('\t');table.Add(a[0],a);}
  if(mode=="coast"){foreach(var k in table.Keys){takes.Add(k);takes.Add("Night"+k);}takes.AddRange(new[]{"LyraStates","VoltStates"});}
  else if(mode=="trace"){
   foreach(var block in File.ReadLines(work+"Review/Sim.tsv").Skip(1).Select(a=>a.Split('\t')).GroupBy(a=>a[0])){data.Add(block.Key,block.ToArray());takes.Add(block.Key);}
  }
  else if(mode=="bonus")for(int j=1;j<=43;j++)takes.Add("Disc"+j.ToString("00"));
  else if(mode=="hero"){foreach(var ln in File.ReadAllLines(work+"moves.tsv")){var p=ln.Split('\t');moves[p[0]]=p.Skip(1).Select(int.Parse).ToArray();takes.Add(p[0]);if(p[0].EndsWith("Final")){takes.Add("Night"+p[0]);takes.Add("Miss"+p[0]);}}}
  else takes.AddRange(mode.Split(','));
  Next();
 }catch(Exception x){Fail(x);}}
 void Next(){
  movie?.Close();movie=null;log.Flush();images.Flush();events.Flush();
  if(layer){DestroyImmediate(layer);DestroyImmediate(cast);DestroyImmediate(scene);sprites.Clear();}
  if(++ix==takes.Count){log.Close();images.Close();events.Close();RenderTexture.ReleaseTemporary(target);Debug.Log("M10-PLAY-PASS "+mode+" "+total);enabled=false;EditorApplication.Exit(0);return;}
  take=takes[ix];night=take.StartsWith("Night");old=take.StartsWith("Miss");key=take.Substring(old?4:night?5:0);f=0;face=night?-1:1;pre=0;
  layer=new GameObject("Native");cast=new GameObject("Originals");fx=new Effects(layer.transform);
  role="";stage=night?"Street":"Market";
  if(mode=="trace")key=key.Replace("Follow","");
  if(table.TryGetValue(key,out var a)){
   role=roles[int.Parse(a[1])];warm=int.Parse(a[2]);active=int.Parse(a[3]);half=float.Parse(a[4],System.Globalization.CultureInfo.InvariantCulture);
   pre=warm;n=warm+active+18;
   if(mode=="trace"){n=data[take].Length;previous="";hitAt=-80;}
   if(!night)stage=role=="Lyra"?"TideHall":role=="Volt"?"StormDeck":role=="Kite"?"Sunpier":"Market";
  }else if(key.EndsWith("States")){stage=key=="LyraStates"?"TideHallPhase":"StormDeckPhase";n=119;}
  else if(key.StartsWith("Disc")){n=32;stage=ix%2==0?"Alley":"Market";}
  else{stage=night?"Alley":key[0]=='A'?"StormDeck":key[0]=='M'?"TideHall":"Corona";pre=key=="RBladeFull"||key=="RGunFull"?44:5;n=pre+moves[key][0]+(old?8:15);}
  var bg=Resources.Load<GameObject>("Backbeat/Streets/"+stage);if(!bg)throw new Exception("scene "+stage);
  scene=Instantiate(bg);foreach(var animator in scene.GetComponentsInChildren<Animator>())animator.enabled=false;
  movie=File.Create(dir+take+".rgb");Debug.Log("TAKE "+take+" "+n);
 }
 static Vector3 Pt(float x,float lane=0,float z=0)=>new Vector3(x,-1.8f+.56f*lane+z);
 void Show(string name,Vector3 at,int order,int d=1,float t=-1,float width=0,float height=0,float angle=0){
  if(!fx.Show(name,at,order,d,t,width,height,angle))throw new Exception("VFX "+name);
  if(name!="Shadow")events.WriteLine(string.Join("\t",take,f,age,name,at.x,at.y,d,t,width,height));
 }
 void Man(string who,string act,int time,float x,int d,float lane=0,float z=0,string id="",bool echo=false){
  bool h=who=="Rin"||who=="Mio"||who=="Apai";var res="Backbeat/"+(h?"Hero/":"Enemies/");var label=who+id;
  if(!sprites.TryGetValue(label,out var sr)){
   var prefab=Resources.Load<GameObject>(res+who);if(!prefab)throw new Exception("actor "+who);
   var obj=Instantiate(prefab,cast.transform);sr=obj.GetComponent<SpriteRenderer>();sprites.Add(label,sr);var an=obj.GetComponent<Animator>();if(an)an.enabled=false;
   if(echo)sr.sharedMaterial=Resources.Load<Material>("Backbeat/VFX/Echo");
  }
  var path=res+(h?(who=="Apai"?"":who)+"Motion/":"Motion/"+who+"_")+act;
  if(!motion.TryGetValue(path,out var clip)){clip=Resources.Load<AnimationClip>(path);if(!clip)throw new Exception(path);motion.Add(path,clip);}
  clip.SampleAnimation(sr.gameObject,Mathf.Max(0,time)/60f);sr.transform.position=Pt(x,lane,z);sr.enabled=true;sr.sortingOrder=(echo?280:h?380:345)-Mathf.RoundToInt(lane*12);sr.flipX=d<0;
  if(!echo)Show("Shadow",Pt(x,lane),-31,1,0,1.38f,.33f);
 }
 void Update(){try{
  age=f-pre;foreach(var sr in sprites.Values)sr.enabled=false;
  fx.Begin(f);fx.SetEventTime(f);
  if(mode=="trace")Trace();else if(role!="")Enemy();else if(key.EndsWith("States"))States();else if(key.StartsWith("Disc"))Discs();else Hero();
  fx.End();
  var b=new MaterialPropertyBlock();foreach(var sr in layer.GetComponentsInChildren<SpriteRenderer>()){
   if(!sr.enabled||sr.name.StartsWith("Shadow"))continue;sr.GetPropertyBlock(b);
   images.WriteLine(string.Join("\t",take,f,age,sr.name.Replace("(Clone)",""),sr.transform.position.x,sr.transform.position.y,sr.flipX,sr.sortingOrder,b.GetFloat("_CelX"),b.GetFloat("_CelY"),b.GetFloat("_Exposure")));
  }
  log.WriteLine(string.Join("\t",take,f,age,stage,old,face,string.Join(",",sprites.Values.Where(i=>i.enabled).Select(i=>i.sprite.name))));
  lens.Render();RenderTexture.active=target;photo.ReadPixels(new Rect(0,0,1280,720),0,0,false);photo.Apply();var raw=photo.GetRawTextureData();movie.Write(raw,0,raw.Length);RenderTexture.active=null;
  total++;if(++f==n)Next();
 }catch(Exception x){Fail(x);}}
 void Fail(Exception x){Debug.LogException(x);movie?.Close();log?.Close();events?.Close();images?.Close();enabled=false;EditorApplication.Exit(3);}




 Dictionary<string,int[]> moves=new Dictionary<string,int[]>();
 string[] vinyl;
 Dictionary<string,string[][]> data=new Dictionary<string,string[][]>();string previous;int hitAt;Vector3 tailAt;
 void Trace(){
  var raw=data[take][f];
  float Read(int i)=>float.Parse(raw[i],System.Globalization.CultureInfo.InvariantCulture);
  string phase=raw[2];bool wind=phase=="Windup",on=phase=="Active";bool second=raw[6]=="True";
  if(phase!="Recovery")key=raw[3];
  int tick=(int)Read(4),d=(int)Read(21);
  float t=tick/Mathf.Max(1,Read(5)),x=Read(17),y=Read(18),px=Read(13),py=Read(14);
  age=tick;
  string pose=phase=="Feint"?"Feint":(second&&phase!="Recovery"?"Second":"")+key+phase;
  Man(role,pose,tick,x,d,y,Read(19));
  if(f>0&&raw[15]!=data[take][f-1][15]){hitAt=f;Show(role+"Hit",Pt(px,py,1),764,d);}
  Man("Rin",f-hitAt<16?"Hurt":"Idle",f-hitAt<16?f-hitAt:f%31,px,-d,py,Read(20));
  if(previous=="Active"&&!on)Show(role+"Fade",tailAt,127,d);
  previous=phase;
  if(phase=="Feint")Show(role+"Gap",Pt(x,y,2.8f),770,d,t);
  if(!wind&&!on)return;
  float cx=Read(7),cy=Read(8),h=Read(11),edge=Read(12),left=Mathf.Max(-8.1f,Mathf.Min(Read(9),Read(10))),right=Mathf.Min(8.1f,Mathf.Max(Read(9),Read(10)));
  string floor=(wind?"Warn":"Fire")+key;
  tailAt=Pt(cx,cy);
  void Ground(float mid,float breadth,float lane,float depth,int dir)=>Show(floor,Pt(mid,lane),-60,dir,t,breadth,.56f*depth);
  if(key=="VoltWings"){
   Show("VoltSafe",Pt(cx,cy),-56,1,t,2*h,1.12f*h);
   foreach(int side in new[]{-1,1}){
    float w=8.1f-h-side*cx,room=3.05f-h-side*cy;
    float mid=cx+side*(h+w*.5f);
    if(w>0){Ground(mid,w,0,6.1f,side);if(on)Show("VoltCurtain",Pt(mid,-3.05f),142,side,t,w,4.8f);}
    if(room>0)Show("VoltApron",Pt(cx,cy+side*(h+.5f*room)),-60,1,t,2*h,room*.56f);
   }
  }else if(key=="KiteDrop"||key=="LyraWell"||key=="BafflePulse"||key=="VoltRod"){
   Ground(cx,2*h,key=="VoltRod"?0:cy,key=="VoltRod"?6.1f:2*h,1);
   if(on){
    if(key=="BafflePulse")Show("BaffleBox",tailAt,142,d,t);
    else Show(key=="KiteDrop"?"KiteBlade":key=="LyraWell"?"LyraSplash":"VoltBolt",key=="VoltRod"?Pt(cx):tailAt,142,d,t,2*h,key=="LyraWell"?3.2f:6.4f);
   }
  }else if(key=="LyraBreach"){
   Ground(0,16.2f,0,6.1f,1);if(on)Show("LyraTail",Pt(0),128,d,t);
  }else{
   if(right>left)Ground((left+right)*.5f,right-left,cy,2*h,d);
   if(key=="InkJet"){tailAt=Pt(right,cy);if(on)Show("InkSpray",Pt((left+right)*.5f,cy),142,d,t,right-left);}
   else if(on){
    tailAt=Pt(Mathf.Clamp(edge,-8.1f,8.1f),cy);
    Show(key=="AxleSlide"?"AxleWake":key=="LyraString"?"LyraHarp":"VoltWake",Pt(edge,cy),key=="LyraString"?142:128,d,t);
   }
  }
 }
 void Enemy(){
  int d=face;bool ready=age<0,on=age>=0&&age<active,tail=age==active;
  float t=ready?(age+warm)/(float)warm:Mathf.Min(1f,(float)age/active),start=-3.2f;
  if(key=="LyraString"||key=="VoltDive")start=-6.64f;
  if(key=="AxleSlide")start=-4.2f;
  if(key=="BafflePulse"||key=="VoltWings")start=-.95f;
  float lane=key=="VoltWings"?(night?1.23f:-.74f):0;
  float h=key=="BafflePulse"?3.65f:half;
  float speed=key=="LyraString"?20:key=="VoltDive"?42:key=="AxleSlide"?16:0;
  float size=key=="LyraString"?.48f:.84f;
  float edge=start+speed/60*Mathf.Clamp(age+1,0,active);
  float player=key=="InkJet"?-.12f:key=="VoltWings"?-1.65f:key=="BafflePulse"?1.26f:.91f;
  float x=(key=="VoltDive"||key=="AxleSlide")?Mathf.Min(edge,7.19f):start;
  float atX=key=="KiteDrop"||key=="LyraWell"||key=="VoltRod"?player:key=="LyraBreach"?0:speed>0?Mathf.Min(8f,edge):start;
  int delay=key=="LyraString"?21:key=="AxleSlide"?16:key=="VoltDive"?10:key=="KiteDrop"?2:0;
  float hitlane=key=="VoltWings"?lane-.07f:0;
  float avoid=night?Mathf.SmoothStep(0,1,Mathf.Clamp01((age+23)/23f)):0;
  bool jump=key=="LyraBreach"||key=="BafflePulse"||key=="AxleSlide";
  float air=night&&jump?Mathf.Max(0,1.91f-.011f*(age-delay)*(age-delay)):0;
  if(night&&key=="VoltWings")player=Mathf.Lerp(5.6f,start+1.36f,avoid);
  else if(!night&&key=="VoltWings")player=3.9f;
  float px=player;
  if(night&&!jump&&key!="VoltWings"){
   if(key=="VoltRod"||key=="LyraWell"||key=="KiteDrop")px+=3.08f*avoid;
   else hitlane+=1.95f*avoid;
  }
  string state=ready?"Windup":on?"Active":"Recovery";
  Man(role,key+state,ready?f:on?age:age-active,x*d,d,lane);
  Man("Rin",air>0?"Apex":!night&&age>=delay&&age-delay<15?"Hurt":"Idle",air>0?4:age>=delay?age-delay:f%24,px*d,-d,hitlane,air);
  if(!night&&age==delay)Show(role+"Hit",Pt(px*d,hitlane,1),764,d);
  if(tail)Show(role+"Fade",Pt((key=="InkJet"?start+3.56f:atX)*d,lane),127,d);
  if(!ready&&!on)return;
  string floor=(ready?"Warn":"Fire")+key;
  void Zone(float center,float wide,float y,float tall,int dir)=>Show(floor,Pt(center,y),-60,dir,t,wide,tall*.56f);
  if(speed>0){
   float left=ready?start-size:edge-speed/60-size;
   float right=ready?start+speed*active/60+size:edge+size;
   left=Mathf.Max(-8.1f,left);right=Mathf.Min(8.1f,right);
   if(right>left)Zone(d*(right+left)*.5f,right-left,0,2*h,d);
   if(on)Show(key=="AxleSlide"?"AxleWake":key=="LyraString"?"LyraHarp":"VoltWake",Pt(d*(key=="LyraString"?edge:x)),key=="LyraString"?142:128,d,t);
  }else if(key=="InkJet"){
   Zone((start+2.075f)*d,4.15f,0,2*h,d);
   if(on)Show("InkSpray",Pt((start+2.075f)*d),142,d,t,4.15f);
  }else if(key=="VoltWings"){
   float ax=start*d;
   Show("VoltSafe",Pt(ax,lane),-56,1,t,2*h,1.12f*h);
   foreach(int side in new[]{-1,1}){
    float w=8.1f-h-side*ax,room=3.05f-h-side*lane;
    float cx=ax+side*(h+w*.5f);
    if(w>0){Zone(cx,w,0,6.1f,side);if(on)Show("VoltCurtain",Pt(cx,-3.05f),142,side,t,w,4.8f);}
    if(room>0)Show("VoltApron",Pt(ax,lane+side*(h+.5f*room)),-60,1,t,2*h,room*.56f);
   }
  }else if(key=="LyraBreach"){
   Zone(0,16.2f,0,6.1f,1);if(on)Show("LyraTail",Pt(0),128,d,t);
  }else{
   Zone(atX*d,2*h,0,key=="VoltRod"?6.1f:2*h,d);
   if(on){
    if(key=="BafflePulse")Show("BaffleBox",Pt(start*d),142,d,t);
    else Show(key=="KiteDrop"?"KiteBlade":key=="LyraWell"?"LyraSplash":"VoltBolt",Pt(atX*d),142,d,t,2*h,key=="LyraWell"?3.2f:6.4f);
   }
  }
 }
 void States(){
  string id=key.Substring(0,4);
  string part=f<20?"Gap":f<46?"Phase":f<76?"Break":"Out";int tick=f<20?f:f<46?f-20:f<76?f-46:f-76;
  Man(id,part=="Gap"?"Feint":part=="Phase"?"Frenzy":part,tick,1.3f,-1);
  Man("Apai","Idle",f%32,-2.6f,1);
  if(part=="Gap")Show(id+part,Pt(1.3f,0,2.8f),770,-1,tick/20f);
  else if(tick==0)Show(id+part,Pt(1.3f),165,-1);
 }
 void Discs(){
  int j=ix+1;string who=j>=26&&j<=34?"Rin":j>=12&&j<=17||j==24||j==25||j>=38&&j<=40?"Mio":"Apai";
  bool foot=new[]{4,5,12,20,23,36,37,40,41}.Contains(j);
  foreach(int side in new[]{-1,1}){
   float x=side*3.69f;
   bool home=new[]{3,6,16,18,19,20,24,30,41,43}.Contains(j);
   string[] cue="Swap Swap Swap AirLeft Bounce AirSlide Break Windmill HammerLive DriveChargeLive DriveRush BatSlide BatChargeBeat BatBeatLive BatReturn BatReturn BatChargeLive Jab DriveFinal Jump HammerLive Swap HammerLive MReel BatChargeLive BladeLU GunLU ToBlade ToGun FreeToGun GunU RBladeFull RBridgeBlade RBuoy ABorer AMeteor AFracture MReel MSteal MComet Slide AMatrix Jab".Split(' ');
   int[] mark={5,5,5,5,7,3,9,14,12,7,6,7,7,6,5,5,8,5,47,3,12,6,12,7,7,8,8,6,4,4,12,8,9,7,6,9,9,7,6,9,3,55,5};
   Man(who,cue[j-1],mark[j-1]-4+f,x-1.34f,1,0,0,side.ToString());
   Man("Skater",f<4?"Idle":"Hurt",Math.Max(0,f-4),x+.26f,-1,0,0,side.ToString());
   if(f==4){
    var pt=Pt(home?x-1.34f:x,0,foot?0:.88f);
    Show(vinyl[j-1],pt,689);
    if(side>0)Show("Max"+j.ToString("00"),pt,698);
   }
  }
 }


 Actor[] victims={new Actor(Role.Skater,100,0,0,-1),new Actor(Role.Skater,100,0,0,-1),new Actor(Role.Skater,100,0,0,-1)};
 void Hero(){
  int d=face;string who=key[0]=='A'?"Apai":key[0]=='M'?"Mio":"Rin";
  bool ult=key.EndsWith("Final"),full=key=="AMatrixFinal"||key=="MStarsFinal"||key=="RGridFinal";
  string name=ult?key.Substring(0,key.Length-5):key.Replace("Perfect","");
  int[] ticks=moves[key];bool locked=ult&&who=="Mio"&&!night&&!old&&age>=32;
  bool draw=key=="RGunFull"||key=="RBladeFull",gun=key.Contains("Gun");
  int wind=age,stop=draw?6:key.StartsWith("MArcFull")?7:3;
  if(!old){foreach(int strike in ticks.Skip(1))if(wind>=strike)wind=Math.Max(strike,wind-stop);}
  int action=wind;int rewind=0;
  string pose=name+(locked?"Beat":key.EndsWith("Perfect")?"Beat":night&&who=="Rin"?"Gun":"")+(night&&ult?"Air":"");
  float x=d*(full?-1.2f:-1.22f);
  bool airborne=key.Contains("Bridge")||key=="AMeteor"||key=="MComet";
  float z=airborne?Mathf.Clamp(1.8f-.129f*wind,0,1.8f):0;
  if(wind<0||wind>=ticks[0]){
   if(draw&&wind<0){
    pose=gun?"RGunCharge":"RBladeCharge";action=Mathf.Min(32,f);
    Show((gun?"ChargeGun":"ChargeBlade")+(f>=32?"Full":""),Pt(x,0,1.05f),671,d,f>=32?(f-32)%20/20f:f/32f);
   }else{pose=gun?"GunIdle":"Idle";action=0;}
  }
  Man(who,pose,action,x,d,0,z);
  if(ult&&wind>=0&&wind<ticks[0]){
   Show(key,full?Vector3.zero:Pt(x,0,1.05f),full?-82:-14,d,wind/(float)ticks[0],full?17.77778f:0,full?10:0);
   if(key=="MStarsFinal"&&wind<50)Show("MStarsPitch",Pt(x,0,1.05f),200,d,wind/50f);
   if(full&&night)Show("WarnVoltRod",Pt(6.39f),-60,1,wind/(float)ticks[0],2.76f,3.416f);
   if(who=="Mio"){
    int op=full?26:24,end=full?39:38;
    if(wind<=(locked?(full?42:44):end))Show("BatFinal"+(locked?"Lock":wind<op?"Prep":"Open"),Pt(x-d*.55f,0,2.24f),756,d,locked?(wind-32)/12f:wind<op?wind/(float)op:(wind-op)/(float)(end-op));
   }
   if(who=="Apai")foreach(int side in new[]{-1,1}){
    float xx=full?side*(6.34f-12.62f*Mathf.Repeat((wind+6+(side+1)*4.5f)/18f,1)):side*(3.56f-2.25f*Mathf.SmoothStep(0,1,wind/12f));
    if(!full||wind<=44)Man("Apai",name+(side<0?"Left":"Right"),wind,xx,-side,full?.84f*side:0,0,"Echo"+side,true);
   }
  }
  if(draw&&age==ticks[1])Show(gun?"FullGunTrail":"FullBladeWind",Pt(x+d*(gun?4.4f:1.45f),0,1.05f),179,d,-1,gun?7.72f:0,gun?1.48f:0);
  if(old)return;
  for(int i=0;i<(full?3:1);i++){
   float target=d*(i==1?-4.55f:i==2?4.2f:key.Contains("Gun")||key=="RBuoy"?2.38f:who=="Mio"?.87f:.57f);
   float lane=i==1?1.46f:i==2?-1.16f:0;
   float lift=night?Mathf.SmoothStep(0,1.52f,(wind-ticks[1])/9f):0;
   int rec=-1;
   rewind=0;
   for(int j=1;j<ticks.Length;j++){
    int stamp=ticks[j]+rewind;
    if(age>=stamp)rec=Math.Min(age-stamp,Math.Max(0,age-stamp-stop));
    if(age==stamp){
     bool beat=locked&&(name=="MStars"&&j>=2||name=="MTriple"&&j==3);
     string effect=ult?"Live"+name+j+(beat?"Perfect":""):key;
     Vector3 point=Pt(target-.31f*d,lane,.98f+lift);
     fx.Contact(victims[i]);
     if(!fx.Show(effect,point,751,d,-1,0,0,0,victims[i]))throw new Exception(effect);
     events.WriteLine(string.Join("\t",take,f,wind,effect,point.x,point.y,d,-1,0,0));
    }
    rewind+=stop;
   }
   Man(i==1?"Kite":i==2?"Axle":"Skater",rec<0||rec>19?"Idle":lift>.4f?"AirHit":"HurtHeavy",Math.Max(0,rec),target,-d,lane,lift);
  }
 }
}
#endif

