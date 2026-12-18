using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
class ParishBench{
 [Serializable]class Slot{public string mat;public int verts,tris;}
 [Serializable]class Part{public string path;public float[] p,angle;public bool active;public Slot[] slots;}
 [Serializable]class Lamp{public string group;public float[] p,c;public float strength,r;}
 [Serializable]class Manifest{public Part[] parts;public Lamp[] lights;}
 static string src=Environment.GetEnvironmentVariable("PARISH_SRC")+"/";
 static string home="Assets/Procession/Art/Environment/";
 static string res="Assets/Procession/Resources/Procession/Environment/";
 static string prefix=Environment.GetEnvironmentVariable("PARISH_MESH")??"Cathedral";
 static Vector3 V(float[] a)=>new Vector3(a[0],a[1],a[2]);
 static Vector3 P(float x,float y,float z)=>new Vector3(x,y,z);
 static GameObject city;
 static Transform T(string path)=>city.transform.Find(path);
 static GameObject Make(string name,Transform par,Vector3 loc){
  GameObject g=new GameObject(name);g.transform.SetParent(par,false);g.transform.localPosition=loc;return g;}
 static Material Finish(string name){
  bool sky=name=="Eclipse";
  string path=sky?res+"Eclipse.mat":home+"Materials/"+name+".mat";
  Material m=AssetDatabase.LoadAssetAtPath<Material>(path);
  string d=home+"Paint/";
  var shader=Shader.Find(sky?"Skybox/Panoramic":"Standard");
  if(!m){m=new Material(shader); AssetDatabase.CreateAsset(m,path);}
  m.shader=shader;
  string tex=name;
  Color tint=Color.white;
  float metal=0,gloss=1;
  switch(name){
   case "Robe":tex="Red";tint=new Color(.39f,1.42f,1.42f);break;
   case "Dark":tex="Pale";tint=new Color(.36f,.39f,.44f);break;
   case "Roof":tex="Pale";tint=new Color(.32f,.39f,.5f);metal=.28f;break;
   case "Mask":tex="Gold";metal=.47f;break;
   case "Pale":tint=new Color(.86f,.86f,.88f);break;
   case "Iron":metal=.53f;break;
   case "Bell":metal=.4f;break;
   case "Silver":tex="Gold";metal=.36f;tint=new Color(.73f,1.06f,1.82f);break;
   case "Gold":metal=.46f;tint=new Color(1.1f,1.08f,.98f);break;
   case "Wax":tex="Pale";tint=new Color(1.44f,1.2f,.93f);break;
   case "Sea":tint=new Color(.47f,.53f,.59f);break;
   case "Glow":case "Cold":case "Lava":case "Window":case "Shade":{
    m.shader=Shader.Find("Unlit/Color");
    m.color=name=="Glow"?new Color(1,.85f,.52f):name=="Cold"?new Color(.46f,.75f,.81f):name=="Window"?new Color(.93f,.61f,.26f):name=="Shade"?new Color(.051f,.053f,.077f):new Color(1,.41f,.11f);
    EditorUtility.SetDirty(m);return m;
   }
  }
  var a=AssetDatabase.LoadAssetAtPath<Texture2D>(d+tex+".png");
  if(!a)throw new Exception("texture "+tex);
  m.SetTexture("_MainTex",a);
  if(sky){m.SetFloat("_Mapping",1);m.SetFloat("_ImageType",0);m.SetFloat("_Rotation",90f);m.SetFloat("_Exposure",1.02f);}
  else{
   m.color=tint;m.SetFloat("_Metallic",metal);m.SetFloat("_GlossMapScale",gloss);m.SetFloat("_SmoothnessTextureChannel",1);
   m.SetTexture("_BumpMap",AssetDatabase.LoadAssetAtPath<Texture2D>(d+tex+"_N.png"));m.EnableKeyword("_NORMALMAP");m.SetFloat("_BumpScale",.84f);
   m.EnableKeyword("_SMOOTHNESS_TEXTURE_ALBEDO_CHANNEL_A");
  }
  EditorUtility.SetDirty(m);return m;
 }
 static void Import(){
  Directory.CreateDirectory(res);Directory.CreateDirectory(home+"Meshes");Directory.CreateDirectory(home+"Paint");Directory.CreateDirectory(home+"Materials");
  foreach(string path in Directory.GetFiles(src+"Paint","*.png")){
   string to=home+"Paint/"+Path.GetFileName(path);
   if(!File.Exists(to)||File.GetLastWriteTimeUtc(to)!=File.GetLastWriteTimeUtc(path))File.Copy(path,to,true);
  }
  AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
  foreach(string path in Directory.GetFiles(home+"Paint","*.png")){
   var t=(TextureImporter)AssetImporter.GetAtPath(path.Replace('\\','/'));
   var mode=path.EndsWith("_N.png")?TextureImporterType.NormalMap:TextureImporterType.Default;
   int size=path.EndsWith("Eclipse.png")?4096:2048;
   if(t.textureType==mode&&t.anisoLevel==6&&t.maxTextureSize==size)continue;
   t.textureType=mode;t.anisoLevel=6;t.mipmapEnabled=true;t.maxTextureSize=size;t.textureCompression=TextureImporterCompression.Compressed;
   t.sRGBTexture=mode==TextureImporterType.Default;t.alphaIsTransparency=false;t.npotScale=TextureImporterNPOTScale.None;t.SaveAndReimport();
  }
  city=new GameObject("HangingParish");
  var data=JsonUtility.FromJson<Manifest>(File.ReadAllText(src+"Source/"+prefix+".json"));
  var mats=new Dictionary<string,Material>();
  using(var b=new BinaryReader(File.OpenRead(src+"Source/"+prefix+".meshdata"))){
   foreach(var o in data.parts){
    int idx=o.path.LastIndexOf('/');
    Transform parent=idx<0?city.transform:T(o.path.Substring(0,idx));
    if(!parent)throw new Exception("node "+o.path);
    var g=Make(o.path.Substring(idx+1),parent,V(o.p));g.transform.localEulerAngles=V(o.angle);g.SetActive(o.active);
    if(o.path=="Bearer")g.transform.localScale=Vector3.one*1.3f;
    if(o.slots.Length==0)continue;
    string file=home+"Meshes/"+o.path.Replace('/','_')+".asset";
    var mesh=AssetDatabase.LoadAssetAtPath<Mesh>(file);
    bool fresh=!mesh;if(fresh)mesh=new Mesh();else mesh.Clear();
    mesh.name=o.path.Replace('/','_');
    int count=o.slots.Sum(m=>m.verts);
    if(count>65535)mesh.indexFormat=IndexFormat.UInt32;
    var verts=new Vector3[count];var norm=new Vector3[count];var uv=new Vector2[count];
    var tris=new List<int[]>();var materials=new List<Material>();int offset=0;
    foreach(var s in o.slots){
     if(!mats.ContainsKey(s.mat))mats.Add(s.mat,Finish(s.mat));
     materials.Add(mats[s.mat]);
     for(int j=offset;j<offset+s.verts;j++){
      verts[j]=P(b.ReadSingle(),b.ReadSingle(),b.ReadSingle());norm[j]=P(b.ReadSingle(),b.ReadSingle(),b.ReadSingle());uv[j]=new Vector2(b.ReadSingle(),b.ReadSingle());
     }
     var indices=new int[s.tris*3];for(int i=0;i<indices.Length;i++)indices[i]=offset+b.ReadInt32();
     tris.Add(indices);offset+=s.verts;
    }
    mesh.vertices=verts;mesh.normals=norm;mesh.uv=uv;mesh.subMeshCount=tris.Count;
    for(int i=0;i<tris.Count;i++)mesh.SetTriangles(tris[i],i);
    mesh.RecalculateBounds();mesh.RecalculateTangents();
    if(fresh)AssetDatabase.CreateAsset(mesh,file);else EditorUtility.SetDirty(mesh);
    g.AddComponent<MeshFilter>().sharedMesh=mesh;var renderer=g.AddComponent<MeshRenderer>();renderer.sharedMaterials=materials.ToArray();
    if(o.path.StartsWith("Horizon")||o.path=="Sea")renderer.shadowCastingMode=ShadowCastingMode.Off;
   }
   if(b.BaseStream.Length!=b.BaseStream.Position)throw new Exception("unexpected mesh data");
  }
  var sun=Make("Lighting",city.transform,Vector3.zero).AddComponent<Light>();sun.type=LightType.Directional;
  sun.transform.rotation=Quaternion.LookRotation(P(-.47f,-.74f,-.83f));sun.intensity=1.25f;sun.color=new Color(1f,.88f,.76f);sun.shadows=LightShadows.Soft;sun.shadowStrength=.84f;sun.shadowBias=.022f;sun.shadowNormalBias=.26f;
  foreach(var l in data.lights){
   var lamp=Make("Pool",T(l.group),V(l.p)).AddComponent<Light>();lamp.type=LightType.Point;lamp.color=new Color(l.c[0],l.c[1],l.c[2]);lamp.range=l.r;lamp.intensity=l.strength;lamp.shadows=LightShadows.None;
  }
  Solids();Finish("Eclipse");AssetDatabase.SaveAssets();
  var prefab=PrefabUtility.SaveAsPrefabAsset(city,res+"HangingParish.prefab");
  if(!prefab)throw new Exception("prefab");Object.DestroyImmediate(city);
  city=(GameObject)PrefabUtility.InstantiatePrefab(prefab);AssetDatabase.SaveAssets();
 }
 static void Box(string path,Vector3 center,Vector3 size,float ax=0,float az=0){
  var parent=T(path);if(ax!=0||az!=0){parent=Make("Incline",parent,center).transform;parent.localRotation=Quaternion.Euler(ax,0,az);center=Vector3.zero;}
  var b=parent.gameObject.AddComponent<BoxCollider>();b.center=center;b.size=size;
 }
 static void Solids(){
  for(int i=0;i<5;i++){
   for(int s=-1;s<=1;s+=2)Box("Refuge"+i,P(2.9f*s,2,0),P(.8f,4,3.3f));
   Box("Refuge"+i,P(0,i==0?9.45f:7.53f,0),P(6,.52f,3.11f));
  }
  Box("Street",P(-.5f,-.32f,-28),P(41,.64f,12));
  Box("Footfall",P(-15,-.32f,-15),P(10,.64f,14));Box("Footfall",P(-15,1.653f,-3),P(10,.64f,10.77f),-21.8014f);
  Box("Footfall",P(-15,3.68f,7.5f),P(10,.64f,11));Box("Footfall",P(0,7.68f,-5.5f),P(18,.64f,21));
  Box("UpperWalk",P(-2.5f,3.68f,9),P(15,.64f,6));Box("UpperWalk",P(9,5.64223f,9),P(8.944f,.64f,6),0,26.565f);
  Box("UpperWalk",P(16,7.68f,9),P(6,.64f,6));Box("UpperWalk",P(15,7.68f,-3),P(8,.64f,18));Box("UpperWalk",P(10,7.68f,-7),P(2,.64f,6));
  Box("Approach",P(0,7.68f,8.5f),P(8,.64f,7));Box("Shortcut",P(0,-.32f,-6.403124f),P(6,.64f,12.806248f));
  Box("Tower",P(0,18,.32f),P(8,36,.64f));Box("Tower/Bell",P(0,-1.47f,0),P(2.33f,2.25f,2.26f));
  for(int i=-1;i<=1;i+=2)Box("Tower",P(i*3.8f,18,-1),P(.68f,36,2));
  if(T("RoyalGate"))Box("RoyalGate",P(0,7.68f,55),P(22,.64f,14));
 }
 static AnimationClip Kneel(){
  string path=res+"Genuflection.anim";
  AnimationClip c=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
  if(!c){c=new AnimationClip();c.legacy=true;AssetDatabase.CreateAsset(c,path);}
  c.ClearCurves();c.frameRate=30;c.wrapMode=WrapMode.ClampForever;
  void Line(string node,string channel,Func<float,float> sample){
   var keys=new Keyframe[61];
   for(int i=0;i<=60;i++){
    float t=i/60f;keys[i]=new Keyframe(t,sample(t));
   }
   var curve=new AnimationCurve(keys);for(int i=0;i<=60;i++)curve.SmoothTangents(i,0);
   c.SetCurve(node,typeof(Transform),channel,curve);
  }
  void X(string node,Func<float,float> radians){
   Line(node,"localRotation.x",t=>Mathf.Sin(radians(t)*.5f));
   Line(node,"localRotation.y",t=>0);Line(node,"localRotation.z",t=>0);Line(node,"localRotation.w",t=>Mathf.Cos(radians(t)*.5f));
  }
  Line("Bearer","localPosition.x",t=>47);Line("Bearer","localPosition.z",t=>24);Line("Bearer","localPosition.y",t=>12.35f-18.2f*t);
  X("Bearer/Head",t=>-22*t*Mathf.Deg2Rad);
  X("Tower",t=>Mathf.PI*.5f*t);
  for(int s=0;s<2;s++){
   bool right=s==1;string limb="Bearer/"+(right?"Vow":"Stay");
   float D(float t)=>right?7.25f+5.55f*t:-5;
   float A(float t)=>Mathf.Acos(Mathf.Sqrt(Mathf.Pow(28.5f-14*t,2)+D(t)*D(t))/30.5f);
   X(limb,t=>A(t)-Mathf.Atan2(D(t),28.5f-14*t));X(limb+"/Shin",t=>-2*A(t));
  }
  c.EnsureQuaternionContinuity();EditorUtility.SetDirty(c);AssetDatabase.SaveAssets();return c;
 }
 static Camera cam;
 static void Shot(string name,Vector3 eye,Vector3 target,float fov=59){
  cam.transform.position=eye;cam.transform.LookAt(target);cam.fieldOfView=fov;
  var rt=cam.targetTexture;cam.Render();RenderTexture.active=rt;
  var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
  tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
  File.WriteAllBytes(src+"Review/"+prefix+"_"+name+".jpg",tex.EncodeToJPG(95));Object.DestroyImmediate(tex);RenderTexture.active=null;
 }
 static void Capture(){
  QualitySettings.shadowDistance=80;QualitySettings.shadows=ShadowQuality.All;QualitySettings.pixelLightCount=5;
  RenderSettings.skybox=AssetDatabase.LoadAssetAtPath<Material>(res+"Eclipse.mat");
  RenderSettings.ambientMode=AmbientMode.Trilight;RenderSettings.ambientSkyColor=new Color(.42f,.5f,.64f);RenderSettings.ambientEquatorColor=new Color(.32f,.35f,.42f);RenderSettings.ambientGroundColor=new Color(.21f,.19f,.21f);
  RenderSettings.fog=true;RenderSettings.fogMode=FogMode.ExponentialSquared;RenderSettings.fogDensity=.0102f;RenderSettings.fogColor=new Color(.43f,.487f,.566f);
  cam=new GameObject("Study").AddComponent<Camera>();cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.clearFlags=CameraClearFlags.Skybox;
  cam.targetTexture=new RenderTexture(1600,900,24,RenderTextureFormat.ARGB32){antiAliasing=2};
  Shot("00",P(-11.4f,3.3f,-35.4f),P(-16.5f,1.4f,-28.79f));
  T("Coffin/Lid").localEulerAngles=P(0,0,108);
  Shot("01",P(-15,2.5f,-33.6f),P(-14.56f,3.35f,-16));
  Shot("17",P(-15,2.39f,-30.49f),P(-15,1.188f,-24.87f));
  Shot("02",P(-15,2.41f,-19.28f),P(-15,1.19f,-13.65f));
  Shot("03",P(-11.8f,6.75f,9),P(-1,7.86f,9.48f));
  Shot("04",P(12.25f,10.79f,-7),P(0,9.18f,-6));
  Shot("21",P(-7.34f,4.28f,9),P(-2.34f,7.05f,9));
  Shot("15",P(0,11,-3),P(34,22,24));
  Shot("16",P(-6,10.6f,8.12f),P(-1.8f,11,10.56f));
  Shot("05",P(-25,20,-8),P(3,21,15),68);
  T("Warning/Slack").gameObject.SetActive(false);T("Warning/Taut").gameObject.SetActive(true);
  for(int i=0;i<4;i++)T("WarningBells/Toll"+i).localEulerAngles=P(0,0,25);
  Shot("19",P(-15,2.41f,-19.28f),P(-15,1.19f,-13.65f));
  T("Warning/Slack").gameObject.SetActive(true);T("Warning/Taut").gameObject.SetActive(false);
  for(int i=0;i<4;i++)T("WarningBells/Toll"+i).localEulerAngles=Vector3.zero;
  T("Shortcut").localEulerAngles=P(-38.65981f,0,0);
  T("Shackle/Bound").gameObject.SetActive(false);T("Shackle/Released").gameObject.SetActive(true);
  T("Tower").localEulerAngles=P(90,0,0);T("Approach").gameObject.SetActive(true);
  if(T("Bearer")){
   var clip=Kneel();
   for(int i=0;i<=60;i++){
    float t=i/60f;clip.SampleAnimation(city,t);
    if((T("Bearer").localPosition-P(47,12.35f-18.2f*t,24)).magnitude>.001f)throw new Exception("yoke displacement");
    var foot=T("Bearer/Vow/Shin").TransformPoint(P(0,-15.25f,0));if(Mathf.Abs(foot.y+31.2f)>.02f)throw new Exception("foot slips "+foot);
    if(i==30)Shot("20",P(-23.5f,17.5f,-2),P(3,15.5f,20.5f),68);
   }
   clip.SampleAnimation(city,0);
   clip.SampleAnimation(city,1);
   if((T("Tower").TransformPoint(P(0,36,0))-P(0,8,48)).magnitude>.001f)throw new Exception("bridge");
  }
  Debug.Log("AXIS "+T("Bearer").position+" / "+T("Tower/Bell").position);
  Shot("06",P(-22,15,4),P(3,10,26),68);
  Shot("07",P(0,10.4f,2),P(0,9.4f,13));
  Shot("08",P(.84f,10.4f,10.13f),P(.3f,9.6f,18));
  Shot("09",P(0,10.4f,40),P(0,13,63));
  Shot("10",P(0,10.4f,56),P(0,9.34f,45));
  Shot("11",P(15,10.4f,-8),P(15,3.1f,-19));
  Shot("12",P(-8,6.4f,9),P(5,5.2f,9));
  Shot("13",P(0,11,-3),P(34,22,24));
  Shot("18",P(1.8f,10.42f,16.5f),P(35,18,18));
  Shot("14",P(-5,9.9f,7.9f),P(-1.8f,11,10.56f));
  Debug.Log("Verification "+city.GetComponentsInChildren<MeshFilter>(true).Length+" meshes, "+city.GetComponentsInChildren<BoxCollider>(true).Length+" colliders, "+city.GetComponentsInChildren<Light>(true).Length+" lights");
 }
 public static void Bake(){EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);Import();Capture();}
}
