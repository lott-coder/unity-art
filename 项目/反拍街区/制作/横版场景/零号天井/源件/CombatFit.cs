// Isolated Unity art fitting only. Hand-placed samples, no combat simulation.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using Obj=UnityEngine.Object;
public static class CombatFit {
 static string folder=>Path.Combine(Environment.GetEnvironmentVariable("BB_OUT"),"../合景");
 static GameObject group;
 static GameObject Place(string key, float x, float y, float z, int sort, bool left){
  var go=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/"+key),group.transform);
  go.transform.position=new Vector3(x+64,-1.8f+.56f*y+z,0);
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
 static void Frame(Camera cam,string kind,bool crown){
  bool first=kind.StartsWith("Ring")||kind=="Pillar"||kind=="Rush"||kind=="Return",live=kind=="Live";
  bool active=kind.EndsWith("Active");string stage=live?"ZeroCourtLive":first?"ZeroCourt":"ZeroRift";
  int age=first?30:live?92:kind=="Shift"?28:78;
  group=ZenithPress.Place(stage);
  var root=group.GetComponent<Animator>();root.enabled=false;
  root.runtimeAnimatorController.animationClips.Single().SampleAnimation(group,age/60f);
  foreach(var a in group.GetComponentsInChildren<Animator>())if(a!=root){
   var clip=a.runtimeAnimatorController.animationClips.Single();
   clip.SampleAnimation(a.gameObject,1.64f%clip.length);
  }
  if(!live)foreach(float s in new[]{-1f,1f})FX("WallEdge",s*7.71f,0,0,4.3f,s<0,.44f,-44);
  float t=active?.48f:.76f,x=1.95f,y=.3f;
  string hero="Apai",pose="Run",shot=null;float hx=-2.28f,hy=-.67f,hz=0;
  if(first){
   if(kind.StartsWith("Ring")){
    FX(active?"FireZeroRing":"WarnZeroRing",x,y,8.8f,1.84f*1.12f,true,t);
    shot=active?"ZeroRingActive":"ZeroRingWindup";
    if(active){pose="AirHammer";hx=-1.35f;hz=1.46f;}
   }else if(kind=="Pillar"){
    FX("FireZeroCut",hx,-.56f,2.2f,2.2f*1.12f,true,.38f);
    FX("MuteBeam",hx,-.56f,2.2f,7.4f,true,.38f,140);
    shot="ZeroCutActive";hero="Mio";pose="BatSlide";hx=.22f;
   }else{
    hy=2.05f;x=4.46f;shot=kind=="Rush"?"ZeroRushWindup":"SecondZeroRushWindup";
    FX(kind=="Rush"?"WarnZeroRush":"WarnZeroReturn",-1.82f,y,14.24f,.86f*1.12f,true,t);
   }
   Pose("Zero",shot,x,y,0,t,true);
  }else if(kind=="Shift"){
   if(crown)Pose("Zero","ZeroShift",x,y,0,28/78f,true);
   FX("ZeroShift",x,y,0,0,true,28/78f,140);
  }else if(kind.StartsWith("Mute")){
   float lane=kind.Contains("Back")?1.10f:-1.10f;
   float lo=lane-.94f,hi=lane+.94f;
   void Band(float a,float b){
    FX(active?"FireZeroMute":"WarnZeroMute",0,(a+b)/2,16.2f,(b-a)*.56f,true,t,-58);
    if(active)FX("ZeroCurtain",0,b,16.2f,3.95f,true,t,134);
   }
   Band(-3.05f,lo);Band(hi,3.05f);FX("ZeroSafe",0,lane,16.2f,1.0528f,false,t,-56);
   hero="Mio";hy=active?lane:-lane;shot=active?"ZeroMuteActive":"ZeroMuteWindup";
  }else if(kind.StartsWith("Crash")){
   FX(active?"FireZeroCrash":"WarnZeroCrash",0,0,16.2f,3.416f,true,t,-58);
   shot=active?"SecondZeroCrashActive":"SecondZeroCrashWindup";
   if(active){pose="AirHammer";hz=1.31f;hy=-1.07f;}
  }else if(kind=="Gap"){
   FX("ZeroCrashGap",x,y+3.1f/.56f,0,0,true,.5f,140);shot="Feint";pose="Slide";
  }else if(live){pose="Win";hx=0;hy=0;}
  if(!first&&!live&&kind!="Shift"&&crown)Pose("ZeroCrown",shot,x,y,0,t,true);
  Pose(hero,pose,hx,hy,hz,.43f,false);
  ZenithPress.Capture(cam,64,1920,1080,0,"../合景/"+kind);
  Debug.Log("Fitting "+kind+" | crown actor present="+crown);
  Obj.DestroyImmediate(group);
 }
 public static void Fit(){
  if(File.ReadAllText("owner.txt").Trim()!="Zenith70d8-20261224")throw new Exception("wrong project");
  Directory.CreateDirectory(folder);EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("Fit").AddComponent<Camera>();
  cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
  bool crown=Resources.Load<GameObject>("Backbeat/Enemies/ZeroCrown");
  foreach(var kind in new[]{"Ring","RingActive","Pillar","Rush","Return","Shift","MuteFront","MuteFrontActive","MuteBack","MuteBackActive","Gap","Crash","CrashActive","Live"})Frame(cam,kind,crown);
 }
}
