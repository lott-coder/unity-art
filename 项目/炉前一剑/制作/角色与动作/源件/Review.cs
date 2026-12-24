using System;
using System.IO;
using UnityEngine;
using UnityEditor;
using System.Linq;
using System.Collections.Generic;
using Obj=UnityEngine.Object;
public static partial class Review {
 static Camera lens;
 static GameObject arena,p,b;
 static string folder="../Proof/";
 static Texture2D image;
 static RenderTexture rt;
 static void Boot(int w=1366,int h=768) {
  Export.Safe();Directory.CreateDirectory(folder);if(!Application.isPlaying)UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);
  arena=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/ForgeArena/ForgeArena.prefab"));
  RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.35f,.39f,.48f);
  lens=new GameObject("Meter").AddComponent<Camera>();lens.clearFlags=CameraClearFlags.SolidColor;lens.backgroundColor=new Color(.32f,.36f,.42f);lens.farClipPlane=150;lens.nearClipPlane=.05f;
  rt=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);rt.antiAliasing=4;lens.targetTexture=rt;
  image=new Texture2D(w,h,TextureFormat.RGB24,false);
  p=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Export.Home+"Shijian.prefab"));
  b=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Export.Home+"Xuanzhen.prefab"));
 }
 static Dictionary<GameObject,Mesh> cpu=new Dictionary<GameObject,Mesh>();
 static void RefreshCPU(GameObject g){
  var skin=g.GetComponentInChildren<SkinnedMeshRenderer>();
  if(!cpu.ContainsKey(g)){
   var o=new GameObject("Readback");o.transform.SetParent(g.transform,false);var m=new Mesh();
   o.AddComponent<MeshFilter>().sharedMesh=m;o.AddComponent<MeshRenderer>().sharedMaterial=skin.sharedMaterial;cpu[g]=m;skin.enabled=false;
  }
  skin.BakeMesh(cpu[g]);
 }
 static void Snap(string name,bool jpg=false){
  if(!Application.isPlaying){RefreshCPU(p);RefreshCPU(b);}
  lens.Render();RenderTexture.active=rt;
  image.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);image.Apply();RenderTexture.active=null;
  File.WriteAllBytes(folder+name+(jpg?".jpg":".png"),jpg?image.EncodeToJPG(94):image.EncodeToPNG());
 }
 static void Meter(float gap,float lift=0,float angle=0){
  float yaw=angle==0?Mathf.Lerp(64,26,Mathf.InverseLerp(1.38f,5.8f,gap)):angle;
  var forward=Quaternion.AngleAxis(-yaw,Vector3.up)*Vector3.forward;
  float distance=4.35f+gap*.505f+lift*.65f;
  float close=Mathf.InverseLerp(4,1.3f,gap);
  lens.fieldOfView=38+close*4+lift*5;
  var eye=-forward*distance+Vector3.up*(2.04f+.45f*close+.085f*gap);
  var target=Vector3.up*(1.02f+.18f*close+.46f*lift);
  lens.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(target-eye));
  p.transform.SetPositionAndRotation(Vector3.back*gap/2,Quaternion.identity);
  b.transform.SetPositionAndRotation(Vector3.forward*gap/2,Quaternion.Euler(0,180,0));
 }
 static void Sample(GameObject actor,string move,float ms){
  var clip=actor.GetComponent<Animation>().GetClip(move);
  if(!clip)throw new Exception("missing clip "+move);
  clip.SampleAnimation(actor,ms*.001f);
 }
 static void Pair(string title,string player,int pt,string foe,int bt,float dist,float angle=0){
  Meter(dist,foe=="Crush"?1:0,angle);Sample(p,player,pt);Sample(b,foe,bt);Snap(title);
 }
 static void Audit(GameObject g,bool e) {
  var anim=g.GetComponent<Animation>();var bones=g.GetComponentsInChildren<Transform>().ToDictionary(t=>t.name);
  var glove=bones["HandR"];var rear=bones["HandL"];var grip=bones["Grip"];var tip=bones["BladeTip"];var butt=bones["RearGrip"];
  var lines=new List<string>{"name,duration,samples,rightMaxMm,leftMaxMm,tipMinY,footMinY,bladeErrorMm,loopErrorMm"};
  var supports=new List<string>{"clip,foot,stride,plantDeltaMm,soleHeightErrorMm"};
  int count=0;
  foreach(AnimationState s in anim){
   var c=s.clip;float r=0,l=0,y=99,a=99,err=0;
   bool hold=e||s.name.StartsWith("Catch")||s.name.StartsWith("Brace")||new[]{"Guard","Block","Parry"}.Contains(s.name);
   int n=Mathf.CeilToInt(c.length*120);c.SampleAnimation(g,0);var pos=bones.Values.Select(x=>x.position).ToArray();
   for(int i=0;i<=n;i++){
    c.SampleAnimation(g,(float)i/n*c.length);
    r=Mathf.Max(r,(glove.position-grip.position).magnitude);
    if(hold)l=Mathf.Max(l,(rear.position-butt.position).magnitude);
    y=Mathf.Min(y,tip.position.y);a=Mathf.Min(a,Mathf.Min(bones["FootL"].position.y,bones["FootR"].position.y));
    err=Mathf.Max(err,Mathf.Abs((tip.position-grip.position).magnitude-(e?1.56f:1.32f)));
   }
   float loop=c.wrapMode==WrapMode.Loop?bones.Values.Select((t,j)=>(t.position-pos[j]).magnitude).Max():0;
   if(s.name.StartsWith("Brace")||s.name.StartsWith("Walk")||s.name.StartsWith("Run")){
    bool run=s.name.StartsWith("Run");
    float stride=run?(e?2.16f:2.05f):(e?1.26f:1.18f);
    Vector3 dir=s.name.EndsWith("F")?Vector3.forward:s.name.EndsWith("B")?Vector3.back:s.name.EndsWith("R")?Vector3.right:Vector3.left;
    foreach(string k in new[]{"R","L"}){
     Vector3 anchor=Vector3.zero;float drift=0,dh=0;
     for(int i=0;i<=64;i++){
      float phase=(k=="R"?0:.5f)+i*(run?.365f:.53f)/64;
      c.SampleAnimation(g,phase%1);
      var point=bones["Foot"+k].TransformPoint(Vector3.down*(e?.1062f:.09f))+dir*phase*stride;
      if(i==0)anchor=point;
      drift=Mathf.Max(drift,(point-anchor).magnitude);dh=Mathf.Max(dh,Mathf.Abs(point.y));
     }
     supports.Add(string.Format("{0},{1},{2:F3},{3:F3},{4:F3}",s.name,k,stride,1000*drift,1000*dh));
    }
   }
   lines.Add(string.Format("{0},{1:F4},{2},{3:F3},{4:F3},{5:F4},{6:F4},{7:F3},{8:F3}",s.name,c.length,n+1,1000*r,hold?1000*l:-1,y,a,1000*err,1000*loop));count++;
  }
  File.WriteAllLines(folder+(e?"Xuanzhen":"Shijian")+".csv",lines);
  File.WriteAllLines(folder+(e?"Xuanzhen":"Shijian")+"Steps.csv",supports);
  Debug.Log("CHECK clips "+count+" missing scripts "+g.GetComponentsInChildren<Component>().Count(x=>!x));
 }
 public static void Check(){
  Boot();Audit(p,false);Audit(b,true);
  Pair("CatchSlash","Slash",240,"CatchSlash",596,1.916f);
  Pair("CatchReturn","Return",220,"CatchReturn",659,1.979f);
  Pair("CatchPairOne","CatchPairOne",862,"PairOne",640,2.182f);
  Pair("CatchPairTwo","CatchPairTwo",900,"PairTwo",395,2.22f);
  Pair("CatchCrush","CatchCrush",680,"Crush",1200,2f);
  Pair("CatchPursuit","CatchPursuit",866,"Pursuit",775,2.186f);
  MotionCheck();MotionCheck(true);
  Pair("Ready","Ready",0,"Guard",0,4.2f);Pair("Guard","Guard",0,"Guard",0,2.35f);
  Pair("Slash","Slash",253,"Guard",0,2.07f);Pair("Return","Return",217,"Block",0,1.76f);
  Pair("PairOne","Guard",0,"PairOne",672,2.06f);Pair("PairTwo","Parry",0,"PairTwo",404,2.05f);
  Pair("Lift","Ready",0,"Crush",903,2.58f);Pair("Floor","Ready",0,"Crush",1305,2.98f);
  Pair("Pursuit","Ready",0,"Pursuit",603,3.82f);
  Pair("Broken","Ready",0,"Broken",410,1.99f);
  Pair("Dead","Ready",0,"Finish",991,2);Pair("PlayerDown","Dead",935,"Ready",0,2.0f);
  Pair("Counter","Slash",258,"Recover",410,1.74f);Pair("Side","Guard",0,"Guard",0,2.25f,91);
  Pair("Reverse","Guard",0,"Guard",0,2.25f,-88);
  p.transform.SetPositionAndRotation(new Vector3(.87f,0,0),Quaternion.Euler(0,-13,0));
  b.transform.SetPositionAndRotation(new Vector3(-.8f,0,0),Quaternion.Euler(0,23,0));
  Sample(p,"Ready",0);Sample(b,"Guard",0);
  lens.transform.SetPositionAndRotation(new Vector3(0,1.31f,5.24f),Quaternion.Euler(2.4f,180,0));lens.fieldOfView=28;Snap("Front");
 }
}
