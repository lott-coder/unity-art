using System;
using System.Linq;
using UnityEngine;
using UnityEditor;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public partial class Press {
 static V Read<V>(BinaryReader r,Func<V> make){return make();}
 static Vector3 V3(BinaryReader r)=>new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());
 static Quaternion Q4(BinaryReader r)=>new Quaternion(r.ReadSingle(),r.ReadSingle(),r.ReadSingle(),r.ReadSingle());
 static string[] fields={"localPosition.x","localPosition.y","localPosition.z","localRotation.x","localRotation.y","localRotation.z","localRotation.w"};
 static T Store<T>(T o,string file) where T:Object{
  var old=AssetDatabase.LoadAssetAtPath<T>(file);
  if(old){EditorUtility.CopySerialized(o,old);EditorUtility.SetDirty(old);Object.DestroyImmediate(o);return old;}
  AssetDatabase.CreateAsset(o,file);return o;
 }
 static void Curves(GameObject go, Animation player){
  if(!AssetDatabase.IsValidFolder(path+"Clips")) AssetDatabase.CreateFolder(path.TrimEnd('/'),"Clips");
  using var r=new BinaryReader(File.OpenRead(dest+"curves.bin"));
  int count=r.ReadInt32();
  var map=go.GetComponentsInChildren<Transform>().ToDictionary(t=>t.name);
  var bones=Enumerable.Range(0,count).Select(i=>map[r.ReadString()]).ToArray();
  var bind=bones.Select(t=>t.rotation).ToArray();
  var paths=bones.Select(t=>AnimationUtility.CalculateTransformPath(t,go.transform)).ToArray();
  var parents=bones.Select(t=>Array.IndexOf(bones,t.parent)).ToArray();
  int n=r.ReadInt32();
  for(int i=0;i<n;i++){
   string name=r.ReadString();
   var clip=new AnimationClip{name=name,frameRate=60,legacy=true,wrapMode=name.EndsWith("Idle")?WrapMode.Loop:WrapMode.ClampForever};
   int frames=r.ReadInt32();float[] times=Enumerable.Range(0,frames).Select(j=>r.ReadSingle()).ToArray();
   var data=new float[count,7,frames];
   var pos=new Vector3[count];var rot=new Quaternion[count];var previous=new Quaternion[count];
   for(int j=0;j<frames;j++){
    for(int b=0;b<count;b++){
     pos[b]=V3(r);rot[b]=Q4(r)*bind[b];int par=parents[b];
     if(par<0)continue;
     Quaternion inv=Quaternion.Inverse(rot[par]),q=inv*rot[b];Vector3 p=inv*(pos[b]-pos[par]);
     if(j>0&&Quaternion.Dot(q,previous[b])<0)q=new Quaternion(-q.x,-q.y,-q.z,-q.w);
     previous[b]=q;
     for(int k=0;k<3;k++)data[b,k,j]=p[k];
     for(int k=0;k<4;k++)data[b,3+k,j]=q[k];
    }
   }
   var keys=new List<EditorCurveBinding>();var curves=new List<AnimationCurve>();
   for(int b=1;b<count;b++){
    bool usesPos=false;
    for(int j=0;j<frames;j++)for(int k=0;k<3;k++)if(Mathf.Abs(data[b,k,j]-bones[b].localPosition[k])>1e-5f)usesPos=true;
    if(bones[b].name.StartsWith("Lid")||bones[b].name.StartsWith("Brow")||bones[b].name.StartsWith("Smile")||bones[b].name=="Gaze"||bones[b].name=="Hips")usesPos=true;
    for(int k=usesPos?0:3;k<7;k++){
     List<Keyframe> kk=new List<Keyframe>();
     for(int j=0;j<frames;j++){
      float a=data[b,k,j];float left=j==0?0:(a-data[b,k,j-1])/(times[j]-times[j-1]);
      float right=j==frames-1?0:(data[b,k,j+1]-a)/(times[j+1]-times[j]);
      if(j>0&&j<frames-1&&Mathf.Abs(left)<0.0001f&&Mathf.Abs(right)<0.0001f)continue;
      if(j>0&&j<frames-1){float d=(data[b,k,j+1]-data[b,k,j-1])/(times[j+1]-times[j-1]);left=right=d;}kk.Add(new Keyframe(times[j],a,left,right));
     }
     keys.Add(EditorCurveBinding.FloatCurve(paths[b],typeof(Transform),fields[k]));curves.Add(new AnimationCurve(kk.ToArray()));
    }
   }
   AnimationUtility.SetEditorCurves(clip,keys.ToArray(),curves.ToArray());
   clip.EnsureQuaternionContinuity();
   var opt=AnimationUtility.GetAnimationClipSettings(clip);opt.loopTime=name.EndsWith("Idle");opt.stopTime=times.Last();AnimationUtility.SetAnimationClipSettings(clip,opt);
   clip=Store(clip,path+"Clips/"+name+".anim");player.AddClip(clip,name);if(i==0)player.clip=clip;
   Debug.Log("CC Clip "+name+" "+clip.length+" "+clip.legacy+" "+keys.Count);
  }
 }
 static Material Material(string name,Texture2D tex,bool light){
  var mat=new Material(Shader.Find("Tide/ChengCheng/Emulsion")){name=name,mainTexture=tex};mat.SetFloat("_Light",light?1:0);mat.SetFloat("_Edge",light?0:.00087f);return Store(mat,path+name+".mat");
 }
 public static void Assemble(){
  var go=load();go.name="ChengCheng";
  var ti=(TextureImporter)AssetImporter.GetAtPath(path+"CC_Colors.png");ti.wrapMode=TextureWrapMode.Clamp;ti.mipmapEnabled=true;
  ti.textureCompression=TextureImporterCompression.Uncompressed;ti.maxTextureSize=2048;ti.filterMode=FilterMode.Trilinear;ti.SaveAndReimport();
  var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(path+"CC_Colors.png");
  var a=Material("CC_Enamel",tex,false);var b=Material("CC_Lumen",tex,true);
  if(go.GetComponentsInChildren<SkinnedMeshRenderer>().Length!=7)throw new Exception("Check skinning");foreach(var sm in go.GetComponentsInChildren<SkinnedMeshRenderer>()){
   Debug.Log("CC Mesh "+sm.name+" "+sm.sharedMesh.vertexCount+" "+sm.bones.Length+" slots "+string.Join(",",sm.sharedMaterials.Select(m=>m.name)));
   sm.sharedMaterials=sm.sharedMaterials.Select(m=>m.name.Contains("Lumen")?b:a).ToArray();
   sm.quality=SkinQuality.Bone4;sm.updateWhenOffscreen=true;
  }
  var anim=go.GetComponent<Animation>()??go.AddComponent<Animation>();anim.playAutomatically=true;anim.cullingType=AnimationCullingType.AlwaysAnimate;
  Curves(go,anim);anim.clip.SampleAnimation(go,0);
  PrefabUtility.SaveAsPrefabAsset(go,path+"ChengCheng.prefab");AssetDatabase.SaveAssets();Object.DestroyImmediate(go);
  Audit();
 }
 public static void Audit(){
  var pre=AssetDatabase.LoadAssetAtPath<GameObject>(path+"ChengCheng.prefab");
  var go=Object.Instantiate(pre);var player=go.GetComponent<Animation>();var map=go.GetComponentsInChildren<Transform>().ToDictionary(t=>t.name);
  var lines=new List<string>();
  var cam=new GameObject("Sample").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.59f,.71f,.77f);cam.nearClipPlane=.02f;cam.farClipPlane=15;cam.allowMSAA=true;
  var sun=new GameObject("Daylight").AddComponent<Light>();sun.type=LightType.Directional;sun.transform.rotation=Quaternion.Euler(35,153,0);sun.intensity=.83f;
  RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.34f,.37f,.45f);RenderSettings.skybox=null;
  void Snap(string file,Vector3 c,Vector3 aim,float fov,int width=752,int height=900){
   var proxies=new List<GameObject>();var copies=new List<Mesh>();
   foreach(var skin in go.GetComponentsInChildren<SkinnedMeshRenderer>()){
    var obj=new GameObject("Pose");var mesh=new Mesh();skin.BakeMesh(mesh);
    obj.transform.SetPositionAndRotation(skin.transform.position,skin.transform.rotation);
    obj.AddComponent<MeshFilter>().sharedMesh=mesh;obj.AddComponent<MeshRenderer>().sharedMaterials=skin.sharedMaterials;skin.enabled=false;
    proxies.Add(obj);copies.Add(mesh);
   }
   cam.fieldOfView=fov;cam.transform.position=c;cam.transform.LookAt(aim);
   var rt=new RenderTexture(width,height,24){antiAliasing=4};cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;
   var tex=new Texture2D(width,height,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,width,height),0,0);tex.Apply();
   File.WriteAllBytes(dest+file+".png",tex.EncodeToPNG());cam.targetTexture=null;RenderTexture.active=null;rt.Release();Object.DestroyImmediate(tex);Object.DestroyImmediate(rt);foreach(var q in proxies)Object.DestroyImmediate(q);foreach(var m in copies)Object.DestroyImmediate(m);
  }
  foreach(AnimationState s in player){
   var clip=s.clip;clip.SampleAnimation(go,0);
   Vector3 footL=map["Foot.L"].position,footR=map["Foot.R"].position;float max=0;
   var start=map.Values.Select(b=>b.position).ToArray();
   for(int i=0;i<=Mathf.CeilToInt(clip.length*120);i++){
    clip.SampleAnimation(go,Mathf.Min(clip.length,i/120f));
    max=Mathf.Max(max,Vector3.Distance(map["Foot.L"].position,footL),Vector3.Distance(map["Foot.R"].position,footR));
   }
   float loop=map.Values.Select((b,i)=>Vector3.Distance(b.position,start[i])).Max();
   float time=s.name switch{"RoomIdle"=>2.44f,"BattleIdle"=>1.86f,"Guard"=>.265f,"Parry"=>.166f,"Dodge"=>.15f,"Hit"=>.091f,"HeavyHit"=>.153f,"Down"=>1.5f,"Victory"=>.58f,"Draw"=>.34f,"Heavy"=>.485f,"Project"=>.54f,"Heal"=>.385f,_=>0};
   clip.SampleAnimation(go,time);
   lines.Add(s.name+" "+s.length.ToString("F4")+" "+clip.wrapMode+" max_ankle_mm="+(max*1000).ToString("F4")+" end_delta_mm="+(loop*1000).ToString("F4")+" sample_s="+time+" ReelFace="+map["ReelFace"].position.ToString("F4")+" FilmOut="+map["FilmOut"].position.ToString("F4"));
   Snap("Unity_"+s.name,new Vector3(2.73f,1.58f,-1.51f),new Vector3(0,.88f,0),39,530,650);
   if(s.name=="RoomIdle"){
    Snap("Unity_Reel",new Vector3(-.73f,1.29f,1.45f),new Vector3(-.062f,1.17f,.35f),27,980,720);
    clip.SampleAnimation(go,0);Snap("Unity_Title",new Vector3(-.24f,1.58f,.96f),new Vector3(-.01f,1.515f,.05f),27,1080,1080);
    clip.SampleAnimation(go,.86f);Snap("Unity_Blink",new Vector3(-.21f,1.58f,.96f),new Vector3(-.01f,1.515f,.05f),27,720,720);clip.SampleAnimation(go,0);Snap("Unity_Idle",new Vector3(-.82f,1.27f,2.9f),new Vector3(0,.88f,0),34);
   }
  }
  File.WriteAllLines(dest+"unity-check.txt",lines);
 }
}

