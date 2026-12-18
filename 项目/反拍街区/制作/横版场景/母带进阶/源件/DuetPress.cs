// Offline creation only, not a gameplay component.
using System;
using System.IO;
using System.Linq;
using System.Text;
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using Obj=UnityEngine.Object;
public static class DuetPress {
 [Serializable] public class Run { public string n; public int ticks; public Part[] parts; }
 [Serializable] public class Part { public string id,name,layer; public int sort; public bool flip; public Pose[] keys; }
 [Serializable] public class Pose { public int f; public float x,y,r,s,a; }
 [Serializable] public class Plate { public string id; public float[] box; }
 [Serializable] public class Layer { public string name; public float amount; }
 [Serializable] public class Kit { public Loop[] details;public Run[] runs; public Plate[] plates; public Layer[] layers; }
 const string Root="Assets/Resources/Backbeat/Streets/", Old="Assets/Resources/Backbeat/Stages/";
 static string Output=>Environment.GetEnvironmentVariable("BB_OUT");
 static Kit input;
 static string PathOf(string n)=>Root+"Art/MD_"+n+".png";
 static void Check(bool yes,string msg){if(!yes)throw new Exception(msg);}
 static void Isolated(){
  Check(File.ReadAllText("owner.txt").Trim()=="MasterDuet70d8-20261224","isolated press");
  input=JsonUtility.FromJson<Kit>(File.ReadAllText("kit.json"));
 }
 [Serializable] public class Loop { public string key; public int w,h,cols,cells; public float seconds; }
 static Sprite[] Sheet(string file)=>AssetDatabase.LoadAllAssetsAtPath(file).OfType<Sprite>().OrderBy(r=>r.name).ToArray();
 static void SheetImport(string file,int ppu,Loop loop=null) {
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
  var image=Root+"Art/"+data.key+".png";
  SheetImport(image,108,data);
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
 static void Import(string file) {
  var t=AssetImporter.GetAtPath(file) as TextureImporter;
  t.textureType=TextureImporterType.Sprite;t.spriteImportMode=SpriteImportMode.Single;
  t.alphaIsTransparency=true;t.isReadable=false;t.sRGBTexture=true;t.spritePixelsPerUnit=108;
  t.mipmapEnabled=false;t.filterMode=FilterMode.Bilinear;t.wrapMode=TextureWrapMode.Clamp;
  t.maxTextureSize=4096;t.npotScale=TextureImporterNPOTScale.None;t.textureCompression=TextureImporterCompression.Uncompressed;
  TextureImporterSettings opts=new TextureImporterSettings();t.ReadTextureSettings(opts);
  opts.spriteMeshType=SpriteMeshType.FullRect;opts.spriteGenerateFallbackPhysicsShape=false;t.SetTextureSettings(opts);
  var win=t.GetPlatformTextureSettings("Standalone");
  win.overridden=true;win.maxTextureSize=4096;win.format=TextureImporterFormat.BC7;
  if(file.EndsWith("Ground.png")){t.alphaSource=TextureImporterAlphaSource.None;t.alphaIsTransparency=false;win.format=TextureImporterFormat.RGB24;}win.compressionQuality=50;
  t.SetPlatformTextureSettings(win);t.SaveAndReimport();
 }
 static GameObject Make(Transform parent,string label){
  var x=new GameObject(label);x.transform.SetParent(parent,false);return x;
 }
 static void Track(AnimationClip clip,string path,Type type,string property,Pose[] poses,Func<Pose,float> value){
  var curve=new AnimationCurve();
  for(int i=0;i<poses.Length;i++)curve.AddKey(new Keyframe(poses[i].f/60f,value(poses[i])));
  for(int i=0;i<poses.Length;i++){
   AnimationUtility.SetKeyLeftTangentMode(curve,i,AnimationUtility.TangentMode.Linear);
   AnimationUtility.SetKeyRightTangentMode(curve,i,AnimationUtility.TangentMode.Linear);
  }
  AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(path,type,property),curve);
 }
 static void Construct(Run run){
  var go=new GameObject(run.n);
  foreach(var layer in input.layers)Make(go.transform,layer.name).transform.localPosition=Vector3.zero;
  string path=Root+"Motion/"+run.n;
  var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(path+".anim");
  if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,path+".anim");}else clip.ClearCurves();
  clip.frameRate=60;
  foreach(var p in run.parts){
   var plate=input.plates.FirstOrDefault(h=>h.id==p.id);
   bool loop=plate==null&&p.id!="Wings";
   var node=Make(go.transform.Find(p.layer),p.name);
   var a=p.keys[0];
   node.transform.localPosition=new Vector3((a.x-960)/108f,(540-a.y)/108f,0);
   node.transform.localRotation=Quaternion.Euler(0,0,-a.r);
   bool fades=p.keys.Length>1&&p.keys.Any(k=>k.a!=a.a);float scale=a.s*(loop&&fades?a.a:1);
   node.transform.localScale=new Vector3(scale,scale,1);
   var view=Make(node.transform,"Cel");
   var sr=view.AddComponent<SpriteRenderer>();sr.flipX=p.flip;
   sr.sortingOrder=p.sort;
   if(plate!=null){
    var box=plate.box;
    sr.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(PathOf(p.id));
    Check(sr.sprite.texture.width==(int)box[2]&&sr.sprite.texture.height==(int)box[3],"resample "+p.id);
    view.transform.localPosition=new Vector3((p.flip?-1:1)*(box[0]+box[2]*.5f)/108,-(box[1]+box[3]*.5f)/108,0);
   }else if(loop){
    sr.sprite=AssetDatabase.LoadAllAssetsAtPath(Root+"Art/"+p.id+".png").OfType<Sprite>().OrderBy(r=>r.name).First();
    var ctrl=AssetDatabase.LoadAssetAtPath<RuntimeAnimatorController>(Root+"Motion/"+p.id+".controller");
    Check(ctrl,"no loop "+p.id);view.AddComponent<Animator>().runtimeAnimatorController=ctrl;
   }else sr.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(Old+"Art/Wings.png");
   sr.color=new Color(1,1,1,a.a);
   if(p.keys.Length==1)continue;
   var motionPath=p.layer+"/"+p.name;
   var keys=p.keys;
   if(keys.Any(x=>x.x!=a.x||x.y!=a.y)){
    Track(clip,motionPath,typeof(Transform),"m_LocalPosition.x",keys,x=>(x.x-960)/108);
    Track(clip,motionPath,typeof(Transform),"m_LocalPosition.y",keys,x=>(540-x.y)/108);
   }
   if(keys.Any(x=>x.r!=a.r))Track(clip,motionPath,typeof(Transform),"localEulerAnglesRaw.z",keys,x=>-x.r);
   if(keys.Any(x=>x.s!=a.s)){
    foreach(string axis in new[]{"x","y"})Track(clip,motionPath,typeof(Transform),"m_LocalScale."+axis,keys,x=>x.s*(loop?x.a:1));
   }
   if(!loop&&keys.Any(x=>x.a!=a.a))Track(clip,motionPath+"/Cel",typeof(SpriteRenderer),"m_Color.a",keys,x=>x.a);
  }
  var cfg=AnimationUtility.GetAnimationClipSettings(clip);cfg.loopTime=false;cfg.stopTime=run.ticks/60f;AnimationUtility.SetAnimationClipSettings(clip,cfg);EditorUtility.SetDirty(clip);
  var controller=AssetDatabase.LoadAssetAtPath<AnimatorController>(path+".controller");
  if(!controller){
   controller=AnimatorController.CreateAnimatorControllerAtPath(path+".controller");
   var machine=controller.layers[0].stateMachine;var state=machine.AddState(run.n);state.motion=clip;state.writeDefaultValues=false;machine.defaultState=state;
  }
  var main=go.AddComponent<Animator>();main.runtimeAnimatorController=controller;main.cullingMode=AnimatorCullingMode.AlwaysAnimate;
  PrefabUtility.SaveAsPrefabAsset(go,Root+run.n+".prefab",out bool ok);Check(ok,run.n);Obj.DestroyImmediate(go);
 }
 public static void Build(){
  Isolated();foreach(var d in input.details)LoopAsset(d);foreach(var p in input.plates)Import(PathOf(p.id));
  foreach(var r in input.runs){Debug.Log("Assembling "+r.n);Construct(r);}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();Verify();
 }
 public static GameObject Place(string name){
   var go=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/Streets/"+name));
   go.transform.localPosition=Vector3.zero;var ts=go.transform.Cast<Transform>().ToArray();
   Check(ts.Length==7,name);
   foreach(var node in ts)Check(Mathf.Abs(node.position.x)<.0001f,"stage offset "+node.name);
   return go;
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

 static float At(Pose[] keys,int f,Func<Pose,float> v){
  int i=1;while(i<keys.Length&&keys[i].f<f)i++;
  if(i==keys.Length)return v(keys[i-1]);
  return Mathf.Lerp(v(keys[i-1]),v(keys[i]),(f-keys[i-1].f)/(float)(keys[i].f-keys[i-1].f));
 }
 public static void Verify(){
  Isolated();EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("Duets").AddComponent<Camera>();cam.orthographic=true;
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
  var log=new StringBuilder(Application.unityVersion+" | "+SystemInfo.graphicsDeviceName+" | "+SystemInfo.graphicsDeviceType+" | "+QualitySettings.activeColorSpace+"\n");
  byte[] reference=null;byte[] previous=null;byte[] ground=null;
  foreach(var r in input.runs){
   if(r.n=="StormDeck"){ground=null;reference=null;previous=null;}var go=Place(r.n);var anim=go.GetComponent<Animator>();var clip=anim.runtimeAnimatorController.animationClips.Single();
   var sr=go.GetComponentsInChildren<SpriteRenderer>();var locals=go.GetComponentsInChildren<Animator>().Where(a=>a!=anim).ToArray();
   Check(sr.Length==r.parts.Length&&sr.All(p=>p.sprite&&p.sharedMaterial&&p.sortingOrder<=-150),"bindings "+r.n);
   Check(!clip.isLooping&&Mathf.Abs(clip.length*60-r.ticks)<.1f,"length "+r.n+" "+clip.length*60);
   foreach(var a in locals){
    var c=a.runtimeAnimatorController.animationClips.Single();
    var view=a.GetComponent<SpriteRenderer>();a.Rebind();a.Update(0f);var initial=view.sprite;
    var frames=AnimationUtility.GetObjectReferenceCurve(c,AnimationUtility.GetObjectReferenceCurveBindings(c).Single()).Length-1;
    var visited=new System.Collections.Generic.HashSet<Sprite>();
    for(int k=0;k<=frames*2;k++){a.Update(c.length*(k==0?.5f:1)/frames);visited.Add(view.sprite);}
    Check(c.isLooping&&visited.Count==frames&&view.sprite==initial,"loop "+a.name);
    a.speed=0;a.Update(.73f);Check(view.sprite==initial,"pause");a.speed=1;a.Update(c.length/frames);Check(view.sprite!=initial,"resume");
    c.SampleAnimation(a.gameObject,0);
   }
   var nodes=r.parts.Select(p=>go.transform.Find(p.layer+"/"+p.name)).ToArray();
   anim.Rebind();anim.Update(0);
   int probes=0;
   foreach(int f in Enumerable.Range(0,r.ticks+1)){
    if(f!=0)anim.Update(1f/60);
    if(f==12){
     var state=anim.GetCurrentAnimatorStateInfo(0).normalizedTime;
     anim.speed=0;anim.Update(.41f);Check(Mathf.Abs(anim.GetCurrentAnimatorStateInfo(0).normalizedTime-state)<.00001f,"action pause");anim.speed=1;
    }
    Check(Mathf.Abs(Mathf.Clamp01(anim.GetCurrentAnimatorStateInfo(0).normalizedTime)*r.ticks-f)<.02f,"sync "+r.n+" "+f);
    for(int j=0;j<r.parts.Length;j++){
     var part=r.parts[j];var ps=part.keys;var trans=nodes[j];var q=trans.position;
     Check(Mathf.Abs((q.x)*108+960-At(ps,f,a=>a.x))<.12f&&Mathf.Abs(540-q.y*108-At(ps,f,a=>a.y))<.12f,r.n+" position "+part.name+" "+f+" "+q);
     Check(Mathf.Abs(Mathf.DeltaAngle(trans.localEulerAngles.z,-At(ps,f,a=>a.r)))<.2f,"angle "+part.name+" "+f+" "+trans.localEulerAngles);
     var cel=trans.GetChild(0).GetComponent<SpriteRenderer>();
     if(!cel.GetComponent<Animator>())Check(Mathf.Abs(cel.color.a-At(ps,f,a=>a.a))<.015f,"opacity "+part.name+" "+f);
    }
    bool key=f==0||f==r.ticks||new[]{8,16,21,24,30,36,48,60,72}.Contains(f);
    {var floor=Capture(cam,0,480,270,0,null).Skip(41*480*3).Take(90*480*3).ToArray();if(ground==null)ground=floor;else Check(floor.SequenceEqual(ground),"floor changed "+r.n+" f "+f);}
    if(key){
     foreach(var l in locals){var a=l.runtimeAnimatorController.animationClips[0];a.SampleAnimation(l.gameObject,(f/60f)%a.length);}
     var image=Capture(cam,0,1920,1080,0,r.n+"-"+f.ToString("00"));
     if(f==0&&previous!=null){
      int diff=0;
      for(int x=0;x<image.Length;x+=3)if(image[x]!=previous[x]||image[x+1]!=previous[x+1]||image[x+2]!=previous[x+2])diff++;
      log.AppendLine("Handoff prior vs "+r.n+" F0, "+diff+" changed pixels (local loops at different phases)");
     }
     if(f==r.ticks)previous=image;
    }
    foreach(float kick in new[]{-.105f,.105f}){
     Capture(cam,0,560,240,kick,null);Capture(cam,0,320,240,kick,null);probes+=2;
    }
    if(f==r.ticks){Capture(cam,0,1680,720,-.105f,r.n+"-wide");Capture(cam,0,960,720,.105f,r.n+"-narrow");}
   }
   var art=sr.Select(s=>s.sprite.texture).Distinct();
   log.AppendLine(r.n+" | X0 | "+r.ticks+" action frames at 60 Hz, sample 0..end incl. | 7 layers | "+sr.Length+" renderers | "+locals.Length+" ambient x2 + pause | "+probes+" offset probes | textures "+art.Sum(t=>UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(t)));
   anim.Update(1f/60);var apex=Capture(cam,0,640,360,0,null);anim.Update(1.77f);
   Check(apex.SequenceEqual(Capture(cam,0,640,360,0,null)),"end hold "+r.n);
   anim.speed=0;
   foreach(int f in new[]{0,r.ticks/2,r.ticks}){
    clip.SampleAnimation(go,f/60f);
    Capture(cam,0,960,540,0,r.n+"-sample"+f);
    if(f==0||f==r.ticks){
     foreach(var l in locals)l.runtimeAnimatorController.animationClips[0].SampleAnimation(l.gameObject,0);
     var match=Capture(cam,0,1920,1080,0,r.n+"-align"+f);
     if(f==0&&reference!=null){int changed=0;int max=0;for(int j=0;j<match.Length;j++){int d=Math.Abs(match[j]-reference[j]);if(d>0){changed++;max=Math.Max(max,d);}}log.AppendLine("Aligned ambient phases at handoff to "+r.n+" | "+changed+" RGB components, max "+max+"/255");}
     if(f==r.ticks)reference=match;
    }
   }
   Obj.DestroyImmediate(go);Debug.Log("Reviewed "+r.n);
  }
  log.AppendLine("Ground identical inside each venue F0..36, F0..42, F0..48 (480x270 rows 139..228 incl.)");File.WriteAllText(Path.Combine(Output,"Readback.txt"),log.ToString());Debug.Log(log);
 }
 public static void Reel(){
  Isolated();EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("Reel").AddComponent<Camera>();cam.orthographic=true;
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
  using(var frames=File.Create("../reel.rgb")){
   int z=0;
   foreach(var run in input.runs){
    int duration=new[]{90,90,90,90,90,90}[z++];
    var go=Place(run.n);
    var top=go.GetComponent<Animator>();var clip=top.runtimeAnimatorController.animationClips.Single();top.enabled=false;
    var anims=go.GetComponentsInChildren<Animator>().Where(a=>a!=top).ToArray();
    foreach(var a in anims){a.Rebind();a.Update(0);}
    for(int f=0;f<duration;f++){
     clip.SampleAnimation(go,Mathf.Min(f/60f,clip.length));
     foreach(var p in run.parts){var h=go.transform.Find(p.layer+"/"+p.name);var k=p.keys;var at=h.position;
      Check(Math.Abs((at.x)*108+960-At(k,f,a=>a.x))<.16f&&Math.Abs(540-at.y*108-At(k,f,a=>a.y))<.16f,"sample position");
      Check(Math.Abs(Mathf.DeltaAngle(h.localEulerAngles.z,-At(k,f,a=>a.r)))<.2f,"sample orientation");
     }
     if(f%2!=0)continue;
     if(f>0)foreach(var a in anims)a.Update(2/60f);
     byte[] img=Capture(cam,0,1280,720,0,null);
     frames.Write(img,0,img.Length);
    }
    Debug.Log("Explicit sample on disabled root "+run.n+" "+duration+" ticks");
    Obj.DestroyImmediate(go);
   }
  }
 }

}


