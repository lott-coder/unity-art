// Offline Unity 2021.3 art press / readback. Never add this utility to the game.
using System;
using System.IO;
using System.Linq;
using System.Text;
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using Obj=UnityEngine.Object;
public static class StreetPress {
 [Serializable] public class Run { public string n; public float end; public Track[] frames; public Lamp[] live; }
 [Serializable] public class Track { public string name; public int ppu,sort; public float follow; public float[] box; }
 [Serializable] public class Lamp { public string key; public float x,y,s; }
 [Serializable] public class Loop { public string key; public int w,h,cols,cells; public float seconds; }
 [Serializable] public class Data { public Run[] runs; public Loop[] details; }
 const string Root="Assets/Resources/Backbeat/Streets/", Old="Assets/Resources/Backbeat/Stages/";
 static string Output=>Environment.GetEnvironmentVariable("BB_OUT");
 static Data input=>JsonUtility.FromJson<Data>(File.ReadAllText("routes.json"));
 static string PathOf(string n)=>Root+"Art/"+n+".png";
 static void Check(bool yes,string msg){if(!yes)throw new Exception(msg);}
 static Sprite[] Sheet(string file)=>AssetDatabase.LoadAllAssetsAtPath(file).OfType<Sprite>().OrderBy(r=>r.name).ToArray();
 static void Import(string file,int ppu,Loop loop=null) {
  var t=AssetImporter.GetAtPath(file) as TextureImporter;
  t.textureType=TextureImporterType.Sprite;
  t.spriteImportMode=loop!=null?SpriteImportMode.Multiple:SpriteImportMode.Single;
  t.alphaIsTransparency=true;t.isReadable=false;t.sRGBTexture=true;t.spritePixelsPerUnit=ppu;
  t.mipmapEnabled=false;t.filterMode=FilterMode.Bilinear;t.wrapMode=TextureWrapMode.Clamp;
  t.maxTextureSize=8192;t.npotScale=TextureImporterNPOTScale.None;t.textureCompression=TextureImporterCompression.Uncompressed;
  TextureImporterSettings opts=new TextureImporterSettings();t.ReadTextureSettings(opts);
  opts.spriteMeshType=SpriteMeshType.FullRect;opts.spriteGenerateFallbackPhysicsShape=false;t.SetTextureSettings(opts);
  if(loop!=null) {
   int rows=(loop.cells+loop.cols-1)/loop.cols;
   t.spritesheet=Enumerable.Range(0,loop.cells).Select(i=>new SpriteMetaData{name=loop.key+"_"+i.ToString("00"),
    alignment=0,pivot=new Vector2(.5f,.5f),rect=new Rect(2+i%loop.cols*(loop.w+4),2+(rows-i/loop.cols-1)*(loop.h+4),loop.w,loop.h)}).ToArray();
  } else {
   t.GetSourceTextureWidthAndHeight(out int width,out int height);
   if(width%4==0 && height%4==0){
    var win=t.GetPlatformTextureSettings("Standalone");
    win.overridden=true;win.maxTextureSize=8192;win.format=TextureImporterFormat.BC7;win.compressionQuality=50;
    t.SetPlatformTextureSettings(win);
   }
  }
  t.SaveAndReimport();
 }
 static void LoopAsset(Loop data){
  var image=PathOf(data.key);
  Import(image,108,data);
  var cells=Sheet(image);
  var name=Root+"Motion/"+data.key;
  var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(name+".anim");
  if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,name+".anim");}
  clip.frameRate=120;
  var keys=Enumerable.Range(0,data.cells+1).Select(i=>new ObjectReferenceKeyframe{
    time=i==data.cells?data.seconds-1f/120:i*data.seconds/data.cells,value=cells[Math.Min(i,data.cells-1)]}).ToArray();
  AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve("",typeof(SpriteRenderer),"m_Sprite"),keys);
  var settings=AnimationUtility.GetAnimationClipSettings(clip);settings.loopTime=true;settings.stopTime=data.seconds;
  AnimationUtility.SetAnimationClipSettings(clip,settings);EditorUtility.SetDirty(clip);
  if(AssetDatabase.LoadAssetAtPath<AnimatorController>(name+".controller")==null){
   var control=AnimatorController.CreateAnimatorControllerAtPath(name+".controller");
   var machine=control.layers[0].stateMachine;
   var state=machine.AddState(data.key);state.motion=clip;state.writeDefaultValues=false;machine.defaultState=state;
  }
 }
 static GameObject Child(GameObject r,string name,Sprite sp,float x,float y,int depth) {
   var go=new GameObject(name);
   go.transform.SetParent(r.transform,false);go.transform.localPosition=new Vector3((x-960)/108,(540-y)/108,0);
   var sr=go.AddComponent<SpriteRenderer>();sr.sprite=sp;sr.sortingOrder=depth;
   return go;
 }
 static void Assemble(Run run){
  var root=new GameObject(run.n);
  foreach(var track in run.frames) {
   var file=PathOf(run.n+"_"+track.name);Import(file,track.ppu);
   var sprite=AssetDatabase.LoadAssetAtPath<Sprite>(file);
   var box=track.box;
   Check(sprite.texture.width==Mathf.RoundToInt(box[2]*track.ppu/108f) && sprite.texture.height==Mathf.RoundToInt(box[3]*track.ppu/108f),"resampled "+file);
   Child(root,track.name,sprite,box[0]+box[2]/2f,box[1]+box[3]/2f,track.sort);
  }
  var wing=AssetDatabase.LoadAssetAtPath<Sprite>(Old+"Art/Wings.png");
  Child(root,"WingL",wing,-204,540,-150);
  Child(root,"WingR",wing,2124+run.end*108,540,-150).GetComponent<SpriteRenderer>().flipX=true;
  var ambient=new GameObject("Ambient");ambient.transform.SetParent(root.transform,false);
  int number=0;
  foreach(var loc in run.live) {
   Sprite sprite; RuntimeAnimatorController ctrl;
   if(input.details.Any(item=>item.key==loc.key)) {
    sprite=Sheet(PathOf(loc.key)).First();ctrl=AssetDatabase.LoadAssetAtPath<RuntimeAnimatorController>(Root+"Motion/"+loc.key+".controller");
   } else {
    var part=AssetDatabase.LoadAssetAtPath<GameObject>(Old+loc.key+".prefab").transform.Find("Ambient");
    sprite=part.GetComponent<SpriteRenderer>().sprite;ctrl=part.GetComponent<Animator>().runtimeAnimatorController;
   }
   var unit=Child(ambient,(++number).ToString("00")+"_"+ctrl.name,sprite,loc.x,loc.y,-180);
   unit.transform.localScale=new Vector3(loc.s,loc.s,1);unit.AddComponent<Animator>().runtimeAnimatorController=ctrl;
  }
  PrefabUtility.SaveAsPrefabAsset(root,Root+run.n+".prefab",out bool ok);Check(ok,"save "+run.n);Obj.DestroyImmediate(root);
 }
 public static void Build(){
  Check(File.ReadAllText("owner.txt").Trim()=="Gate70d8-20261217","isolated press");
  foreach(var loop in input.details)LoopAsset(loop);
  foreach(var r in input.runs){Debug.Log("Assembling "+r.n);Assemble(r);}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();Verify();
 }
 static void Pan(Transform[] ts,Vector3[] basis,float c){
  for(int i=0;i<ts.Length;i++){
   string n=ts[i].name;
   float dx=n=="Sky"?.6f*c:n=="Streetwall"||n=="Ambient"?.10f*c:n=="Rim"?-.1f*c:0;
   ts[i].localPosition=basis[i]+Vector3.right*dx;
  }
 }
 public static byte[] Capture(Camera cam,float c,int w,int h,float shake,string file){
  cam.orthographicSize=5*Mathf.Max(1,16f/9*h/w);cam.aspect=(float)w/h;
  cam.transform.position=new Vector3(c+shake,.6f*shake,-10);
  var screen=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32);
  var old=RenderTexture.active;cam.targetTexture=screen;cam.Render();RenderTexture.active=screen;
  var tex=new Texture2D(w,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();
  var bytes=tex.GetRawTextureData();
  for(int i=0;i<bytes.Length;i+=3)if(bytes[i+1]>234&&bytes[i]<20&&bytes[i+2]<20)throw new Exception("clear pixel at "+file+" "+c+" "+i);
  if(file!=null)File.WriteAllBytes(Path.Combine(Output,file+".png"),tex.EncodeToPNG());
  RenderTexture.active=old;cam.targetTexture=null;RenderTexture.ReleaseTemporary(screen);Obj.DestroyImmediate(tex);
  return bytes;
 }
 public static void Verify(){
  Check(File.ReadAllText("owner.txt").Trim()=="Gate70d8-20261217","isolated press"); EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("StreetReview").AddComponent<Camera>();
  cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
  var log=new StringBuilder(Application.unityVersion+" | "+SystemInfo.graphicsDeviceName+" | "+SystemInfo.graphicsDeviceType+"\n");
  foreach(var run in input.runs) {
   var go=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/Streets/"+run.n));
   var ts=go.transform.Cast<Transform>().ToArray();var basis=ts.Select(t=>t.localPosition).ToArray();
   foreach(var name in new[]{"Sky","Streetwall","Ground","Rim","WingL","WingR","Ambient"})Check(go.transform.Find(name),run.n+" "+name);
   var all=go.GetComponentsInChildren<SpriteRenderer>();var anims=go.GetComponentsInChildren<Animator>();
   Check(ts.Length==7&&anims.Length==run.live.Length&&all.All(r=>r.sprite&&r.sortingOrder<=-150&&r.sharedMaterial),"bindings "+run.n);
   foreach(var a in anims){
    var clip=a.runtimeAnimatorController.animationClips.Single();Check(clip.isLooping,"not loop");
    var sr=a.GetComponent<SpriteRenderer>();
    a.Rebind();a.Update(0);var start=sr.sprite;
    var count=AnimationUtility.GetObjectReferenceCurve(clip,AnimationUtility.GetObjectReferenceCurveBindings(clip).Single()).Length-1;
    var visited=new System.Collections.Generic.HashSet<Sprite>();
    for(int k=0;k<=count*2;k++) {
     a.Update(clip.length*(k==0?.5f:1)/count);Check(sr.sprite,"missing cel");visited.Add(sr.sprite);
    }
    Check(visited.Count==count&&sr.sprite==start,"loop "+a.name);
    a.speed=0;a.Update(.75f);Check(sr.sprite==start,"pause");a.speed=1;a.Update(clip.length/count);Check(sr.sprite!=start,"resume");
    clip.SampleAnimation(a.gameObject,0);
   }
   Check(run.end==0 && run.live.Length==(run.n=="Sluice"?3:5), "single screen expected");
   Pan(ts,basis,0);
   int shots=0;
   foreach(var a in anims){
    var sp=a.GetComponent<SpriteRenderer>();
    var ceiling=a.transform.position.y-sp.sprite.rect.height*a.transform.localScale.y/(2*sp.sprite.pixelsPerUnit);
    Check(ceiling>0,"effect touches walkable area "+a.name);
    log.AppendLine(run.n+" "+a.name+" lowest Y = "+ceiling);
   }
   var stable = Capture(cam,0,1920,1080,0,run.n+"-00");
   foreach(float phase in new[]{0f,.37f,.88f,1.3f,2.31f,3.02f,4.08f,5.31f,6.02f}){
    foreach(var a in anims)a.runtimeAnimatorController.animationClips[0].SampleAnimation(a.gameObject,phase%a.runtimeAnimatorController.animationClips[0].length);
    foreach(var shake in new[]{-.105f,0f,.105f}){
     var fig=Capture(cam,0,1920,1080,shake,shake==0&&phase>0?run.n+"-frame"+Mathf.RoundToInt(phase*100):null);
     if(phase>0&&shake==0)Check(!stable.SequenceEqual(fig),"no movement");
     Capture(cam,0,1680,720,shake,phase==0&&shake<0?run.n+"-wide":null);
     Capture(cam,0,960,720,shake,phase==0&&shake>0?run.n+"-narrow":null);
     shots+=3;
    }
   }
   foreach(var a in anims)a.runtimeAnimatorController.animationClips[0].SampleAnimation(a.gameObject,0);
   Check(stable.SequenceEqual(Capture(cam,0,1920,1080,0,null)),"restore");
   var art=all.Select(sr=>sr.sprite.texture).Distinct();
   log.AppendLine(run.n+" | 7 tracks, "+anims.Length+" animated, all cels visited, two loops each, pause/resume | camera X 0 | "+shots+" frames at 3 aspects x 3 offsets x 9 times | reset matched | "+art.Sum(t=>UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(t))+" texture bytes");
   foreach(var tx in art)log.AppendLine(tx.name+" "+tx.width+"x"+tx.height+" "+tx.format);
   Obj.DestroyImmediate(go);
  }
  File.WriteAllText(Path.Combine(Output,"Readback.txt"),log.ToString());Debug.Log("Routes OK\n"+log); 
 }
}



