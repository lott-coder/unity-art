// Offline export of the authored OBJ modules and painted textures to a native prefab.
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor;
using System;
using System.IO;
using Obj=UnityEngine.Object;
public static class ArenaExport{
 const string home="Assets/Game/Art/ForgeArena/";
 static GameObject root;
 static Material map(string name,bool floor=false){
  var png=home+name+".png";var tex=(TextureImporter)AssetImporter.GetAtPath(png);
  tex.maxTextureSize=4096;tex.textureCompression=TextureImporterCompression.Uncompressed;tex.mipmapEnabled=name!="IronPigments";
  if(name=="QuenchedSlate"||name=="Evenfall"||name=="IronPigments"){
   var pc=tex.GetPlatformTextureSettings("Standalone");pc.name="Standalone";pc.overridden=true;pc.format=TextureImporterFormat.BC7;pc.maxTextureSize=4096;pc.compressionQuality=60;tex.SetPlatformTextureSettings(pc);
  }
  tex.npotScale=TextureImporterNPOTScale.None;tex.wrapMode=name=="Evenfall"?TextureWrapMode.Repeat:TextureWrapMode.Clamp;tex.anisoLevel=floor?8:1;tex.SaveAndReimport();
  var fp=home+name+".mat";var mat=AssetDatabase.LoadAssetAtPath<Material>(fp);
  var shader=Shader.Find(floor?"Standard":"Unlit/Texture");
  if(!mat){mat=new Material(shader); AssetDatabase.CreateAsset(mat,fp);}
  mat.shader=shader;mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(png);
  if(floor){mat.SetFloat("_Glossiness",.27f);mat.SetFloat("_Metallic",.07f);mat.SetFloat("_GlossyReflections",0);mat.EnableKeyword("_GLOSSYREFLECTIONS_OFF");mat.color=new Color(.81f,.82f,.83f);}
  EditorUtility.SetDirty(mat);return mat;
 }
 static int triangles,vertices;
 static void part(string file,Material mat){
  string obj=home+file+".obj";var imp=(ModelImporter)AssetImporter.GetAtPath(obj);imp.globalScale=1;imp.importNormals=ModelImporterNormals.Calculate;imp.normalSmoothingAngle=20;
  imp.importAnimation=false;imp.importCameras=false;imp.importLights=false;imp.addCollider=false;imp.materialImportMode=ModelImporterMaterialImportMode.None;imp.isReadable=false;imp.SaveAndReimport();
  Mesh mesh=AssetDatabase.LoadAssetAtPath<Mesh>(obj);
  if(!mesh)throw new Exception("no Mesh "+obj);
  var t=new GameObject(file,typeof(MeshFilter),typeof(MeshRenderer));t.transform.SetParent(root.transform,false);
  t.GetComponent<MeshFilter>().sharedMesh=mesh;var renderer=t.GetComponent<MeshRenderer>();renderer.sharedMaterial=mat;
  renderer.shadowCastingMode=ShadowCastingMode.Off;renderer.receiveShadows=file=="DuelStone";renderer.lightProbeUsage=LightProbeUsage.Off;renderer.reflectionProbeUsage=ReflectionProbeUsage.Off;
  Debug.Log("PART "+file+" "+mesh.bounds+" "+mesh.vertexCount+" "+mesh.GetIndexCount(0)/3);
  vertices+=mesh.vertexCount;triangles+=(int)mesh.GetIndexCount(0)/3;
  if(file=="DuelStone"&&Mathf.Abs(mesh.bounds.size.x-16.48f)>.01f)throw new Exception("radius mismatch");
 }
 static Light lamp(string name,Color tint,float strength,float pitch,float yaw,bool key){
  var l=new GameObject(name,typeof(Light)).GetComponent<Light>();l.transform.SetParent(root.transform,false);l.type=LightType.Directional;l.color=tint;l.intensity=strength;
  l.transform.localRotation=Quaternion.Euler(pitch,yaw,0);l.shadows=key?LightShadows.Soft:LightShadows.None;l.shadowStrength=.76f;l.shadowBias=.024f;l.shadowNormalBias=.23f;return l;}
 public static void Gray(){Run(true);}
 public static void Final(){Run(false);}
 public static void Run(bool gray){
  root=new GameObject("ForgeArena");var palette=map("IronPigments");
  var stone=map("QuenchedSlate",true);var sky=map("Evenfall");var bed=map("Firebed");
  part("DuelStone",stone);part("Mists",sky);part("Annulus",palette);
  if(gray)part("Study",palette);
  else{
   foreach(string n in new[]{"Foundry","Crane","Portal","Highlands","OldPines","ForgeBanners"})part(n,palette);
   part("Hearth",bed);part("Coals",palette);
   var glow=map("AshGlow");glow.shader=Shader.Find("Legacy Shaders/Particles/Additive");glow.SetColor("_TintColor",new Color(1f,.83f,.61f,.22f));EditorUtility.SetDirty(glow);part("ReflectedHeat",glow);
   var coalLayer = root.transform.Find("Coals");
   var anim = coalLayer.gameObject.AddComponent<Animation>();
   string filename=home+"Bellows.anim";
   AnimationClip clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(filename);
   if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,filename);}
   clip.ClearCurves();clip.legacy=true;clip.wrapMode=WrapMode.Loop;clip.frameRate=30;
   var pulse=new AnimationCurve();int i=0;
   foreach(float rise in new float[]{1,.936f,1.061f,1.023f,.973f,1.047f,.989f,.92f,1.028f,1.065f,1.013f,.966f,1.024f,1.048f,.963f,.996f,1.058f,.982f,.948f,1}){
    pulse.AddKey(i/6f,rise);i++;
   }
   for(int j=0;j<pulse.length;j++)pulse.SmoothTangents(j,0);
   pulse.MoveKey(0,new Keyframe(0,1,0,0));pulse.MoveKey(pulse.length-1,new Keyframe(19f/6,1,0,0));
   clip.SetCurve("",typeof(Transform),"localScale.y",pulse);clip.SetCurve("",typeof(Transform),"localScale.x",AnimationCurve.Constant(0,19f/6,1.135f));clip.SetCurve("",typeof(Transform),"localScale.z",AnimationCurve.Constant(0,19f/6,1.135f));
   EditorUtility.SetDirty(clip);anim.AddClip(clip,"Bellows");anim.clip=clip;anim.playAutomatically=true;anim.cullingType=AnimationCullingType.BasedOnRenderers;
  }
  lamp("ColdMoon",new Color(.86f,.915f,1f),1.02f,47,-37,true);
  lamp("LastSun",new Color(1f,.61f,.38f),.76f,17,129,false);
  foreach(Transform child in root.transform){
   if(child.GetComponent<MeshFilter>() && child.name!="Mists" && child.name!="Annulus" && child.name!="DuelStone")
    child.localScale=new Vector3(1.135f,1f,1.135f);
   child.rotation=Quaternion.Euler(0,-35,0)*child.rotation;
  }
  var pf=PrefabUtility.SaveAsPrefabAsset(root,home+"ForgeArena.prefab");AssetDatabase.SaveAssets();Obj.DestroyImmediate(root);
  foreach(var r in pf.GetComponentsInChildren<MeshRenderer>())if(!r.sharedMaterial||!r.sharedMaterial.mainTexture||!r.GetComponent<MeshFilter>().sharedMesh)throw new Exception("missing "+r.name);
  Debug.Log("ARENA_PASS "+triangles+" tris "+vertices+" vertices");Proof.Render();
 }
}




