using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Text;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static partial class Hearth {
 static string home=Path.GetFullPath(".."+Path.DirectorySeparatorChar+".."+Path.DirectorySeparatorChar+"exports");
 const string dir="Assets/SpringFauna/",pref="Assets/Resources/SpringFauna/";
 static string[] ids={"Hantuan","Xueque","Keguan","Shibei","Duanxian","Shuangguan"};
 static string Word(BinaryReader f)=>Encoding.ASCII.GetString(f.ReadBytes(f.ReadInt32()));
 static Vector3 V(BinaryReader f){float x=f.ReadSingle(),y=f.ReadSingle(),z=f.ReadSingle();return new Vector3(x,z,y);}
 static T Save<T>(T obj,string path) where T:Object {
  var old=AssetDatabase.LoadAssetAtPath<T>(path);
  if(old){if(old is Mesh dst && obj is Mesh src){dst.Clear();dst.indexFormat=src.indexFormat;dst.vertices=src.vertices;dst.triangles=src.triangles;dst.uv=src.uv;dst.normals=src.normals;dst.boneWeights=src.boneWeights;dst.bindposes=src.bindposes;dst.tangents=src.tangents;dst.RecalculateBounds();}else EditorUtility.CopySerialized(obj,old);EditorUtility.SetDirty(old);return old;}
  AssetDatabase.CreateAsset(obj,path);return obj;
 }
 public static void Import(){
  Directory.CreateDirectory(pref);
  foreach(var n in ids)Directory.CreateDirectory(dir+n);
  AssetDatabase.Refresh();
  var mat=new Material(Shader.Find("Standard"));mat.name="Hearth";
  foreach(var v in new[]{"Hearth","Finish"}){
   var path=dir+v+".png";var it=(TextureImporter)AssetImporter.GetAtPath(path);it.sRGBTexture=v=="Hearth";it.maxTextureSize=2048;it.mipmapEnabled=true;it.textureCompression=TextureImporterCompression.CompressedHQ;it.alphaIsTransparency=false;it.SaveAndReimport();
   mat.SetTexture(v=="Hearth"?"_MainTex":"_MetallicGlossMap",AssetDatabase.LoadAssetAtPath<Texture2D>(path));
  }
  mat.EnableKeyword("_METALLICGLOSSMAP");mat.SetFloat("_GlossMapScale",.84f);mat.SetFloat("_Glossiness",.22f);mat.SetColor("_EmissionColor",new Color(.105f,.096f,.085f));mat.SetTexture("_EmissionMap",mat.mainTexture);mat.EnableKeyword("_EMISSION");
  mat=Save(mat,dir+"Hearth.mat");
  foreach(var n in ids)Build(n,mat);
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  Check();
 }
 static void Build(string id,Material mat){
  var g=new GameObject(id);var a=g.AddComponent<Animation>();a.playAutomatically=true;a.cullingType=AnimationCullingType.AlwaysAnimate;
  var bones=new List<Transform>();var paths=new Dictionary<string,Transform>();
  var root=dir+id+"/";
  using(var f=new BinaryReader(File.OpenRead(Path.Combine(home,id+".loom")))){
   int nb=f.ReadInt32();
   for(int i=0;i<nb;i++){
    var n=Word(f);int p=f.ReadInt32();var t=new GameObject(n).transform;
    t.SetParent(p<0?g.transform:bones[p],false);t.position=V(f);bones.Add(t);paths.Add(n,t);
   }
   int nm=f.ReadInt32();for(int k=0;k<nm;k++){
    var n=Word(f);var mesh=new Mesh{name=id+"_"+n};int nv=f.ReadInt32(),ni=f.ReadInt32();
    var verts=new Vector3[nv];var norm=new Vector3[nv];var uv=new Vector2[nv];var bw=new BoneWeight[nv];var tri=new int[ni];
    for(int i=0;i<nv;i++){verts[i]=V(f);norm[i]=V(f);uv[i]=new Vector2(f.ReadSingle(),f.ReadSingle());}
    for(int i=0;i<nv;i++)bw[i]=new BoneWeight{boneIndex0=f.ReadInt32(),weight0=1};
    for(int i=0;i<ni;i+=3){tri[i]=f.ReadInt32();tri[i+2]=f.ReadInt32();tri[i+1]=f.ReadInt32();}
    mesh.indexFormat=nv>65534?IndexFormat.UInt32:IndexFormat.UInt16;
    mesh.vertices=verts;mesh.normals=norm;mesh.uv=uv;mesh.triangles=tri;mesh.boneWeights=bw;mesh.bindposes=bones.Select(t=>t.worldToLocalMatrix).ToArray();mesh.RecalculateTangents();mesh.RecalculateBounds();
    var o=new GameObject(n);o.transform.SetParent(g.transform,false);var sm=o.AddComponent<SkinnedMeshRenderer>();
    sm.sharedMesh=Save(mesh,root+n+".asset");sm.sharedMaterial=mat;sm.rootBone=bones[0];sm.bones=bones.ToArray();sm.localBounds=new Bounds(new Vector3(0,1,0),Vector3.one*7.5f);
    o.SetActive(n!="Spring" && n!="Cracked");
   }
  }
  using(var f=new BinaryReader(File.OpenRead(Path.Combine(home,id+".beats")))){
   int nc=f.ReadInt32();for(int i=0;i<nc;i++){
    int count=f.ReadInt32()+1;bool loop=f.ReadInt32()!=0;int nb=f.ReadInt32();var name=Word(f);var clip=new AnimationClip{name=name,legacy=true,frameRate=30,wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever};
    for(int j=0;j<nb;j++){
     var bone=Word(f);var t=paths[bone];var path=AnimationUtility.CalculateTransformPath(t,g.transform);
     var cs=new Keyframe[10][];for(int u=0;u<10;u++)cs[u]=new Keyframe[count];
     for(int k=0;k<count;k++){
      var p=t.localPosition+V(f);var q=-V(f);var w=f.ReadSingle();var s=V(f);
      float[] vals={p.x,p.y,p.z,q.x,q.y,q.z,w,s.x,s.y,s.z};
      for(int u=0;u<10;u++)cs[u][k]=new Keyframe(k/30f,vals[u]);
     }
     for(int u=0;u<10;u++){
      var field=u<3?"localPosition."+"xyz"[u]:u<7?"localRotation."+"xyzw"[u-3]:"localScale."+"xyz"[u-7];
      for(int k=0;k<count;k++){if(k>0)cs[u][k].inTangent=(cs[u][k].value-cs[u][k-1].value)*30;if(k<count-1)cs[u][k].outTangent=(cs[u][k+1].value-cs[u][k].value)*30;}
      var keys=cs[u];
      if(keys.All(m=>Math.Abs(m.value-keys[0].value)<1e-6f))keys=new[]{keys.First(),keys.Last()};
      clip.SetCurve(path,typeof(Transform),field,new AnimationCurve(keys));
     }
    }
    // one-shot visibility changes leave combat shell count under independent gameplay control
    foreach(Transform child in g.transform){
     bool? vis=null;
     if(child.name.StartsWith("Shell_")){
      if(name=="Break" || name=="Exposed" || name=="Purify" || name=="Free")vis=false;
      if(name=="Wake")vis=true;
     }
     if(child.name=="Spring" && new[]{"Break","Exposed","Wake","Purify","Free"}.Contains(name))vis=name=="Free"||name=="Purify";
     if(child.name=="AntlerFrost" && (name=="Purify"||name=="Free"||name=="Crack"))vis=false;
     if(child.name=="Cracked" && (name=="Purify"||name=="Free"||name=="Crack"))vis=name=="Crack";
     if(vis.HasValue)clip.SetCurve(child.name,typeof(GameObject),"m_IsActive",AnimationCurve.Constant(0,clip.length,vis.Value?1:0));
    }
    clip.EnsureQuaternionContinuity();clip=Save(clip,root+name+".anim");a.AddClip(clip,name);if(name=="Idle")a.clip=clip;
   }
  }
  PrefabUtility.SaveAsPrefabAsset(g,pref+id+".prefab");Object.DestroyImmediate(g);
 }
}

