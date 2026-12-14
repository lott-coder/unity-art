using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor;
using static UnityEngine.Mathf;
using Obj=UnityEngine.Object;

public static partial class Loom{
 const string A="Assets/SpringFX/",R="Assets/Resources/SpringFX/";
 static Vector3 X=Vector3.right,Y=Vector3.up,Z=Vector3.forward,O=Vector3.zero,U=Vector3.one;
 static Vector3 Rad(float a)=>Sin(a)*X+Cos(a)*Z;
 static Vector3 V(float x,float y,float z)=>new Vector3(x,y,z);
 static Color C(string s){Color c;ColorUtility.TryParseHtmlString("#"+s,out c);return c;}
 static System.Random rng=new System.Random(665);
 static float Rand(float a,float b)=>Mathf.Lerp(a,b,(float)rng.NextDouble());
 static Dictionary<string,Mesh> meshes=new Dictionary<string,Mesh>();
 static Dictionary<string,Material> dyes=new Dictionary<string,Material>();
 static List<string> book=new List<string>();
 static T Save<T>(T obj,string path)where T:Obj{
  var prev=AssetDatabase.LoadAssetAtPath<T>(path);if(!prev){AssetDatabase.CreateAsset(obj,path);return obj;}
  EditorUtility.CopySerialized(obj,prev);EditorUtility.SetDirty(prev);return prev;
 }
 static Material Dye(string name,string tex,int q,string color="ffffff",bool lit=false){
  var m=new Material(Shader.Find(lit?"Standard":"Tuochunji/SpringFX/Pigment")){name=name,renderQueue=q};
  m.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(A+"Paint/"+tex+".png");
  m.color=C(color); if(lit){m.SetFloat("_Glossiness",.19f);m.SetInt("_Cull",0);}
  return dyes[name]=Save(m,A+"Dyes/"+name+".mat");
 }
 class Cloth{
  public List<Vector3> v=new List<Vector3>(); public List<Vector2> uv=new List<Vector2>();public List<int> tri=new List<int>(); public List<Color> c=new List<Color>();
  public void Point(Vector3 pt,float x,float y,int tile=-1,Color? col=null){
   v.Add(pt);c.Add((col??Color.white).linear);uv.Add(tile<0?new Vector2(x,y):new Vector2((tile%4+.012f+x*.976f)*.25f,(3-tile/4+.012f+y*.976f)*.25f));
  }
  public void Surf(int h,int w,Action<float,float> act,bool flip=false){
   int start=v.Count;
   for(int i=0;i<=h;i++)for(int j=0;j<=w;j++){
    int a=v.Count;act((float)i/h,(float)j/w);
    if(i==h||j==w)continue;int b=a+1,e=b+w,f=e+1;
    tri.AddRange(flip?new[]{a,b,e,b,f,e}:new[]{a,e,b,b,e,f});
   }
  }
  public Mesh Bake(string key){
   var m=new Mesh(){name=key};if(v.Count>64000)m.indexFormat=IndexFormat.UInt32;
   m.SetVertices(v);m.SetColors(c);m.SetUVs(0,uv);m.SetTriangles(tri,0);m.RecalculateNormals();m.RecalculateBounds();m.RecalculateTangents();
   return meshes[key]=Save(m,A+"Mesh/"+key+".asset");
  }
 }
 static void Board(string id,int tile=-1,bool ground=false,float left=-.5f,float back=-.5f,float width=1,float height=1){
  var g=new Cloth();g.Surf(1,1,(t,u)=>g.Point(X*(left+width*u)+(ground?Z:Y)*(back+height*t),u,t,tile));g.Bake(id);
 }
 static void Polar(string name,float ri,float ro,int tile=-1,float start=0,float sweep=PI*2,int repeat=1){
  var g=new Cloth();
  g.Surf(192,1,(t,u)=>{var d=Rad(start+t*sweep);g.Point(d*Lerp(ri,ro,u),tile==-2?.5f+.5f*d.x*u:t*repeat,tile==-2?.5f+.5f*d.z*u:u,tile==-2?-1:tile);});
  g.Bake(name);
 }
 static void Extract(){
  var a=Obj.Instantiate(Resources.Load<GameObject>("SpringCast/Qinghe"));
  var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/SpringCast/Motions/Qinghe_ReturnSeed.anim");clip.SampleAnimation(a,92/30f);
  var s=a.GetComponentsInChildren<SkinnedMeshRenderer>(true).First(k=>k.name=="Offering");var b=a.GetComponentsInChildren<Transform>(true).First(k=>k.name=="FinalSeed");
  var mesh=new Mesh(){name="Kernel"};s.BakeMesh(mesh);var m=Matrix4x4.Translate(-b.position)*s.transform.localToWorldMatrix;
  mesh.vertices=mesh.vertices.Select(pt=>m.MultiplyPoint3x4(pt)).ToArray();mesh.normals=mesh.normals.Select(pt=>m.MultiplyVector(pt).normalized).ToArray();
  mesh.RecalculateBounds();mesh.RecalculateTangents();meshes["Kernel"]=Save(mesh,A+"Mesh/Kernel.asset");seedMats=s.sharedMaterials;
  Debug.Log("Kernel transfer local="+b.position.ToString("F6")+" extent="+mesh.bounds);
  Obj.DestroyImmediate(a);
 }
 static Material[] seedMats;
 static void Setup(){
  foreach(string f in Directory.GetFiles(A+"Paint","*.png")){
   var path=f.Replace('\\','/'); var ti=AssetImporter.GetAtPath(path) as TextureImporter;
   if(ti.userData=="Apricot2")continue;
   ti.userData="Apricot2";ti.alphaIsTransparency=true;ti.wrapMode=f.Contains("Haven")?TextureWrapMode.Repeat:TextureWrapMode.Clamp;
   ti.wrapModeV=TextureWrapMode.Clamp;ti.mipmapEnabled=true;ti.npotScale=TextureImporterNPOTScale.None;ti.anisoLevel=4;
   ti.textureCompression=TextureImporterCompression.CompressedHQ;
   var plat=ti.GetPlatformTextureSettings("Standalone");plat.overridden=true;plat.format=TextureImporterFormat.BC7;plat.maxTextureSize=2048;ti.SetPlatformTextureSettings(plat);ti.SaveAndReimport();
  }
  foreach(var q in new[]{("Core",3023,"fff5a1"),("Plum",3034,"ffffff"),("Jade",3032,"80ffd0"),("Ice",3037,"adf3ff"),("Amber",3033,"ffce68"),("Rose",3031,"ff7275"),("Leaf",3017,"ffffff"),("Stamp",3085,"ffffff"),("Tip",3131,"ffffd4"),("Thread",3026,"fff9b3"),("Shadow",3024,"467063"),("Glow",3021,"ffaf39")})Dye(q.Item1,"Apricot",q.Item2,q.Item3);
  Dye("Wood","Apricot",2000,"ffffff",true);
  foreach(var f in Directory.GetFiles(A+"Paint","*.png")){
   string k=Path.GetFileNameWithoutExtension(f);if(k=="Apricot")continue;
   Dye(k,k,k=="Warm"?3002:k.StartsWith("Route")?3018:k.StartsWith("Track")?3100:k.StartsWith("Lock")?3110:3120);
  }
  foreach(var it in new[]{("Bloom",0),("Petal",1),("Blade",2),("Dust",3),("Mark",4),("Crack",5),("Shard",6),("Flake",7),("Soft",8),("Dash",9),("Slash",10)})Board(it.Item1,it.Item2);
  Board("BloomFlat",0,true);Board("LeafFlat",2,true);Board("Feather",1,true);Board("Glint",3,true);Board("Haze",8,true);
  Board("Span",-1,true,-1,0,2,1);Polar("Circle",0,1,-2);Polar("Cap",0,1,-2,-PI*.5f,PI);Polar("Snowbank",1.0002f,1.46f,-1,0,2*PI,4);
  Polar("FrostField",1.46f,8,11);Polar("Ring",.943f,1,11);Polar("Hem",.97f,1,11);
  Polar("Cheek",.82f,1,11,-.64f,1.28f);Polar("Crescent",.965f,1,11,-1.24f,2.48f);
  Extract();
 }
 static GameObject root;static AnimationClip clip;static float len; static bool cyclic;
 static GameObject Node(string name,GameObject par=null){
  var g=new GameObject(name);g.transform.SetParent((par??root).transform,false);return g;
 }
 static GameObject Set(string name,string mesh,string mat,Vector3 at,Vector3 size,Vector3 rot=default,GameObject par=null){
  var g=Node(name,par);var t=g.transform;t.localPosition=at;t.localScale=size;t.localEulerAngles=rot;
  g.AddComponent<MeshFilter>().sharedMesh=meshes[mesh];
  var r=g.AddComponent<MeshRenderer>();r.sharedMaterials=mesh=="Kernel"?seedMats:new[]{dyes[mat]};
  r.shadowCastingMode=ShadowCastingMode.Off;r.receiveShadows=false;r.lightProbeUsage=LightProbeUsage.Off;r.reflectionProbeUsage=ReflectionProbeUsage.Off;
  return g;
 }
 static void Start(string key,float time,bool loop=false){
  len=time;cyclic=loop;root=new GameObject(key);
  clip=new AnimationClip{name=key,legacy=true,frameRate=60,wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever};
 }
 static void K(GameObject go,string prop,params float[] a){
  var c=new AnimationCurve();
  for(int j=0;j<a.Length;j+=2)c.AddKey(new Keyframe(a[j]*len,a[j+1]));
  for(int j=0;j<c.length;j++){AnimationUtility.SetKeyLeftTangentMode(c,j,AnimationUtility.TangentMode.Linear);AnimationUtility.SetKeyRightTangentMode(c,j,AnimationUtility.TangentMode.Linear);}
  clip.SetCurve(AnimationUtility.CalculateTransformPath(go.transform,root.transform),prop.StartsWith("material")?typeof(MeshRenderer):typeof(Transform),prop,c);
 }
 static void Fade(GameObject go,params float[] keys)=>K(go,"material._Opacity",keys);
 static void Scale(GameObject go,params float[] keys){
  for(int j=0;j<3;j++){var a=(float[])keys.Clone();for(int k=1;k<a.Length;k+=2)a[k]*=go.transform.localScale[j];K(go,"localScale."+"xyz"[j],a);}
 }
 static void Move(GameObject go,params (float t,Vector3 v)[] keys){
  for(int j=0;j<3;j++){int n=j;K(go,"localPosition."+"xyz"[j],keys.SelectMany(x=>new float[]{x.t,x.v[n]}).ToArray());}
 }
 static void Spin(GameObject go,params (float t,Vector3 v)[] keys){
  Quaternion prev=Quaternion.identity;
  var seq=keys.Select(k=>{var v=Quaternion.Euler(k.v);if(Quaternion.Dot(prev,v)<0)v=new Quaternion(-v.x,-v.y,-v.z,-v.w);prev=v;return(k.t,v);}).ToArray();
  for(int j=0;j<4;j++){int n=j;K(go,"localRotation."+"xyzw"[j],seq.SelectMany(x=>new float[]{x.t,x.v[n]}).ToArray());}
 }
 static void End(){
  if(!cyclic && clip.length<len-.00001f){
    var first=AnimationUtility.GetCurveBindings(clip).First();var curve=AnimationUtility.GetEditorCurve(clip,first);
    curve.AddKey(len,curve.Evaluate(len));AnimationUtility.SetEditorCurve(clip,first,curve);
  }
  clip.EnsureQuaternionContinuity(); clip=Save(clip,A+"Motion/"+root.name+".anim");
  var a=root.AddComponent<Animation>();a.AddClip(clip,clip.name);a.clip=clip;a.playAutomatically=true;a.cullingType=AnimationCullingType.AlwaysAnimate;
  clip.SampleAnimation(root,0);
  var ms=root.GetComponentsInChildren<MeshFilter>(true);book.Add(root.name+","+len+","+cyclic+","+ms.Length+","+ms.Sum(v=>v.sharedMesh.triangles.Length/3));
  PrefabUtility.SaveAsPrefabAsset(root,R+root.name+".prefab");Obj.DestroyImmediate(root);
 }
 public static void Make(){
   Setup();Botany();Ground();Combat();Home();
   File.WriteAllLines("manifest.csv",book);AssetDatabase.SaveAssets();
   Debug.Log("Finished weaving "+book.Count);
 }
}
