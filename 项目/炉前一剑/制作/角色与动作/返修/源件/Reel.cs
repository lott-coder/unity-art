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
    Boot(1280,720);SetupCombat();lens.enabled=false;Time.captureFramerate=60;
    foreach(var t in new[]{p,b})t.GetComponentInChildren<SkinnedMeshRenderer>().updateWhenOffscreen=true;
    Debug.Log("CHECK play="+Application.isPlaying);
   }
   if(frame>=0){
    Snap(film+"/"+frame.ToString("0000"),true);
    if(frame%120==0)Debug.Log("CHECK frame "+frame);
   }
   frame++;
   if(frame>=60*25||beats>=102){File.WriteAllLines(folder+film+".csv",events);Debug.Log("CHECK saved "+frame+" frames");Stop(0);return;}
   Keyframe(frame/60f);
  }catch(Exception ex){Debug.LogException(ex);Stop(3);}
 }
 static void Stop(int code){
  SessionState.SetBool(Key,false);EditorApplication.update-=OnTick;EditorApplication.Exit(code);
 }
}
