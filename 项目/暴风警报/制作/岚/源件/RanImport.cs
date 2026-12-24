// Offline interchange importer and sampling checks. Never copied to the game.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static class RanImport {
 const string Dir="Assets/Game/Content/StormRan/";
 static readonly string Src=Path.GetFullPath("../data")+"/";
 [Serializable]class Index {public string[] bones;public int body;}
 static T[] Read<T>(string file,int stride,Func<BinaryReader,T> parse){
  using(var b=new BinaryReader(File.OpenRead(Src+file))) {
   var a=new T[b.BaseStream.Length/stride];for(int i=0;i<a.Length;i++)a[i]=parse(b);return a;
  }
 }
 static T Store<T>(T obj,string path) where T:Object{
  var old=AssetDatabase.LoadAssetAtPath<T>(Dir+path);
  if(old){ EditorUtility.CopySerialized(obj,old);EditorUtility.SetDirty(old);Object.DestroyImmediate(obj);return old;}
  AssetDatabase.CreateAsset(obj,Dir+path);return obj;
 }
 static Vector3 V(BinaryReader b)=>new Vector3(b.ReadSingle(),b.ReadSingle(),-b.ReadSingle());
 static Transform Site(Transform par,string name,Vector3 p){
  var t=new GameObject(name).transform;t.SetParent(par,false);t.localPosition=p*.001f;return t;
 }
 public static void Import(){
  EditorSettings.serializationMode=SerializationMode.ForceText;
  var root=new GameObject("Ran");var anim=root.AddComponent<Animation>();anim.playAutomatically=false;
  anim.cullingType=AnimationCullingType.AlwaysAnimate;
  var d=JsonUtility.FromJson<Index>(File.ReadAllText(Src+"model.json"));
  var rest=Read("rest",12,b=>V(b));
  var bones=d.bones.Select((name,j)=>Site(root.transform,name,rest[j])).ToArray();
  Site(root.transform.Find("Grip"),"BladeBase",new Vector3(55,0,0));
  Site(root.transform.Find("Grip"),"BladeTip",new Vector3(1075,18,0));
  Site(root.transform.Find("Grip"),"Pommel",new Vector3(-152,0,0));
  Site(root.transform.Find("BootL"),"KickTip",new Vector3(0,-26,-96));
  var m=new Mesh {name="RanRig"};
  m.vertices=Read("p",12,b=>V(b)*.001f);m.normals=Read("n",12,b=>V(b));m.colors32=Read("c",4,b=>new Color32(b.ReadByte(),b.ReadByte(),b.ReadByte(),b.ReadByte()));
  var tri=Read("tri",4,b=>b.ReadInt32());
  for(int j=0;j<tri.Length;j+=3){var a=tri[j];tri[j]=tri[j+2];tri[j+2]=a;}
  var ids=Read("b",4,b=>b.ReadInt32());var w=Read("w",4,b=>b.ReadSingle());
  m.bindposes=bones.Select(b=>b.worldToLocalMatrix).ToArray();
  var skin=new BoneWeight[m.vertexCount];
  for(int j=0;j<skin.Length;j++){
   int k=j*4;int a=w[k]>=w[k+1]?k:k+1;int b=a==k?k+1:k;
   skin[j]=new BoneWeight{boneIndex0=ids[a],boneIndex1=ids[b],weight0=w[a],weight1=w[b]};
  }
  m.boneWeights=skin;m.subMeshCount=2;m.SetTriangles(tri,0,d.body*3,0);m.SetTriangles(tri,d.body*3,tri.Length-d.body*3,1);
  m.RecalculateBounds();
  var smr=Site(root.transform,"Breakwater",Vector3.zero).gameObject.AddComponent<SkinnedMeshRenderer>();
  smr.sharedMesh=Store(m,"RanRig.asset");smr.bones=bones;smr.rootBone=root.transform;smr.quality=SkinQuality.Bone2;smr.updateWhenOffscreen=true;
  smr.shadowCastingMode=ShadowCastingMode.Off;smr.receiveShadows=false;smr.lightProbeUsage=LightProbeUsage.Off;smr.reflectionProbeUsage=ReflectionProbeUsage.Off;
  smr.localBounds=new Bounds(Vector3.up*.65f,new Vector3(4.1f,3.2f,3.5f));
  var mats=new List<Material>();
  foreach(var s in new[]{"RanInk","RanWake"}){
   var sh=AssetDatabase.LoadAssetAtPath<Shader>(Dir+s+".shader");if(!sh||ShaderUtil.ShaderHasError(sh))throw new Exception(s);
   mats.Add(Store(new Material(sh){name=s+"Surface"},s+"Surface.mat"));
  }
  smr.sharedMaterials=mats.ToArray();
  using(var b=new BinaryReader(File.OpenRead(Src+"keys"))){
   foreach(var row in File.ReadAllLines(Src+"clips.txt")){
    var spec=row.Split(' ');string key=spec[0];int frames=int.Parse(spec[1]);bool loop=spec[2]=="1";
    var clip=new AnimationClip{name=key,frameRate=60,legacy=true,wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever};
    var vals=new float[frames,bones.Length,10];
    for(int i=0;i<frames;i++)for(int j=0;j<bones.Length;j++)for(int c=0;c<10;c++){
     float value=b.ReadSingle();
     vals[i,j,c]=c<3?value*(c==2?-.001f:.001f):c==3||c==4?-value:value;
    }
    for(int j=0;j<bones.Length;j++)for(int c=0;c<10;c++){
     string property=c<3?"localPosition."+"xyz"[c]:c<7?"localRotation."+"xyzw"[c-3]:"localScale."+"xyz"[c-7];
     var pts=new List<Keyframe>();float eps=c<3?.0000008f:.000002f;
     for(int i=0;i<frames;i++){
      float v=vals[i,j,c],inT=i==0?0:(v-vals[i-1,j,c])*60,outT=i==frames-1?0:(vals[i+1,j,c]-v)*60;
      if((c<3 || c>=7) && i!=0 && i!=frames-1 && Mathf.Abs(inT)<eps && Mathf.Abs(outT)<eps)continue;
      pts.Add(new Keyframe(i/60f,v,inT,outT));
     }
     clip.SetCurve(bones[j].name,typeof(Transform),property,new AnimationCurve(pts.ToArray()));
    }
    // Source signs already continuous. Preserve the supplied slopes.
    clip=Store(clip,"Clips/Ran_"+key+".anim");clip.name=key;EditorUtility.SetDirty(clip);anim.AddClip(clip,key);
    if(key=="Idle")anim.clip=clip;
   }
  }
  anim.clip.SampleAnimation(root,0);AssetDatabase.SaveAssets();
  var prefab=PrefabUtility.SaveAsPrefabAsset(root,Dir+"Ran.prefab",out bool saved);
  if(!saved)throw new Exception("Save");
  Object.DestroyImmediate(root);AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  Verify();
 }
 static void Snap(GameObject o,Camera cam,string key,int frame,int side=1,bool portrait=false){
  o.transform.localScale=Vector3.one;
  var a=o.GetComponent<Animation>();a.GetClip(key).SampleAnimation(o,frame/60f);
  var smr=o.GetComponentInChildren<SkinnedMeshRenderer>();
  var baked=new Mesh();smr.BakeMesh(baked);
  smr.enabled=false;
  var print=new GameObject("BakedPose");print.transform.localScale=new Vector3(side,1,1);
  print.AddComponent<MeshFilter>().sharedMesh=baked;print.AddComponent<MeshRenderer>().sharedMaterials=smr.sharedMaterials;
  var rt=RenderTexture.GetTemporary(portrait?900:1440,portrait?900:810,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
  cam.targetTexture=rt;cam.orthographicSize=portrait?.33f:.866f;
  cam.transform.position=portrait?new Vector3(.02f,.707f,-10):new Vector3(.119f*side,.646f,-10);
  cam.Render();RenderTexture.active=rt;
  var pic=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);pic.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);pic.Apply();
  File.WriteAllBytes(Src+key+"-"+frame+(side<0?"L":"")+(portrait?"CU":"")+".png",pic.EncodeToPNG());
  Object.DestroyImmediate(pic);RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(print);Object.DestroyImmediate(baked);smr.enabled=true;
 }
 public static void TextPass(){
  EditorSettings.serializationMode=SerializationMode.ForceText;
  var files=AssetDatabase.GetDependencies(Dir+"Ran.prefab").Where(s=>s.StartsWith(Dir) && !s.EndsWith(".shader")).ToArray();
  AssetDatabase.ForceReserializeAssets(files,ForceReserializeAssetsOptions.ReserializeAssets);
  AssetDatabase.SaveAssets();Debug.Log("Ran resaved "+files.Length);Verify();
 }
 public static void Reel(){
  Verify();
  var go=AssetDatabase.LoadAssetAtPath<GameObject>(Dir+"Ran.prefab");
  var root=Object.Instantiate(go);var anim=root.GetComponent<Animation>();
  var skin=root.GetComponentInChildren<SkinnedMeshRenderer>();
  var cam=new GameObject("Tide").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.68f,.77f,.83f);cam.orthographic=true;
  cam.orthographicSize=.929f;cam.transform.position=new Vector3(.08f,.631f,-10);
  var rt=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
  cam.targetTexture=rt;
  var pic=new Texture2D(1280,720,TextureFormat.RGB24,false);
  var baked=new Mesh();skin.enabled=false;var print=new GameObject("Pose");
  print.AddComponent<MeshFilter>().sharedMesh=baked;print.AddComponent<MeshRenderer>().sharedMaterials=skin.sharedMaterials;
  var folder=Src+"reel/";Directory.CreateDirectory(folder);
  var report=new List<string>{"clip,frame,lowerY,upperY,minX,maxX"};
  foreach(var line in File.ReadAllLines(Src+"clips.txt")){
   var spec=line.Split(' ');var clip=anim.GetClip(spec[0]);
   for(int i=0;i<int.Parse(spec[1]);i++){
    bool wide=spec[0].StartsWith("D")||spec[0]=="HP"||spec[0].StartsWith("J")||spec[0]=="Win"||spec[0].StartsWith("Guard");
    cam.orthographicSize=wide?1.20f:.929f;
    cam.transform.position=new Vector3(.08f,spec[0].StartsWith("J")?.45f:wide?.852f:.631f,-10);
    clip.SampleAnimation(root,i/60f);skin.BakeMesh(baked);
    baked.RecalculateBounds();var bounds=baked.bounds;
    report.Add(spec[0]+","+i+","+bounds.min.y+","+bounds.max.y+","+bounds.min.x+","+bounds.max.x);
    cam.Render();RenderTexture.active=rt;pic.ReadPixels(new Rect(0,0,1280,720),0,0);pic.Apply();RenderTexture.active=null;
    File.WriteAllBytes(folder+spec[0]+i.ToString("000")+".png",pic.EncodeToPNG());
   }
  }
  File.WriteAllLines(Src+"bounds.csv",report);
  Object.DestroyImmediate(pic);cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
  Object.DestroyImmediate(cam.gameObject);Object.DestroyImmediate(print);Object.DestroyImmediate(baked);Object.DestroyImmediate(root);
 }
 public static void Pair(){
  var one=AssetDatabase.LoadAssetAtPath<GameObject>(Dir+"Ran.prefab");
  var two=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Content/StormYue/Yue.prefab");
  if(!two)return;
  foreach(var key in new[]{"Idle","Full","FH","HK","HP","DH","Guard","Switch"}){
   var a=Object.Instantiate(one);var b=Object.Instantiate(two);
   int side=key=="Switch"?-1:1;
   float distance=key=="Idle"||key=="Switch"?2.15f:key=="FH"?1.50f:key=="HP"?1.31f:key=="DH"?.938f:key=="HK"?.95f:.78f;
   a.transform.localPosition=new Vector3(-distance*side/2,0,0);a.transform.localScale=new Vector3(side,1,1);
   b.transform.localPosition=new Vector3(distance*side/2,key=="DH"?.405f:0,0);b.transform.localScale=new Vector3(-side,1,1);
   string ak=key=="Switch"?"Idle":key;int t=key=="HP"?16:key=="HK"||key=="DH"?14:key=="FH"?9:0;
   string bk=key=="Guard"?"LP":key=="DH"?"Jump":t==0?"Idle":"HitHeavy";
   a.GetComponent<Animation>().GetClip(ak).SampleAnimation(a,t/60f);
   b.GetComponent<Animation>().GetClip(bk).SampleAnimation(b,(bk=="Jump"?27:bk=="LP"?5:bk=="Idle"?0:2)/60f);
   var cam=new GameObject("Bout").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.66f,.74f,.812f);cam.orthographic=true;
   cam.orthographicSize=1.025f+.055f*distance;cam.transform.position=new Vector3(-.13f*side,cam.orthographicSize-.32f,-10);
   var rt=RenderTexture.GetTemporary(1920,1080,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
   cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;
   var pic=new Texture2D(1920,1080,TextureFormat.RGB24,false);pic.ReadPixels(new Rect(0,0,1920,1080),0,0);pic.Apply();
   File.WriteAllBytes(Src+"Duo"+key+".png",pic.EncodeToPNG());
   Object.DestroyImmediate(pic);RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
   Object.DestroyImmediate(cam.gameObject);Object.DestroyImmediate(a);Object.DestroyImmediate(b);
  }
 }
 public static void Verify(){
  var go=AssetDatabase.LoadAssetAtPath<GameObject>(Dir+"Ran.prefab");
  var root=Object.Instantiate(go);var anim=root.GetComponent<Animation>();
  var rend=root.GetComponentInChildren<SkinnedMeshRenderer>();
  int count=0;float error=0;
  var grip=root.transform.Find("Grip");var baseT=grip.Find("BladeBase");var tip=grip.Find("BladeTip");
  using(var b=new BinaryReader(File.OpenRead(Src+"keys"))){
   foreach(var line in File.ReadAllLines(Src+"clips.txt")){
    var spec=line.Split(' ');var clip=anim.GetClip(spec[0]);
    if(!clip)throw new Exception(line);
    for(int i=0;i<int.Parse(spec[1]);i++){
     clip.SampleAnimation(root,i/60f);
     if(Mathf.Abs(Vector3.Distance(baseT.position,tip.position)-1.020159f)>.0001f)throw new Exception("blade "+line);
     foreach(var t in rend.bones){
      Vector3 expected=V(b)*.001f;
      Quaternion q=new Quaternion(-b.ReadSingle(),-b.ReadSingle(),b.ReadSingle(),b.ReadSingle());
      var sc=new Vector3(b.ReadSingle(),b.ReadSingle(),b.ReadSingle());
      float prev=error;error=Mathf.Max(error,(t.localPosition-expected).magnitude,(t.localScale-sc).magnitude,1-Mathf.Abs(Quaternion.Dot(q,t.localRotation)));if(error>prev&&error>.0001f)Debug.Log("DELTA "+error+" "+line+" f"+i+" "+t.name+" "+expected+" "+t.localPosition+" "+q+" "+t.localRotation+" "+sc+" "+t.localScale);
     }
     count++;
    }
   }
  }
  foreach(var key in new[]{"FH","HitLight","Idle","HP","HitHeavy","Feint","Charge","Full","Fallen","HitCharge","Win"}){
   anim.GetClip(key).SampleAnimation(root,key=="FH"?9/60f:key=="HP"?16/60f:0);
   if(key!="FH" && key!="HP" && key!="Full" && rend.bones.Skip(26).Any(t=>t.localScale.magnitude>.0001f))throw new Exception("stale trail "+key);
  }
  Debug.Log("RAN QA clips="+anim.GetClipCount()+" frames="+count+" maxError="+error+" triangles="+rend.sharedMesh.triangles.Length/3+" deps="+AssetDatabase.GetDependencies(Dir+"Ran.prefab").Length);
  if(error>.0002f)throw new Exception("Sample mismatch");
  if(SystemInfo.graphicsDeviceType!=GraphicsDeviceType.Null){
   var cam=new GameObject("Side").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.63f,.71f,.8f);cam.orthographic=true;cam.nearClipPlane=.07f;cam.farClipPlane=30;
   Snap(root,cam,"Idle",0);Snap(root,cam,"Idle",0,-1);Snap(root,cam,"Idle",0,1,true);
   foreach(string pair in new[]{"Win 64","Charge 36","Full 1","FH 7","FH 8","FH 9","FH 10","FH 15","FH 28","HP 16","HK 14","JHK 11","DH 14","BH 18","LK 6","LP 5","Feint 5","HitCharge 2","Lose 42"}){
    var x=pair.Split(' ');Snap(root,cam,x[0],int.Parse(x[1]));
   }
   Snap(root,cam,"FH",9,-1);Snap(root,cam,"HitHeavy",1);
   foreach(int side in new[]{-1,1}) {
    var prefab=(GameObject)PrefabUtility.InstantiatePrefab(go);root.SetActive(false);
    prefab.transform.localScale=new Vector3(side,1,1);
    prefab.GetComponent<Animation>().GetClip("FH").SampleAnimation(prefab,9/60f);
    var rt=RenderTexture.GetTemporary(1440,810,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
    cam.targetTexture=rt;cam.orthographicSize=1.067f;cam.transform.position=new Vector3(.12f*side,.675f,-10);cam.Render();
    RenderTexture.active=rt;
    var pic=new Texture2D(1440,810,TextureFormat.RGB24,false);pic.ReadPixels(new Rect(0,0,1440,810),0,0);pic.Apply();
    File.WriteAllBytes(Src+"Live"+side+".png",pic.EncodeToPNG());
    Object.DestroyImmediate(pic);RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(prefab);
   }
   Object.DestroyImmediate(cam.gameObject);
  }
  Object.DestroyImmediate(root);Pair();
 }
}
