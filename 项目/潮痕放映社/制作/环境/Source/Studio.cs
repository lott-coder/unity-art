// Offline asset press for an isolated Unity 2021.3 Built-in workspace. Never install in the game.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static class Studio{
 [Serializable] class Motion {public string key; public float[] values;}
 [Serializable] class Piece {public string name,mat; public float[] pivot; public int nv,nt; public string[] shapes;public Motion[] curves;}
 [Serializable] class Lamp {public string name;public float[] xyz,c,target;public float power,reach;}
 [Serializable] class Shot {public string name;public float[] pos,look; public float fov;}
 [Serializable] class Data {public string name;public Piece[] meshes;public Lamp[] lights;public Shot[] cams;}
 const string env="Assets/Tide/Art/Environment/";
 static string output="plates/";
 static Vector3 V(float[] p)=>new Vector3(p[0],p[1],p[2]);
 static Vector3 Read(BinaryReader f)=>new Vector3(f.ReadSingle(),f.ReadSingle(),f.ReadSingle());
 static void Say(string t){File.AppendAllText("report.txt",t+"\n"); Debug.Log(t);}
 static Dictionary<string,Material> mats=new Dictionary<string,Material>();
 static T Save<T>(T asset,string path) where T:Object{
  T existing=AssetDatabase.LoadAssetAtPath<T>(path);
  if(existing!=null){EditorUtility.CopySerialized(asset,existing);Object.DestroyImmediate(asset);EditorUtility.SetDirty(existing);return existing;}
  AssetDatabase.CreateAsset(asset,path);return asset;
 }
 static Material Paint(string key){
  if(mats.TryGetValue(key,out var saved))return saved;
  bool blend=key=="Mist"||key=="Glass"||key=="Light"||key=="Pool";
  bool ground=key=="Floor"||key=="Pool";
  bool sky=key=="Dawn"||key=="Dusk"||key=="Deep";
  Shader shader=Shader.Find(ground?"Particles/Standard Surface":"Particles/Standard Unlit");
  if(!shader)throw new Exception("missing shader "+key);
  var m=new Material(shader){name=key};
  m.SetInt("_Cull",0);m.SetFloat("_Mode",blend?2:0);m.SetColor("_Color",Color.white);
  m.SetInt("_ZWrite",blend?0:1);
  m.SetInt("_SrcBlend",(int)(blend?BlendMode.SrcAlpha:BlendMode.One));
  m.SetInt("_DstBlend",(int)(blend?BlendMode.OneMinusSrcAlpha:BlendMode.Zero));
  m.SetInt("_BlendOp",(int)BlendOp.Add);
  m.SetOverrideTag("RenderType",blend?"Transparent":"Opaque");
  m.DisableKeyword("_ALPHATEST_ON");m.DisableKeyword("_ALPHAPREMULTIPLY_ON");m.DisableKeyword("_FADING_ON");
  if(blend)m.EnableKeyword("_ALPHABLEND_ON");else m.DisableKeyword("_ALPHABLEND_ON");
  m.SetShaderPassEnabled("GrabPass",false);
  if(ground){m.SetFloat("_Metallic",0);m.SetFloat("_Glossiness",.07f);}
  if(sky){
   string file=env+"Skies/"+key+".png";
   var importer=(TextureImporter)AssetImporter.GetAtPath(file);
   importer.npotScale=TextureImporterNPOTScale.None;importer.maxTextureSize=4096;importer.textureCompression=TextureImporterCompression.CompressedHQ;
   importer.wrapMode=TextureWrapMode.Clamp;importer.mipmapEnabled=true;importer.SaveAndReimport();
   m.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(file);
   Say(key+" "+m.mainTexture.width+"x"+m.mainTexture.height+" "+UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(m.mainTexture));
  }
  m.renderQueue=blend?(key=="Pool"?2700:key=="Glass"?2750:key=="Light"?2990:2850):2000;
  m=Save(m,env+"Materials/"+key+".mat");mats[key]=m;return m;
 }
 static void Make(Data d){
  var go=new GameObject(d.name);
  var clip=new AnimationClip{name=d.name+"_Air",legacy=true,frameRate=30,wrapMode=WrapMode.Loop};
  string folder=env+"Meshes/"+d.name+"/";Directory.CreateDirectory(folder);AssetDatabase.Refresh();
  int count=0;
  using(var f=new BinaryReader(File.OpenRead("data/"+d.name+".bin"))){
   foreach(var m in d.meshes){
    Transform parent=go.transform;
    foreach(var part in m.name.Split('/')){
     var tr=parent.Find(part);
     if(!tr){tr=new GameObject(part).transform;tr.SetParent(parent,false);}parent=tr;
    }
    var ob=parent.gameObject;
    ob.transform.localPosition=V(m.pivot);
    var mesh=new Mesh{name=m.name.Replace("/","_")};
    var pos=new Vector3[m.nv];var colors=new Color32[m.nv];var uv=new Vector2[m.nv];var tri=new int[m.nt];
    for(int j=0;j<m.nv;j++){
     pos[j]=Read(f);
     colors[j]=new Color32((byte)f.ReadSingle(),(byte)f.ReadSingle(),(byte)f.ReadSingle(),(byte)f.ReadSingle());
     uv[j]=new Vector2(f.ReadSingle(),f.ReadSingle());
    }
    for(int j=0;j<m.nt;j++)tri[j]=f.ReadInt32();
    if(m.nv>65534)mesh.indexFormat=IndexFormat.UInt32;
    mesh.vertices=pos;mesh.colors32=colors;mesh.uv=uv;mesh.triangles=tri;mesh.RecalculateNormals();mesh.RecalculateBounds();
    foreach(var s in m.shapes){
     var disp=new Vector3[m.nv];for(int j=0;j<m.nv;j++)disp[j]=Read(f);
     mesh.AddBlendShapeFrame(s,100,disp,null,null);
    }
    mesh=Save(mesh,folder+mesh.name+".asset");
    Renderer ren;
    if(m.shapes.Length==0){ob.AddComponent<MeshFilter>().sharedMesh=mesh;ren=ob.AddComponent<MeshRenderer>();}
    else{var sk=ob.AddComponent<SkinnedMeshRenderer>();sk.sharedMesh=mesh;sk.updateWhenOffscreen=true;var b=mesh.bounds;b.Expand(3);sk.localBounds=b;ren=sk;}
    ren.sharedMaterial=Paint(m.mat);ren.shadowCastingMode=ShadowCastingMode.Off;ren.receiveShadows=(m.mat=="Floor"||m.mat=="Pool");ren.lightProbeUsage=LightProbeUsage.Off;ren.reflectionProbeUsage=ReflectionProbeUsage.Off;
    foreach(var track in m.curves){
     int steps=track.values.Length-1;var keys=new Keyframe[steps+1];
     for(int k=0;k<=steps;k++){
      float slope=(track.values[(k+1)%steps]-track.values[(k+steps-1)%steps])*steps/24f;
      keys[k]=new Keyframe(12f*k/steps,track.values[k],slope,slope);
     }
     var ac=new AnimationCurve(keys){preWrapMode=WrapMode.Loop,postWrapMode=WrapMode.Loop};
     clip.SetCurve(m.name,track.key.StartsWith("blendShape")?typeof(SkinnedMeshRenderer):typeof(Transform),track.key,ac);count++;
    }
   }
   if(f.BaseStream.Position!=f.BaseStream.Length)throw new IOException("misaligned");
  }
  if(count>0){
   clip.EnsureQuaternionContinuity();clip=Save(clip,env+"Motion/"+clip.name+".anim");
   var anim=go.AddComponent<Animation>();anim.AddClip(clip,clip.name);anim.clip=clip;anim.playAutomatically=true;anim.wrapMode=WrapMode.Loop;anim.cullingType=AnimationCullingType.AlwaysAnimate;
  }
  foreach(var l in d.lights){
   var obj=new GameObject(l.name);obj.transform.SetParent(go.transform,false);obj.transform.position=V(l.xyz);
   var light=obj.AddComponent<Light>();light.color=new Color(l.c[0],l.c[1],l.c[2]);light.intensity=l.power;
   if(l.reach>0){light.type=LightType.Point;light.range=l.reach;}
   else{light.type=LightType.Directional;obj.transform.LookAt(V(l.target));light.shadows=LightShadows.Soft;light.shadowStrength=.63f;light.shadowBias=.03f;light.shadowNormalBias=.19f;}
  }
  PrefabUtility.SaveAsPrefabAsset(go,env+"Prefabs/"+d.name+".prefab",out bool success);if(!success)throw new Exception(d.name);
  Say(d.name+" curves="+count+" triangles="+d.meshes.Sum(m=>m.nt)/3);
  Object.DestroyImmediate(go);
 }
 static void Capture(Camera cam,int h,string path){
  var rt=RenderTexture.GetTemporary(h*16/9,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
  cam.targetTexture=rt;cam.aspect=16f/9;cam.Render();
  var old=RenderTexture.active;RenderTexture.active=rt;
  var tex=new Texture2D(rt.width,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,rt.width,h),0,0);tex.Apply();
  File.WriteAllBytes(output+path+".png",tex.EncodeToPNG());Object.DestroyImmediate(tex);
  RenderTexture.active=old;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
 }
 static GameObject Block(float x,float z,float h){
  var o=GameObject.CreatePrimitive(PrimitiveType.Capsule);
  o.transform.position=new Vector3(x,h/2,z);o.transform.localScale=new Vector3(h*.35f,h*.5f,h*.35f);return o;
 }
 static void Check(Data d,string mode){
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  RenderSettings.ambientMode=AmbientMode.Flat;RenderSettings.ambientLight=new Color(.4f,.43f,.55f);RenderSettings.fog=false;
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(env+"Prefabs/"+d.name+".prefab");
  var go=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
  var cam=new GameObject("Study").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.73f,.8f,.85f);cam.nearClipPlane=.05f;cam.farClipPlane=160;
  var anim=go.GetComponent<Animation>();var clip=anim?anim.clip:null;
  foreach(var r in go.GetComponentsInChildren<Renderer>())if(!r.sharedMaterial||!r.sharedMaterial.shader.isSupported)throw new Exception("Material "+r);
  if(clip){
   var bindings=AnimationUtility.GetCurveBindings(clip);
   foreach(var bind in bindings)if(!go.transform.Find(bind.path))throw new Exception("binding "+bind.path);
   Say(d.name+" animated="+bindings.Length+" duration="+clip.length+" autoplay="+anim.playAutomatically+" wrap="+clip.wrapMode);
   clip.SampleAnimation(go,0);
  }
  foreach(var c in d.cams){
   cam.transform.position=V(c.pos);cam.transform.LookAt(V(c.look));cam.fieldOfView=c.fov;
   string id=d.name+"_"+c.name;
   bool main=c.name=="Title"||c.name=="Main";
   if(mode=="movie"){
    if(main){
     var skin=go.GetComponentsInChildren<SkinnedMeshRenderer>();
     var baked=skin.Select(m=>{
      var child=new GameObject("Preview");child.transform.SetParent(m.transform,false);
      var mesh=Object.Instantiate(m.sharedMesh);mesh.ClearBlendShapes();child.AddComponent<MeshFilter>().sharedMesh=mesh;child.AddComponent<MeshRenderer>().sharedMaterial=m.sharedMaterial;
      m.enabled=false;return mesh;
     }).ToArray();
     var scratch=new Mesh();for(int j=0;j<=288;j++){
      clip.SampleAnimation(go,j/24f);
      for(int k=0;k<skin.Length;k++){
       var sk=skin[k];sk.BakeMesh(scratch);baked[k].vertices=scratch.vertices;baked[k].RecalculateBounds();
       if(j==0||j==24||j==54||j==288)Say(sk.name+" frame "+j+" weight "+sk.GetBlendShapeWeight(0)+" endpoint "+baked[k].vertices[baked[k].vertexCount-1]);
      }
      Capture(cam,360,d.name+"_"+j.ToString("000"));
     }
     foreach(var mesh in baked)Object.DestroyImmediate(mesh);Object.DestroyImmediate(scratch);
    }
    continue;
   }
   if(mode!="rough")Capture(cam,main?1080:540,id);
   var proxies=new List<GameObject>();
   if(c.name=="Title"||c.name=="Prep")proxies.Add(Block(1.27f,-1.25f,1.74f));
   else{proxies.Add(Block(0,-2.5f,1.74f));if(c.name=="Low"||c.name=="Side")proxies.Add(Block(0,2.5f,c.name=="Low"?3.35f:1.9f));else{proxies.Add(Block(-1.5f,2.5f,1.86f));proxies.Add(Block(1.5f,2.5f,1.86f));}}
   Capture(cam,540,id+"_Scale");foreach(var o in proxies)Object.DestroyImmediate(o);
  }
  Object.DestroyImmediate(go);Object.DestroyImmediate(cam.gameObject);
 }
 static void Produce(string mode){
  output=mode+"/";Directory.CreateDirectory(output);mats.Clear();
  foreach(string dir in new[]{"Materials","Motion","Meshes","Skies","Prefabs"})Directory.CreateDirectory(env+dir);
  AssetDatabase.Refresh();var list=Directory.GetFiles("data","*.json").Select(f=>JsonUtility.FromJson<Data>(File.ReadAllText(f))).ToList();
  if(mode=="rough"||mode=="print")foreach(var d in list)Make(d);
  if(mode=="rig"){foreach(var d in list.Where(n=>n.name=="DawnScreen"))Make(d);AssetDatabase.SaveAssets();AssetDatabase.Refresh();Produce("movie");return;}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();foreach(var d in list)Check(d,mode);
  Say("PASS "+mode);
 }
 public static void Start(){
  Say("READY");EditorApplication.update+=Watch;
 }
 static double last=0;
 static void Watch(){
  if(EditorApplication.timeSinceStartup<last)return;last=EditorApplication.timeSinceStartup+.25;
  if(!File.Exists("job.txt"))return;
  string mode=File.ReadAllText("job.txt").Trim(); File.Delete("job.txt");
  if(mode=="exit"){EditorApplication.Exit(0);return;}
  try{Produce(mode);}catch(Exception e){Say("FAIL "+e);}
 }
}

