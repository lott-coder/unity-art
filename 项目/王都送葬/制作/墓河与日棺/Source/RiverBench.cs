using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
class RiverBench{
 [Serializable]class Slot{public string mat;public int verts,tris;}
 [Serializable]class Part{public string path;public float[] p,angle;public bool active;public Slot[] slots;}
 [Serializable]class Lamp{public string group;public float[] p,c;public float strength,r;}
 [Serializable]class Manifest{public Part[] parts;public Lamp[] lights;}
 static string src=Environment.GetEnvironmentVariable("PARISH_SRC")+"/";
 static string parentHome="Assets/Procession/Art/Environment/";
 static string home=parentHome+"GraveRiver/";
 static string res="Assets/Procession/Resources/Procession/Environment/";
 static string prefix=Environment.GetEnvironmentVariable("PARISH_MESH")??"Cathedral";
 static Vector3 V(float[] a)=>new Vector3(a[0],a[1],a[2]);
 static Vector3 P(float x,float y,float z)=>new Vector3(x,y,z);
 static GameObject city;
 static Transform T(string path)=>city.transform.Find(path);
 static GameObject Make(string name,Transform par,Vector3 loc){
  GameObject g=new GameObject(name);g.transform.SetParent(par,false);g.transform.localPosition=loc;return g;}
 static Material Finish(string name){
  var old=AssetDatabase.LoadAssetAtPath<Material>(parentHome+"Materials/"+name+".mat");
  if(old)return old;
  string file=home+"Materials/"+name+".mat";
  Material mat=AssetDatabase.LoadAssetAtPath<Material>(file);
  if(!mat){mat=new Material(Shader.Find("Standard"));AssetDatabase.CreateAsset(mat,file);}
  if(name=="Water"){
   mat.color=Color.white;
   mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(home+"Paint/Water.png");
   mat.SetTexture("_BumpMap",AssetDatabase.LoadAssetAtPath<Texture2D>(home+"Paint/Water_N.png"));
   mat.EnableKeyword("_NORMALMAP");mat.SetFloat("_BumpScale",.79f);mat.SetFloat("_Glossiness",.737f);mat.SetFloat("_Metallic",.08f);
   mat.SetFloat("_Mode",3);mat.SetOverrideTag("RenderType","Transparent");mat.SetInt("_SrcBlend",(int)BlendMode.One);mat.SetInt("_DstBlend",(int)BlendMode.OneMinusSrcAlpha);
   mat.SetInt("_ZWrite",0);mat.EnableKeyword("_ALPHAPREMULTIPLY_ON");mat.renderQueue=3000;
   mat.SetTexture("_EmissionMap",mat.mainTexture);mat.SetColor("_EmissionColor",new Color(.11f,.24f,.29f));mat.EnableKeyword("_EMISSION");
  }else if(name=="Glass"){
   mat.shader=Shader.Find("Unlit/Texture");mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(home+"Paint/Glass.png");
  }else if(name=="Foam"){
   mat.shader=Shader.Find("Unlit/Color");mat.color=new Color(.365f,.602f,.679f);
  }else if(name=="Soaked"){
   var stone=AssetDatabase.LoadAssetAtPath<Material>(parentHome+"Materials/Floor.mat");
   mat.CopyPropertiesFromMaterial(stone);mat.color=new Color(.65f,.78f,.89f);mat.SetFloat("_GlossMapScale",1.09f);
  }else throw new Exception("Unknown "+name);
  EditorUtility.SetDirty(mat);return mat;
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
  city=new GameObject("GraveRiver");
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
    if(o.path=="Tide"||o.path=="Wake")renderer.shadowCastingMode=ShadowCastingMode.Off;
   }
   if(b.BaseStream.Length!=b.BaseStream.Position)throw new Exception("unexpected mesh data");
  }
  foreach(var l in data.lights){
   var lamp=Make("Pool",T(l.group),V(l.p)).AddComponent<Light>();lamp.type=LightType.Point;lamp.color=new Color(l.c[0],l.c[1],l.c[2]);lamp.range=l.r;lamp.intensity=l.strength;lamp.shadows=LightShadows.None;
  }
  Solids();AssetDatabase.SaveAssets();
  var prefab=PrefabUtility.SaveAsPrefabAsset(city,res+"GraveRiver.prefab");
  if(!prefab)throw new Exception("prefab");Object.DestroyImmediate(city);
  city=(GameObject)PrefabUtility.InstantiatePrefab(prefab);AssetDatabase.SaveAssets();
 }
 static void Box(string path,Vector3 center,Vector3 size,float ax=0,float az=0){
  var parent=T(path);if(ax!=0||az!=0){parent=Make("Incline",parent,center).transform;parent.localRotation=Quaternion.Euler(ax,0,az);center=Vector3.zero;}
  var b=parent.gameObject.AddComponent<BoxCollider>();b.center=center;b.size=size;
 }
 static void Solids(){
  for(int j=-1;j<=1;j+=2){
   Box("Portal",P(j*6.64f,9.5f,69.68f),P(5.41f,13,12.47f));
   Box("Vestibule",P(j*13,11,75.21f),P(18,11,1.18f));
   Box(j<0?"GateL":"GateR",P(-1.824f*j,3.8f,.25f),P(3.62f,7.64f,.73f));
   for(int i=0;i<4;i++)Box("ChoirAisle",P(14.41f*j,11,126+i*11),P(2.26f,17,2.26f));
   Box("Pump",P(19+4.42f*j,8,111),P(1.47f,13,1.88f));
  }
  Box("Vestibule",P(26.3f,11,74.67f),P(11.17f,11,1.93f));
  Box("Vestibule",P(0,15.56f,69),P(8.06f,1,13));
  Box("Pump",P(19,9.32f,109.91f),P(2.67f,2.72f,1.1f));
  Box("Sluice",P(19,9.22f,111),P(7.1f,8.36f,1));
  Box("Ark",P(0,8.65f,154),P(16,4.7f,5));
  Box("RiverVault",P(20.54f,11,94.49f),P(1.78f,12,1.78f));
  Box("RiverVault",P(11.12f,11,105.53f),P(1.78f,12,1.78f));
  for(int i=0;i<4;i++){
   Box("EastWall",P(30.4f,11,75.46f+i*10.5f),P(2,11,2));
   Box("WestWall",P(-19.21f,11,75.46f+i*10.5f),P(2,11,2));
  }
  Box("Heights",P(0,7.68f,69),P(7,.64f,14));
  Box("Heights",P(5.5f,7.68f,80),P(45,.64f,8));
  Box("Heights",P(25,7.68f,90),P(6,.64f,12));
  Box("Heights",P(20,7.68f,103),P(16,.64f,14));
  Box("Ford",P(0,6.293f,89),P(8,.64f,10.371f),15.3763f);
  Box("Ford",P(0,4.93f,100),P(8,.64f,12));
  Box("Ford",P(8,6.2866f,100),P(8.46f,.64f,8),0,18.9704f);
  Box("Bed",P(-13,5.67f,92),P(6,.64f,16.49f),14.036f);
  Box("Bed",P(-13,3.68f,105.5f),P(6,.64f,11));
  Box("Bed",P(0,4.295f,108.5f),P(8,.64f,5.154f),14.036f);
  Box("Bed",P(-6,3.68f,114),P(20,.64f,6));
  Box("Bed",P(0,5.1627f,121.5f),P(8,.64f,9.487f),-18.435f);
  Box("Choir",P(0,6.68f,138),P(24,.64f,24));
 }
 static Camera cam;
 static void Shot(string name,Vector3 eye,Vector3 target,float fov=59){
  cam.transform.position=eye;cam.transform.LookAt(target);cam.fieldOfView=fov;
  var rt=cam.targetTexture;cam.Render();RenderTexture.active=rt;
  var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
  tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
  File.WriteAllBytes(src+"Review/"+prefix+"_"+name+".jpg",tex.EncodeToJPG(95));Object.DestroyImmediate(tex);RenderTexture.active=null;
 }
 static void CheckWalk(){
   float[][] pieces={new float[]{-3.5f,3.5f,62f,76f,8f,0f,0f},
new float[]{-17f,17f,76f,84f,8f,0f,0f},
new float[]{-4f,4f,84f,94f,8f,-2.75f,0f},
new float[]{-4f,4f,94f,106f,5.25f,0f,0f},
new float[]{4f,12f,96f,104f,5.25f,0f,2.75f},
new float[]{17f,28f,76f,84f,8f,0f,0f},
new float[]{22f,28f,84f,96f,8f,0f,0f},
new float[]{12f,28f,96f,110f,8f,0f,0f},
new float[]{-16f,-10f,84f,100f,8f,-4f,0f},
new float[]{-16f,-10f,100f,111f,4f,0f,0f},
new float[]{-4f,4f,106f,111f,5.25f,-1.25f,0f},
new float[]{-16f,4f,111f,117f,4f,0f,0f},
new float[]{-4f,4f,117f,126f,4f,3f,0f},
new float[]{-12f,12f,126f,150f,7f,0f,0f}};int count=0;float err=0f;
   Physics.SyncTransforms();
   foreach(var s in pieces){
    for(int i=0;i<4;i++)for(int j=0;j<7;j++){
     float u=(i+.5f)/4,v=(j+.5f)/7;
     float x=Mathf.Lerp(s[0],s[1],u),z=Mathf.Lerp(s[2],s[3],v),y=s[4]+s[5]*v+s[6]*u;
     if(!Physics.Raycast(P(x,y+.3f,z),Vector3.down,out RaycastHit hit,.66f))throw new Exception("gap near "+P(x,y,z));
     err=Mathf.Max(err,Mathf.Abs(hit.point.y-y));count++;
    }
   }
   if(err>.004f)throw new Exception("incline "+err);
   if(Physics.SphereCast(P(0,9.5f,60),.9f,Vector3.forward,out RaycastHit obstacle,19))throw new Exception("portal blocked by "+obstacle.transform.name);
   Debug.Log("Ground "+pieces.Length+" sections, "+count+" probes, max delta "+err+" m, return portal clear");
 }
 static void Film(){
  var rt=cam.targetTexture;
  cam.targetTexture=new RenderTexture(1280,720,24,RenderTextureFormat.ARGB32){antiAliasing=2};rt.Release();
  string dir=Environment.GetEnvironmentVariable("RIVER_SEQUENCE");
  if(string.IsNullOrEmpty(dir))return;
  Directory.CreateDirectory(dir);
  int frame=0;
  float Ease(float start,float end,float t)=>Mathf.SmoothStep(0,1,Mathf.InverseLerp(start,end,t));
  void Pan(Vector3 a,Vector3 b,Vector3 u,Vector3 v,int frames,Action<float> follow=null){
   for(int i=0;i<frames;i++){
    float t=i/(frames-1f);follow?.Invoke(t);
    cam.transform.position=Vector3.Lerp(a,b,t);cam.transform.LookAt(Vector3.Lerp(u,v,t));
    var dst=cam.targetTexture;cam.Render();RenderTexture.active=dst;
    var tex=new Texture2D(dst.width,dst.height,TextureFormat.RGB24,false);
    tex.ReadPixels(new Rect(0,0,dst.width,dst.height),0,0);tex.Apply();
    File.WriteAllBytes(Path.Combine(dir,frame.ToString("0000")+".jpg"),tex.EncodeToJPG(96));Object.DestroyImmediate(tex);RenderTexture.active=null;frame++;
   }
  }
  T("Sea").gameObject.SetActive(false);T("Ordinary").gameObject.SetActive(true);T("Ark").gameObject.SetActive(true);
  T("Tide").localPosition=P(0,5.11f,0);T("Sluice").localPosition=Vector3.zero;T("Wheel").localEulerAngles=Vector3.zero;
  Pan(P(0,10,56),P(0,10.15f,67),P(0,11,64),P(0,10,81),65,t=>{
   float a=90*Ease(.06f,.56f,t);T("GateL").localEulerAngles=P(0,-a,0);T("GateR").localEulerAngles=P(0,a,0);
  });
  Pan(P(.45f,10.46f,74),P(-.56f,10.2f,83.64f),P(3,9.29f,91),P(-.65f,7.89f,97),65);
  Pan(P(-1.23f,7.65f,94),P(-.78f,7.61f,98.12f),P(7.11f,7.75f,102),P(4.32f,6.25f,105),93,t=>{
    float peak=Ease(.25f,.56f,t)*(1-Ease(.64f,.99f,t));
    T("Herald").localEulerAngles=P(0,0,22*Mathf.Sin(13*t)*Mathf.Sin(Mathf.PI*t));
    T("Tide").localPosition=T("Wake").localPosition=P(0,5.11f+.5f*peak,0);T("Wake").gameObject.SetActive(peak>.12f);
  });
  Pan(P(17.3f,10,104.2f),P(19.5f,9.62f,105.9f),P(19,10.41f,109),P(19,9.7f,109),58,t=>{
   float a=Ease(.04f,.89f,t);T("Sluice").localPosition=P(0,4.8f*a,0);T("Wheel").localEulerAngles=P(0,0,502*a);
  });
  Pan(P(-12.52f,10.61f,84),P(-13,8.07f,94),P(-9,6.21f,102),P(-10.4f,5.54f,104),76,t=>T("Tide").localPosition=P(0,5.11f-1.87f*Ease(.05f,.7f,t),0));
  Pan(P(0,6.44f,117),P(.4f,9.62f,129),P(0,9.1f,131),P(0,10.11f,146),66);
  Pan(P(-4.6f,9.58f,131),P(-.89f,9.48f,139),P(.66f,11.91f,154),P(0,12.53f,154),54);
  T("Ordinary").gameObject.SetActive(false);T("City").gameObject.SetActive(true);
  Pan(P(-.89f,9.48f,139),P(1,9.66f,141),P(0,12.53f,154),P(0,12.55f,154),64);
  T("City").gameObject.SetActive(false);T("Ark").gameObject.SetActive(false);T("Sea").gameObject.SetActive(true);
  Pan(P(1,9.66f,141),P(-1,9.66f,147),P(0,12.55f,154),P(0,12.51f,168),76);
  Debug.Log("Sequence "+frame);
 }
 static void Capture(){
  QualitySettings.shadowDistance=80;QualitySettings.shadows=ShadowQuality.All;QualitySettings.pixelLightCount=5;
  RenderSettings.skybox=AssetDatabase.LoadAssetAtPath<Material>(res+"Eclipse.mat");
  RenderSettings.ambientMode=AmbientMode.Trilight;RenderSettings.ambientSkyColor=new Color(.42f,.5f,.64f);RenderSettings.ambientEquatorColor=new Color(.32f,.35f,.42f);RenderSettings.ambientGroundColor=new Color(.21f,.19f,.21f);
  RenderSettings.fog=true;RenderSettings.fogMode=FogMode.ExponentialSquared;RenderSettings.fogDensity=.0102f;RenderSettings.fogColor=new Color(.43f,.487f,.566f);
  cam=new GameObject("Study").AddComponent<Camera>();cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.clearFlags=CameraClearFlags.Skybox;
  cam.targetTexture=new RenderTexture(1600,900,24,RenderTextureFormat.ARGB32){antiAliasing=2};
  var parish=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(res+"HangingParish.prefab"));
  AssetDatabase.LoadAssetAtPath<AnimationClip>(res+"Genuflection.anim").SampleAnimation(parish,1);
  parish.transform.Find("RoyalGate").GetComponent<MeshRenderer>().enabled=false;
  parish.transform.Find("Approach").gameObject.SetActive(true);
  parish.transform.Find("Shortcut").localEulerAngles=P(-38.6598f,0,0);
  Shot("00",P(0,10.4f,40),P(0,13,63));
  Shot("01",P(0,10.4f,56),P(0,11,62));
  T("GateL").localEulerAngles=P(0,-90,0);T("GateR").localEulerAngles=P(0,90,0);
  CheckWalk();Shot("02",P(0,10.4f,56),P(0,10.02f,68));
  Shot("03",P(0,10.4f,69),P(0,9.14f,50));
  Shot("04",P(.2f,10.4f,74),P(0,9.1f,82));
  Shot("05",P(.42f,10.4f,82),P(.02f,8.94f,89));
  Shot("06",P(1,10.4f,80),P(16,9.71f,80));
  Shot("07",P(25,10.4f,84),P(24,9.19f,93));
  Shot("08",P(-1,7.66f,96),P(8,8.13f,99));
  Shot("09",P(-2.5f,7.56f,95.7f),P(-6.2f,5.57f,97.61f));
  Shot("10",P(-13,10.4f,84),P(-12,5.7f,98));
  Shot("11",P(0,7.66f,95),P(0,6.62f,101));
  T("Herald").localEulerAngles=P(0,0,22);
  T("Tide").localPosition=P(0,5.61f,0);T("Wake").localPosition=P(0,5.61f,0);T("Wake").gameObject.SetActive(true);
  Shot("12",P(0,7.66f,95),P(0,6.62f,101));
  Shot("13",P(-1,7.66f,96),P(8,8.13f,99));
  Shot("14",P(13,10.4f,99.7f),P(20,9.25f,103));
  Shot("15",P(19,10.4f,104),P(19,9.47f,109));
  T("Herald").localEulerAngles=Vector3.zero;
  T("Tide").localPosition=P(0,3.24f,0);T("Wake").gameObject.SetActive(false);T("Sluice").localPosition=P(0,4.8f,0);T("Wheel").localEulerAngles=P(0,0,502);
  Shot("16",P(19,10.4f,104),P(19,9.47f,109));
  Shot("17",P(14,10.4f,99.4f),P(-2,5.5f,103));
  Shot("18",P(-13,10.4f,84),P(-12,5.7f,98));
  Shot("19",P(-13,6.4f,104),P(-11,5.25f,113));
  Shot("20",P(0,6.4f,112),P(0,8.17f,128));
  Shot("21",P(0,9.42f,127),P(0,8.33f,135));
  Shot("22",P(-9,9.42f,131),P(1,8.42f,139));
  Shot("23",P(0,9.42f,140),P(0,11.29f,154));
  Shot("24",P(0,9.42f,144),P(0,8.41f,150));
  T("Ordinary").gameObject.SetActive(false);T("City").gameObject.SetActive(true);
  Shot("25",P(0,9.42f,140),P(0,11.29f,154));
  Shot("26",P(0,9.42f,144),P(0,8.41f,150));
  T("City").gameObject.SetActive(false);T("Ark").gameObject.SetActive(false);T("Sea").gameObject.SetActive(true);
  Shot("27",P(0,9.42f,140),P(0,11.29f,154));
  Shot("28",P(0,9.42f,144),P(0,8.41f,150));
  Shot("29",P(0,9.42f,129),P(0,6.1f,112));
  Shot("30",P(0,10.4f,82.66f),P(.1f,9.68f,74));
  Shot("31",P(-10.41f,6.4f,113),P(1.76f,5.17f,113));
  Shot("32",P(14,14,89),P(.1f,5.41f,97));
  Film();
  Debug.Log("Verification "+city.GetComponentsInChildren<MeshFilter>(true).Length+" meshes, "+city.GetComponentsInChildren<BoxCollider>(true).Length+" colliders, "+city.GetComponentsInChildren<Light>(true).Length+" lights");
 }
 public static void Bake(){EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);Import();Capture();}
}
