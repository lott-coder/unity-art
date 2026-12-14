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
 const string D="Assets/SpringCast/",P="Assets/Resources/SpringCast/",W=@"D:\DevelopTools\Unity资深美术\项目\驮春记\制作\人物与信物\复核\倒地返修\",V=@"C:\Users\Administrator\AppData\Local\CodexBlenderMCP\sessions\01a272f5-b263-77b3-88e6-301f7b0269c2\tmp\";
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
   Make("Qinghe");
   Say("FINISHED "+serial);
  } finally{cam.targetTexture=null;RenderTexture.active=null;Obj.DestroyImmediate(pix);Obj.DestroyImmediate(target);EditorSceneManager.ClosePreviewScene(sc);}
 }
 static int serial;
 static float floor(string label, bool verbose=false){
  float lowest=100;string hits="";string lowestName="";
  foreach(var r in inst.GetComponentsInChildren<SkinnedMeshRenderer>()){
   r.BakeMesh(baked);baked.GetVertices(vertices);var m=r.transform.localToWorldMatrix;
   float h=10;
   foreach(var v in vertices)h=Math.Min(h,m.m10*v.x+m.m11*v.y+m.m12*v.z+m.m13);
   if(h<lowest){lowest=h;lowestName=r.name;}
   if(h<.045f)hits+=" "+r.name+"="+(h*1000).ToString("F4");
  }
  if(verbose)Say(label+" floor_mm "+(lowest*1000).ToString("F4")+" "+lowestName+" /"+hits);
  return lowest;
 }
 static Mesh baked=new Mesh();static List<Vector3> vertices=new List<Vector3>(48000);
 static void Make(string n){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(P+n+".prefab");
  inst=Obj.Instantiate(prefab);SceneManager.MoveGameObjectToScene(inst,sc);
  actor=inst.GetComponent<Animator>();actor.cullingMode=AnimatorCullingMode.AlwaysAnimate;actor.Rebind();actor.speed=0;actor.Update(0);
  var bones=inst.GetComponentsInChildren<Transform>(true);
  var idle=new Vector3[bones.Length];var run=new Vector3[bones.Length];
  pose("Idle",0);for(int i=0;i<bones.Length;i++)idle[i]=bones[i].position;
  pose("Run",0);for(int i=0;i<bones.Length;i++)run[i]=bones[i].position;
  var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(D+"Motions/Qinghe_Down.anim");
  Say("Down asset "+a.name+" length="+a.length+" fps="+a.frameRate+" loop="+a.isLooping);
  var ctrl=actor.runtimeAnimatorController as AnimatorController;
  Assert(ctrl.layers[0].stateMachine.states.Any(s=>s.state.name=="Down"&&s.state.motion==a),"Wrong motion");
  
  float all=1,tail=1,held=1;int idx=0;
  for(int f=0;f<=350;f++){
   pose("Down",f/350f);
   float h=floor("frame "+(f*.1f).ToString("F1"),f%10==0||f>338||f<50);
   Assert(Vector3.Distance(inst.transform.position,Vector3.zero)<.000001f,"root drift");
   if(h<all){all=h;idx=f;}
   if(f>=200)tail=Math.Min(h,tail);
   if(f>=280)held=Math.Min(h,held);
  }
  Say("350 intervals min_mm "+(all*1000).ToString("F5")+" at frame "+(idx*.1f)+" | last 15 min_mm "+(tail*1000).ToString("F5")+" | settled min_mm "+(held*1000).ToString("F5"));
  pose("Down",.99f);float live=floor("live 0.99",true);
  Pic("side",90,0,1.68f,new Vector3(0,.311f,0));
  Pic("three",135,24,1.92f,new Vector3(0,.26f,0));
  pose("Down",1);float end=floor("end 1",true);
  if(Application.dataPath.Contains("TSAtelier")){Assert(all>=-.00001f&&live>=0&&end>=0&&held>=0,"Intersection");}
  foreach(var back in new[]{"Idle","Run"}){
   pose("Hit",.45f);pose("Down",.99f);inst.SetActive(false);inst.SetActive(true);
   actor.speed=0;pose(back,0);
   var targetPose=back=="Idle"?idle:run;
   var error=bones.Select((t,i)=>(t.position-targetPose[i]).magnitude).Max();
   Say("Hit -> Down .99 -> disable/enable -> "+back+" max position delta mm="+(1000*error).ToString("F5")+" root="+inst.transform.position);
   Assert(error<.0001f,"reset residue");
  }
  if(!Application.dataPath.Contains("TSAtelier")){
   for(int f=0;f<96;f++){
    string state=f<36?"Down":f<66?"Idle":"Run";float progress=f<36?f/35f:f<66?(f-36)/90f:((f-66)%14)/14f;
    pose(state,progress);Pic("",108,10,2.19f,new Vector3(0,.92f,0));
   }
   Assert(all>=-.00001f&&live>=0&&end>=0&&held>=0,"Intersection");
  }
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
  if(id!="")File.WriteAllBytes(W+"Unity_"+id+".png",pix.EncodeToPNG());else File.WriteAllBytes(V+"RevisedDown"+(serial++).ToString("D4")+".jpg",pix.EncodeToJPG(94));
  foreach(var s in sk)s.enabled=true;foreach(var x in objs)Obj.DestroyImmediate(x);foreach(var x in meshes)Obj.DestroyImmediate(x);
 }
}

