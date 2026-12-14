using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static class Kiln {
 const string root="Assets/Manman/";
 static string src=Environment.GetEnvironmentVariable("MM_PATH"), review=src+"/../预览/";
 [Serializable] class Data {public Node[] nodes;public Clip[] clips;}
 [Serializable] class Node {public string name,file; public float[] pos;public bool on;public Cube[] boxes;}
 [Serializable] class Cube {public string label;public float[] pos,size;public float yaw;}
 [Serializable] class Clip {public string name;public bool loop;public Track[] tracks;}
 [Serializable] class Track {public string k,path;public Pt[] points;}
 [Serializable] class Pt {public float t;public float[] v;}
 static Vector3 V(float[] p)=>new Vector3(p[0],p[1],p[2]);
 static Dictionary<string,Transform> tr=new Dictionary<string,Transform>();
 static Transform get(string p)=>p==""?main.transform:tr[p];
 static GameObject main; static Material mat;
 static bool gray; static Camera cam;
 static Vector3 Vec(BinaryReader b)=>new Vector3(b.ReadSingle(),b.ReadSingle(),b.ReadSingle());
 static T Write<T>(T a,string p) where T:Object {
  string f=root+p;var prev=AssetDatabase.LoadAssetAtPath<T>(f);
  if(!prev){AssetDatabase.CreateAsset(a,f);return a;}
  EditorUtility.CopySerialized(a,prev);if(prev is Mesh mm){mm.UploadMeshData(false);}EditorUtility.SetDirty(prev);Object.DestroyImmediate(a);return prev;
 }
 static void Model(GameObject go,string name,string path){
 using(var b=new BinaryReader(File.OpenRead(path))){
  int n=b.ReadInt32(),k=b.ReadInt32(),sh=b.ReadInt32();
  var p=new Vector3[n];var normal=new Vector3[n];var uv=new Vector2[n];var idx=new int[k];
  for(int i=0;i<n;i++){p[i]=Vec(b);normal[i]=Vec(b);uv[i]=new Vector2(b.ReadSingle(),b.ReadSingle());}
  for(int i=0;i<k;i++)idx[i]=b.ReadInt32();
  var mesh=new Mesh{name=name,indexFormat=n<65535?IndexFormat.UInt16:IndexFormat.UInt32};
  mesh.vertices=p;mesh.normals=normal;mesh.uv=uv;mesh.triangles=idx;mesh.RecalculateTangents();
  for(int j=0;j<sh;j++){
   var delta=new Vector3[n];var norm=new Vector3[n];var val=b.ReadSingle();
   for(int i=0;i<n;i++){delta[i]=Vec(b);norm[i]=Vec(b);}
   mesh.AddBlendShapeFrame("Flex",val,delta,norm,null);
  }
  if(!gray)mesh=Write(mesh,"Mesh/"+name+".asset");
  if(sh>0){var r=go.AddComponent<SkinnedMeshRenderer>();r.sharedMesh=mesh;r.localBounds=mesh.bounds;r.updateWhenOffscreen=true;r.sharedMaterial=mat;}
  else{go.AddComponent<MeshFilter>().sharedMesh=mesh;go.AddComponent<MeshRenderer>().sharedMaterial=mat;}
 }}
 static void Bake(Clip c,Animation a){
  var clip=new AnimationClip{name=c.name,legacy=true,frameRate=30,wrapMode=c.loop?WrapMode.Loop:WrapMode.ClampForever};
  foreach(var t in c.tracks){
   if(!tr.ContainsKey(t.path))throw new Exception(t.path);
   for(int i=0;i<t.points[0].v.Length;i++){
    AnimationCurve f=new AnimationCurve(t.points.Select(p=>new Keyframe(p.t,p.v[i])).ToArray());
    for(int j=0;j<f.length;j++){
     var mode=AnimationUtility.TangentMode.ClampedAuto;
     AnimationUtility.SetKeyLeftTangentMode(f,j,mode);AnimationUtility.SetKeyRightTangentMode(f,j,mode);
    }
    string key=t.k=="P"?"localPosition":t.k=="S"?"localScale":t.k=="R"?"localEulerAnglesRaw":"blendShape.Flex";
    clip.SetCurve(t.path,t.k=="F"?typeof(SkinnedMeshRenderer):typeof(Transform),t.k=="F"?key:key+"."+"xyz"[i],f);
   }
  }
  clip=Write(clip,"Motion/"+c.name+".anim");a.AddClip(clip,c.name);if(c.name=="Slumber")a.clip=clip;
 }
 static Texture2D Tex(string name){
  string f=root+"Paint/"+name+".png";var ti=(TextureImporter)AssetImporter.GetAtPath(f);
  ti.textureType=name=="Relief"?TextureImporterType.NormalMap:TextureImporterType.Default;ti.maxTextureSize=name=="Relief"?2048:4096;ti.anisoLevel=6;ti.textureCompression=TextureImporterCompression.CompressedHQ;ti.SaveAndReimport();
  return AssetDatabase.LoadAssetAtPath<Texture2D>(f);
 }
 static void Build(string tag){
  var mode=EditorSettings.serializationMode;if(!gray)EditorSettings.serializationMode=SerializationMode.ForceBinary;
  var data=JsonUtility.FromJson<Data>(File.ReadAllText(tag+".json"));
  main=new GameObject("ManmanTown");mat=new Material(Shader.Find("Standard")){name="EmbroideredSaddle"};
  mat.SetFloat("_Glossiness",.16f);
  if(!gray){
   mat.mainTexture=Tex("Pigments");mat.SetTexture("_BumpMap",Tex("Relief"));mat.EnableKeyword("_NORMALMAP");mat.SetFloat("_BumpScale",.46f);
   mat.SetTexture("_EmissionMap",Tex("Lantern"));mat.SetColor("_EmissionColor",Color.white*.95f);mat.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;mat.EnableKeyword("_EMISSION");
   mat=Write(mat,"EmbroideredSaddle.mat");
  }
  foreach(var v in data.nodes){
   int i=v.name.LastIndexOf('/');var g=new GameObject(v.name.Substring(i+1));var t=g.transform;
   t.SetParent(i<0?main.transform:get(v.name.Substring(0,i)));tr.Add(v.name,t);t.position=V(v.pos);g.SetActive(v.on);
   if(!string.IsNullOrEmpty(v.file))Model(g,Path.GetFileNameWithoutExtension(v.file),v.file);
   foreach(var bx in v.boxes){
    var o=new GameObject(bx.label);o.transform.SetParent(t);o.transform.position=V(bx.pos);
    o.transform.eulerAngles=new Vector3(0,bx.yaw,0);o.AddComponent<BoxCollider>().size=V(bx.size);
   }
  }
  if(gray)return;EditorSettings.serializationMode=mode;
  var a=main.AddComponent<Animation>();a.cullingType=AnimationCullingType.AlwaysAnimate;a.playAutomatically=true;
  foreach(var c in data.clips)Bake(c,a);
  if(a.clip)a.clip.SampleAnimation(main,0);AssetDatabase.SaveAssets();
  PrefabUtility.SaveAsPrefabAsset(main,root+"ManmanTown.prefab");Object.DestroyImmediate(main);
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  main=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(root+"ManmanTown.prefab"));
  foreach(var k in tr.Keys.ToArray())tr[k]=main.transform.Find(k);
 }
 static void Studio(){
  foreach(var obj in UnityEngine.SceneManagement.SceneManager.GetActiveScene().GetRootGameObjects())if(obj!=main)obj.SetActive(false);
  cam=new GameObject("Review").AddComponent<Camera>();cam.useOcclusionCulling=false;cam.nearClipPlane=.055f;cam.farClipPlane=420;cam.clearFlags=CameraClearFlags.SolidColor;
  cam.backgroundColor=new Color(.80f,.888f,.99f);
  RenderSettings.ambientMode=AmbientMode.Trilight;RenderSettings.ambientSkyColor=new Color(.76f,.825f,.97f);RenderSettings.ambientEquatorColor=new Color(.63f,.65f,.75f);RenderSettings.ambientGroundColor=new Color(.49f,.39f,.5f);
  var l=new GameObject("Sun").AddComponent<Light>();l.type=LightType.Directional;l.transform.eulerAngles=new Vector3(43,143,0);l.color=new Color(1,.9f,.77f);l.intensity=1.37f;l.shadows=LightShadows.Soft;l.shadowStrength=.72f;l.shadowBias=.02f;
  QualitySettings.shadows=ShadowQuality.All;QualitySettings.shadowDistance=100;QualitySettings.shadowResolution=ShadowResolution.VeryHigh;QualitySettings.shadowCascades=4;
  if(!gray){RenderSettings.fog=true;RenderSettings.fogMode=FogMode.Linear;RenderSettings.fogStartDistance=36;RenderSettings.fogEndDistance=177;RenderSettings.fogColor=cam.backgroundColor;}
 }
 static void Shot(string name,Vector3 p,Vector3 at,float f=46,int w=1120,int h=630){
  cam.transform.position=p;cam.transform.LookAt(at);cam.orthographic=f<0;if(f<0)cam.orthographicSize=-f;else cam.fieldOfView=f;
  var baked=new List<GameObject>();foreach(var r in main.GetComponentsInChildren<SkinnedMeshRenderer>()){
    var temp=new GameObject("ReviewSample");baked.Add(temp);temp.transform.SetParent(r.transform,false);Mesh m=new Mesh();r.BakeMesh(m);m.RecalculateBounds();temp.AddComponent<MeshFilter>().sharedMesh=m;temp.AddComponent<MeshRenderer>().sharedMaterial=r.sharedMaterial;r.enabled=false;}
  var rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,w>900?4:1);cam.targetTexture=rt;cam.aspect=w/(float)h;cam.Render();RenderTexture.active=rt;
  var tex=new Texture2D(w,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();
  File.WriteAllBytes(review+name+".png",tex.EncodeToPNG());Object.DestroyImmediate(tex);RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
  foreach(var obj in baked){obj.transform.parent.GetComponent<SkinnedMeshRenderer>().enabled=true;Object.DestroyImmediate(obj.GetComponent<MeshFilter>().sharedMesh);Object.DestroyImmediate(obj);}
 }
 static void Walk(string id){
  Shot(id+"Home",new Vector3(0,3.4f,-12.3f),new Vector3(0,1.45f,-3),53);
  Shot(id+"Fork",new Vector3(3,3.4f,-3.7f),new Vector3(2,1,4),53);
  Shot(id+"Pier",new Vector3(0,3.3f,8),new Vector3(0,1,16),53);
  Shot(id+"Tea",new Vector3(-3.1f,2.12f,-3),new Vector3(-8,1.45f,-4),48);
  Shot(id+"Back",new Vector3(0,3.4f,13),new Vector3(-.6f,1.55f,3),50);
 }
 static void Ortho(string id){
  bool was=get("Horizon").gameObject.activeSelf;get("Horizon").gameObject.SetActive(false);
  bool fog=RenderSettings.fog;RenderSettings.fog=false;
  Vector3 at=new Vector3(0,-4.5f,0);
  Shot(id+"Front",at+Vector3.forward*56,at,-15,680,600); Shot(id+"Profile",at+Vector3.right*60,at,-15,1260,600);
  Shot(id+"Rear",at-Vector3.forward*56,at,-15,680,600);Shot(id+"3Q",new Vector3(37,12,47),at,36);
  get("Horizon").gameObject.SetActive(was);RenderSettings.fog=fog;
 }
 public static void Gray(){gray=true;Build("gray");Studio();Walk("G");Ortho("G");}

 static void Portrait(string id){
  Shot(id+"Face",new Vector3(10,-4,39),new Vector3(0,-7,23),47);
  Shot(id+"Eye",new Vector3(10,-6,29),new Vector3(5,-7,23),44);
  Shot(id+"Nose",new Vector3(14,-7,32),new Vector3(3,-8,24),62);
  Shot(id+"Ear",new Vector3(1,2,6),new Vector3(7,2,16),52);
 }
 public static void Town(){Build("final");Studio();Walk("Ice");Ortho("Ice");Portrait("Ice");Close("Ice");
   foreach(var item in tr)if(item.Key.Contains("Blossom")||item.Key.Contains("Embers")||item.Key.Contains("Soar")||item.Key.Contains("Asterism"))item.Value.gameObject.SetActive(true);
   else if(item.Key.Contains("Hoar")||item.Key.Contains("SnowRoof")||item.Key.Contains("Frost"))item.Value.gameObject.SetActive(false);
   Walk("Bloom");Close("Bloom");
 }
 static void Close(string id){
  Shot(id+"Kitchen",new Vector3(-5.55f,1.81f,-4.4f),new Vector3(-8.8f,1.52f,-4.4f),46);
  Shot(id+"Tree",new Vector3(3.5f,2.38f,-6.3f),new Vector3(0,2.86f,.2f),65);
  Shot(id+"Kite",new Vector3(3.9f,2.4f,-3),new Vector3(10,2.28f,-3),57);
  Shot(id+"Stars",new Vector3(-2,2.18f,3),new Vector3(-8,2.75f,8),47);
  Shot(id+"Top",new Vector3(0,32,-17),new Vector3(0,0,.5f),55);
  Shot(id+"Gate",new Vector3(1.1f,2.2f,6),new Vector3(0,2.34f,14),48);
  Shot(id+"Hearth",new Vector3(.2f,2.2f,-4),new Vector3(-5,1.91f,-11),54);
 }
  static AnimationClip clip(string n)=>main.GetComponent<Animation>().GetClip(n);
 static void Level(int stage){
  foreach(var item in tr){
   string k=item.Key;int level=k.Contains("Embers")||k.Contains("Blossom1")?1:k.Contains("Soar")||k.Contains("Blossom2")?2:k.Contains("Asterism")||k.Contains("Blossom3")?3:0;
   if(level>0)item.Value.gameObject.SetActive(stage>=level);
   if(k.Contains("Hoar"))item.Value.gameObject.SetActive(stage<int.Parse(k.Substring(k.Length-1)));
  }
 }
 const string lift="Caravan/Lift",eye=lift+"/Head/OrbR/Lids",deck=lift+"/Town/Deck";
 static void Act(string n,float time){
  clip(n).SampleAnimation(main,time);
 }
 static void ProofShots(){
  Level(0);Act("Slumber",0);Walk("Ice");Ortho("Ice");Close("Ice");
  Shot("Title",new Vector3(49,10,52),new Vector3(0,-4,4),36,1600,900);
  for(int i=0;i<=3;i++){
   Level(i);Act("Slumber",2.18f);Shot("Step"+i,new Vector3(7,5.8f,-13),new Vector3(0,3,1.21f),45);
  }
  foreach(float t in new float[]{0,1.95f,2.82f,3.72f,4.66f,6.34f,7.33f,10,18}){
   Act("EndingTravel",t);
   Debug.Log("MMOK "+t+" Lift="+get(lift).position+" eyelid="+get(eye).GetComponent<SkinnedMeshRenderer>().GetBlendShapeWeight(0)+" legs="+get("Caravan/ForeRLeg").position+" yaw="+get(lift+"/Head").localEulerAngles);
   int i=Mathf.RoundToInt(t*100);
   Shot("Rise"+i,new Vector3(36,2,46),new Vector3(0,-2,3),42);
   if(t<3)Shot("Wink"+i,new Vector3(12,-4.65f,32),new Vector3(5,-7,23),32);
  }
  foreach(string n in new[]{"EndingTravel","EndingStay"}){
   Act(n,18);
   Shot(n,new Vector3(42,6,57),new Vector3(0,-.88f,12),39,1600,900);
  }
  Act("EndingStay",7.23f);Shot("BeforeThaw",new Vector3(0,21,18),new Vector3(0,-3,75),59);
  Act("EndingStay",10.5f);Shot("AfterThaw",new Vector3(0,21,18),new Vector3(0,-3,75),59);
  Act("SpringIdle",1);Walk("Bloom");Close("Bloom");Portrait("Bloom");
  Shot("Awake",new Vector3(10,-2,47),new Vector3(0,-4,22),46,1600,900);
  Debug.Log("MMOK Spring "+get(deck).position+" "+get(eye).GetComponent<SkinnedMeshRenderer>().GetBlendShapeWeight(0));
 }
 public static void Finish(){Build("final");Studio();ProofShots();}


 static void Restore(){
  main=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(root+"ManmanTown.prefab"));
  foreach(var t in main.GetComponentsInChildren<Transform>(true))if(t!=main.transform)tr[AnimationUtility.CalculateTransformPath(t,main.transform)]=t;Studio();
 }
 public static void FixCue(){
  string path=root+"ManmanTown.prefab";
  using(var e=new PrefabUtility.EditPrefabContentsScope(path)){
    e.prefabContentsRoot.transform.Find("Cues/Valleys").localPosition=new Vector3(0,21,18);
    e.prefabContentsRoot.transform.Find("Cues/Trail").localPosition=new Vector3(57,7,45);
  }
  LightUp();
 }
 public static void LightUp(){
  var a=AssetDatabase.LoadAssetAtPath<Material>(root+"EmbroideredSaddle.mat");a.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;
  a.SetColor("_EmissionColor",Color.white*.95f);a.EnableKeyword("_EMISSION");EditorUtility.SetDirty(a);AssetDatabase.SaveAssets();
  Restore();Level(3);Act("EndingTravel",2.82f);
  var lift=get("Caravan/Lift");var eye=lift.Find("Head/OrbR").position;
  Shot("C_eye",Vector3.Lerp(get("Cues/Iris").position,eye+new Vector3(3,.8f,5),.588f),eye,34);
  Act("EndingTravel",7.2f);Shot("C_lift",get("Cues/Lift").position,lift.position+new Vector3(0,-7.3f,4),46);
  Act("EndingTravel",8.8f);Shot("C_pan",get("Cues/Valleys").position,new Vector3(0,-1,70),65);
  Act("EndingTravel",18f);Shot("C_go",get("Cues/Trail").position+new Vector3(5,4,3),lift.position+new Vector3(0,-7.4f,5),37);
  Act("EndingStay",18f);Shot("C_stop",get("Cues/Rest").position+new Vector3(-5,-2,-5),lift.position+new Vector3(0,-7.4f,5),45);
  Act("Slumber",1f);Shot("C_stars",new Vector3(-2,2.18f,3),new Vector3(-8,2.75f,8),47);
 }
 public static void Audit(){Restore();Level(3);var report=new List<string>();
  foreach(var r in main.GetComponentsInChildren<Renderer>(true))if(!r.sharedMaterial||!r.sharedMaterial.mainTexture||!r.sharedMaterial.shader.isSupported)throw new Exception(r.name);
  foreach(var c in main.GetComponentsInChildren<MeshFilter>(true))if(!c.sharedMesh)throw new Exception(c.name);
  var limbs=new[]{"ForeR","HindR","ForeL","HindL"}.Select(n=>get("Caravan/"+n+"Leg/Palm")).ToArray();
  foreach(string n in new[]{"Slumber","EndingTravel","SpringIdle","EndingStay","Slumber","SpringIdle"}){
   Vector3[] prev=null;float drift=0,stationary=0;float time=clip(n).length;
   for(int i=0;i<=time*30;i++){
    Act(n,i/30f);var p=limbs.Select(t=>t.position).ToArray();
    if(time==6)stationary=Mathf.Max(stationary,get(deck).position.magnitude);
    if(prev!=null)for(int j=0;j<4;j++)if(p[j].y< -16.999f&&prev[j].y< -16.999f)drift=Mathf.Max(drift,Mathf.Abs(p[j].z-prev[j].z));
    prev=p;
   }
   report.Add(n+" / duration "+time+" / palm "+limbs[0].position+" / shank "+limbs[0].parent.position+" / deck "+get(deck).position+" / support delta "+drift+" / idle displacement "+stationary);
  }
  Act("EndingTravel",13.27f);Act("SpringIdle",1f);Shot("Reset",new Vector3(32,1,46),new Vector3(0,-7,5),46);
  Shot("Restored",new Vector3(45,0,0),new Vector3(0,-7,0),46);
  Act("Slumber",0);Level(0);Physics.SyncTransforms();
  int rays=0;Vector3 q=new Vector3(0,0,-8.43f);
  foreach(var target in new Vector3[]{new Vector3(0,0,-4),new Vector3(-6.43f,0,-4),new Vector3(0,0,-4),new Vector3(6.43f,0,-3.31f),new Vector3(3.6f,0,-2.9f),new Vector3(0,0,-1.91f),new Vector3(3.33f,0,-1),new Vector3(3.43f,0,2.1f),new Vector3(0,0,7),new Vector3(0,0,16.7f),new Vector3(0,0,7),new Vector3(-6.34f,0,5.53f),new Vector3(-3.63f,0,3.23f),new Vector3(-3.42f,0,-1.11f),new Vector3(0,0,-5.66f)}){
    for(int j=0;j<48;j++){Vector3 p=Vector3.Lerp(q,target,j/47f);rays++;
     if(!Physics.Raycast(p+Vector3.up*.3f,Vector3.down,.31f))report.Add("void "+p);
     var hits=Physics.OverlapCapsule(p+Vector3.up*.4f,p+Vector3.up*1.45f,.34f);if(hits.Length>0)report.Add("obstacle "+p+" "+hits[0].transform.parent.name);
    }q=target;
  }
  report.Add("Route samples "+rays);File.WriteAllLines(review+"Audit.txt",report);
 }
 public static void Movie(){
   Restore();Level(3);int i=0;
   for(int branch=0;branch<2;branch++)for(int j=branch*240;j<=432;j++){
    if(branch==1&&j==240){Act("Slumber",0);Act("EndingStay",0);}
    float t=j/24f;Act(branch==0?"EndingTravel":"EndingStay",t);
    Vector3 p,at;float f;
    if(t<1.42f){p=new Vector3(1.7f,1.75f+1*t,-3.7f);at=new Vector3(0,1.49f+1.09f*t,0);f=47;}
    else if(t<3.25f){p=new Vector3(12,-4.65f,32)+new Vector3(.85f,.3f,1.51f)*(t-1.4f);at=new Vector3(5,-7,23);f=32;}
    else if(t<7.45f){p=new Vector3(39,2+t*.48f,46);at=new Vector3(0,-4.51f+Mathf.Max(0,t-4.2f)*1.21f,3);f=42;}
    else if(t<10.3f){p=new Vector3(0,21,18);at=new Vector3(0,-3,75);f=59;}
    else if(branch==0){p=new Vector3(51,5+1.43f*(t-10),43);at=new Vector3(0,-.4f,5+1.48f*(t-10));f=43;}
    else {p=new Vector3(27-(t-10)*.5f,6-(t-10)*.25f,52-(t-10)*.375f);at=new Vector3(0,-2.8f,5);f=47;}
    Shot("Frames/f"+i++.ToString("D4"),p,at,f,896,504);
   }
   Level(0);for(int j=0;j<145;j++){
     Act("Slumber",j/24f);Shot("Frames/f"+i++.ToString("D4"),new Vector3(43,6,47),new Vector3(0,-3,3),38,896,504);
   }
 }


public static void Face(){Build("face");Studio();Portrait("Sleep");foreach(var r in main.GetComponentsInChildren<SkinnedMeshRenderer>())r.SetBlendShapeWeight(0,100);Portrait("Look");}
}
