/* Unity 2021.3.53f1 sample bench. Render original project prefabs in an isolated offline copy only. */
using System;
using System.Linq;
using System.IO;
using UnityEditor;
using UnityEngine;
using System.Globalization;
using Object=UnityEngine.Object;
using System.Collections.Generic;
public static class StormScreen {
 static float F(string s)=>float.Parse(s,CultureInfo.InvariantCulture);
 static GameObject Instance(string path){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/"+path+".prefab");
  if(!prefab)throw new Exception(path);var go=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
  foreach(var m in go.GetComponentsInChildren<SkinnedMeshRenderer>())m.updateWhenOffscreen=true;
  return go;
 }
 static void Pose(GameObject go,string role,string move,int tick,float x){
  var clip=go.GetComponent<Animation>().GetClip(move);
  if(!clip)throw new Exception(role+" "+move);
  clip.SampleAnimation(go,Mathf.Min(clip.length,tick/60f));
  go.transform.position=new Vector3(x,0,0);go.transform.localScale=new Vector3(role=="Yue"?-1:1,1,1);
 }
 public static void Render(){
  Camera cam=new GameObject("Lens").AddComponent<Camera>();cam.enabled=false;cam.orthographic=true;cam.aspect=16f/9;cam.allowHDR=false;cam.nearClipPlane=.05f;cam.farClipPlane=100;
  var rt=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);rt.antiAliasing=2;rt.Create();
  cam.targetTexture=rt;cam.clearFlags=CameraClearFlags.Depth;
  var cap=new Texture2D(1920,1080,TextureFormat.RGB24,false);
  var backs=new Dictionary<int,Texture2D>();
  var fx=new Dictionary<string,GameObject>();
  bool stage=File.Exists("Assets/StormGate/StormGate.prefab");
  GameObject gate=null;
  if(stage){
   gate=Instance("StormGate/StormGate");cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.45f,.77f,.92f);
   Debug.Log("Gate active");
  }
  int count=0;
  foreach(var row in File.ReadLines("../plan.tsv")){
   string[] d=row.Split('\t');
   string file=d[0];int ppu=int.Parse(d[1]);
   float size=540f/ppu;cam.orthographicSize=size;
   cam.transform.position=new Vector3(0,size-.32f,-10f);
   // Each static batch sample must upload fresh skinning. No player loop between Render calls.
   var r=Instance("StormRan/Ran");var y=Instance("StormYue/Yue");
   Pose(r,"Ran",d[2],int.Parse(d[3]),F(d[4]));
   Pose(y,"Yue",d[5],int.Parse(d[6]),F(d[7]));
   foreach(var old in fx.Values)old.SetActive(false);
   if(d[8]!="-"){
    string id=d[8];
    if(!fx.ContainsKey(id))fx[id]=Instance("StormImpact/FX/SSFX_"+id);
    var go=fx[id];go.SetActive(true);
    go.transform.position=new Vector3(F(d[10]),F(d[11]),-1.42f);
    go.transform.localScale=new Vector3(F(d[12]),Mathf.Abs(F(d[12])),1);
    int frame=int.Parse(d[9]);
    var ac=go.GetComponent<Animator>();var clip=ac.runtimeAnimatorController.animationClips[0];
    clip.SampleAnimation(go,(frame+.02f)/60f);
    if(frame<6 && !go.GetComponent<SpriteRenderer>().sprite)throw new Exception("unexpected blank "+id);
   }
   if(stage){
    var far=gate.transform.Find("Far");
    if(far)far.localScale=Vector3.one*size*2*cam.aspect/8.6f;
    var an=gate.GetComponent<Animation>();
    if(an&&an.clip)an.clip.SampleAnimation(gate,(count/60f)%an.clip.length);
    for(int j=0;j<2;j++){
     var sh=gate.transform.Find("Shadow"+(j+1));if(sh){sh.gameObject.SetActive(true);var a=sh.localPosition;a.x=j==0?F(d[4]):F(d[7]);sh.localPosition=a;}
    }
   }else{
    if(!backs.ContainsKey(ppu)){
     var back=new Texture2D(2,2,TextureFormat.RGBA32,false);
     back.LoadImage(File.ReadAllBytes("../stage"+ppu+".png"));backs[ppu]=back;
    }
    Graphics.Blit(backs[ppu],rt);
   }
   cam.Render();RenderTexture.active=rt;cap.ReadPixels(new Rect(0,0,1920,1080),0,0);cap.Apply(false,false);
   File.WriteAllBytes("../native/"+file+".jpg",cap.EncodeToJPG(96));RenderTexture.active=null;
   Object.DestroyImmediate(r);Object.DestroyImmediate(y);
   if(++count%75==0)Debug.Log("Rendered "+count);
  }
  Debug.Log("Storm Pair checked "+count+" | native gate "+stage+" | "+SystemInfo.graphicsDeviceName+" | "+Application.unityVersion);
 }
}
