using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using static UnityEngine.Mathf;
using Obj=UnityEngine.Object;
public static partial class Sample{
 static void GroundAt(string level,Vector3 position){
  var g=Get("Valleys/"+level,-position);foreach(Transform h in g.GetComponentsInChildren<Transform>(true))if(h.name=="Spring")h.gameObject.SetActive(false);
 }
 static void GameView(Vector3 seed,float pitch=28,float yaw=0){
  float w=Min(3.8f,seed.magnitude*.42f);var p=Y*.96f+Vector3.ClampMagnitude(seed*.33f,2);
  View(p-Quaternion.Euler(pitch+7+w*1.6f,yaw,0)*Z*(7.6f+w),p);
 }
 static GameObject Guide(string id,Vector3 from,Vector3 to,float r,float t){
  var delta=to-from;var g=Fx(id,from,t,Atan2(delta.x,delta.z)*Rad2Deg);Shape(g,r,delta.magnitude);
  return g;
 }
 static Vector3 seed=V(-2.74f,0,5.96f);
 static Vector3[] targets={V(-1.53f,0,2.16f),V(-1.41f,0,4.34f),V(1.47f,0,2.29f)};
 static void Cross(float t,bool danger=true,bool reduced=false,bool route=true){
  Hero(O,"Idle",t).transform.Find("SeedCarried").gameObject.SetActive(false);
  if(!reduced)Fx("WarmField",seed,t*.44f);
  if(route)Guide("RecallGuide",seed,O,.85f,t);
  foreach(var p in targets){
   Enemy(p,"Hantuan","Idle",t);
   if(p.x<0){var icon=Fx("PreviewMark",p+Y*1.59f,t);icon.transform.rotation=cam.transform.rotation;Fx("PreviewFoot",p,t);}
  }
  if(danger){
    var e=V(3.66f,0,3.37f);Enemy(e,"Keguan","Charge_Lock",t,-90);
    Guide("Path_Lock",e,e-X*6.7f,.92f,t);
  }
 }
 static void Warnings(string mode){
  Floor(.49f);
  Guide("Path_"+mode,V(-7,0,-1.93f),V(-4.56f,0,1.56f),.78f,.41f);
  var d=Fx("Ice_"+mode,V(-2.54f,0,.32f),.41f);
  var g=Fx("Shock_"+mode,V(1.4f,0,0),.41f);g.transform.localScale=U*(2.12f/3.85f);
  var f=Fx("Freeze_"+mode,V(6.65f,0,.35f),.41f);
  f.transform.localScale=V(1.32f/5.4f,1,1.32f/5.4f);Arena(f,V(6.06f,0,0),2.53f,V(6.65f,0,.35f),1.32f);
  View(V(0,12,-6),O);cam.orthographic=true;cam.orthographicSize=2.91f;Snap("Warnings"+mode);Clear();
 }
 static void DryRun(){
  LightBox();Proof();Size(1920,1080);GameView(seed);
  GroundAt("Xingxibu",V(3,0,31));Cross(.61f);
  Snap("InBattle");Clear();
  GroundAt("Xingxibu",V(3,0,31));Cross(.61f,false);Snap("Quiet");Clear();
  GroundAt("Xingxibu",V(3,0,31));Cross(.61f,true,true);Snap("Less");Clear();
  GroundAt("Xingxibu",V(3,0,31));Cross(.61f,true,false,false);Snap("Solo");Clear();
  Size(1776,544);foreach(var mode in new[]{"Track","Lock","Strike"})Warnings(mode);
  Size(1280,720);
  var pos=V(4.22f,0,4.52f);
  GroundAt("Dongxingtai",V(-3,23,140));Enemy(pos,"Shuangguan","FrostRing_Lock",.47f,212);Hero(O,"Idle");
  var ice=Fx("Freeze_Lock",pos,.61f);ice.transform.localScale=V(5.04f/5.4f,1,5.04f/5.4f);Arena(ice,V(0,0,3),10.5f,pos,5.04f);GameView(pos,38,22);Snap("Haven");Clear();
  Floor(.27f);var ring=Fx("Freeze_Lock",X*8.36f,.49f);ring.transform.localScale=V(5.04f/5.4f,1,5.04f/5.4f);Arena(ring,O,10.5f,X*8.36f,5.04f);
  View(V(0,23,-.04f),O);cam.orthographic=true;cam.orthographicSize=11.13f;Snap("Boundary");Clear();
  for(int stage=1;stage<=3;stage++){
   GroundAt("Xingxibu",V(3,0,31));Hero(O,"Brush"+stage,.31f);Fx("Brush"+stage,O,.31f);
   View(V(3.21f,2.19f,4.37f),V(0,.96f,.84f),43);Snap("Brush"+stage);Clear();
  }
  for(int j=0;j<5;j++){
   var action=new[]{"Contact","Peel","Break","Recoat","Purify"}[j];var loc=Z*3.3f;
   GroundAt("Dongxingtai",V(-3,23,140));Hero(O,"Idle");Enemy(loc,"Shuangguan",j<2?"Pounce2_Track":j==2?"Break":j==3?"Wake":"Idle",.33f);
   Fx(action,j==4?loc:loc+Y*1.72f-Z*1.37f,j==2?.25f:j==3?.43f:j==4?.49f:.23f);
   if(j<2)Guide("Path_Track",loc,-Z*2.3f,1.18f,.33f);
   GameView(O,22,17);Snap(action);Clear();
  }
  Offer(3.06f);Snap("InHand");Clear();Offer(3.08f);Snap("InFlight");Clear();Offer(3.68f);Snap("Above");Clear();
  Town(5.62f);Snap("Awake");Clear();
  foreach(string asset in new[]{"Dodge","Drink","Pickup","SeedReady","VeinReturn","Plant","RootBridge","Recall"}){
   Floor(.24f);Fx(asset,O,.44f);if(asset=="RootBridge")View(V(4,5,-2),Z*3.5f);else if(asset=="VeinReturn")View(V(2,2,5),Y*1.84f);else View(V(1.4f,1.75f,-2),Y*.41f);Snap(asset);Clear();
  }
  Validate();
 }
 public static void Check(){Loom.Make();DryRun();}
 public static void Again(){DryRun();}
 static void Offer(float t){
  var p=V(.28f,.03f,-2.24f);
  var a=Hero(p,"ReturnSeed",Min(1,t/3.2f));var bone=a.GetComponentsInChildren<Transform>(true).First(h=>h.name=="FinalSeed");
  if(t>=.8f&&t<92/30f)Fx("OfferingAura",bone.position,(t-.8f)/(68/30f));
  if(t>=92/30f)Fx("OfferingRise",p,(t-92/30f)/1.04f);
  View(p+V(.86f,1.58f,1.19f),p+V(.02f,1.24f+Max(t-3.08f,0)*1.48f,.39f),37);
 }
 static void Town(float t){
  var a=Get("SpringTown/ManmanTown",O);var g=a.transform;
  var motion=a.GetComponent<Animation>().GetClip("EndingTravel");motion.SampleAnimation(a,t);
  var lift=g.Find("Caravan/Lift");
  for(int j=1;j<=3;j++){
   lift.Find("Town/Apricot/Blossom"+j).gameObject.SetActive(true);lift.Find("Town/Apricot/Hoar"+j).gameObject.SetActive(false);
  }
  View(g.Find("Cues/Lift").position,lift.position+V(0,-7.3f,4),46);
  Fx("ManmanBloom",lift.position-Z*1.9f,(t-3.88f)/3.48f);
 }
 static void Validate(){
  var lines=new List<string>();int count=0;
  foreach(var path in Directory.GetFiles("Assets/Resources/SpringFX","*.prefab")){
   var key=Path.GetFileNameWithoutExtension(path);
   var g=Fx(key,O);var clip=g.GetComponent<Animation>().clip;var binds=AnimationUtility.GetCurveBindings(clip);
   foreach(var b in binds)if(!g.transform.Find(b.path))throw new System.Exception("lost binding "+key+" "+b.path);
   foreach(var m in g.GetComponentsInChildren<MeshFilter>()){
    var mr=m.GetComponent<MeshRenderer>();if(!m.sharedMesh||mr.sharedMaterials.Length!=m.sharedMesh.subMeshCount)throw new System.Exception(key);
    if(mr.sharedMaterials.Any(mat=>!mat||!mat.mainTexture||!mat.shader||!mat.shader.isSupported||ShaderUtil.ShaderHasError(mat.shader)))throw new System.Exception("material "+key);
   }
   foreach(float q in new[]{0f,.14f,.31f,.5f,.79f,.99f,1f,.31f}){
    clip.SampleAnimation(g,q*clip.length);foreach(var v in g.GetComponentsInChildren<Transform>())if(float.IsNaN(v.position.sqrMagnitude+v.lossyScale.sqrMagnitude))throw new System.Exception("bad TRS "+key);
   }
   string[] deps=AssetDatabase.GetDependencies(path.Replace('\\','/'));
   lines.Add(key+" "+clip.length.ToString("F5")+" "+clip.wrapMode+" "+binds.Length+" "+deps.Length);count++;Clear();
  }
  File.WriteAllLines("audit.txt",lines);Debug.Log("PASS ASSETS "+count);
 }
}
