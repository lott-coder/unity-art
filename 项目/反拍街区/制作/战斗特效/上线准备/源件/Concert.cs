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
 static bool Owned=>File.Exists(work+"owner-BBFX-S9-01a27ce3")&&File.ReadAllText(work+"owner-BBFX-S9-01a27ce3").Trim()==home;
 public static void Begin(){if(!Owned)throw new Exception("owner");EditorApplication.isPlaying=true;}
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
 static void Once(){if(Owned&&Application.isBatchMode&&File.Exists(work+"Concert"))new GameObject("Shooting").AddComponent<Concert>();}
 Camera lens;RenderTexture target;Texture2D photo;StreamWriter log,images,events;FileStream movie;
 GameObject scene,cast,layer;Effects fx;
 Dictionary<string,SpriteRenderer> sprites=new Dictionary<string,SpriteRenderer>();
 Dictionary<string,AnimationClip> motion=new Dictionary<string,AnimationClip>();
 List<string> takes=new List<string>(); Dictionary<string,string[]> table=new Dictionary<string,string[]>();
 string take,key,role,stage,dir,mode;int f,n,age,ix=-1,total,pre,warm,active,face;float half;bool old,night;
 string[] roles={"","Skater","Bass","Treble","Drop","Hooker","Cutter","Anchor","Twin","Zero","Surge","Prism","Skip","Flag","Helio"};
 void Start(){try{
  mode=File.ReadAllText(work+"Concert").Trim();dir=work+"Review/"+mode+"/";Directory.CreateDirectory(dir);
  Time.captureFramerate=60;Application.targetFrameRate=-1;QualitySettings.vSyncCount=0;
  lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
  transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
  target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32);lens.targetTexture=target;
  photo=new Texture2D(1280,720,TextureFormat.RGB24,false);
  log=new StreamWriter(dir+"OnCamera.tsv");images=new StreamWriter(dir+"Cels.tsv");events=new StreamWriter(dir+"Events.tsv");
  log.WriteLine("Take\tFrame\tAction\tStage\tOld\tFace\tSprites");images.WriteLine("Take\tFrame\tAge\tKey\tX\tY\tFlip\tOrder\tU\tV\tAlpha");events.WriteLine("Take\tFrame\tAge\tKey\tX\tY\tFace\tProgress\tWidth\tHeight");
  foreach(var ln in File.ReadAllLines(work+"takes.tsv")){var a=ln.Split('\t');table.Add(a[0],a);}
  table.Add("ZeroReturn",table["ZeroRush"]);table.Add("Second",table["Track"]);
  if(mode=="street")foreach(var k in table.Keys.Take(21).Concat(new[]{"ZeroReturn","Second"})){takes.Add(k);takes.Add("Old"+k);}
  else if(mode=="day"){foreach(var k in table.Keys.Skip(21).Take(5)){takes.Add(k);takes.Add("Night"+k);}takes.AddRange(new[]{"Encore","HelioEvents","Mix","Impacts"});}
  else if(mode=="hero")HeroList();
  else takes.AddRange(mode.Split(','));
  Next();
 }catch(Exception x){Fail(x);}}
 void Next(){
  movie?.Close();movie=null;log.Flush();images.Flush();events.Flush();
  if(layer){DestroyImmediate(layer);DestroyImmediate(cast);DestroyImmediate(scene);sprites.Clear();}
  if(++ix==takes.Count){log.Close();images.Close();events.Close();RenderTexture.ReleaseTemporary(target);Debug.Log("S9-PLAY-PASS "+mode+" "+total);enabled=false;EditorApplication.Exit(0);return;}
  take=takes[ix];old=take.StartsWith("Old");night=take.StartsWith("Night");key=take.Substring(old?3:night?5:0);f=0;face=night?-1:1;pre=20;
  layer=new GameObject("Native");cast=new GameObject("Originals");fx=new Effects(layer.transform);
  if(old){var map=(Dictionary<string,GameObject>)typeof(Effects).GetField("sources",System.Reflection.BindingFlags.Instance|System.Reflection.BindingFlags.NonPublic).GetValue(fx);
   foreach(var o in Resources.LoadAll<GameObject>("Before"))map.Add(o.name,o);if(map.Count!=33)throw new Exception("backup "+map.Count);}
  if(table.TryGetValue(key,out var a)){
   role=roles[int.Parse(a[1])];if(key=="ZeroMute"||key=="ZeroCrash")role="ZeroCrown";
   warm=int.Parse(a[2]);active=int.Parse(a[3]);half=float.Parse(a[4],System.Globalization.CultureInfo.InvariantCulture);
   if(int.Parse(a[1])>=12)pre=warm;
   n=pre+active+18;
   stage=night?"Street":role=="Helio"?"Corona":role=="Flag"||role=="Skip"?"Market":role=="ZeroCrown"?"ZeroRift":role=="Zero"?"ZeroCourt":role=="Surge"?"Sluice":role=="Prism"?"Spire":role=="Drop"?"Radio":role=="Anchor"?"Harbor":role=="Twin"?"Mirror":"Street";
  }else{role="";stage=key.StartsWith("Helio")||key=="Encore"?"Corona":key=="Mix"?"Market":"Alley";n=GetLength();}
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
  if(role!="")Enemy();else Hero();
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


 void Enemy(){
  int d=face;bool ready=age<0,on=age>=0&&age<active,tail=age==active;
  float t=ready?(age+warm)/(float)warm:Mathf.Min(1f,(float)age/active);
  int a=Mathf.Clamp(age,0,active-1);string code=key=="Second"?"SecondTrack":key=="ZeroReturn"?"SecondZeroRush":key;
  bool centered=key=="SurgeRoll"||key=="SurgeFlood"||key=="ZeroRing"||key=="AnchorSlam"||key=="Quake";
  float x0=(centered?0:key=="Wave"||key=="TwinWave"||key.StartsWith("ZeroR")||key=="HelioRoll"?-7:key=="Hammer"?-2:-4)*d,x=x0;
  if(key=="ZeroRush"||key=="ZeroReturn")x=Mathf.Clamp(x+d*a*(key=="ZeroRush"?.64f:.9f),-7.25f,7.25f);
  if(key=="Rush")x+=d*a*.239f;
  string rec=role=="Skater"||role=="Bass"||role=="Treble"?"Recovery":(key=="Second"?"Track":key=="ZeroReturn"?"ZeroRush":key)+"Recovery";
  Man(role,ready?code+"Windup":on?code+"Active":rec,ready?age+warm:on?age:age-active,x,d);
  bool jump=key=="Wave"||key=="TwinWave"||key=="SurgeRoll"||key=="ZeroCrash"||key=="HelioFlare"||key=="SkipWheel";
  float offset=key=="SkipWheel"?14:key=="SurgeRoll"?10:key=="Wave"||key=="TwinWave"?29:3;
  float lift=jump?Mathf.Max(0,1.69f-.006f*(age-offset)*(age-offset)):0;
  float player=d*(key=="HelioEclipse"?-1:key=="SurgeFlood"?1.9f:key=="FlagPress"?4.35f:2.4f);
  float lane=jump||key=="HelioEclipse"||key=="SurgeFlood"?0:key=="ZeroMute"?1.1f:-1.98f;
  if(key=="SkipWheel"&&age>=32)lane=-1.85f*Mathf.SmoothStep(0,1,(age-32)/13f);
  Man("Rin",lift>0?"Apex":key=="SkipWheel"&&age>=32&&age<45?"Out":"Idle",f%24,player,-d,lane,lift);
  string name=(ready?"Warn":"Fire")+key;
  void Zone(float cx,float w,float y=0,float h=0,int side=0){
   if(ready||on)Show(name,Pt(cx,y),-60,side==0?d:side,t,w,h==0?half*1.12f:h);
  }
  void Fade(float at,string kind="Lane",float width=0,int side=0,float y=0){
   if(tail&&!old)Show("Fade"+kind,Pt(at,y),127,side==0?d:side,-1,width);
  }
  switch(key){
   case "Rush":Zone(ready?x0+d*2.03f:x,ready?5.74f:1.68f);Fade(x,"Wheel");break;
   case "Hammer":Zone(x0+1.16f*d,3.08f);Fade(x0+1.16f*d,"Lane",3.08f);break;
   case "Track":case "Second":Zone(0,17.6f);Fade(0,"Lane",16);break;
   case "Quake":Zone(0,5.96f);Fade(0,"Lane",6);break;
   case "ZeroRush":case "ZeroReturn":float end=key=="ZeroRush"?5.8f:7.25f;Zone(ready?(x0+d*end)*.5f:x,ready?7+end+1.68f:1.68f);Fade(x,"Wheel");break;
   case "Wave":case "TwinWave":
   case "HelioRoll":{
    bool big=key=="HelioRoll";float front=x0+d*(big?(a+1)*23f/60:a*.317f);
    if(ready)Zone(.55f*d,15.1f);else if(Mathf.Abs(front)<8.7f){Zone(front,big?1.72f:.96f);if(on&&!big&&!old)Show(key=="Wave"?"WaveCrest":"TwinCrest",Pt(front),128,d,t);if(on&&big)Show("HelioWheel",Pt(front),142,d,t);}
    if(!old&&age==(big?39:47))Show("FadeWheel",Pt(7.86f*d),127,d);
   }break;
   case "Hook":case "AnchorHook":{
    Zone(x0+d*3.6f,7.2f);
    if(age>=(old?0:-6)&&age<active+6){
     float q=(age+6f)/(active+12);
     float factor=old?(on?1-.82f*t:.18f*(1-(age-active)/57f)):age<0?Mathf.SmoothStep(0,1,(age+6)/6f):on?1-.82f*t:.18f*(1-(age-active)/6f);
     var from=Pt(x0+d*.48f,0,.91f);var tip=Vector3.Lerp(from,Pt(x0+d*7.2f,0,.61f),factor);var delta=tip-from;
     if(delta.magnitude>.01f)Show("HookLine",(from+tip)*.5f,260,1,old?t:q,delta.magnitude,0,Mathf.Atan2(delta.y,delta.x)*Mathf.Rad2Deg);
     Show("HookHead",tip,261,d,old?t:q);
    }Fade(x0+d*3.6f,"Lane",7.2f);
   }break;
   case "Cut":case "TwinCut":case "ZeroCut":case "PrismPair":{
    bool pair=key=="PrismPair";float w=pair?2.68f:half*2;
    foreach(int s in pair?new[]{1,-1}:new[]{1}){
     float z=s*1.76f;Zone(z,w);if(on)Show(pair?"PrismBeam":key=="Cut"?"CutBeam":key=="TwinCut"?"TwinBeam":"MuteBeam",Pt(z),142,d,t,w,7.4f);
     Fade(z,"Pillar",w);
    }
   }break;
   case "AnchorSlam":case "ZeroRing":float span=key=="ZeroRing"?8.8f:6.16f;Zone(0,span);Fade(0,"Lane",span);break;
   case "PrismColumn":Zone(.82f,2.7f,0,3.416f);Fade(.82f,"Pillar",2.7f);break;
   case "PrismRow":Zone(0,16.2f);Fade(0,"Lane",16);break;
   case "SurgeRoll":
    foreach(int s in new[]{1,-1}){if(ready)Zone(4.05f*s,8.1f,0,3.416f,s);else if(a<26)Zone(a*s/3f,.96f,0,3.416f,s);
     if(!old&&age==25)Show("FadeWheel",Pt(7.84f*s),127,s);}
    break;
   case "SurgeFlood":case "HelioEclipse":{
    bool eclipse=key=="HelioEclipse";float centre=eclipse?-d:0,margin=eclipse?1.25f:2.85f;
    foreach(int s in new[]{1,-1}){
     float inner=centre+s*margin,w=Mathf.Abs(8.1f*s-inner),z=(8.1f*s+inner)/2;
     Zone(z,w,0,3.416f,s);if(on)Show(eclipse?"HelioCurtain":"SurgeSpout",Pt(z),142,s,t,w,4.8f);Fade(z,"Pillar",w,s);
    }if(eclipse&&(ready||on))Show("HelioSafe",Pt(centre),-56,1,ready?t:1,2.5f,3.416f);
   }break;
   case "ZeroMute":
    foreach(int s in new[]{1,-1}){
     float limit=1.1f+s*.94f,edge=3.05f*s,y=(limit+edge)*.5f;
     Zone(0,16.2f,y,Mathf.Abs(edge-limit)*.56f);if(on)Show("ZeroCurtain",Pt(0,Mathf.Max(edge,limit)),134,d,t,16.2f,3.95f);Fade(0,"Lane",16,d,y);
    }if(ready||on)Show("ZeroSafe",Pt(0,1.1f),-56,1,t,16.2f,1.88f*.56f);
    break;
   case "ZeroCrash":case "HelioFlare":Zone(0,16.2f,0,3.416f);Fade(0,"Lane",16);break;
   case "FlagPress":Zone(.65f,2.36f,0,3.416f);if(on)Show("FlagDrop",Pt(.65f),142,d,t,2.36f,4.8f);Fade(.65f,"Pillar",2.36f);break;
   case "SkipWheel":
    if(ready)Zone(x0+3.8f*d,7.6f);
    if(on)Wheel(x0,d,a,0,half);Fade(x0,"Wheel",0,-d);
    break;
  }
 }


 string[] moves=("BladeJ BladeJJ BladeLift BladeU BladeDash BladeAirJ BladeAirJJ BladeAirU BladeLU GunJ GunJJ GunLift GunU GunDash GunAirJ GunAirJJ GunAirU GunLU RinK RinKJ RinBreak RinScoop RinSlam RinBounce DriveAlt RinAlt ToBlade ToGun BatDrop BatSpin BatAlt HammerLive BatChargeLive BatChargeBeat").Split(' ');
 int[] points={5,5,7,12,6,5,5,9,8,5,5,7,12,6,5,5,9,8,6,6,9,6,6,7,7,8,6,4,7,6,8,14,7,7};
 void HeroList(){
  foreach(string h in new[]{"Drive","Bat","Rin"})foreach(string s in new[]{"Hit","Air","Miss","Armor"})takes.Add(h+"Final"+s);
  takes.AddRange(new[]{"Notes","Late","Free","Backbeat","QuickClip","Sheath"});
  takes.AddRange(moves);
 }
 int GetLength(){
  if(key.Contains("Final"))return key.StartsWith("Bat")?94:key.StartsWith("Drive")?78:72;
  switch(key){case "HelioEvents":return 114;case "Encore":return 94;case "Mix":return 72;case "Notes":case "Late":return 90;case "Free":return 40;case "Backbeat":return 38;case "QuickClip":return 40;case "Sheath":return 74;case "BatChargeBeat":return 65;case "ToBlade":return 42;default:return 38;}
 }
 void Hero(){
  age=f;
  if(key.Contains("Final")){Finale();return;}
  if(key=="Impacts"){Man("Mio","Hurt",f%12,.4f,-1);if(f==1||f==15||f==30)Show(f==1?"SkipHit":f==15?"FlagHit":"HelioHit",Pt(.4f,0,1),764);return;}
  if(key=="Encore"||key=="HelioEvents"||key=="Mix"){Day();return;}
  if(key=="Notes"||key=="Late"){
   bool late=key=="Late";int q=f<24?f:f-24;var noteAt=Pt(-1.64f,0,2.24f);
   string pose=f<24?"BatJabLive":late?"BatSweepLive":q<=21?"BatBeatLive":"BatDrop";
   Man("Mio",pose,pose=="BatDrop"?q-22:q,-1.09f,1);
   Man("Skater","Idle",f%24,.86f,-1);
   if(f<24)Show(f<14?"BeatPrep":"BeatOpen",noteAt,756,1,f<14?f/14f:(f-14)/16f);
   else if(q<13)Show("BeatNextPrep",noteAt,756,1,q/13f);
   else if(q<=(late?28:21))Show("BeatNextOpen",noteAt,756,1,(q-13)/15f);
   if(f==24+(late?29:22))Show(late?"BeatNextClose":"BeatNextSweet",noteAt,756);
   if(!late&&f==53){Show("BatDrop",Pt(.55f,0,1.18f),790);Show("ProcChainScore",Pt(-1.24f,0,1.86f),726);}
   return;
  }
  if(key=="Free"){
   bool drawingGun=f<20;Man("Rin",drawingGun?"FreeToGun":"FreeToBlade",f%20,0,1);
   if(f%20==0)Show(drawingGun?"DrawGun":"DrawBlade",Pt(0,0,1.05f),221);
   return;
  }
  if(key=="Backbeat"){
   Man("Apai","Jab",f,-1.48f,1);Man("Apai","UltimateEchoGround",16+f,1.54f,-1,0,0,"t",true);
   Man("Skater",f>=8?"Hurt":"Idle",Math.Max(0,f-8),.51f-.83f*Mathf.SmoothStep(0,1,(f-8)/13f),-1);
   if(f==8){Show("EchoHit",Pt(.75f,0,1.1f),790,-1);Show("ProcBackbeat",Pt(.34f,0,1.19f),721,-1);}return;
  }
  if(key=="Sheath"){
   Man("Rin",f<24?"BladeU":f<40?"ToGun":"GunU",f<24?f:f<40?f-24:f-40,-1.15f,1);
   Man("Bass",f<52?"Guard":"Break",f<52?f%24:f-52,1.26f,-1);
   if(f==12)Show("BladeU",Pt(.77f,0,1.2f),790);
   if(f>=12&&f<52)Show("SheathReady",Pt(-1.59f,0,1.83f),726,1,(f-12)/20f);
   if(f==28)Show("DrawGun",Pt(-1.15f,0,1.05f),221);
   if(f==52){Show("GunPierce",Pt(1.59f,0,1.21f),221,1,-1,4.2f);Show("GunU",Pt(.81f,0,1.21f),790);Show("ProcSheath",Pt(1.31f,0,1.08f),720);}
   return;
  }
  int m=Array.IndexOf(moves,key=="QuickClip"?"ToGun":key),hit=points[m];string move=moves[m];
  int hold=move.StartsWith("BatCharge")?7:move=="HammerLive"?5:0;
  age=f-Mathf.Clamp(f-hit,0,hold);
  bool gun=move.StartsWith("Gun")||move=="ToGun",air=move.Contains("Air")||move=="RinSlam"||move=="RinBounce";
  string actor=move.StartsWith("Bat")?"Mio":move=="HammerLive"||move=="DriveAlt"?"Apai":"Rin";
  float z=air?1.14f:0,x=gun?-2.4f:-1.1f,ex=gun?1.61f:.84f;
  if(move=="RinAlt")x+=3.49f*Mathf.SmoothStep(0,1,(age-2)/6f);
  int d=move=="RinAlt"&&age>=hit?-1:1;
  Man(actor,move,age,x,d,0,z);
  if(move=="BatChargeBeat")ex+=6.7f*Mathf.SmoothStep(0,1,(age-hit)/17f);
  Man("Skater",age<hit?"Idle":move=="BatChargeBeat"&&age>=hit+17?"Crash":"HurtHeavy",Math.Max(0,age-hit),ex,-1,0,z);
  var at=Pt(ex-d*.28f,0,z+(move=="RinScoop"||move=="RinK"?.27f:move=="BladeLift"?1.43f:move=="HammerLive"||move.StartsWith("BatCharge")?.87f:gun||move.StartsWith("To")||move.StartsWith("Bat")?.96f:1.26f));
  if(f==hit){
   string core=move=="HammerLive"?"LiveHammer":move=="BatChargeLive"?"LiveBatCharge":move=="BatChargeBeat"?"LiveBatSweet":move;
   Show(core,at,790,d);
   if(gun)Show(move=="GunU"?"GunPierce":"GunTrail",Pt(.38f,0,z+1.14f),221,1,-1,3.7f);
   if(move.StartsWith("Blade"))Show(move.EndsWith("U")?"BladeWide":"BladeWind",Pt(x+1.26f,0,z+1.17f),221);
   if(move=="HammerLive")Show("ProcKickDrum",Pt(ex),127);
   if(move=="BladeLU")Show("ProcRoundDance",Pt(x,0,.89f),222);
   if(move=="GunLU")Show("ProcStreetSweep",Pt(x+.55f,0,1.12f),222);
   if(key=="ToGun")Show("ProcTracer",at,720);
   if(key=="QuickClip")Show("ProcQuickClip",Pt(x,0,1.43f),726);
  }
  if(move=="ToBlade"&&f>=hit&&f<hit+14)Show("ScarReady",at,724,1,(f-hit)/14f);
  if(move=="ToBlade"&&f==hit+14)Show("ProcScar",at,720);
  if(move=="BatChargeBeat"&&f==hit+hold+17)Show("ProcOutfield",Pt(7.69f,0,1),720);
 }


 void Finale(){
  bool drive=key.StartsWith("Drive"),bat=key.StartsWith("Bat"),miss=key.EndsWith("Miss"),air=key.EndsWith("Air"),guard=key.EndsWith("Armor");
  string name=drive?"Drive":bat?"Bat":"Rin",motion=name+"Final";
  int[] hits=drive?new[]{8,15,22,29,46}:bat?new[]{10,58}:new[]{6,12,18,35};
  int length=drive?62:bat?80:54,last=hits.Last();
  int hold=bat?7:4;
  age=f-(miss?0:Mathf.Clamp(f-last,0,hold));
  float z=air?1.38f*Mathf.SmoothStep(0,1,(age-hits[0])/14f):0;
  float x=drive?-.35f:bat?-1.16f:-1.8f,ex=drive?.8f:bat?.98f:1.33f;
  if(!drive&&!bat)x+=3.95f*Mathf.SmoothStep(0,1,(age-27)/8f);
  float target=ex+(miss?0:guard?0:drive?.34f:2.34f)*Mathf.SmoothStep(0,1,(age-last)/11f);
  if(bat&&air&&age>=43)motion+="Beat";
  Man(drive?"Apai":bat?"Mio":"Rin",motion+(air?"Air":""),age,x,1);
  if(!miss)Man(guard?"Helio":"Skater",age<hits[0]?"Idle":guard?"Armored":age>=last?"HurtHeavy":air?"AirHit":"Hurt",Mathf.Max(0,age-hits[0])%16,target,-1,0,z);
  if(drive&&age>=3&&age<39)foreach(int side in new[]{-1,1})
    Man("Apai","Drive"+(side<0?"Left":"Right")+(air?"Air":""),age,ex+side*1.65f,-side,0,0,"e"+side,true);
  if(age<length)Show(name+"Final",Pt(x,0,1.05f),-14,1,age/(float)length);
  if(bat&&age>=10&&age<58){
   string key2=age<34?"BatFinalPrep":air&&age>=43?"BatFinalLock":age<=51?"BatFinalOpen":null;
   if(key2!=null)Show(key2,Pt(x-.55f,0,2.24f),756,1,age<34?(age-10)/24f:air&&age>=43?(age-43)/15f:(age-34)/17f);
  }
  if(!drive&&!bat&&!miss&&age>=6&&age<35)Show("RinMark",Pt(target,0,z+1),722,1,(age-6)/29f);
  int index=Array.IndexOf(hits,f);
  if(index>=0){
   int d=drive&&index%2==1?-1:!bat&&!drive&&index==3?-1:1;
   if(!drive&&!bat&&f<35)Show("GunTrail",Pt(.12f,0,1.01f+z*.5f),221,1,-1,2.79f,0,Mathf.Atan2(z,2.79f)*Mathf.Rad2Deg);
   if(!miss){
    var pos=Pt(target-d*.28f,0,z+(drive&&index==4?1.46f:.96f));
    Show(air&&bat&&index==1?"LiveBatPerfect":"Live"+name+"O"+(index+1),pos,790,d);
    if(guard)Show("Armored",pos,792,d);
   }
  }
 }
 void Day(){
  if(key=="HelioEvents"){
   Man("Helio",f<32?"Frenzy":f<65?"Break":"Out",f<32?f:f<65?f-32:f-65,.62f,-1);
   Man("Apai","Idle",f%32,-1.8f,1);
   if(f==0||f==32||f==65)Show(f==0?"HelioPhase":f==32?"HelioBreak":"HelioOut",Pt(.62f),190,-1);
   return;
  }
  if(key=="Mix"){
   Man("Rin",f<19?"BladeJ":f<40?"ToGun":"GunU",f<19?f:f<40?f-19:f-40,-1.23f,1,-1.58f);
   Man("Skater","Hurt",f%13,.43f,-1,-1.58f);
   Man("Flag",f<48?"FlagPressWindup":f<58?"FlagPressActive":"FlagPressRecovery",f<48?f:f<58?f-48:f-58,4.3f,-1,2.1f);
   Man("Skip",f<60?"SkipWheelActive":"SkipWheelRecovery",f<60?f:f-60,-5.87f,1,.95f);
   if(f<48)Show("WarnFlagPress",Pt(3.08f),-60,-1,f/48f,2.36f,3.416f);
   if(f>=48&&f<58){Show("FireFlagPress",Pt(3.08f),-60,-1,(f-48)/10f,2.36f,3.416f);Show("FlagDrop",Pt(3.08f),142,-1,(f-48)/10f,2.36f,4.8f);}
   if(f<60)Wheel(-5.87f,1,f,.95f,.71f);
   if(f==5||f==23||f==52)Show(f==5?"BladeJ":f==23?"ToGun":"GunU",Pt(.15f,-1.58f,1),790);
   if(f==23||f==52)Show("GunTrail",Pt(.7f,-1.58f,1),221,1,-1,2.76f);
   return;
  }
  int a=f-18;
  Man("Helio",a<0?"Feint":a<46?"SecondHelioFlareWindup":a<56?"SecondHelioFlareActive":"SplitHelioFlareRecovery",a<0?f:a<46?a:a<56?a-46:a-56,-3,1);
  Man("Rin",a>=35&&a<=62?"Apex":"Idle",f%24,2.6f,-1,0,Mathf.Max(0,1.68f-.008f*(a-49)*(a-49)));
  if(a<0)Show("HelioGap",Pt(-3,0,2.8f),770,1,f/18f);
  else if(a<56)Show(a<46?"WarnHelioFlare":"FireHelioFlare",Pt(0),-60,1,a<46?a/46f:(a-46)/10f,16.2f,3.416f);
  if(a==56)Show("FadeLane",Pt(0),127,1,-1,16);

 }
 void Wheel(float x0,int d,int a,float lane,float radius){
  bool turn=a>=24&&a<36,back=a>=36;float q=turn?(a-24)/12f:back?(a-36)/24f:a/24f;
  float v=turn?1:(back?59-a:a+1)/24f;
  float edge=x0+7.6f*d*(v+v*v*(1-v));int dir=back?-d:d;
  if(turn)Show("WarnSkipReturn",Pt(x0+3.8f*d,lane),-60,-d,q,7.6f,radius*1.12f);
  else Show("FireSkipWheel",Pt(edge,lane),-60,dir,q,.96f,radius*1.12f);
  Show(turn?"SkipTurn":"SkipWheel",Pt(edge,lane,.4f),142,dir,q);
 }
}
#endif

