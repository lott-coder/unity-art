using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using System.IO;
using System;
using Object=UnityEngine.Object;

public static partial class Proof{
 public static void Unify(){
 foreach(var f in Directory.GetFiles(Signal.Dir,"SS_*.anim")){
 var old=f.Replace('\\','/');var e=AssetDatabase.MoveAsset(old,old.Replace("SS_","SSGateAnim_"));if(e!="")throw new Exception(e);}
 var a=Signal.Dir+"SS_Round.png";if(File.Exists(a)){
 string err=AssetDatabase.MoveAsset(a,Signal.Dir+"SS_GateSplash.png");if(err!="")throw new Exception(err);}
 Signal.Bake();Review();}
 static GameObject[] posed=new GameObject[2];
 static void Pose(int index,string clip,float x,float y,float time=0,int d=1){
 if(posed[index])Object.DestroyImmediate(posed[index]);
 var name=index==0?"Ran":"Yue";
 var path="Assets/Game/Content/Storm"+name+"/"+name+".prefab";
 var src=AssetDatabase.LoadAssetAtPath<GameObject>(path);if(!src)return;
 var actor=Object.Instantiate(src);var a=actor.GetComponent<Animation>();var c=a.GetClip(clip);
 if(!c)throw new Exception(name+"."+clip);
 c.SampleAnimation(actor,time);
 var r=actor.GetComponentInChildren<SkinnedMeshRenderer>();var mesh=new Mesh();r.BakeMesh(mesh);
 var p=posed[index]=new GameObject(name);p.AddComponent<MeshFilter>().sharedMesh=mesh;
 p.AddComponent<MeshRenderer>().sharedMaterials=r.sharedMaterials;p.transform.position=new Vector3(x,y,0);p.transform.localScale=new Vector3(d,1,1);
 Object.DestroyImmediate(actor);
 var sh=g.Find("Shadow"+(index+1));sh.gameObject.SetActive(true);sh.localPosition=new Vector3(x,-.01f,2.48f);sh.localScale=new Vector3((index==0?.205f:.245f)/(1+.45f*y),.143f,1);
 }
 public static void Release(){
 Review();
 Object.DestroyImmediate(h.gameObject);Object.DestroyImmediate(g.gameObject);Object.DestroyImmediate(cam.gameObject);
 Together();
 Object.DestroyImmediate(h.gameObject);Object.DestroyImmediate(g.gameObject);Object.DestroyImmediate(cam.gameObject);
 foreach(var p in posed)if(p)Object.DestroyImmediate(p);
 Motion();}
 public static void Together(){Start();WithPoses();}
 static void WithPoses(){
 Pose(0,"Idle",-1.075f,0,.2f);Pose(1,"Idle",1.075f,0,.2f,-1);
 Page("Select");Shoot("LiveSelect",1.155f,0,1600,900);
 Swap("Select/Ran","Select/Yue");On("Select/Ran/Other");On("Select/Yue/Other",false);Say("Select/Ran/Other/Tag","2P");Shoot("LiveYue",1.155f,0,1280,720);
 Page("Battle");Shoot("LiveIdle");Pose(0,"Jump",-2.48f,1.081f,.18f);Pose(1,"Idle",-1.33f,0,.13f,-1);Shoot("LiveApex",1.69f,-1.9f);
 Pose(0,"Charge",2.23f,0,.183f);Pose(1,"Idle",3.46f,0,.1f,-1);On("Battle/P1/Full");Shoot("LiveCharge",1.111f,2.74f);On("Battle/P1/Full",false);
 Pose(0,"FH",-.77f,0,.15f);Pose(1,"HitHeavy",.82f,0,.05f,-1);Shoot("LiveDraw",1.116f);
 var fx=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Content/StormImpact/FX/SSFX_LanRain.prefab");
 if(fx){var impact=Object.Instantiate(fx);impact.transform.position=new Vector3(.795f,.61f,-.6f);var ani=impact.GetComponent<Animator>();ani.enabled=false;
 var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/Game/Content/StormImpact/Animation/SSClip_LanRain.anim");clip.SampleAnimation(impact,.0333f);
 Say("Battle/P1/Combo/Count","3");On("Battle/P1/Combo");Say("Battle/P2/Hp","384");Find("Battle/P2/Health").GetComponent<Image>().fillAmount=.384f;Find("Battle/P2/Trail").GetComponent<Image>().fillAmount=.543f;
 Shoot("LiveImpact",1.116f);Object.DestroyImmediate(impact);On("Battle/P1/Combo",false);Say("Battle/P2/Hp","1000");Find("Battle/P2/Health").GetComponent<Image>().fillAmount=1;Find("Battle/P2/Trail").GetComponent<Image>().fillAmount=1;}
 Pose(0,"Idle",-3.5f,0,.18f);Pose(1,"Idle",3.5f,0,.15f,-1);Shoot("LiveFar",2.43f,-.185f);
 Pose(0,"Idle",-2.38f,0,.12f,-1);Pose(1,"Idle",-3.49f,0,.15f,1);Shoot("LiveCorner",1.095f,-2.965f);
 Page("Result");Pose(0,"Win",-1.12f,0,.65f);Pose(1,"Lose",.87f,0,.68f,-1);Shoot("LiveResult",1.55f);Pose(0,"Win",-1.21f,0,.65f);Shoot("LiveResultB",1.65f);
 Debug.Log("SS_POSES Ran="+(bool)posed[0]+" Yue="+(bool)posed[1]);}
}
