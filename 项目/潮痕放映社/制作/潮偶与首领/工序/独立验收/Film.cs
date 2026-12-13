using UnityEngine;
using UnityEditor;
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object = UnityEngine.Object;
public static partial class Proof
{
 static void Stand(GameObject g,float x) {
  g.transform.position=new Vector3(x,0,2.5f);g.transform.rotation=Quaternion.LookRotation(Vector3.back*2.5f-g.transform.position);
 }
 public static void Theatre(){
  RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.4f,.43f,.55f);RenderSettings.fog=false;
  CameraSet(1920,1080);cam.orthographic=false;cam.backgroundColor=new Color(.118f,.225f,.31f,1);
  for(int j=0;j<12;j++) {
   bool boss=j>=3&&j<10;
   var place=new[]{"FloodedBoxOffice","MoonGallery","DawnScreen","MoonGallery","MoonGallery","DawnScreen","DawnScreen","DawnScreen","DawnScreen","DawnScreen","FloodedBoxOffice","FloodedBoxOffice"}[j];
   var env=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Tide/Art/Environment/Prefabs/"+place+".prefab"));
   var air=env.GetComponent<Animation>();if(air){air.enabled=false;air.clip.SampleAnimation(env,.75f);}
   var lens=new Tide.Stage.StageLens(cam);lens.BeginFight(j>=5&&j<10);
   lens.Fight(3,.033f,0,boss,false,false,false,false,true);
   var roots=new List<GameObject>();
   for(int i=0;i<(boss?1:2);i++){
    int idx=boss?(j<5?3:4):new int[,]{{1,0},{2,1},{0,2},{1,2},{1,0}}[j>=10?j-7:j,i];var g=Spawn(idx);roots.Add(g);
    Stand(g,boss?0:i==0?-1.5f:1.5f);Bake(g);
    string clip=j>=10?(j==11&&i==0?"M22_1":"Idle"):j==8?"M53_3P2":j==9?"M52_1P2":j<3?"Idle":j==3?"Idle":j==4?"M42_1":j==5?"Idle":j==6?"IdleP2":"M53_3P2";
    Set(g,clip,j==4||j==8||j==11?.4f:j==7||j==9?.5f:.19f+i*.47f);skin.BakeMesh(shell);
    shell.bounds=new Bounds(Vector3.zero,Vector3.one*14);
   }
   Snap("Theatre"+j);Object.DestroyImmediate(env);
   foreach(var g in roots)Object.DestroyImmediate(g);
  }
  Object.DestroyImmediate(cam.gameObject);RenderTexture.ReleaseTemporary(screen);
 }
 public static void Last(){
  var path=dir+"ScreenWhale.prefab";
  var whale=PrefabUtility.LoadPrefabContents(path);
  Set(whale,"Idle",0);
  PrefabUtility.SaveAsPrefabAsset(whale,path);PrefabUtility.UnloadPrefabContents(whale);
  AssetDatabase.SaveAssets();Poses();Object.DestroyImmediate(cam.gameObject);RenderTexture.ReleaseTemporary(screen);Film();
 }
 public static void Film(){
  Theatre();
  CameraSet(1000,800);
  Directory.CreateDirectory("Dailies");
  for(int i=4;i<5;i++) {
   var g=Spawn(i);Bake(g);Look(i,i==4?-46:-34);
   var list=File.ReadAllLines("play"+i+".txt");
   var bones=g.GetComponentsInChildren<Transform>().Skip(1).ToArray();
   var p=new Vector3[bones.Length];var q=new Quaternion[bones.Length];var s=new Vector3[bones.Length];
   int blend=0;string last="";
   for(int j=0;j<list.Length;j++){
    var row=list[j].Split(' ');string c=row[0];float frame=float.Parse(row[1]);
    if(c!=last) {
     for(int b=0;b<bones.Length;b++){p[b]=bones[b].localPosition;q[b]=bones[b].localRotation;s[b]=bones[b].localScale;}
     blend=0;last=c;
    }
    Set(g,c,frame/30f);
    float weight=float.Parse(row[2]);
    if(weight<1) {
     for(int b=0;b<bones.Length;b++){
      var t=bones[b];t.localPosition=Vector3.Lerp(p[b],t.localPosition,weight);t.localRotation=Quaternion.Slerp(q[b],t.localRotation,weight);
      t.localScale=Vector3.Lerp(s[b],t.localScale,weight);
     }
    }
    blend++;
    Dump(cam,"Dailies/"+i+"_"+j.ToString("D4")+".jpg");
   }
   Log("reel "+ids[i]+" frames "+list.Length);Object.DestroyImmediate(g);
  }
 }
}





