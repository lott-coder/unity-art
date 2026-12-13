// Offline comparisons only. Never installed in the game.
using System;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static class WetStudy{
 const string Root="Assets/Tide/Art/";
 const string Mat=Root+"Environment/Materials/";
 const string PathSet=Root+"Environment/Prefabs/FloodedBoxOffice.prefab";
 static Material Paint(string key,int queue,float opacity){
  string path=Mat+key+".mat";
  Material mat=AssetDatabase.LoadAssetAtPath<Material>(path);
  if(!mat){ mat=new Material(AssetDatabase.LoadAssetAtPath<Shader>(Mat+"WaterShadow.shader"));mat.name=key;AssetDatabase.CreateAsset(mat,path);}
  mat.renderQueue=queue;mat.SetFloat("_Opacity",opacity);mat.SetColor("_Ink",new Color(.045f,.047f,.118f,1));
  mat.SetOverrideTag("RenderType","Opaque");
  EditorUtility.SetDirty(mat);
  return mat;
 }
 static GameObject Actor(string key,Vector3 p,string clip){
  var g=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(Root+key+".prefab"));
  g.transform.position=p;g.transform.rotation=p.z<0?Quaternion.Euler(0,34,0):Quaternion.LookRotation(new Vector3(0,0,-2.5f)-p);
  var anim=g.GetComponent<Animation>();anim.enabled=false;
  anim.GetClip(clip).SampleAnimation(g,.93f%anim.GetClip(clip).length);
  foreach(var sk in g.GetComponentsInChildren<SkinnedMeshRenderer>()){
   var ob=new GameObject("pose");ob.transform.SetParent(sk.transform,false);
   var m=new Mesh();sk.BakeMesh(m);m.RecalculateBounds();ob.AddComponent<MeshFilter>().sharedMesh=m;
   var r=ob.AddComponent<MeshRenderer>();r.sharedMaterials=sk.sharedMaterials;r.shadowCastingMode=sk.shadowCastingMode;sk.enabled=false;
  }
  return g;
 }
 static void Shoot(Camera cam,string name){
  var rt=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
  cam.targetTexture=rt;cam.aspect=16f/9;cam.Render();var prev=RenderTexture.active;RenderTexture.active=rt;
  var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply();
  File.WriteAllBytes("Wet/"+name+".png",tex.EncodeToPNG());Object.DestroyImmediate(tex);
  RenderTexture.active=prev;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
 }
 static void Render(string mode){
  AssetDatabase.Refresh();
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  RenderSettings.ambientMode=AmbientMode.Flat;RenderSettings.ambientLight=new Color(.4f,.43f,.55f);RenderSettings.fog=false;
  var go=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(PathSet));
  var anim=go.GetComponent<Animation>();anim.enabled=false;anim.clip.SampleAnimation(go,.93f);
  var hero=Actor("Characters/ChengCheng/ChengCheng",new Vector3(0,0,-2.5f),"BattleIdle");
  var crab=Actor("Enemies/ReelCrab",new Vector3(-1.5f,0,2.5f),"Idle");
  var gull=Actor("Enemies/TicketGull",new Vector3(1.5f,0,2.5f),"Idle");
  var cam=new GameObject("Test camera").AddComponent<Camera>();
  cam.transform.position=new Vector3(5.46f,1.25f,-5.52f);cam.transform.LookAt(new Vector3(.275f,.73f,-.43f));cam.fieldOfView=35;cam.farClipPlane=210;cam.nearClipPlane=.05f;
  var l=go.transform.Find("Honey light").GetComponent<Light>();
  var gr=go.transform.Find("Floor/Grout").GetComponent<MeshRenderer>(); var baseMat=gr.sharedMaterial;
  var s=GetSettings();
  if(mode=="first")Shoot(cam,"Dry");
  if(mode=="verify"){
   Shoot(cam,"Reload");
   File.AppendAllText("Wet/status.log","Loaded "+baseMat.name+" / "+baseMat.renderQueue+" / "+l.shadowResolution+"\n");
   cam.transform.position=new Vector3(7.5f,1.37f,-.52f);cam.transform.LookAt(new Vector3(0,.76f,0));cam.fieldOfView=37;Shoot(cam,"Side");
   cam.transform.position=new Vector3(1.46f,.49f,-1.66f);cam.transform.LookAt(new Vector3(-.25f,.63f,2.5f));cam.fieldOfView=45;Shoot(cam,"Low");
   File.AppendAllText("Wet/status.log","verified\n");return;
  }
  Apply(go,s);
  Shoot(cam,mode);
  foreach(var actor in new []{hero,crab,gull})foreach(var mr in actor.GetComponentsInChildren<MeshRenderer>())mr.shadowCastingMode=ShadowCastingMode.Off;
  Shoot(cam,mode+"Unlit");
  foreach(var actor in new []{hero,crab,gull})foreach(var mr in actor.GetComponentsInChildren<MeshRenderer>())mr.shadowCastingMode=ShadowCastingMode.On;
  crab.SetActive(false);gull.transform.position=new Vector3(0,0,2.5f);gull.transform.rotation=Quaternion.Euler(0,180,0);Shoot(cam,mode+"Solo");
  gull.SetActive(false);hero.SetActive(false);Shoot(cam,mode+"Empty");
  if(mode=="deliver"){
   var original=PrefabUtility.LoadPrefabContents(PathSet);Apply(original,s);
   PrefabUtility.SaveAsPrefabAsset(original,PathSet);PrefabUtility.UnloadPrefabContents(original);
   AssetDatabase.SaveAssets();
  }
  File.AppendAllText("Wet/status.log",mode+" done\n");
 }
 static float[] GetSettings(){return Array.ConvertAll(File.ReadAllText("Wet/settings").Trim().Split(','),v=>float.Parse(v,System.Globalization.CultureInfo.InvariantCulture));}
 static void Apply(GameObject go,float[] s){
  var l=go.transform.Find("Honey light").GetComponent<Light>();
  l.transform.rotation=Quaternion.LookRotation(new Vector3(s[0],-1,s[1]));l.intensity=s[2];l.shadowStrength=s[3];l.shadowBias=s[4];l.shadowNormalBias=s[5];
  l.shadowResolution=LightShadowResolution.FromQualitySettings;
  var gr=go.transform.Find("Floor/Grout").GetComponent<MeshRenderer>();
  var d=Paint("WetPaving",2499,s[6]);
  d.SetColor("_TileLight",new Color(s[7],s[8],s[9],s[10]));
  gr.sharedMaterial=d;
 }
 public static void Start(){
  File.AppendAllText("Wet/status.log","READY\n");EditorApplication.update+=Watch;
 }
 static double last;
 static void Watch(){
  if(EditorApplication.timeSinceStartup<last)return;last=EditorApplication.timeSinceStartup+.25;
  if(!File.Exists("Wet/job"))return;
  var job=File.ReadAllText("Wet/job").Trim();File.Delete("Wet/job");
  if(job=="exit"){EditorApplication.Exit(0);return;}
  try{Render(job);}catch(Exception e){File.AppendAllText("Wet/status.log","FAIL "+e+"\n");}
 }
}
