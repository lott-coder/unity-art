/* 单独离线装配工程的 Editor 工具。永不放进游戏。*/
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Globalization;
using Object=UnityEngine.Object;
public static class StormBake {
 const string Root="Assets/StormImpact/";
 static string T(string name)=>Root+"Sheets/SSAtlas_"+name+".png";
 static string P(string name)=>Root+"FX/SSFX_"+name+".prefab";
 static string A(string name)=>Root+"Animation/SSClip_"+name+".anim";
 static string C(string name)=>Root+"Animation/SSPlay_"+name+".controller";
 static string[] table=>File.ReadAllLines("../timing.tsv");
 static string[] audio=>Directory.GetFiles(Root,"*.wav",SearchOption.AllDirectories).Select(a=>a.Replace('\\','/')).OrderBy(a=>a).ToArray();
 static void Assert(bool ok,string msg){if(!ok)throw new Exception(msg);}
 static Sprite[] Frames(string name)=>AssetDatabase.LoadAllAssetsAtPath(T(name)).OfType<Sprite>().OrderBy(s=>s.name).ToArray();
 static void ImportAudio(){
  foreach(string path in audio){
   bool loop=path.Contains("/Music/");
   AudioImporter ai=(AudioImporter)AssetImporter.GetAtPath(path);
   var s=ai.defaultSampleSettings;
   s.compressionFormat=loop?AudioCompressionFormat.Vorbis:AudioCompressionFormat.PCM;
   s.quality=.79f;s.sampleRateSetting=AudioSampleRateSetting.PreserveSampleRate;
   s.loadType=loop?AudioClipLoadType.CompressedInMemory:AudioClipLoadType.DecompressOnLoad;
   ai.forceToMono=false;ai.loadInBackground=false;ai.preloadAudioData=true;ai.ambisonic=false;
   ai.defaultSampleSettings=s;ai.SaveAndReimport();
  }
 }
 public static void Bake(){
  foreach(string dir in new[]{"FX","Animation"})if(!AssetDatabase.IsValidFolder(Root+dir))AssetDatabase.CreateFolder("Assets/StormImpact",dir);
  ImportAudio();
  foreach(string row in table){
   string[] d=row.Split('\t');string name=d[0];int size=int.Parse(d[1]),cols=int.Parse(d[3]);float span=float.Parse(d[2],CultureInfo.InvariantCulture);
   int[] ticks=d[4].Split(',').Select(int.Parse).ToArray();
   var tex=(TextureImporter)AssetImporter.GetAtPath(T(name));
   tex.textureType=TextureImporterType.Sprite;tex.spriteImportMode=SpriteImportMode.Multiple;
   tex.spritePixelsPerUnit=size/span;tex.npotScale=TextureImporterNPOTScale.None;
   tex.maxTextureSize=2048;tex.sRGBTexture=true;tex.alphaIsTransparency=true;
   tex.filterMode=FilterMode.Bilinear;tex.wrapMode=TextureWrapMode.Clamp;
   tex.isReadable=false;tex.mipmapEnabled=false;tex.textureCompression=TextureImporterCompression.Uncompressed;
   var standalone=tex.GetPlatformTextureSettings("Standalone");
   standalone.overridden=true;standalone.maxTextureSize=2048;standalone.format=TextureImporterFormat.BC7;
   standalone.compressionQuality=75;tex.SetPlatformTextureSettings(standalone);
   var s=new TextureImporterSettings();tex.ReadTextureSettings(s);s.spriteMeshType=SpriteMeshType.FullRect;s.spriteExtrude=0;tex.SetTextureSettings(s);
   var cells=new List<SpriteMetaData>();
   for(int i=0;i<ticks.Length;i++)cells.Add(new SpriteMetaData{name=name+"_"+i.ToString("00"),alignment=0,pivot=new Vector2(.5f,.5f),
     rect=new Rect((i%cols)*size,((ticks.Length+cols-1)/cols-1-i/cols)*size,size,size)});
   tex.spritesheet=cells.ToArray();tex.SaveAndReimport();
   Sprite[] sprites=Frames(name);Assert(sprites.Length==ticks.Length,"slice "+name);
   AnimationClip clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(A(name));
   if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,A(name));}
   clip.frameRate=60;clip.wrapMode=WrapMode.ClampForever;
   var keys=new List<ObjectReferenceKeyframe>();int at=0;
   for(int i=0;i<ticks.Length;i++){keys.Add(new ObjectReferenceKeyframe{time=at/60f,value=sprites[i]});at+=ticks[i];}
   keys.Add(new ObjectReferenceKeyframe{time=at/60f,value=null});
   AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve("",typeof(SpriteRenderer),"m_Sprite"),keys.ToArray());
   var conf=AnimationUtility.GetAnimationClipSettings(clip);conf.loopTime=false;conf.startTime=0;conf.stopTime=at/60f;AnimationUtility.SetAnimationClipSettings(clip,conf);
   EditorUtility.SetDirty(clip);
   AnimatorController ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(C(name));
   if(!ctrl){ctrl=AnimatorController.CreateAnimatorControllerAtPathWithClip(C(name),clip);}
   ctrl.layers[0].stateMachine.defaultState.name="Impact";
   var go=new GameObject("SSFX_"+name);var sr=go.AddComponent<SpriteRenderer>();
   sr.sprite=sprites[0];sr.sortingOrder=100;
   var anim=go.AddComponent<Animator>();anim.runtimeAnimatorController=ctrl;anim.applyRootMotion=false;
   anim.cullingMode=AnimatorCullingMode.AlwaysAnimate;anim.updateMode=AnimatorUpdateMode.UnscaledTime;
   PrefabUtility.SaveAsPrefabAsset(go,P(name));Object.DestroyImmediate(go);
  }
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();Verify();
 }
 public static void Verify(){
  List<string> report=new List<string>();report.Add(Application.unityVersion+" batch import / standalone, animation sampling. Real-time playback and full game not tested.");
  long bytes=0;int count=0;
  foreach(var row in table){
   string[] d=row.Split('\t');string name=d[0];int size=int.Parse(d[1]);float span=float.Parse(d[2],CultureInfo.InvariantCulture);
   int[] ticks=d[4].Split(',').Select(int.Parse).ToArray();
   var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(P(name));var go=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
   var sr=go.GetComponent<SpriteRenderer>();var ac=go.GetComponent<Animator>().runtimeAnimatorController as AnimatorController;
   Assert(ac!=null && sr.sprite && sr.sharedMaterial && sr.sharedMaterial.shader!=null,name+" binding");
   var clip=ac.animationClips[0];var ss=Frames(name);
   Assert(ss.Length==ticks.Length && !clip.isLooping && Mathf.Abs(60*clip.length-ticks.Sum()-1)<.01f,name+" timing "+clip.length);
   Assert(AssetDatabase.GetDependencies(P(name),true).All(k=>k.StartsWith(Root)||!k.StartsWith("Assets/")),name+" external");
   var tex=sr.sprite.texture;
   Assert(!tex.isReadable && tex.width==int.Parse(d[3])*size && tex.height==size*((ticks.Length+int.Parse(d[3])-1)/int.Parse(d[3])),name+" atlas");
   bytes+=tex.width*tex.height*(tex.format==TextureFormat.BC7?1:4);
   for(int round=0;round<2;round++){
    go.transform.localScale=new Vector3(round==0?1:-1,1,1);
    int cursor=0;
    for(int i=0;i<ticks.Length;i++){
     for(int j=0;j<ticks[i];j++){
      clip.SampleAnimation(go,(cursor+.03f)/60f);
      Assert(sr.sprite==ss[i],name+" frame "+cursor+" expected "+ss[i]+" got "+sr.sprite);
      Assert((sr.sprite.pivot-Vector2.one*(size/2f)).magnitude<.01f && Mathf.Abs(sr.sprite.bounds.size.x-span)<.001f,name+" size");
      cursor++;
     }
    }
    clip.SampleAnimation(go,(cursor+.03f)/60f);Assert(sr.sprite==null,name+" did not clear");
    clip.SampleAnimation(go,clip.length);Assert(sr.sprite==null,name+" final retained");
   }
   report.Add(name+" frames="+ss.Length+" ticks="+ticks.Sum()+" width="+span+" "+tex.format+" "+tex.width+"x"+tex.height+" sampled right/left, end=null");
   count+=ss.Length;Object.DestroyImmediate(go);
  }
  foreach(string path in audio){
   var clip=AssetDatabase.LoadAssetAtPath<AudioClip>(path);bool loop=path.Contains("/Music/");
   Assert(clip && clip.frequency==48000 && clip.channels==(loop?2:1) && clip.samples>4000 && clip.preloadAudioData,path);
   Assert(clip.loadType==(loop?AudioClipLoadType.CompressedInMemory:AudioClipLoadType.DecompressOnLoad),path+" load");
   report.Add(clip.name+" "+clip.frequency+" Hz / "+clip.channels+" ch / "+clip.samples+" samples, "+clip.loadType);
  }
  string summary="Storm verified: "+table.Length+" FX, "+count+" sprites, "+bytes+" bytes (texture data), "+audio.Length+" audio";
  report.Add(summary);Debug.Log(summary);File.WriteAllLines("../UnityCheck.txt",report);
 }
}
