// Backbeat offline import rig, only in isolated art project
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;
public static partial class CoastPress {
 static Sprite Art(string id)=>AssetDatabase.LoadAssetAtPath<Sprite>(PathOf(id));
 static void Keys(AnimationClip clip,string path,Type type,string key,params float[] frames){
   var c=new AnimationCurve();
   for(int i=0;i<frames.Length;i+=2)c.AddKey(frames[i]/60f,frames[i+1]);
   for(int i=0;i<c.length;i++){
    AnimationUtility.SetKeyLeftTangentMode(c,i,AnimationUtility.TangentMode.Linear);
    AnimationUtility.SetKeyRightTangentMode(c,i,AnimationUtility.TangentMode.Linear);
   }
   AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(path,type,key),c);
 }
 static void Extra(GameObject root,GameObject ambient,Run run){
  string id=run.n;bool bright=id=="CoronaLive",sun=id=="Sunpier";
  if(!sun&&id!="Corona"&&!bright)return;
  string file=Root+"Motion/"+(sun?"SC_Arrival":"CoronaLive");var anim=AssetDatabase.LoadAssetAtPath<AnimationClip>(file+".anim");
  if(sun||bright){
   if(!anim){anim=new AnimationClip();AssetDatabase.CreateAsset(anim,file+".anim");}else anim.ClearCurves();
   anim.frameRate=60;
  }
  void Alpha(string path,params float[] a){Keys(anim,path,typeof(SpriteRenderer),"m_Color.a",a);}
  void Move(string path,bool along,params float[] a){
   for(int i=1;i<a.Length;i+=2)a[i]=along?(a[i]-960)/108:(540-a[i])/108;
   Keys(anim,path,typeof(Transform),along?"m_LocalPosition.x":"m_LocalPosition.y",a);
  }
  if(sun){
   // Image center offset from the front coupler is (-363,-91).
   Child(ambient,"FirstTrain",Art("SC_Car"),-191,273,-188);
   Move("Ambient/FirstTrain",true,0,-191,22,93,47,398,72,622,91,703,102,722,112,719);Move("Ambient/FirstTrain",false,0,273,112,273);
   foreach(int j in new[]{-1,1}){
    var name=j<0?"CloudA":"CloudB";
    var go=Child(ambient,name,Art("SC_Cloud"),960+j*360,161,-187);
    go.transform.localScale=new Vector3(2.15f,1.33f,1);
    var sp=go.GetComponent<SpriteRenderer>();sp.color=new Color(1,1,1,.92f);sp.flipX=j>0;
    Move("Ambient/"+name,true,0,960+j*360,24,960+j*771,57,960+j*1539);
    Move("Ambient/"+name,false,0,161,24,87,57,-112);
    Alpha("Ambient/"+name,0,.92f,18,.64f,57,0);
   }
  }else{
   for(int i=0;i<12;i++){
    float r=30*i,a=r*Mathf.Deg2Rad;var n=new GameObject("Blade"+i.ToString("00"));
    n.transform.SetParent(ambient.transform,false);n.transform.localPosition=new Vector3(0,(540-267)/108f,0);
    n.transform.localRotation=Quaternion.Euler(0,0,-r);
    Child(n,"Cel",Art("SC_Iris"),960,396,-198);
    if(bright){
     int t=8+(i%3)*4;string part="Ambient/"+n.name;
     Move(part,true,0,960,t,960,t+17,960+92*Mathf.Sin(a),t+39,960+377*Mathf.Sin(a));
     Move(part,false,0,267,t,267,t+17,267-92*Mathf.Cos(a),t+39,267-305*Mathf.Cos(a));
     Keys(anim,part,typeof(Transform),"localEulerAnglesRaw.z",0,-r,t,-r,t+17,-r-14,t+39,-r-76);
     Alpha(part+"/Cel",0,1,t+10,1,t+38,0);
    }
   }
   if(!bright)return;
   foreach(var f in run.frames){
    var box=f.box;
    var s=Child(ambient,"Eclipse"+f.name,Art("Corona_"+f.name),box[0]+box[2]*.5f,box[1]+box[3]*.5f,f.sort+1);
    int start=f.name=="Sky"?9:f.name=="Streetwall"?24:f.name=="Ground"?34:52;
    int end=f.name=="Sky"?51:f.name=="Streetwall"?64:f.name=="Ground"?79:96;
    Alpha("Ambient/"+s.name,0,1,start,1,end,0);
    if(f.name=="Streetwall"||f.name=="Rim"){
     var daylight=root.transform.Find(f.name).GetComponent<SpriteRenderer>();daylight.color=new Color(1,1,1,0);
     Alpha(f.name,0,0,start,0,end,1);
    }
   }
   for(int i=0;i<run.live.Length;i++){
    var t=ambient.transform.GetChild(i);float s=t.localScale.x;t.localScale=new Vector3(0,0,1);
    foreach(string axis in new[]{"x","y"})Keys(anim,"Ambient/"+t.name,typeof(Transform),"m_LocalScale."+axis,0,0,25+i*3,0,60+i*3,s);
   }
   Child(ambient,"Rays",Art("SC_Crest"),960,267,-197).GetComponent<SpriteRenderer>().color=new Color(1,1,1,0);
   Alpha("Ambient/Rays",0,0,12,0,29,.84f,50,.37f,77,0);
   Keys(anim,"Ambient/Rays",typeof(Transform),"localEulerAnglesRaw.z",0,0,75,-39);
  }
  int duration=sun?112:96;
  var opt=AnimationUtility.GetAnimationClipSettings(anim);opt.loopTime=false;opt.stopTime=duration/60f;AnimationUtility.SetAnimationClipSettings(anim,opt);EditorUtility.SetDirty(anim);
  var ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(file+".controller");
  if(!ctrl){
   ctrl=AnimatorController.CreateAnimatorControllerAtPath(file+".controller");var m=ctrl.layers[0].stateMachine;
   var st=m.AddState(id);st.motion=anim;st.writeDefaultValues=false;m.defaultState=st;
  }
  var driver=root.AddComponent<Animator>();driver.runtimeAnimatorController=ctrl;driver.cullingMode=AnimatorCullingMode.AlwaysAnimate;
 }
 static void TestGate(Run run,GameObject go,Camera cam){
   var root=go.GetComponent<Animator>();if(!root)return;
   var clip=root.runtimeAnimatorController.animationClips.Single();int duration=run.n=="Sunpier"?112:96;
   Check(!clip.isLooping&&Mathf.Abs(clip.length*60-duration)<.02f,"duration "+clip.length*60);
   root.Rebind();root.Update(0);
   for(int k=0;k<=duration+15;k++){
    if(k>0)root.Update(1/60f);
    if(k==12){root.speed=0;float prior=root.GetCurrentAnimatorStateInfo(0).normalizedTime;root.Update(.5f);Check(Mathf.Abs(root.GetCurrentAnimatorStateInfo(0).normalizedTime-prior)<.001f,"pause");root.speed=1;}
    if(run.n=="Sunpier")Check(Mathf.Abs(go.transform.Find("Ambient/FirstTrain").localPosition.y*108-267)<.1f,"train height "+k);if(k<=duration){
     Check(Mathf.Abs(root.GetCurrentAnimatorStateInfo(0).normalizedTime*duration-k)<.05f,"action "+k);
     Capture(cam,0,560,240,.105f,null);Capture(cam,0,320,240,-.105f,null);
    }
    if(k%8==0||k==duration)Capture(cam,0,1280,720,0,run.n+"-cue"+k);
   }
   if(run.n=="CoronaLive"){
    Check(go.transform.Find("Ambient/EclipseRim").GetComponent<SpriteRenderer>().color.a<.01f,"Rim opacity");
    Check(go.transform.Find("Ambient/Blade08/Cel").GetComponent<SpriteRenderer>().color.a<.01f,"Leaf opacity");
   }else Check(Mathf.Abs(go.transform.Find("Ambient/FirstTrain").localPosition.x*108-719+960)<.1f,"Train stop");
   root.enabled=false;clip.SampleAnimation(go,clip.length);
   Debug.Log("One shot OK "+run.n+" frames "+duration+" plus hold");
 }
}

