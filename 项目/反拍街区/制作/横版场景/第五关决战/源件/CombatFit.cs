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
  go.transform.position=new Vector3(x,-1.8f+.56f*y+z,0);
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
 static void Frame(Camera cam,string kind,int phase){
  bool surge=kind.StartsWith("Surge"),active=phase==1;
  string boss=surge?"Surge":"Prism",key=(active?"Fire":"Warn")+kind;
  string stage=surge?"Sluice":"Spire";
  group=Obj.Instantiate(Resources.Load<GameObject>("Backbeat/Streets/"+stage));
  foreach(var a in group.GetComponentsInChildren<Animator>())a.runtimeAnimatorController.animationClips.Single().SampleAnimation(a.gameObject,phase==0?.4f:1.64f);
  foreach(float s in new[]{-1f,1f})FX("WallEdge",s*7.71f,0,0,4.3f,s<0,.44f,-44);
  float bx=surge?1.44f:3.92f, by=surge?-.42f:1.18f;
  string pose=kind+(active?"Active":"Windup");
  float p=active?.39f:.82f;
  const float depth=3.416f;
  if(phase==2) {
   bx=7.24f;by=3.05f;
   Pose(boss,"Rebound",bx,by,1.18f,.27f,true);
   Pose("Apai","Jab",5.44f,2.62f,0,.39f,false);
  } else if(phase==3){
   Pose(boss,"Break",-.1f,-3.05f,0,.36f,true);
   Pose("Mio","BatSwing",-2.14f,-3.05f,0,.54f,false);
  } else {
   switch(kind){
   case "SurgeRoll":
    if(!active)FX(key,bx,0,.96f,depth,false,p);
    else foreach(float dir in new[]{-1,1})FX(key,bx+dir*(11*20/60f),0,.96f,depth,dir<0,11/56f);
    Pose("Apai",active?"AirHammer":"Run",active?-2.16f:-4.25f,.26f,active?1.46f:0,.46f,false);
    break;
   case "SurgeFlood":
    foreach(float dir in new[]{-1,1}){
     float anchor=bx+dir*2.85f,end=dir*8.1f,w=Mathf.Abs(anchor-end),center=(anchor+end)*.5f;
     FX(key,center,0,w,depth,dir<0,p);
     if(active)FX("SurgeSpout",center,0,w,4.76f,dir<0,p,142);
    }
    Pose("Mio",active?"BatSwing":"Run",active?-.51f:-3.19f,-.58f,0,.48f,false);break;
   case "PrismPair":
    foreach(float dir in new[]{-1,1}){
     FX(key,dir*2.74f,-.66f,2.68f,1.0752f,false,p);
     if(active)FX("PrismBeam",dir*2.74f,-.66f,2.68f,7.4f,false,p,142);
    }
    Pose("Mio",active?"BatSlide":"Run",active?-.44f:-2.61f,-.81f,0,.36f,false);break;
   case "PrismRow":
    FX(key,0,-.18f,16.2f,.9184f,false,p);
    Pose("Apai","Run",-2.7f,active?-1.93f:.09f,0,.63f,false);break;
   case "PrismColumn":
    FX(key,-1.45f,0,2.70f,depth,false,p);
    Pose("Mio",active?"BatSlide":"Run",active?.78f:-1.42f,1.32f,0,.48f,false);break;
   }
   Pose(boss,pose,bx,by,0,active&&kind=="SurgeRoll"?11/56f:p,true);
  }
  var name=phase>1?stage+(phase==2?"-rebound":"-break"):key;
  StreetPress.Capture(cam,0,1920,1080,0,"../合景/"+name);
  Obj.DestroyImmediate(group);Debug.Log("Shot "+name);
 }
 public static void Fit(){
  if(File.ReadAllText("owner.txt").Trim()!="Gate70d8-20261217")throw new Exception("wrong project");
  Directory.CreateDirectory(folder);
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("Fit").AddComponent<Camera>();
  cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
  foreach(string move in new[]{"SurgeRoll","SurgeFlood","PrismPair","PrismRow","PrismColumn"})for(int i=0;i<2;i++)Frame(cam,move,i);
  foreach(string move in new[]{"SurgeRoll","PrismPair"})for(int i=2;i<4;i++)Frame(cam,move,i);
 }
}

