using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using T=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public static partial class Studio{
 static void SecondChecks(){
  OpenProof();
  foreach(var r in inst.GetComponentsInChildren<Transform>(true))Check(r.GetComponents<Component>().All(o=>o),"Component "+r.name);
  foreach(var im in inst.GetComponentsInChildren<Image>(true))Check(im.sprite,"Image "+im.name);
  foreach(var t in inst.GetComponentsInChildren<Text>(true))Check(t.font,"Font "+t.name);
  foreach(var f in Directory.GetFiles(U+"Motion","*.anim")){
    var c=AssetDatabase.LoadAssetAtPath<AnimationClip>(f.Replace('\\','/'));
    report.Add(c.name+" "+c.length+" s "+AnimationUtility.GetCurveBindings(c).Length+" curves");
  }
  foreach(var size in new[]{(1920,1080),(1280,720),(1280,800),(1680,720),(1024,768)}){
   Size(size.Item1,size.Item2);string prefix=size.Item1+"-"+size.Item2+"-";
   Page("Title");Play("Intro","Title",1.46f);Play("TitleIdle","Title",.25f);Frame(prefix+"Title");
   Page("Draft");Play("Focus","Draft/Card1",.12f);Frame(prefix+"Draft");
   Page("Route");Frame(prefix+"Route");
   Page("Pause");Frame(prefix+"Pause");
   Page("Moves");Frame(prefix+"Moves");
   Page("Collection");Frame(prefix+"Collection");
   Page("Acquire");Play("Install","Acquire",1.14f);Frame(prefix+"Acquire");
   Page("Result");
   Enable("Result/Victory");Enable("Result/Defeat",false);Play("PressWin","Result/Victory",1.5f);Play("Issue","Result",1.5f);Frame(prefix+"Win");
   Enable("Result/Victory",false);Enable("Result/Defeat");Play("PressLoss","Result/Defeat",1.5f);Frame(prefix+"Loss");
   Page("HUD");Enable("HUD/Level");Enable("HUD/Boss");Enable("HUD/Practice",false);Enable("HUD/Go");
   for(int j=1;j<=4;j++){
    string q="HUD/Proc"+j;Enable(q);Enable(q+"/Ready",j==3);Play("Proc",q,.28f);if(j==3)Txt(q+"/State","追加空掠");
   }
   Frame(prefix+"Proc");
   for(int j=1;j<=4;j++)Enable("HUD/Proc"+j,false);
   Enable("HUD/Go",false);Enable("HUD/Boss",false);Enable("HUD/Level",false);Enable("HUD/Practice");Frame(prefix+"Practice");
  }
  Size(1280,720);
  foreach(string n in new[]{"Launch","Fork","Turn","Wipe"}){
   float dur=n=="Launch"?1.5f:n=="Turn"?.6f:n=="Wipe"?.4f:.64f;
   for(int i=1;i<=9;i++){
    Page(i<5?"Title":n=="Launch"?"Draft":n=="Fork"?"Route":"Moves");Enable("Wipe");
    Play(n,"Wipe",dur*i*.1f);Frame(n+"-"+i,false);
   }
  }
  report.Add("raycasts "+rays+" / texts "+fields);
  File.WriteAllLines(Path.Combine(output,"Readback.txt"),report);Debug.Log("PROOF COMPLETE "+report.Count(q=>q.StartsWith("FAIL"))+" faults");
  CloseProof();
 }
}
