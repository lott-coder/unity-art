// Temporary isolated proof. No validation components are serialized into the delivery.
using System.IO;
using UnityEditor;
using UnityEngine;
using System.Linq;
using System;
using Obj=UnityEngine.Object;
public static class Lens {
 public static string proof=Path.GetFullPath("../proof");
 static Camera cam;
 static Texture2D pic;
 static RenderTexture rt;
 public static string[] effects={"Cut","Block","Parry","Break","Ignite","FireHit","Finish","Step","CrushGround","BladeFire","Swing"};
 public static GameObject Load(string key){
  var asset=AssetDatabase.LoadAssetAtPath<GameObject>(Temper.Root+"Fx"+key+".prefab");
  if(!asset)throw new Exception("Missing "+key);
  var o=Obj.Instantiate(asset); o.name=key;
  int i=539;
  foreach(var a in o.GetComponentsInChildren<AudioSource>())a.mute=true;
  foreach(var ps in o.GetComponentsInChildren<ParticleSystem>()){
   ps.Stop(false,ParticleSystemStopBehavior.StopEmittingAndClear);
   ps.useAutoRandomSeed=false;ps.randomSeed=(uint)i++;
  }
  return o;
 }
 static void Sim(GameObject o,float sec,bool reset=true){
  foreach(var p in o.GetComponentsInChildren<ParticleSystem>()){
   float remaining=sec;bool first=reset;
   while(remaining>0.00001f){float dt=Mathf.Min(remaining,1f/120);p.Simulate(dt,false,first,false);remaining-=dt;first=false;}
  }
 }
 static void Init(){
  Directory.CreateDirectory(proof);
  UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);
  cam=new GameObject("Meter").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color32(30,43,57,255);
  cam.nearClipPlane=.05f;cam.farClipPlane=130;cam.enabled=false;cam.allowHDR=false;
  rt=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32);rt.antiAliasing=2;cam.targetTexture=rt;
  pic=new Texture2D(1920,1080,TextureFormat.RGB24,false);
 }
 static void Meter(Vector3 at,float distance=5.29f,float angle=42){
  cam.fieldOfView=angle;
  cam.transform.SetPositionAndRotation(at+new Vector3(0,0,-distance),Quaternion.identity);
 }
 static void Shot(string key,bool crop=true){
  cam.Render();var prev=RenderTexture.active;RenderTexture.active=rt;
  pic.ReadPixels(new Rect(0,0,1920,1080),0,0);pic.Apply(false);
  RenderTexture.active=prev;
  if(crop){
   var p=new Texture2D(600,464,TextureFormat.RGB24,false);
   p.SetPixels(pic.GetPixels(660,308,600,464));p.Apply(false);
   File.WriteAllBytes(Path.Combine(proof,key+".png"),p.EncodeToPNG());Obj.DestroyImmediate(p);
  }else File.WriteAllBytes(Path.Combine(proof,key+".png"),pic.EncodeToPNG());
 }
 static void Clean(){cam.targetTexture=null;rt.Release();Obj.DestroyImmediate(rt);Obj.DestroyImmediate(pic);Obj.DestroyImmediate(cam.gameObject);}
 public static void Live(){
  UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);
  EditorApplication.EnterPlaymode();
 }
 public static void Check(){
  Init();Meter(Vector3.zero);
  Debug.Log("FORGE "+Application.unityVersion+" "+SystemInfo.graphicsDeviceName+" "+QualitySettings.activeColorSpace);
  foreach(string n in effects) {
   var g=Load(n);
   foreach(var r in g.GetComponentsInChildren<Renderer>())
    if(!r.sharedMaterial||!r.sharedMaterial.mainTexture||!r.sharedMaterial.shader.isSupported)throw new Exception(n);
   var a=g.GetComponent<AudioSource>();
   if(n!="Swing"&&n!="BladeFire" &&(!a||!a.clip||!a.playOnAwake||a.clip.channels!=1||a.clip.frequency!=48000))throw new Exception("audio "+n);
   if(n=="Swing"){Obj.DestroyImmediate(g); continue;}
   if(n=="BladeFire"){
    g.transform.SetPositionAndRotation(new Vector3(-.48f,-.27f,0),Quaternion.LookRotation(new Vector3(.85f,.53f,.1f)));g.transform.localScale=new Vector3(1,1,1.12f);
   }
   foreach(int t in new int[]{16,47,91,148,230,530,810}){
    Sim(g,t*.001f);
    Shot(n+t);
    if(t==810&&n!="BladeFire"&&g.GetComponentsInChildren<ParticleSystem>().Any(z=>z.particleCount!=0))throw new Exception("residual "+n);
   }
   Debug.Log("FORGE "+n+" "+g.GetComponentsInChildren<Renderer>().Length+" meshes; "+(a?a.clip.samples:0)+" samples");
   Obj.DestroyImmediate(g);
  }
  var layers=new[]{"Block","FireHit","Break"}.Select(Load).ToArray();
  foreach(int t in new int[]{16,47,91,148,230,530}){foreach(var o in layers)Sim(o,t*.001f);Shot("Stack"+t);}
  foreach(var o in layers)Obj.DestroyImmediate(o);
  Clean();Debug.Log("FORGE proof ready");
 }
}

