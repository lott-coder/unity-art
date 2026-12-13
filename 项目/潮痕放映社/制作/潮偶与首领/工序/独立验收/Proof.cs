using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object = UnityEngine.Object;
public static partial class Proof
{
 [Serializable] public class Cut {public string name; public int start,end;}
 [Serializable] public class Show {public Cut[] TicketGull,ReelCrab,LampJelly,TicketMaster,ScreenWhale;}
 static string[] ids={"TicketGull","ReelCrab","LampJelly","TicketMaster","ScreenWhale"};
 const string dir="Assets/Tide/Art/Enemies/";
 static Show show=JsonUtility.FromJson<Show>(File.ReadAllText("Cuts.json"));
 static Cut[] Cuts(string id)=>(Cut[])typeof(Show).GetField(id).GetValue(show);
 static Transform Get(GameObject g,string n)=>g.GetComponentsInChildren<Transform>(true).First(t=>t.name==n);
 static void Log(string z)=>Debug.Log("CHECK "+z);
 public static void Import()
 {
  var ti=(TextureImporter)AssetImporter.GetAtPath(dir+"Patina.png");
  ti.sRGBTexture=true;ti.maxTextureSize=2048;ti.mipmapEnabled=true;ti.wrapMode=TextureWrapMode.Clamp;ti.textureCompression=TextureImporterCompression.CompressedHQ;ti.anisoLevel=4;ti.SaveAndReimport();
  var sh=AssetDatabase.LoadAssetAtPath<Shader>(dir+"SaltPrint.shader");
  foreach(var m in ShaderUtil.GetShaderMessages(sh))Log(m.message);
  string path=dir+"SaltPrint.mat";
  Material mat=AssetDatabase.LoadAssetAtPath<Material>(path);
  if(!mat){mat=new Material(sh);AssetDatabase.CreateAsset(mat,path);}
  mat.shader=sh;mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"Patina.png");mat.SetFloat("_Stroke",.0046f);EditorUtility.SetDirty(mat);AssetDatabase.SaveAssets();
  foreach(string id in ids) {
   var cuts=Cuts(id);string f=dir+id+".fbx";
   var imp=(ModelImporter)AssetImporter.GetAtPath(f);
   imp.animationType=ModelImporterAnimationType.Legacy;imp.importAnimation=true;imp.importCameras=false;imp.importLights=false;
   imp.importNormals=ModelImporterNormals.Import;imp.importTangents=ModelImporterTangents.None;
   imp.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
   imp.animationCompression=ModelImporterAnimationCompression.Off;
   imp.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material),"SaltPrint"),mat);
   imp.SaveAndReimport();
   var take=imp.defaultClipAnimations.First();Log(id+" take "+take.takeName+" "+take.firstFrame+"-"+take.lastFrame);
   imp.clipAnimations=cuts.Select(c=>{
    bool loop=c.name.StartsWith("Idle")||c.name.StartsWith("Down");
    return new ModelImporterClipAnimation {name=c.name,takeName=take.takeName,firstFrame=c.start,lastFrame=c.end,loopTime=loop,wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever};
   }).ToArray();imp.SaveAndReimport();
   var model=AssetDatabase.LoadAssetAtPath<GameObject>(f);
   var g=Object.Instantiate(model);g.name=id;
   var clips=AssetDatabase.LoadAllAssetsAtPath(f).OfType<AnimationClip>().Where(x=>!x.name.StartsWith("__")).ToDictionary(c=>c.name);
   var anim=g.GetComponent<Animation>();if(anim)Object.DestroyImmediate(anim);anim=g.AddComponent<Animation>();
   foreach(var c in cuts){var clip=clips[c.name];if(!clip.legacy||Mathf.Abs(clip.length-(c.end-c.start)/30f)>.002f)throw new Exception(c.name+" clip time "+clip.length);anim.AddClip(clip,clip.name);}
   anim.clip=clips["Idle"];anim.playAutomatically=true;anim.cullingType=AnimationCullingType.AlwaysAnimate;
   var sk=g.GetComponentInChildren<SkinnedMeshRenderer>();sk.sharedMaterial=mat;sk.updateWhenOffscreen=false;
   Log(id+" "+sk.name+" "+sk.bones.Length+" bones "+sk.sharedMesh.vertexCount+" v "+sk.sharedMesh.triangles.Length/3+" tri "+clips.Count+" clips. Bounds "+sk.bounds+" base "+Get(g,"Base").position.ToString("F3"));
   foreach(string clip in new[]{"Idle","ParryMid","ParryEnd","Down","Exit"}){
    var ci=clips[clip];ci.SampleAnimation(g,clip=="ParryMid"?.06667f:(clip=="ParryEnd"?.1f:ci.length));Log(id+" "+clip+" cast "+Get(g,"FX_Cast").position.ToString("F3")+" hit "+Get(g,"FX_Hit").position.ToString("F3")+" root "+g.transform.position+" "+g.transform.eulerAngles+" "+g.transform.localScale);
   }
   anim.clip.SampleAnimation(g,0);
   PrefabUtility.SaveAsPrefabAsset(g,dir+id+".prefab");Object.DestroyImmediate(g);
  }
  AssetDatabase.SaveAssets();
  Poses();
 }
 static Camera cam;static Texture2D tex;static RenderTexture screen;
 static void CameraSet(int w,int h) {
  var o=new GameObject("Dailies");cam=o.AddComponent<Camera>();cam.nearClipPlane=.02f;
  cam.backgroundColor=new Color(.755f,.861f,.855f,1);cam.clearFlags=CameraClearFlags.SolidColor;
  screen=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);cam.targetTexture=screen;
  tex=new Texture2D(w,h,TextureFormat.RGB24,false);Directory.CreateDirectory("Renders");
 }
 static GameObject Spawn(int i){
  var g=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(dir+ids[i]+".prefab"));g.GetComponent<Animation>().enabled=false;return g;
 }
 static void Snap(string name) {
  skin.BakeMesh(shell);shell.bounds=new Bounds(Vector3.zero,Vector3.one*14);cam.Render();RenderTexture.active=screen;tex.ReadPixels(new Rect(0,0,tex.width,tex.height),0,0);tex.Apply();RenderTexture.active=null;
  File.WriteAllBytes("Renders/"+name+".png",tex.EncodeToPNG());
 }
 static void Look(int i,float yaw=-31f){
  cam.orthographic=true;cam.orthographicSize=new float[]{1.29f,1.2f,1.42f,1.96f,2.75f}[i];
  var target=new Vector3(0,new float[]{1.09f,.88f,1.08f,1.48f,1.97f}[i],0);
  cam.transform.position=target+Quaternion.Euler(-9,yaw,0)*Vector3.forward*6;cam.transform.LookAt(target);
 }
 static void Set(GameObject g,string c,float t){
  var clip=g.GetComponent<Animation>().GetClip(c);if(!clip)throw new Exception(c);clip.SampleAnimation(g,t);
 }
 public static void Still(){
  CameraSet(960,800);
  for(int i=0;i<5;i++){
   var g=Spawn(i);Bake(g);Look(i);
   Set(g,i==4?"IdleP2":"Idle",0);Snap(ids[i]);Look(i,150f);Snap(ids[i]+"Back");
   Object.DestroyImmediate(g);
  }
 }
}





