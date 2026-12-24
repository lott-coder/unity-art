// Isolated Play Mode review of the serialized costumes at 60 samples per second.
using System;
using System.IO;
using UnityEditor;
using UnityEngine;
public static partial class Review{
 const string Key="ForgeDuel.01a29cb7";
 static int frame=-1,lastTick=-1;
 static float Smooth(float a,float b,float t)=>Mathf.SmoothStep(0,1,Mathf.InverseLerp(a,b,t));
 [InitializeOnLoadMethod] static void ResumeStage(){
  if(SessionState.GetBool(Key,false))EditorApplication.update+=OnTick;
 }
 public static void Roll(){
  Export.Safe();SessionState.SetBool(Key,true);EditorApplication.EnterPlaymode();
 }
 static void OnTick(){
  if(!Application.isPlaying||!EditorApplication.isPlaying||lastTick==Time.frameCount)return;
  lastTick=Time.frameCount;
  try{
   if(frame<0){
    Boot(1280,720);Directory.CreateDirectory(folder+"film");lens.enabled=false;Time.captureFramerate=60;
    foreach(var t in new[]{p,b})t.GetComponentInChildren<SkinnedMeshRenderer>().updateWhenOffscreen=true;
    Debug.Log("CHECK play="+Application.isPlaying);
   }
   if(frame>=0){
    Snap("film/"+frame.ToString("0000"),true);
    if(frame%120==0)Debug.Log("CHECK frame "+frame);
   }
   frame++;
   if(frame>=60*14){Stop(0);return;}
   Direct(frame/60f);
  }catch(Exception ex){Debug.LogException(ex);Stop(3);}
 }
 static void Stop(int code){
  SessionState.SetBool(Key,false);EditorApplication.update-=OnTick;EditorApplication.Exit(code);
 }
 static void Between(GameObject g,string a,float t,string z,float s,float w){
  var ts=g.GetComponentsInChildren<Transform>();
  Sample(g,a,t);var p=new Vector3[ts.Length];var r=new Quaternion[ts.Length];
  for(int j=0;j<ts.Length;j++){p[j]=ts[j].localPosition;r[j]=ts[j].localRotation;}
  Sample(g,z,s);
  for(int j=0;j<ts.Length;j++){ts[j].localPosition=Vector3.Lerp(p[j],ts[j].localPosition,w);ts[j].localRotation=Quaternion.Slerp(r[j],ts[j].localRotation,w);}
 }
 static void Defend(GameObject g,string attack,float gap,float t,float clash,bool parry){
  string catchName="Catch"+attack;float at=(gap-1.32f)*1000;
  float dt=t-clash;
  if(dt<=0)Between(g,"Guard",0,catchName,at,Smooth(-150,-11,dt));
  else if(dt<=55)Sample(g,catchName,at);
  else if(dt<340)Between(g,catchName,at,parry?"Parry":"Block",dt-55,Smooth(55,157,dt));
  else Sample(g,"Guard",0);
 }
 static void Direct(float sec){
  float ms=sec*1000;
  if(sec<2){
   float s=Mathf.Clamp01((sec-.65f)/.67f);float gap=4.2f-1.5f*s;
   Meter(gap);Sample(p,"Ready",ms);
   if(sec<1.32f)Between(b,"Guard",ms,"BraceF",s*1500/1.26f,Smooth(540,685,ms));
   else Between(b,"BraceF",1500/1.26f,"Guard",ms,Smooth(1320,1460,ms));
  }else if(sec<3.5f){
   float a=ms-2000;float g=2.7f-.43f*Smooth(95,228,a)-.39f*Smooth(460,598,a);
   Meter(g);
   if(a<390){
    float t=a<=245?a:a<291?245:Mathf.Lerp(245,390,Smooth(291,390,a));
    Sample(p,"Slash",t);Defend(b,"Slash",2.27f,a,245,false);
   }else{
    float t=a-390;Sample(p,"Return",t<=220?t:t<272?220:t-52);Defend(b,"Return",1.88f,t,220,false);
   }
  }else if(sec<6.5f){
   float t=ms-3500;float g=2.66f-.48f*Smooth(500,646,t)-.44f*Smooth(1095,1243,t);
   Meter(g);
   if(t<870){
    if(t<151)Between(p,"Ready",0,"Guard",0,Smooth(0,128,t));else Defend(p,"PairOne",2.182f,t,640,true);
    Sample(b,"PairOne",t<640?t:t<695?640:Mathf.Lerp(640,870,Smooth(695,870,t)));
   }else{
    t-=870;Defend(p,"PairTwo",1.74f,t,390,true);
    if(t<=390)Sample(b,"PairTwo",t);
    else Between(b,"PairTwo",390,"Recover",t-390,Smooth(436,557,t));
   }
  }else if(sec<9){
   float t=ms-6500;
   Meter(3.75f-.66f*Smooth(995,1155,t),Smooth(0,301,t)*(1-Smooth(2110,2500,t)));
   Sample(p,"Ready",ms);Sample(b,"Crush",t);
  }else if(sec<11.25f){
   float t=ms-9000;
   Meter(5.8f-3.65f*Smooth(435,796,t));Defend(p,"Pursuit",2.186f,t,775,true);
   if(t<=775)Sample(b,"Pursuit",t);
   else Between(b,"Pursuit",775,"Recover",t-775,Smooth(824,948,t));
  }else{
   float t=ms-11250;
   Meter(2.14f-.43f*Smooth(945,1078,t));
   if(t<=850)Sample(p,"Ready",t);else Sample(p,"Slash",t-850);
   if(t<=1090)Sample(b,"Broken",t);else Sample(b,"Finish",t-1090);
  }
 }
}
