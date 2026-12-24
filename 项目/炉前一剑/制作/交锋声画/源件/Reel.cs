// Standalone visual calibration with the host project's temporary artwork, outside the game.
#if UNITY_EDITOR
using System;
using System.IO;
using UnityEngine;
using UnityEditor;
using Starter.Duel;
using System.Collections.Generic;
using System.Linq;
using System.Globalization;
public sealed class Reel:MonoBehaviour {
 const string path="Assets/Game/Art/ForgeFeedback/";
 static string folder=Path.GetFullPath("../Play/");
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
 static void Install(){if(File.Exists("../owner.txt"))new GameObject("Isolated meter").AddComponent<Reel>();}
 ForgeStage stage;
 Fighter p,b;
 SteelFighter A,B;
 GameObject flame,wakeA,wakeB;
 Camera cam;Texture2D tex;RenderTexture rt;
 int f=-1;string rows="frame,clock,fx,emitP,emitB,pointsP,pointsB,flames,rootErrorMM,tipErrorMM,x0,y0,x1,y1\n";
 public GameObject Make(string n,Vector3 point,bool active=true){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(path+"Fx"+n+".prefab");
  if(!prefab)throw new Exception("No "+n);
  var g=Instantiate(prefab,point,Quaternion.identity);
  int seed=539;
  foreach(var ps in g.GetComponentsInChildren<ParticleSystem>()){
   ps.Stop(false,ParticleSystemStopBehavior.StopEmittingAndClear);ps.useAutoRandomSeed=false;ps.randomSeed=(uint)seed++;
   ps.Play(false);
  }
  if(g.TryGetComponent<AudioSource>(out var a)){
   Debug.Log("FORGE "+n+" t="+f+" "+a.clip.name+" "+a.clip.loadState+" awake "+a.playOnAwake);
   Destroy(g,1.3f);
  }
  g.SetActive(active);return g;
 }
 void Start(){
  Directory.CreateDirectory(folder);Time.captureFramerate=60;Application.runInBackground=true;
  cam=new GameObject("Near side").AddComponent<Camera>();cam.enabled=false;cam.gameObject.AddComponent<AudioListener>();
  rt=new RenderTexture(1280,720,24);rt.antiAliasing=2;cam.targetTexture=rt;cam.allowHDR=false;
  tex=new Texture2D(1280,720,TextureFormat.RGB24,false);
  stage=new ForgeStage(transform);p=new Fighter(false,100);b=new Fighter(true,240);
  var arena=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/ForgeArena/ForgeArena.prefab");
  if(arena){
   foreach(Transform old in stage.Root)old.gameObject.SetActive(false);
   Instantiate(arena,Vector3.zero,Quaternion.identity);RenderSettings.skybox=null;
   RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;
   RenderSettings.ambientLight=new Color(.35f,.39f,.48f);
   Debug.Log("FORGE arena loaded");
  }
  A=new SteelFighter(stage,false);B=new SteelFighter(stage,true);
  p.Position=Vector3.back*1.035f;b.Position=-p.Position;
  flame=Make("BladeFire",Vector3.zero,false);wakeA=Make("Swing",Vector3.zero,false);wakeB=Make("Swing",Vector3.zero,false);
  foreach(var w in new[]{wakeA,wakeB})foreach(var tr in w.GetComponentsInChildren<TrailRenderer>(true)){tr.emitting=false;tr.Clear();}
  float gap=Vector3.Distance(p.Position,b.Position),close=Mathf.InverseLerp(4,1.3f,gap);
  float yaw=Mathf.Lerp(64,26,Mathf.InverseLerp(1.38f,5.8f,gap));
  var forward=Quaternion.AngleAxis(-yaw,Vector3.up)*Vector3.forward;
  var eye=-forward*(4.25f+gap*.505f)+Vector3.up*(2.04f+.45f*close+.085f*gap);
  cam.fieldOfView=37+close*5;cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(Vector3.up*(1.02f+.18f*close)-eye));
  Debug.Log("FORGE fov "+cam.fieldOfView+" pos "+eye);
 }
 static Vector3 Edge(SteelFighter a)=>Vector3.MoveTowards(a.Grip,a.Tip,.20f);
 static void Track(GameObject g,SteelFighter a){
  var from=Edge(a);var dir=a.Tip-from;
  g.transform.SetPositionAndRotation(from,Quaternion.LookRotation(dir));
  g.transform.localScale=new Vector3(1,1,dir.magnitude);
 }
 static void Wake(GameObject g,SteelFighter a,bool going){
  Track(g,a);
  if(!g.activeSelf)g.SetActive(true);
  foreach(var tr in g.GetComponentsInChildren<TrailRenderer>()){
   if(going&&!tr.emitting)tr.Clear();tr.emitting=going;
  }
 }
 static Vector3 Near(SteelFighter a,SteelFighter b){
  float best=1e6f;var at=Vector3.zero;
  for(int u=0;u<=40;u++)for(int v=0;v<=40;v++){
   var x=Vector3.Lerp(Edge(a),a.Tip,u/40f);var y=Vector3.Lerp(Edge(b),b.Tip,v/40f);
   float d=(x-y).magnitude;if(d<best){best=d;at=(x+y)*.5f;}
  }
  Debug.Log("FORGE nearest mm "+best*1000);return at;
 }
 static void Pose(Fighter q,Move m,float age=0){
  q.Set(m);q.Age=Mathf.RoundToInt(1000*Mathf.Max(age,0));
 }
 void Update(){
  f++;float t=f/60f-(f<51?.008f:0);
  if(t<.87f)Pose(p,Move.Guard);else if(t<1.16f)Pose(p,Move.Ready);
  else if(t<1.735f)Pose(p,Move.Slash,t-1.16f);
  else if(t<2.435f)Pose(p,Move.Return,t-1.735f);
  else if(t<2.78f)Pose(p,Move.Ready);
  else if(t<3.355f)Pose(p,Move.Slash,t-2.78f);
  else Pose(p,Move.Ready);
  if(t<.37f)Pose(b,Move.PairOne,t+.5f);
  else if(t<.85f)Pose(b,Move.PairTwo,t-.37f);
  else if(t<1.24f)Pose(b,Move.Recover,t-.85f);
  else if(t<1.66f)Pose(b,Move.Guard);
  else if(t<1.967f)Pose(b,Move.Ready);
  else if(t<3.03f)Pose(b,Move.Broken,t-1.967f);else Pose(b,Move.Dead);
  if(f==11||f==47)A.Impact(Cue.Parry);
  if(f==85)B.Impact(Cue.Block);
  if(f==118)B.Impact(Cue.Break);
  A.Pose(p,false,Time.deltaTime);B.Pose(b,false,Time.deltaTime);
  bool hot=f>=60&&f<118;if(f<262){Track(flame,A);flame.SetActive(hot);}
  if(f<262){Wake(wakeA,A,p.Swinging);Wake(wakeB,B,b.Swinging);}
  if(f==11||f==47)Make("Parry",Near(A,B));
  if(f==60)Make("Ignite",Vector3.Lerp(Edge(A),A.Tip,.53f));
  if(f==85){var pt=Near(A,B);Make("Block",pt);Make("FireHit",pt);}
  if(f==118){var pt=Vector3.Lerp(Edge(A),A.Tip,.9f);Make("Cut",pt);Make("FireHit",pt);Make("Break",pt);}
  if(f==182)Make("Finish",Vector3.Lerp(Edge(A),A.Tip,.89f));
  // Separate reset / held guard / empty swing / deliberate stop / tip-to-ground sequence.
  if(f>=262){
   B.Reset();b.Position=Vector3.forward*1.35f;p.Position=Vector3.back*1.6f;
   Pose(p,f<284?Move.Guard:f<310?Move.Slash:Move.Ready,(f-284)/60f);
   Pose(b,f<315?Move.Guard:f<339?Move.Pursuit:Move.Crush,f<339?.47f+(f-315)/60f:.70f+(f-339)/60f);
   B.Pose(b,false,1/60f);A.Pose(p,false,1/60f);
   Track(flame,A);flame.SetActive(f<311);
   Wake(wakeA,A,p.Swinging);Wake(wakeB,B,b.Swinging);
   if(f==262)Make("Ignite",Vector3.Lerp(Edge(A),A.Tip,.55f));
   if(f==273)Make("Block",Edge(A));
   if(f==310)foreach(var tr in wakeA.GetComponentsInChildren<TrailRenderer>())tr.Clear();
   if(f==315)Make("Step",b.Position+new Vector3(.16f,.046f,.021f));
   if(f>=370&&f<=379)Debug.Log("FORGE tip"+f+" "+B.Tip);
   if(f==374){
    var d=B.Tip-B.Grip;
    Vector3 pt=B.Tip.y>0?B.Tip:B.Grip-d*(B.Grip.y/d.y);
    pt.y=.034f;Make("CrushGround",pt);
   }
  }
 }
 void Shot(string key){
  cam.Render();RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply(false);RenderTexture.active=null;
  File.WriteAllBytes(Path.Combine(folder,key+".jpg"),tex.EncodeToJPG(94));
 }
 void LateUpdate(){
  var a=wakeA.GetComponentsInChildren<TrailRenderer>();var z=wakeB.GetComponentsInChildren<TrailRenderer>();
  var tip=flame.transform.TransformPoint(Vector3.forward);var from=Edge(A);
  var x=cam.WorldToScreenPoint(from);var y=cam.WorldToScreenPoint(A.Tip);
  rows+=FormattableString.Invariant($"{f},{f/60f:0.0000},{flame.activeSelf},{p.Swinging},{b.Swinging},{a.Sum(r=>r.positionCount)},{z.Sum(r=>r.positionCount)},{flame.GetComponentsInChildren<ParticleSystem>(true).Sum(s=>s.particleCount)},{1000*Vector3.Distance(flame.transform.position,from):F4},{1000*Vector3.Distance(tip,A.Tip):F4},{x.x:F1},{720-x.y:F1},{y.x:F1},{720-y.y:F1}\n");
  Shot(f.ToString("D3"));
  if(f==14||f==86||f==121||f==318||f==376||f==379){
   var all=FindObjectsOfType<ParticleSystemRenderer>().Select(r=>r.sharedMaterial).Where(mat=>mat&&mat.HasProperty("_InvFade")).Distinct().ToArray();
   var prior=all.Select(ma=>ma.GetFloat("_InvFade")).ToArray();
   for(int i=0;i<all.Length;i++)all[i].SetFloat("_InvFade",1);
   Shot("Soft"+f);
   for(int i=0;i<all.Length;i++)all[i].SetFloat("_InvFade",prior[i]);
  }
  if(f==375||f==379||f==386){
   foreach(var ps in FindObjectsOfType<ParticleSystem>().Where(p0=>p0.gameObject.transform.parent.name=="FxCrushGround(Clone)")){
    var values=new ParticleSystem.Particle[80];int ct=ps.GetParticles(values);
    if(ct>0)Debug.Log("FORGE ground "+f+" "+ps.name+" "+ct+" "+values[0].position+" "+values[0].velocity+" minY "+values.Take(ct).Min(w=>w.position.y)+" maxY "+values.Take(ct).Max(w=>w.position.y));
   }
  }
  if(f==268||f==299||f==335||f==362||f==381){
   Shot("Recheck"+f);
  }
  if(f==121||f==49){
   var active=FindObjectsOfType<ParticleSystemRenderer>().Where(r=>r.name=="Broken circle"||r.name=="Rend"||r.name=="Spall light"||r.name=="White steel"||r.name=="Quench"||r.name=="Incandescence").ToArray();
   var pivots=active.Select(a0=>a0.pivot).ToArray();
   for(int i=0;i<active.Length;i++)active[i].pivot=Vector3.forward*.16f;
   Shot("Forward"+f);
   for(int i=0;i<active.Length;i++)active[i].pivot=Vector3.back*.16f;
   Shot("Back"+f);
   for(int i=0;i<active.Length;i++)active[i].pivot=pivots[i];
  }
  if(f==67||f==87){
   Vector3 e=cam.transform.position;Quaternion q=cam.transform.rotation;
   foreach(int angle in new[]{-42,68}){
    var yaw=Quaternion.Euler(0,angle,0);
    cam.transform.SetPositionAndRotation(yaw*e,yaw*q); Shot("Side"+angle+"_"+f);
   }
   cam.transform.SetPositionAndRotation(e,q);
  }
  if(f==74||f==84||f==87||f==96||f==117){
   var fire=flame.GetComponentsInChildren<Renderer>();
   foreach(var r in fire)r.enabled=false;Shot("Wake"+f);
   foreach(var r in a)r.enabled=false;Shot("Bare"+f);
   foreach(var r in fire)r.enabled=true;Shot("Fire"+f);
   foreach(var r in a)r.enabled=true;
  }
  if(f>=392){File.WriteAllText(Path.Combine(folder,"Track.csv"),rows);Debug.Log("FORGE play complete");EditorApplication.Exit(0);}
 }
}
#endif
