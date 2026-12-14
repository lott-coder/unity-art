using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Obj=UnityEngine.Object;
public static class TSCheck {
 const string D="Assets/SpringCast/",P="Assets/Resources/SpringCast/",W=@"D:\DevelopTools\Unity资深美术\项目\驮春记\制作\人物与信物\",V=@"C:\Users\Administrator\AppData\Local\CodexBlenderMCP\sessions\01a272f5-b263-77b3-88e6-301f7b0269c2\tmp\";
 static Scene sc; static Camera cam; static RenderTexture target;static Texture2D pix;static string log;static GameObject inst;static Animator actor;
 static void Say(string s){log+=s+"\n";File.WriteAllText(W+"Readback.txt",log);}
 static void Assert(bool pass,string msg){if(!pass)throw new Exception(msg);}
 static Transform bone(string name){return inst.GetComponentsInChildren<Transform>(true).First(x=>x.name==name);}
 static void pose(string state,float p){
  int id=Animator.StringToHash("Base Layer."+state);
  Assert(actor.HasState(0,id),"Missing "+state);
  actor.Play(id,0,p);actor.Update(0);
 }
 public static void Assemble(){
  Say(Application.dataPath+" "+Application.unityVersion+" "+SystemInfo.graphicsDeviceName);
  sc=EditorSceneManager.NewPreviewScene();var go=new GameObject("Inspection");SceneManager.MoveGameObjectToScene(go,sc);cam=go.AddComponent<Camera>();cam.scene=sc;cam.enabled=false;cam.nearClipPlane=.025f;cam.farClipPlane=35;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.155f,.228f,.263f);cam.allowHDR=false;
  target=new RenderTexture(640,640,24);target.antiAliasing=2;cam.targetTexture=target;pix=new Texture2D(640,640,TextureFormat.RGB24,false);
  foreach(int j in new int[]{0,1,2,3,4,5}){
   var l=new GameObject("Key");SceneManager.MoveGameObjectToScene(l,sc);var sun=l.AddComponent<Light>();sun.type=LightType.Directional;sun.intensity=new[]{1.15f,.97f,.56f,.32f,.61f,.29f}[j];l.transform.rotation=Quaternion.Euler(new[]{29,32,18,-49,20,-18}[j],new[]{-24,211,137,197,35,15}[j],0);
  }
  try{
   foreach(string n in new[]{"Qinghe","Aling","Lipo","Shuo","ChippedBowl","SwallowKite","BrassAstrolabe"})Make(n);
   Say("FINISHED "+serial);
  } finally{cam.targetTexture=null;RenderTexture.active=null;Obj.DestroyImmediate(pix);Obj.DestroyImmediate(target);EditorSceneManager.ClosePreviewScene(sc);}
 }
 static int serial;
 static void Make(string n){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(P+n+".prefab");
  Assert(prefab&&prefab.transform.localRotation==Quaternion.identity&&prefab.transform.localScale==Vector3.one,n);
  inst=Obj.Instantiate(prefab);SceneManager.MoveGameObjectToScene(inst,sc);
  var renderers=inst.GetComponentsInChildren<Renderer>(true);
  foreach(var r in renderers){
   Assert(r.sharedMaterials.All(m=>m&&m.mainTexture),r.name);
   if(r is SkinnedMeshRenderer)Assert(((SkinnedMeshRenderer)r).bones.All(b=>b),r.name+" missing bones");
  }
  Say(n+" renderers="+renderers.Length);
  actor=inst.GetComponent<Animator>();
  if(actor){
   actor.cullingMode=AnimatorCullingMode.AlwaysAnimate;actor.Rebind();actor.Update(0);actor.speed=0;
   var ctrl=actor.runtimeAnimatorController as AnimatorController;
   foreach(var s in ctrl.layers[0].stateMachine.states){
    string a=s.state.name;
    var clip=(AnimationClip)s.state.motion;Assert(clip&&actor.avatar&&actor.avatar.isValid,a+" avatar");
    pose(a,a=="Down"?.991f:.5f);
    Say(a+" | "+clip.length.ToString("F3")+" | "+clip.isLooping+" | hand "+bone("Hand.R").position.ToString("F3")+" | visible "+string.Join("/",renderers.Where(r=>r.gameObject.activeSelf&&(r.name.StartsWith("HandProp")||r.name=="Sprout"||r.name=="Offering"||r.name=="SeedCarried")).Select(r=>r.name)));
    if(a=="ReturnSeed")pose(a,.75f);
    Pic(n+"_"+a,161,9,2.22f,new Vector3(0,.96f,0));
   }
   if(n=="Qinghe"){
    var seed=inst.transform.Find("SeedCarried").gameObject;seed.SetActive(true);
    pose("Run",.32f);seed.SetActive(true);Pic("Carried",0,28,2.5f,Vector3.up*.96f);seed.SetActive(false);
    pose("Run",.32f);seed.SetActive(false);Pic("Planted",0,28,2.5f,Vector3.up*.96f);
    pose("Run",.27f);seed.SetActive(true);Pic("GameRun",0,28,6.3f,Vector3.up*.96f);
    pose("Run",.27f);seed.SetActive(false);Pic("GameEmpty",0,28,6.3f,Vector3.up*.96f);
    foreach(string side in new[]{"DodgeL","DodgeR"}){
     float dir=side=="DodgeL"?-1:1;
     for(int j=0;j<4;j++){
      bool recall=j>=2;
      inst.transform.position=Vector3.right*dir*(j==0?.8f:1.6f);
      pose(recall?"Recall":side,new[]{.43f,.93f,.28f,.66f}[j]);
      seed.SetActive(false);Pic("Game"+side+j,0,33,7.6f,Vector3.up*.96f);
     }
    }
    inst.transform.position=Vector3.zero;
    pose("DodgeL",.93f);pose("Recall",.28f);Say("DodgeL->Recall root "+inst.transform.position+" seed "+seed.activeSelf);
    pose("Drink",.51f);pose("Hit",.14f);Say("Drink->Hit bowl="+bone("HandProp").gameObject.activeSelf);
    pose("ReturnSeed",.74f);Pic("Palm",101,4,.55f,new Vector3(.02f,1.165f,.49f));Pic("Portrait",207,9,1.14f,new Vector3(0,1.24f,.25f));pose("ReturnSeed",.99f);Say("Offer end "+seed.activeSelf+" / "+bone("Offering").gameObject.activeSelf);
    foreach(var a in new[]{"Walk","Run","Down"}){
     var ankle=bone("Boot.R");int N=a=="Walk"?30:a=="Down"?35:14;
     for(int k=0;k<=N;k++){
      pose(a,(float)k/N);var m=new Mesh();var r=inst.GetComponentsInChildren<SkinnedMeshRenderer>().First(x=>x.name=="TravelWear");r.BakeMesh(m);m.RecalculateBounds();Say(a+" "+k+" R "+ankle.position.ToString("F4")+" min "+m.vertices.Min(v=>r.transform.TransformPoint(v).y).ToString("F4")+" hip "+bone("Hips").position.y.ToString("F4"));Obj.DestroyImmediate(m);
     }
    }
   }
   if(File.Exists(W+"capture.flag")){
    foreach(string a in (n=="Qinghe"?new[]{"Idle","Walk","Run","Run","Run","TurnL","TurnR","Brush1","Brush2","Brush3","DodgeL","Recall","DropSeed","DodgeR","Recall","Drink","Hit","PickUp","Plant","Talk","Victory","ReturnSeed","Down"}:new[]{"Idle","Talk",n=="Aling"?"UseKite":n=="Lipo"?"UseBowl":"UseAstrolabe"})){
     var clip=(AnimationClip)ctrl.layers[0].stateMachine.states.First(s=>s.state.name==a).state.motion;
     int count=Mathf.RoundToInt(clip.length*30);
     bool rear=a.StartsWith("Dodge")||a=="Recall"||a=="Run"||a=="DropSeed";
     if(n=="Qinghe")bone("SeedCarried").gameObject.SetActive(!a.StartsWith("Dodge")&&a!="Recall"&&a!="DropSeed");
     Say("VIDEO "+serial+" "+n+" "+a);
     for(int f=0;f<count;f++){
      pose(a,(float)f/count);if(n=="Qinghe"&&a!="ReturnSeed")bone("SeedCarried").gameObject.SetActive(!a.StartsWith("Dodge")&&a!="Recall"&&a!="DropSeed");
      if(a=="ReturnSeed")Pic("",201,8,1.58f,new Vector3(0,1.13f,.18f));
      else Pic("",rear?0:a=="Walk"?83:156,rear?28:10,rear?2.66f:2.31f,Vector3.up*.95f);
     }
    }
   }
  }else Pic(n,160,25,n=="SwallowKite"?.9f:n=="ChippedBowl"?.31f:.49f,renderers[0].bounds.center);
  Obj.DestroyImmediate(inst);
 }
 static void Pic(string id,float angle,float tilt,float size,Vector3 at){
  var rot=Quaternion.Euler(tilt,angle,0);cam.transform.SetPositionAndRotation(at-rot*Vector3.forward*(size*2.25f),rot);cam.fieldOfView=25;
  if(id.StartsWith("Game")){cam.fieldOfView=54;cam.transform.position=at-rot*Vector3.forward*size;}
  var sk=inst.GetComponentsInChildren<SkinnedMeshRenderer>();var meshes=new List<Mesh>();var objs=new List<GameObject>();
  foreach(var s in sk){
   var mesh=new Mesh();s.BakeMesh(mesh);meshes.Add(mesh);var go=new GameObject("Snapshot");SceneManager.MoveGameObjectToScene(go,sc);go.transform.SetPositionAndRotation(s.transform.position,s.transform.rotation);
   go.transform.localScale=s.transform.lossyScale;go.AddComponent<MeshFilter>().sharedMesh=mesh;go.AddComponent<MeshRenderer>().sharedMaterials=s.sharedMaterials;objs.Add(go);s.enabled=false;
  }
  cam.Render();RenderTexture.active=target;pix.ReadPixels(new Rect(0,0,640,640),0,0);pix.Apply();RenderTexture.active=null;
  if(id!="")File.WriteAllBytes(W+"Unity_"+id+".png",pix.EncodeToPNG());else File.WriteAllBytes(V+"Frame"+(serial++).ToString("D4")+".jpg",pix.EncodeToJPG(94));
  foreach(var s in sk)s.enabled=true;foreach(var x in objs)Obj.DestroyImmediate(x);foreach(var x in meshes)Obj.DestroyImmediate(x);
 }
}

