#if UNITY_EDITOR
// Real BattleRound and StageView, fixed isolated encounters. No manual Effects calls.
using UnityEngine;
using System;
using System.Linq;
using System.Reflection;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using Backbeat.Adventure;
using Backbeat.Battle;
public sealed class StreetPlay:MonoBehaviour {
 static string home=>Path.GetFullPath(Path.Combine(Application.dataPath,".."));
 static string work=>home+"/../";
 static bool Owned=>File.Exists(work+"owner-BBFX-S9-01a27ce3")&&File.ReadAllText(work+"owner-BBFX-S9-01a27ce3").Trim()==home;
 public static void Begin(){if(!Owned)throw new Exception("owner");EditorApplication.isPlaying=true;}
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
 static void Once(){if(Owned&&Application.isBatchMode&&File.Exists(work+"Concert"))new GameObject("Native").AddComponent<StreetPlay>();}
 Camera lens;RenderTexture target;Texture2D photo;StreamWriter log,images,events;FileStream movie;
 string dir,take,mode;int ix=-1,f,n,total;StageView view;BattleRound round;Enemy e;
 List<string> takes=new List<string>();Dictionary<string,string[]> table=new Dictionary<string,string[]>();
 bool dangerous;int stage;bool locked;
 void Start(){try{
  mode=File.ReadAllText(work+"Concert").Trim();dir=work+"Review/"+mode+"/";Directory.CreateDirectory(dir);
  Time.captureFramerate=60;Application.targetFrameRate=-1;QualitySettings.vSyncCount=0;
  lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
  transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
  target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32);lens.targetTexture=target;
  photo=new Texture2D(1280,720,TextureFormat.RGB24,false);
  log=new StreamWriter(dir+"OnCamera.tsv");images=new StreamWriter(dir+"Cels.tsv");events=new StreamWriter(dir+"Events.tsv");
  log.WriteLine("Take\tF\tFrame\tHmove\tHage\tHhold\tHp\tHpos\tHeight\tEphase\tThreat\tAge\tEhold\tEhp\tEpos\tZ\tEdge\tBeat\tO\tSecond\tKeys");
  images.WriteLine("Take\tF\tKey\tX\tY\tFlip\tOrder\tU\tV\tExposure\tAlpha");events.WriteLine("Take\tF\tFrame\tCue\tMove\tActor\tHazard\tVinyl\tAtX\tAtY\tZ\tPointX\tPointY\tPointZ\tHP\tGuard\tBroken\tPerfect");
  foreach(var ln in File.ReadAllLines(work+"takes.tsv")){var a=ln.Split('\t');table.Add(a[0],a);}
  if(mode=="native"){takes.AddRange(table.Keys);takes.Add("Encore");takes.Add("Return");takes.Add("Double");takes.Add("Hold");}
  if(mode=="native"||mode=="inputs"){
   takes.AddRange(new[]{"Edge14","Edge30","Early13","Late31","Next12","Next29","JabSlide","FullNote","NoStrike"});
   foreach(string artist in new[]{"Apai","Mio","Rin"})foreach(string x in new[]{"Stand","Air","Miss"})takes.Add(artist+x);
   takes.AddRange(new[]{"BatPlain","Tempo","Spin","Drive","Charge","Swing","Blade","Round","Sweep","Sheath","Pincer","Alt","Cloud","Line"});
  }
  if(takes.Count==0)takes.AddRange(mode.Split(','));
  Next();
 }catch(Exception x){Fail(x);}}
 void Next(){
  view?.Show(false);view?.Dispose();movie?.Close();movie=null;log.Flush();images.Flush();events.Flush();
  if(++ix==takes.Count){log.Close();images.Close();events.Close();RenderTexture.ReleaseTemporary(target);Debug.Log("S9-PLAY-PASS "+mode+" "+total);enabled=false;EditorApplication.Exit(0);return;}
  take=takes[ix];f=stage=0;locked=false;Debug.Log("TAKE "+take);var k=take=="Encore"?"HelioEclipse":take=="Return"?"ZeroRush":take=="Double"?"Track":take=="Hold"?"SkipWheel":take;
  dangerous=table.TryGetValue(k,out var row);
  Artist who=dangerous?Artist.Rin:take.StartsWith("Mio")||"BatPlain Tempo Spin Charge Swing Line Edge14 Edge30 Early13 Late31 Next12 Next29 JabSlide FullNote NoStrike".Split(' ').Contains(take)?Artist.Mio:take.StartsWith("Apai")||take=="Drive"||take=="Pincer"||take=="Alt"?Artist.Apai:Artist.Rin;
  var mix=Vinyl.KickDrum|Vinyl.Backbeat|Vinyl.ChainScore|Vinyl.Outfield|Vinyl.RoundDance|Vinyl.StreetSweep|Vinyl.Scar|Vinyl.Tracer|Vinyl.QuickClip|Vinyl.Sheath;
  round=new BattleRound(null,RecordStats.BaseHp,mix,who,new FinalMeter{Value=100},take=="Alt"||take=="Line"||take=="Cloud");
  ((List<Enemy>)round.Enemies).Clear();
  var h=round.Hero;
  h.Pos=new Vector2(dangerous?1.48f:take.EndsWith("Miss")?-6f:-.9f,0);
  bool armor=take.EndsWith("Stand")||take=="Sheath";
  Role role=dangerous?(Role)int.Parse(row[1]):armor?Role.Helio:Role.Skater;
  bool centre=k=="ZeroRing"||k=="AnchorSlam"||k=="SurgeFlood"||k=="SurgeRoll"||k=="Quake";
  float at=dangerous?(centre?0:k=="Hammer"?-.4f:k=="Rush"?-1.3f:k=="Wave"||k=="TwinWave"||k=="HelioRoll"?-6.85f:-4f):.78f;
  if(k=="RinMiss")at=5.5f;
  if(k=="Sweep")at=3.29f;
  if(k=="JabSlide")at=2.48f;
  if(k=="Charge"||k=="Swing"){at=5.65f;h.Pos=new Vector2(at-1.71f,0);}
  e=round.Spawn(role,900,at,0,420);
  if(take=="Blade"||take=="Drive")round.Spawn(Role.Skater,600,1.41f,take=="Blade"?1.39f:0,400);
  if(take=="Encore"||take=="Return"||take=="Double")e.Hp=360;
  if(k=="ZeroMute"||k=="ZeroCrash")e.Form=ZeroForm.Crown;
  if(armor)e.Poise=400;
  if(take=="Sweep")h.Weapon=Weapon.Gun;
  h.Face=dangerous?-1:1;
  view=new StageView();
  round.Sounded+=ev=>{
   events.WriteLine(string.Join("\t",take,f,round.Frame,ev.Kind,ev.Move,ev.Actor.Role,ev.Hazard,ev.Record,ev.At.x,ev.At.y,ev.Height,ev.Contact.x,ev.Contact.y,ev.Contact.z,e.Hp,e.Poise,e.Broken,ev.PerfectCharge));
   view.Play(ev,round);
  };
  if(dangerous){
   int cast=int.Parse(row[2]);n=cast+int.Parse(row[3])+21;
   if(k=="ZeroMute"||take=="Encore"||take=="Double"||take=="Return")n+=88;
   typeof(BattleRound).GetMethod("Warn",BindingFlags.Instance|BindingFlags.NonPublic).Invoke(round,new object[]{e,(Threat)Enum.Parse(typeof(Threat),k),false});
  }else n=take=="Sheath"||take=="Blade"?135:109;
  movie=File.Create(dir+take+".rgb");
 }
 Button Controls(){
  var h=round.Hero;
  if(dangerous){
   if(take=="Hold"&&e.Phase==Phase.Active&&e.Age==7&&stage==0){e.HoldPose(round.Frame,6);stage=1;}
   return Button.None;
  }
  if(take=="BatPlain"||take.StartsWith("Mio")||take.StartsWith("Apai")||take.StartsWith("Rin")){
   if(f==7)return Button.Ultimate;
   if(take.StartsWith("Mio")&&!locked&&round.NinthWindow&&h.Age>=42){locked=true;return Button.Ultimate;}
   return Button.None;
  }
  if(take=="Charge"||take=="Swing"){round.SetHeavyHeld(f>=4&&f<(take=="Charge"?40:54));return f==4?Button.Heavy:Button.None;}
  if(take=="Drive")return f==5?Button.Heavy:Button.None;
  if(take=="Round"||take=="Sweep")return f==4?Button.Slide:f==9?Button.Heavy:Button.None;
  if(take=="Edge14"||take=="Edge30"||take=="Early13"||take=="Late31"||take=="Next12"||take=="Next29"||take=="JabSlide"||take=="FullNote"||take=="NoStrike"){
   if(f==3)return take=="JabSlide"?Button.Slide:Button.Punch;
   if(take=="JabSlide"&&f==7)return Button.Punch;
   int open=take=="NoStrike"?99:take=="Early13"?13:take=="Late31"?31:take=="Edge30"?30:14;
   int next=take=="FullNote"?99:take=="Next12"?12:take=="Next29"?29:take=="Edge30"?28:13;
   if(stage==0&&round.BeatAge==open){stage++;return Button.Kick;}
   if(stage==1&&round.SecondBeat&&round.BeatAge==next){stage++;return take=="JabSlide"?Button.Punch:Button.Kick;}
   return Button.None;
  }
  if(take=="Tempo"||take=="Spin"||take=="Line"){
   if(f==3)return Button.Punch;
   if(round.BeatAge==23&&stage==0){stage++;return Button.Kick;}
   if(round.SecondBeat&&round.BeatAge==20&&stage==1){stage++;return take=="Spin"?Button.Punch:Button.Kick;}
   return Button.None;
  }
  if(take=="Sheath")return f==4?Button.Heavy:f==48?Button.Echo:f==76?Button.Heavy:Button.None;
  if(take=="Pincer")return f==4||f==17||f==30?Button.Punch:f==29?Button.Echo:Button.None;
  if(take=="Alt"||take=="Cloud")return f==3?Button.Punch:f==15?(take=="Alt"?Button.Kick:Button.Punch):f==28?Button.Kick:Button.None;
  if(take=="Blade")return f==4||f==16||f==47||f==59?Button.Punch:f==27||f==70?Button.Echo:f==86?Button.Heavy:Button.None;
  return Button.None;
 }
 void Update(){try{
  var h=round.Hero;var input=Controls();
  round.Tick(Vector2.zero,input);view.Render(round,0);
  var b=new MaterialPropertyBlock();var keys=new List<string>();
  foreach(var sr in GameObject.FindObjectsOfType<SpriteRenderer>()){
   if(!sr.enabled||!sr.sprite||!sr.TryGetComponent<Animation>(out var anim)||!anim.clip||sr.name.StartsWith("Shadow"))continue;
   sr.GetPropertyBlock(b);string name=sr.name.Replace("(Clone)","");keys.Add(name);
   images.WriteLine(string.Join("\t",take,f,name,sr.transform.position.x,sr.transform.position.y,sr.flipX,sr.sortingOrder,b.GetFloat("_CelX"),b.GetFloat("_CelY"),b.GetFloat("_Exposure"),sr.color.a));
  }
  log.WriteLine(string.Join("\t",take,f,round.Frame,h.Move,h.Age,h.Held(round.Frame),h.Hp,h.Pos.x,h.Z,e.Phase,e.Threat,e.Age,e.Held(round.Frame),e.Hp,e.Pos.x,e.Z,e.Edge,round.BeatAge,round.NinthLocked,e.Second,string.Join(",",keys)));
  lens.Render();RenderTexture.active=target;photo.ReadPixels(new Rect(0,0,1280,720),0,0,false);photo.Apply();var raw=photo.GetRawTextureData();movie.Write(raw,0,raw.Length);RenderTexture.active=null;
  total++;if(++f==n)Next();
 }catch(Exception x){Fail(x);}}
 void Fail(Exception x){Debug.LogException(x);movie?.Close();log?.Close();events?.Close();images?.Close();enabled=false;EditorApplication.Exit(3);}
}
#endif

