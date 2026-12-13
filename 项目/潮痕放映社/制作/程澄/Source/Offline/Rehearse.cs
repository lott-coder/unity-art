using System;
using System.Linq;
using UnityEngine;
using UnityEditor;
using System.IO;
using Object=UnityEngine.Object;
public partial class Press {
 public static void Finish(){Assemble();UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);Link();UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);ScreeningFull();}
 public static void ContactSheet(){Screening(false);}
 public static void ScreeningFull(){Screening(false);UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);Screening(true);}
 static void Screening(bool movie){
  var pre=AssetDatabase.LoadAssetAtPath<GameObject>(path+"ChengCheng.prefab");
  var go=Object.Instantiate(pre);var player=go.GetComponent<Animation>();player.enabled=false;
  var skins=go.GetComponentsInChildren<SkinnedMeshRenderer>();
  var copies=skins.Select(sm=>{var o=new GameObject("sample");var m=new Mesh();o.transform.SetParent(sm.transform,false);o.AddComponent<MeshFilter>().sharedMesh=m;o.AddComponent<MeshRenderer>().sharedMaterials=sm.sharedMaterials;sm.enabled=false;return m;}).ToArray();
  var cam=new GameObject("Lens").AddComponent<Camera>();cam.nearClipPlane=.05f;cam.farClipPlane=210;cam.allowMSAA=true;
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.032f,.067f,.129f);
  int width=movie?1280:1920,height=movie?720:1080;
  var rt=new RenderTexture(width,height,24){antiAliasing=movie?2:4};cam.targetTexture=rt;
  var tex=new Texture2D(width,height,TextureFormat.RGB24,false);
  GameObject set=null;Animation air=null;int counter=0;
  void Place(string area){
   if(set)Object.DestroyImmediate(set);
   set=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Environment/Prefabs/"+area+".prefab"));
   air=set.GetComponent<Animation>();if(air)air.enabled=false;
   bool room=area=="ProjectionRoom";
   go.transform.SetPositionAndRotation(room?new Vector3(1.27f,0,-1.25f):new Vector3(0,0,-2.5f),Quaternion.Euler(0,room?205:20,0));
  }
  void Aim(Vector3 eye,Vector3 subject,float angle){
   cam.fieldOfView=angle;cam.transform.position=eye;cam.transform.LookAt(subject);
  }
  void Sample(string clip,float ms,string file=""){
   player[clip].clip.SampleAnimation(go,ms*.001f);
   if(air&&air.clip)air.clip.SampleAnimation(set,Mathf.Repeat(counter/60f,air.clip.length));
   for(int j=0;j<skins.Length;j++){skins[j].BakeMesh(copies[j]);copies[j].RecalculateBounds();}
   if(counter==0)cam.Render();cam.Render();RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,width,height),0,0,false);tex.Apply(false);
   if(movie)File.WriteAllBytes(dest+"frames/"+counter.ToString("D5")+".jpg",tex.EncodeToJPG(95));
   else File.WriteAllBytes(dest+"Scene_"+file+".png",tex.EncodeToPNG());
   counter++;
  }
  Vector3 main=new Vector3(5.46f,1.56f,-5.52f),target=new Vector3(.19f,.84f,-.43f);
  Vector3 close=new Vector3(.95f,1.575f,-2.12f),face=new Vector3(1.195f,1.542f,-1.25f);
  Vector3 front=new Vector3(.32f,1.30f,1.28f),mid=new Vector3(0,.96f,-2.5f),reverse=new Vector3(3.59f,1.42f,-3.51f);
  Place("ProjectionRoom");
  if(!movie){
   Aim(new Vector3(.32f,1.5f,-3.38f),new Vector3(.61f,1.34f,-1.25f),31);Sample("RoomIdle",0,"Title");Sample("RoomIdle",0,"Title");
   Aim(close,face,29);Sample("RoomIdle",0,"Face");
   Aim(new Vector3(.46f,1.39f,-2.84f),new Vector3(1.21f,1.28f,-1.25f),32);Sample("RoomIdle",2440,"Spool");
   Place("FloodedBoxOffice");Aim(main,target,34.5f);Sample("Parry",166,"Fight");
   Aim(front,mid,33);Sample("Parry",180,"Parry");Aim(reverse,mid,33);Sample("Heavy",445,"Heavy");
   Place("MoonGallery");Aim(reverse,mid,33);Sample("Dodge",150,"Dodge");Place("DawnScreen");Aim(front,mid,33);Sample("Victory",550,"Victory");
   RenderTexture.active=null;cam.targetTexture=null;rt.Release();return;
  }
  for(int i=0;i<480;i++){
   float a=Mathf.SmoothStep(0,1,Mathf.InverseLerp(45,135,i));float b=Mathf.SmoothStep(0,1,Mathf.InverseLerp(240,476,i));
   Aim(Vector3.Lerp(Vector3.Lerp(close,new Vector3(.46f,1.39f,-2.84f),a),new Vector3(.32f,1.5f,-3.38f),b),Vector3.Lerp(Vector3.Lerp(face,new Vector3(1.21f,1.28f,-1.25f),a),new Vector3(.61f,1.34f,-1.25f),b),29+3*a-b);
   Sample("RoomIdle",i*1000f/60);
  }
  void Take(string n,float len,float offset=0){
   for(int i=0;i<Mathf.RoundToInt(len*.06f);i++)Sample(n,offset+i*1000f/60);
  }
  Place("FloodedBoxOffice");Aim(reverse,mid,33);Take("BattleIdle",4000);Take("Guard",610);Take("Draw",685);Take("BattleIdle",300);Take("Heavy",830);Take("BattleIdle",400);
  Aim(front,mid,33);Take("Guard",265);for(int j=0;j<3;j++){Take("Parry",500);if(j==0)Take("Guard",50,265);else if(j==1){Take("Guard",200,265);Take("Guard",250,265);}else Take("Guard",350,265);}
  Aim(main,target,34.5f);Take("Guard",265);Take("Parry",500);Take("Guard",50,265);Take("Parry",500);Take("BattleIdle",400);
  Place("MoonGallery");Aim(new Vector3(2.95f,1.28f,-.39f),mid,34);Take("Dodge",500);Take("BattleIdle",317);Take("Hit",450);Take("HeavyHit",750);Take("BattleIdle",283);Take("Down",1650);
  Place("DawnScreen");Aim(front,mid,35);Take("BattleIdle",533);Take("Project",1070);Take("BattleIdle",350);Take("Heal",730);Take("BattleIdle",300);Take("Victory",2200);
  RenderTexture.active=null;cam.targetTexture=null;rt.Release();Debug.Log("Frames "+counter);
 }
}
