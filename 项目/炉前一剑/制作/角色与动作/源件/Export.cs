// Isolated Unity 2021.3.53f1 offline serialization of authored meshes, skinned poses and curves.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using Obj=UnityEngine.Object;
public static class Export
{
 public const string Home="Assets/Game/Art/ForgeFighters/";
 [Serializable] public class Geo{public float[] v,uv,w;public int[] tri;}
 [Serializable] public class Bone{public string name,parent;public float[] rest;}
 [Serializable] public class Rig{public Bone[] bones;}
 [Serializable] public class Take{public string name;public float duration;public bool loop;public float[] times,values;}
 [Serializable] public class Library{public Take[] clips;}
 static string Read(string id)=>File.ReadAllText("../Cache/"+id+".json");
 static Vector3 V(float[] a,int i=0)=>new Vector3(a[i],a[i+1],a[i+2]);
 static GameObject Node(string n,Transform parent=null){
  var go=new GameObject(n);go.transform.SetParent(parent,false);return go;
 }
 static T Save<T>(T asset,string file) where T:Obj{
  string p=Home+file;
  T old=AssetDatabase.LoadAssetAtPath<T>(p);
  if(!old){AssetDatabase.CreateAsset(asset,p);return asset;}
  EditorUtility.CopySerialized(asset,old);EditorUtility.SetDirty(old);Obj.DestroyImmediate(asset);return old;
 }
 static Material Pigment(){
  var shader=Shader.Find("Standard");
  var mat=new Material(shader){name="FireAndWater"};
  foreach(var name in new[]{"Lacquer","Temper"}){
   string path=Home+name+".png";
   var imp=(TextureImporter)AssetImporter.GetAtPath(path);imp.sRGBTexture=name=="Lacquer";imp.mipmapEnabled=true;imp.wrapMode=TextureWrapMode.Clamp;
   imp.alphaIsTransparency=false;imp.anisoLevel=4;imp.maxTextureSize=2048;
   var pc=imp.GetPlatformTextureSettings("Standalone");pc.name="Standalone";pc.overridden=true;pc.maxTextureSize=2048;pc.format=TextureImporterFormat.BC7;pc.compressionQuality=65;imp.SetPlatformTextureSettings(pc);
   imp.SaveAndReimport();mat.SetTexture(name=="Lacquer"?"_MainTex":"_MetallicGlossMap",AssetDatabase.LoadAssetAtPath<Texture2D>(path));
  }
  mat.EnableKeyword("_METALLICGLOSSMAP");mat.SetFloat("_GlossMapScale",.91f);mat.SetFloat("_GlossyReflections",.0f);mat.EnableKeyword("_GLOSSYREFLECTIONS_OFF");
  mat.color=new Color(1.02f,1.02f,1.02f);return Save(mat,"FireAndWater.mat");
 }
 static Mesh ToMesh(string name,Transform[] bones){
  var g=JsonUtility.FromJson<Geo>(Read(name));int n=g.v.Length/3;
  var m=AssetDatabase.LoadAssetAtPath<Mesh>(Home+name+".asset");bool existing=m;
  if(existing)m.Clear(false);else m=new Mesh(){name=name};
  var v=new Vector3[n];var uv=new Vector2[n];var weights=new BoneWeight[n];
  if(n>65535)m.indexFormat=UnityEngine.Rendering.IndexFormat.UInt32;
  for(int i=0;i<n;i++){
   v[i]=V(g.v,i*3);uv[i]=new Vector2(g.uv[i*2],g.uv[i*2+1]);
   int j=i*3;weights[i]=new BoneWeight{boneIndex0=(int)g.w[j],boneIndex1=(int)g.w[j+1],weight0=1-g.w[j+2],weight1=g.w[j+2]};
  }
  m.vertices=v;m.uv=uv;m.triangles=g.tri;
  m.RecalculateNormals();var norms=m.normals;
  var seams=new Dictionary<Vector3,List<int>>();
  for(int i=0;i<n;i++){if(!seams.ContainsKey(v[i]))seams.Add(v[i],new List<int>());seams[v[i]].Add(i);}
  var merged=(Vector3[])norms.Clone();
  foreach(var list in seams.Values)if(list.Count>1)foreach(int i in list){
   Vector3 t=norms[i];foreach(int j in list)if(i!=j && Vector3.Dot(norms[i],norms[j])>.51f)t+=norms[j];
   merged[i]=t.normalized;
  }
  m.normals=merged;m.RecalculateTangents();m.RecalculateBounds();
  if(bones!=null){m.bindposes=bones.Select(b=>b.worldToLocalMatrix).ToArray();m.boneWeights=weights;}
  Debug.Log("BUDGET "+name+" vertices "+n+" tris "+g.tri.Length/3+" zero normals "+merged.Count(z=>z.sqrMagnitude<.01f));
  if(existing)EditorUtility.SetDirty(m);else AssetDatabase.CreateAsset(m,Home+name+".asset");
  return m;
 }
 static AnimationClip Clip(Take take,string[] paths,string folder){
  var clip=new AnimationClip{name=take.name,legacy=true,frameRate=60,wrapMode=take.loop?WrapMode.Loop:WrapMode.ClampForever};
  string[] props={"localPosition.x","localPosition.y","localPosition.z","localRotation.x","localRotation.y","localRotation.z","localRotation.w"};
  for(int b=0;b<paths.Length;b++)for(int c=0;c<7;c++){
   int n=take.times.Length;
   float F(int j)=>take.values[(j*paths.Length+b)*7+c];
   var keys=new Keyframe[n];
   for(int j=0;j<n;j++){
    float value=F(j);
    float left=j==0?0:(value-F(j-1))/(take.times[j]-take.times[j-1]);
    float right=j==n-1?0:(F(j+1)-value)/(take.times[j+1]-take.times[j]);
    keys[j]=new Keyframe(take.times[j],value,left,right);
   }
   if(keys.All(k=>Mathf.Abs(k.value-keys[0].value)<.000001f))keys=new[]{keys[0],keys[n-1]};
   clip.SetCurve(paths[b],typeof(Transform),props[c],new AnimationCurve(keys));
  }
  clip.EnsureQuaternionContinuity();return Save(clip,folder+"/"+take.name+".anim");
 }
 static void Actor(string name,bool enemy,Material mat){
  var data=JsonUtility.FromJson<Rig>("{\"bones\":"+Read(name+"Rig")+"}").bones;
  var g=Node(name);var map=new Dictionary<string,Transform>{{"",g.transform}};
  var bones=new List<Transform>();
  foreach(var b in data){
   var o=Node(b.name,map[b.parent]);o.transform.position=V(b.rest);
   map.Add(b.name,o.transform);bones.Add(o.transform);
  }
  var grip=map["Grip"];
  var blade=Node(name+"Dao",grip);
  blade.AddComponent<MeshFilter>().sharedMesh=ToMesh(name+"Dao",null);blade.AddComponent<MeshRenderer>().sharedMaterial=mat;
  Node("BladeBase",grip).transform.localPosition=Vector3.forward*.15f;
  Node("BladeTip",grip).transform.localPosition=Vector3.forward*(enemy?1.56f:1.32f);
  Node("RearGrip",grip).transform.localPosition=Vector3.back*.17f;
  var skin=Node("Costume",g.transform).AddComponent<SkinnedMeshRenderer>();
  skin.sharedMesh=ToMesh(name,bones.ToArray());skin.bones=bones.ToArray();skin.rootBone=g.transform;
  skin.quality=SkinQuality.Bone2;skin.localBounds=new Bounds(new Vector3(0,1.16f,0),new Vector3(3.9f,3,3.95f));skin.sharedMaterial=mat;
  var anim=g.AddComponent<Animation>();anim.playAutomatically=false;anim.cullingType=AnimationCullingType.AlwaysAnimate;
  var clips=JsonUtility.FromJson<Library>(Read(name+"Moves")).clips;
  var paths=bones.Select(b=>AnimationUtility.CalculateTransformPath(b,g.transform)).ToArray();
  if(!AssetDatabase.IsValidFolder(Home+name))AssetDatabase.CreateFolder(Home.TrimEnd('/'),name);
  foreach(var take in clips){
   var clip=Clip(take,paths,name);anim.AddClip(clip,clip.name);
   if(clip.name==(enemy?"Guard":"Ready"))anim.clip=clip;
  }
  anim.clip.SampleAnimation(g,0);
  PrefabUtility.SaveAsPrefabAsset(g,Home+name+".prefab");Obj.DestroyImmediate(g);
 }
 public static void Safe(){if(File.ReadAllText("../owner.txt").Trim()!="01a29cb7-9685-7051-857d-388f748f6490")throw new Exception("Wrong stage");}
 public static void Refine(){
  Safe();
  string name="Shijian";
  var g=AssetDatabase.LoadAssetAtPath<GameObject>(Home+name+".prefab");
  var paths=g.GetComponentInChildren<SkinnedMeshRenderer>().bones.Select(b=>AnimationUtility.CalculateTransformPath(b,g.transform)).ToArray();
  foreach(var take in JsonUtility.FromJson<Library>(Read(name+"Moves")).clips)
   if(take.name.StartsWith("Brace")||take.name=="Block")Clip(take,paths,name);
  AssetDatabase.SaveAssets();
 }
 public static void Build(){
  Safe();var mat=Pigment();
  Actor("Shijian",false,mat);Actor("Xuanzhen",true,mat);AssetDatabase.SaveAssets();
  Debug.Log("CHECK serialization done");
 }
}
