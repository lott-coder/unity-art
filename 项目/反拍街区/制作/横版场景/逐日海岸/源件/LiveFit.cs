// Isolated Unity art fitting only. Hand-placed samples, no combat simulation.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using Obj=UnityEngine.Object;
public static class LiveFit { static float center;
 static string folder=>Path.Combine(Environment.GetEnvironmentVariable("BB_OUT"),"../合景");
 static GameObject group;
 static GameObject Place(string key, float x, float y, float z, int sort, bool left){
  var go=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/"+key),group.transform);
  go.transform.position=new Vector3(x+center,-1.8f+.56f*y+z,0);
  var sp=go.GetComponent<SpriteRenderer>();sp.sortingOrder=sort;sp.flipX=left;
  return go;
 }
 static void FX(string key,float x,float y,float w=0,float h=0,bool left=false,float t=.58f,int sort=-60){
  var go=Place("VFX/"+key,x,y,0,sort,left);
  var a=go.GetComponent<Animation>();
  if(a&&a.clip)a.clip.SampleAnimation(go,t*(a.clip.length-.0001f));
  var s=go.GetComponent<SpriteRenderer>();if(!s.sprite || !s.sharedMaterial.shader.isSupported)throw new Exception(key);
  var v=s.sprite.bounds.size;
  go.transform.localScale=new Vector3(w>0?w/v.x:1,h>0?h/v.y:1,1);
 }
 static void Pose(string key,string shot,float x,float y,float z,float t,bool left) {
  bool hero=key=="Mio"||key=="Apai";
  FX("Shadow",x,y,1.38f,.33f,false,0,-31);
  var go=Place((hero?"Hero/":"Enemies/")+key,x,y,z,Mathf.RoundToInt(400-y*78)+(hero?2:0),left);
  var motion=Resources.Load<AnimationClip>("Backbeat/"+(hero?(key=="Mio"?"Hero/MioMotion/":"Hero/Motion/"):"Enemies/Motion/"+key+"_")+shot);
  motion.SampleAnimation(go,t*(motion.length-.0001f));if(!go.GetComponent<SpriteRenderer>().sprite)throw new Exception(shot);
 }

static Camera cam;
 static string[] route={"Sunpier","Market","Ridge","Sail","Surf","Depot","Bloom","Parade","Corona","CoronaLive"};
 static GameObject Put(int scene,float x,float time){
    var bg=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/Streets/"+route[scene]));
    var ts=bg.transform.Cast<Transform>().ToArray();
    CoastPress.Pan(ts,ts.Select(t=>t.localPosition).ToArray(),x);
    foreach(var a in bg.GetComponentsInChildren<Animator>()){
     var clip=a.runtimeAnimatorController.animationClips.Single();a.enabled=false;
     clip.SampleAnimation(a.gameObject,clip.isLooping?time%clip.length:Mathf.Min(time,clip.length));
    }
    return bg;
 }
 static void Fit(int i,string shot,bool active,float x,bool flip=false){
   center=x;group=Put(i,x,2.3f);string kind=active?"Active":"Windup";
   if(i<9)foreach(float s in new[]{-1f,1f})FX("WallEdge",s*7.71f,0,0,4.3f,s<0,.44f,-44);
   string foe=shot=="SkipWheel"?"Skip":shot=="FlagPress"?"Flag":"Helio";
   string who=(i%2==1||shot=="HelioEclipse")&&i!=9?"Mio":"Apai",act="Run";
   float hx=-2.07f,hy=-.69f,hz=0,ex=2.31f,ey=.31f;
   float f=active?.44f:.66f;
   string key=(active?"Fire":"Warn")+shot;
   if(shot=="SkipWheel"||shot=="HelioRoll"){
    float w=shot=="HelioRoll"?1.02f:.71f;
    float min=foe=="Skip"?ex-7.6f:-8.1f;
    if(active)FX(key,-.72f,hy,foe=="Skip"?.96f:1.72f,w*1.12f,true,f);
    else FX(key,(ex+min)/2,hy,ex-min,w*1.12f,true,f);
    if(active){FX(foe=="Skip"?"SkipWheel":"HelioWheel",-.72f,hy+(foe=="Skip"?.4f/.56f:0),0,0,true,f,142);if(foe=="Skip"&&who=="Apai"){act="AirHammer";hz=1.32f;}else hy=1.91f;}
   }else if(shot=="FlagPress"){
    FX(key,-2.7f,0,2.36f,3.416f,true,f);
    if(active){FX("FlagDrop",-2.7f,0,2.36f,4.8f,true,f,142);act=who=="Apai"?"Slide":"BatSlide";hx=.05f;}
   }else if(shot=="HelioEclipse"){
    float safe=flip?3:-3;
    void Field(float u,float v){
     FX(key,(u+v)/2,0,v-u,3.416f,u<safe,f);
     if(active)FX("HelioCurtain",(u+v)/2,0,v-u,4.8f,u<safe,f,142);
    }
    Field(-8.1f,safe-1.25f);Field(safe+1.25f,8.1f);
    FX("HelioSafe",safe,0,2.5f,3.416f,false,f,-56);hx=active?safe:0;
    if(flip)ex=-2.1f;
   }else if(shot=="HelioFlare"){
    FX(key,0,0,16.2f,3.416f,true,f,-60);
    if(active){act="AirHammer";hz=1.42f;}
   }
   if(i!=9)Pose(foe,shot+kind,ex,ey,0,f,ex>hx);else{act="Win";hx=hy=0;}
   Pose(who,act,hx,hy,hz,.42f,false);
   CoastPress.Capture(cam,center,1920,1080,0,"../合景/"+route[i]+"-"+shot+kind+(flip?"R":""));Obj.DestroyImmediate(group);
 }
 static void Init(){
  if(File.ReadAllText("owner.txt").Trim()!="SunFit70d8-1224")throw new Exception("project owner");
  Directory.CreateDirectory(folder);EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  cam=new GameObject("Coast").AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
 }
 public static void Proof(){
   Init();
   for(int i=0;i<8;i++)foreach(bool active in new[]{false,true})Fit(i,(i==2||i==5||i==6||i==7)?"FlagPress":"SkipWheel",active,new[]{0,32,32,64,0,64,32,32}[i]);
   foreach(var n in new[]{"HelioRoll","HelioEclipse","HelioFlare"})foreach(bool active in new[]{false,true})Fit(8,n,active,0);
   Fit(8,"HelioEclipse",true,0,true);Fit(9,"Win",true,0);
   Debug.Log("shot pass 24 frames");
 }
 public static void Reel(){
  Init();
  using(var stream=File.Create("../coast.rgb")){
    foreach(int i in Enumerable.Range(0,10)){
     var go=Put(i,0,0);
     var ts=go.transform.Cast<Transform>().ToArray();var origin=ts.Select(t=>t.localPosition).ToArray();
     var anims=go.GetComponentsInChildren<Animator>();
     int n=i==0?130:i<8?72:i==8?38:93;
     for(int k=0;k<n;k++){
      float t=k/30f;
      float c=0;
      if(i<8){
       float u=Mathf.Clamp01((k-(i==0?58:0))/71f);
       c=Mathf.Round((u<=.5f?Mathf.SmoothStep(0,32,2*u):Mathf.SmoothStep(32,64,(u-.5f)*2))*72)/72;
      }
      CoastPress.Pan(ts,origin,c);
      foreach(var a in anims){var clip=a.runtimeAnimatorController.animationClips.Single();
       clip.SampleAnimation(a.gameObject,clip.isLooping?t%clip.length:Mathf.Min(clip.length,t));}
      byte[] img=CoastPress.Capture(cam,c,1280,720,0,null);stream.Write(img,0,img.Length);
     }
     Debug.Log("Reel "+route[i]+" "+n);
     Obj.DestroyImmediate(go);
    }
  }
 }
}

