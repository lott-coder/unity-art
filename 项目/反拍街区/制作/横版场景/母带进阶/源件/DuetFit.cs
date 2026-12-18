// Isolated Unity art fitting only. Hand-placed samples, no combat simulation.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using Obj=UnityEngine.Object;
public static class DuetFit { static float center;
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
  bool hero=key=="Mio"||key=="Apai"||key=="Rin";
  FX("Shadow",x,y,1.38f,.33f,false,0,-31);
  var go=Place((hero?"Hero/":"Enemies/")+key,x,y,z,Mathf.RoundToInt(400-y*78)+(hero?2:0),left);
  var motion=Resources.Load<AnimationClip>("Backbeat/"+(hero?(key=="Rin"?"Hero/RinMotion/":key=="Mio"?"Hero/MioMotion/":"Hero/Motion/"):"Enemies/Motion/"+key+"_")+shot);
  motion.SampleAnimation(go,t*(motion.length-.0001f));if(!go.GetComponent<SpriteRenderer>().sprite)throw new Exception(shot);
 }

static Camera cam;

 static void Show(bool v,int kind,bool active){
  string id=v?"Volt":"Lyra",scene=v?"StormDeck":"TideHall";
  string shot=id+(v?new[]{"Dive","Rod","Wings","Clear"}:new[]{"String","Well","Breach","Clear"})[kind];
  string state=kind==3?"":active?"Active":"Windup";
  group=DuetPress.Place(scene+(kind==3?"Clear":kind==0?"":"Phase"));
  foreach(var a in group.GetComponentsInChildren<Animator>()){
    var clip=a.runtimeAnimatorController.animationClips.Single();a.enabled=false;
    clip.SampleAnimation(a.gameObject,clip.isLooping?(active?.68f:.25f)%clip.length:clip.length);
  }
  float ex=3.1f,ey=.35f,hx=-2.63f,hy=-.78f,hz=0,t=active?.43f:.71f;
  string who=(v?new[]{"Mio","Rin","Apai","Rin"}:new[]{"Rin","Mio","Apai","Mio"})[kind];
  string act="Run",key=(active?"Fire":"Warn")+shot;
  if(kind!=3)foreach(float s in new[]{-1f,1f})FX("WallEdge",s*7.71f,0,0,4.3f,s<0,.44f,-44);
  if(kind==0){
   if(!active){float edge=ex+(v?.84f:.48f);FX(key,(edge-8.1f)*.5f,hy,edge+8.1f,(v?.92f:.94f)*1.12f,true,t);}
   else{
    float x=-1.87f;
    FX(key,x+(v?.35f:.1666667f),hy,v?2.38f:1.2933334f,(v?.92f:.94f)*1.12f,true,t);
    FX(v?"VoltWake":"LyraHarp",x,hy,0,0,true,t,v?128:142);
    if(v){ex=x;ey=hy;}
    hx=-3.63f;hy=1.82f;
   }
  }else if(kind==1){
    float w=v?2.76f:4.48f;
    FX(key,hx,v?0:hy,w,v?3.416f:2.5088f,false,t);
    if(active){
     FX(v?"VoltBolt":"LyraSplash",hx,v?0:hy,w,v?6.4f:3.2f,false,t,142);
     hx=v?.25f:.51f;act=v?"BladeDash":"BatSlide";
    }
  }else if(kind==2&&v){
   ex=1.52f;ey=.81f;
   float l=ex-2.95f,r=ex+2.95f;
   void Span(float a,float b,bool left){
    FX(key,(a+b)/2,0,b-a,3.416f,left,t);
    if(active)FX("VoltCurtain",(a+b)/2,0,b-a,4.8f,left,t,142);
   }
   Span(-8.1f,l,true);Span(r,8.1f,false);FX("VoltSafe",ex,ey,r-l,2.95f*1.12f,false,t,-56);
   float bound=ey-2.95f;FX("VoltApron",ex,(bound-3.05f)/2,r-l,(bound+3.05f)*.56f,false,t,-58);
   hx=active?-.51f:-3.3f;hy=.05f;
  }else if(kind==2){
   FX(key,0,0,16.2f,3.416f,false,t);
   if(active){FX("LyraTail",0,0,0,0,false,t,128);act="AirHammer";hz=1.28f;}
  }else {who=v?"Rin":"Mio";act="Win";hx=hy=0;}
  if(kind!=3&&Resources.Load<GameObject>("Backbeat/Enemies/"+id))Pose(id,shot+state,ex,ey,0,t,true);
  Pose(who,act,hx,hy,hz,.43f,false);
  DuetPress.Capture(cam,0,1920,1080,0,"../合景/"+shot+state);
  Obj.DestroyImmediate(group);
 }
 static void Moment(bool v,int phase){
  string id=v?"Volt":"Lyra",scene=v?"StormDeck":"TideHall";
  string pose=new[]{"Idle","Frenzy","Feint","Broken","Down","Out"}[phase];
  string fx=new[]{"","Phase","Gap","Break","","Out"}[phase];
  int frame=new[]{19,24,42,42,42,22}[phase];
  group=DuetPress.Place(scene+(phase==5?"Clear":phase==0?"":"Phase"));
  foreach(var a in group.GetComponentsInChildren<Animator>()){
    var clip=a.runtimeAnimatorController.animationClips.Single();a.enabled=false;
    clip.SampleAnimation(a.gameObject,clip.isLooping?.36f:frame/60f);
  }
  if(phase<5)foreach(float s in new[]{-1f,1f})FX("WallEdge",s*7.71f,0,0,4.3f,s<0,.44f,-44);
  float ey=phase==3?2.1f:phase==4?-2.3f:.13f;
  float ex=phase==0?3.8f:phase==3?5.8f:phase==4?4.9f:1.71f;
  Pose(id,pose,ex,ey,0,phase==5?.32f:.49f,true);
  if(fx.Length>0)FX(id+fx,ex,ey+(fx=="Gap"?2.8f/.56f:0),0,0,true,.4f,770);
  Pose(v?"Rin":"Mio",phase==5?"Win":"Run",phase==3||phase==4?ex-2.67f:-2.2f,ey,0,.51f,false);
  DuetPress.Capture(cam,0,1920,1080,0,"../合景/"+id+pose);
  Obj.DestroyImmediate(group);
 }
 public static void Proof(){
   if(File.ReadAllText("owner.txt").Trim()!="MasterDuet70d8-20261224")throw new Exception("project owner");
   Directory.CreateDirectory(folder);EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
   cam=new GameObject("Duet").AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
   foreach(bool v in new[]{false,true}){
    for(int i=0;i<3;i++)foreach(bool action in new[]{false,true})Show(v,i,action);
    Show(v,3,true);for(int j=0;j<6;j++)Moment(v,j);
   }
   Debug.Log("pass 26 frames Lyra="+(Resources.Load<GameObject>("Backbeat/Enemies/Lyra")!=null)+" Volt="+(Resources.Load<GameObject>("Backbeat/Enemies/Volt")!=null));
 }
}


