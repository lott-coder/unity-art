using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using System;
using System.Linq;
using System.IO;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
public partial class Studio {
 static string dir=>Path.Combine(scratch,"Frames");
 static int number=0;
 static void Frames(int total,Action<float> pose){
   for(int i=0;i<total;i++){pose(i/30f);Frame((number++).ToString("D4"),false,dir);}
 }
 static void SelectCard(int i,float t){
  for(int j=1;j<=3;j++){
   string p="Draft/Card"+j;
   Enable(p+"/Mark",i==j);Play("Drop",p,0);Play("Focus",p,i==j?t:0);
  }
 }
 static void WipeTo(string p){
  for(int f=0;f<=12;f++){
   if(f==6)Page(p);
   Enable("Wipe");Play("Wipe","Wipe",f/30f);Frame((number++).ToString("D4"),false,dir);
  }
  Enable("Wipe",false);
 }
 static void CheckDeck(){
   Page("Draft");
   var data=File.ReadAllLines(Path.Combine(scratch,"records.txt"));
   foreach(int w in new int[]{1920,1280,1024}){
    Size(w,w==1920?1080:w==1280?720:768);
    for(int g=0;g<3;g++){
     SelectCard(g+1,.12f);
     for(int j=0;j<3;j++){
      int i=g*3+j;string path="Draft/Card"+(j+1)+"/";string[] parts=data[i].Split('|');
      F(path+"Icon").GetComponent<Image>().sprite=S("Disc0"+(i+1));
      Txt(path+"Name",parts[0]);Txt(path+"Tag",parts[1]);Txt(path+"Index","0"+(i+1));Txt(path+"Description",parts[2]);
     }
     Frame("Crate-"+w+"-"+g);
    }
   }
   CloseProof();OpenProof();Size(1280,720);
  }
 static void Buttons(){
  Page("Title");var b=F("Title/Start").GetComponent<Button>();
  var pd=new PointerEventData(ev){button=PointerEventData.InputButton.Left};Enable("Title/Start/Mark",false);
  b.OnPointerEnter(pd);Frame("MouseHover");
  b.OnPointerDown(pd);Frame("MouseDown");
  b.OnPointerUp(pd);b.OnPointerExit(pd);ev.SetSelectedGameObject(null);
  b.interactable=false;Frame("Disabled");
  b.interactable=true;Enable("Title/Start/Mark");
  ev.SetSelectedGameObject(b.gameObject);Frame("Selected");ev.SetSelectedGameObject(null);
 }
 static void CheckMotion(){
  Page("Title");Play("TitleIdle","Title",0);var angle=F("Title/Platter").localRotation;
  Play("TitleIdle","Title",1.5f);
  report.Add("Cover platter quarter turn "+F("Title/Platter").localEulerAngles.z);
  Check(Quaternion.Angle(angle,F("Title/Platter").localRotation)>89,"Rotation");
  Play("TitleIdle","Title",6);Check(Quaternion.Angle(angle,F("Title/Platter").localRotation)<.1f,"Loop");
  Page("Draft");
  foreach(var age in new float[]{.02f,.07f,.12f,.18f,.24f}){
   for(int j=1;j<=3;j++){
    SelectCard(j,.12f);Play("Drop","Draft/Card"+j,age);
    SelectCard(1+j%3,.06f);SelectCard(j,.12f);
    for(int k=1;k<=3;k++){
     string b="Draft/Card"+k+"/";
     Check(F(b+"Mark").gameObject.activeSelf==(j==k),"Focus "+k);
     foreach(var a in new[]{"Pressure","Needle","Stamp"})Check(F(b+a).GetComponent<CanvasGroup>().alpha<.001f,"Drop "+a);
     Check(Mathf.Abs(F(b+"Icon").anchoredPosition.y-(j==k?160:142))<.01f,"Height");
    }
   }
  }
  report.Add("Interrupted drop and returned 15 cases x 3 cards");
  foreach(var sec in new[]{.017f,.075f,.11f,.184f}){
   Play("Page","Draft",sec);float x=F("Draft").anchoredPosition.x;
   Play("Page","Draft",sec+.012f);Play("Page","Draft",sec);
   Check(Mathf.Abs(x-F("Draft").anchoredPosition.x)<.001f,"Reverse");
  }
  Play("Page","Draft",.2f);
  Page("Wipe");
  foreach(float t in new[]{0f,.18f,.2f,.22f,.4f}){
   Play("Wipe","Wipe",t);var s=F("Wipe/Curtain");
   report.Add("Wipe "+t+" anchors "+s.anchorMin.x+" "+s.anchorMax.x);
   if(t>=.18f&&t<=.22f)Check(Mathf.Abs(s.anchorMin.x)<.001f&&Mathf.Abs(s.anchorMax.x-1f)<.001f,"Gap");
  }
 }
 static GameObject Orig(string path,float x=0,float y=0,int sort=0,bool left=false){
   var go=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Resources/Backbeat/"+path+".prefab"));
   go.transform.position=new Vector3(x,y,0);
   var sr=go.GetComponent<SpriteRenderer>();
   if(sr){sr.sortingOrder=sort;sr.flipX=left;}
   return go;
 }
 static void Cut(GameObject obj,string path,float t){
  var c=AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/Resources/Backbeat/"+path+".anim");if(!c)throw new Exception(path);c.SampleAnimation(obj,t%c.length);
 }
 static void Venue(){
   var stage=Orig("Stages/Radio");var a=Orig("Hero/Apai",-2.15f,-1.8f,400);var b=Orig("Enemies/Drop",2.15f,-1.8f,401,true);
   cam.transform.position=new Vector3(0,0,-10);cam.orthographicSize=5;cam.cullingMask=~0;inst.GetComponent<Canvas>().planeDistance=1;inst.GetComponent<Canvas>().sortingOrder=32760;
   Page("HUD");Enable("HUD/Boss");
   Txt("HUD/Stage","04    /    电台总控");Txt("HUD/Player/HP","109 / 140");F("HUD/Player/Health").GetComponent<Image>().fillAmount=.779f;
   F("HUD/Player/Beat2").GetComponent<Image>().fillAmount=.56f;
   Txt("HUD/Hint","WASD 走位    J 轻击    K 重击    SPACE 跳跃    L 滑步    I 反拍");
   Txt("HUD/Combo/Count","128");Txt("HUD/Combo/Rank","SSS");
   Cut(a,"Hero/Motion/Idle",.15f);Cut(b,"Enemies/Motion/Drop_TrackWindup",.3f);
   Enable("HUD/Duet");Play("Duet","HUD/Duet",.137f);Play("Hit","HUD/Combo",.05f);Play("Promote","HUD/Combo",.07f);
   Frame("Radio-Accent");Enable("HUD/Duet",false);Play("Promote","HUD/Combo",.28f);Play("Hit","HUD/Combo",.1f);Frame("Radio-View");
   for(int k=0;k<7;k++){
    Txt("HUD/Combo/Rank",new[]{"D","C","B","A","S","SS","SSS"}[k]);
    Txt("HUD/Combo/Count",(k*7).ToString());
    Frames(13,t=>{
     Cut(a,"Hero/Motion/Idle",t+k*.433f);Cut(b,"Enemies/Motion/Drop_Idle",t+k*.433f);
     Play("Promote","HUD/Combo",k>0?t:.28f);Play("Hit","HUD/Combo",t%.17f);
     Enable("HUD/Duet",k==5);if(k==5)Play("Duet","HUD/Duet",t);
    });
   }
   Enable("Pause");Frames(15,t=>Play("Page","Pause",t));Enable("Collection");Frames(29,t=>Play("Page","Collection",t));Frames(6,t=>Play("Page","Collection",.2f-t));Enable("Collection",false);Frames(14,t=>{});Enable("Pause",false);
   Enable("HUD/Boss",false);Enable("HUD/Clear");Txt("HUD/Hint","");
   Object.DestroyImmediate(b);Object.DestroyImmediate(stage);stage=Orig("Stages/OnAir");
   Frames(24,t=>{Play("Clear","HUD/Clear",t);Cut(a,"Hero/Motion/Win",t);});
   WipeTo("Result");
   Object.DestroyImmediate(a);Object.DestroyImmediate(stage);cam.cullingMask=1<<5;
 }
 public static void Reprint(){Run();report.Clear();fields=rays=0;Film();}
 public static void Film(){
   Directory.CreateDirectory(dir);OpenProof();Size(1280,720);
   Buttons();CheckMotion();CheckDeck();
   Page("Title");Frames(184,t=>Play("TitleIdle","Title",t%6));
   Enable("Title/Start/Mark",false);Enable("Title/Moves/Mark");Frames(7,t=>Play("TitleIdle","Title",.13f+t));
   Enable("Moves");Frames(32,t=>Play("Page","Moves",t));Frames(6,t=>Play("Page","Moves",.2f-t));Enable("Moves",false);
   Enable("Title/Start/Mark");Enable("Title/Moves/Mark",false);Frames(9,t=>Play("TitleIdle","Title",t+.36f));
   SelectCard(1,.12f);WipeTo("Draft");
   for(int j=0;j<6;j++){int chosen=new[]{1,2,3,2,1,2}[j];Frames(new[]{13,7,4,3,4,20}[j],t=>SelectCard(chosen,t));}
   Frames(15,t=>Play("Drop","Draft/Card2",t));
   Enable("Route");Frames(19,t=>Play("Page","Route",t));Enable("Route/Alley/Mark",false);Enable("Route/Station/Mark");
   Frames(10,t=>{});SelectCard(2,.12f);
   Frames(6,t=>Play("Page","Route",.2f-t));Enable("Route",false);Frames(15,t=>SelectCard(2,t+.12f));
   Frames(8,t=>SelectCard(3,t));Frames(16,t=>Play("Drop","Draft/Card3",t));
   Page("Route");Frames(24,t=>Play("Page","Route",t));
   Venue();Frames(39,t=>Play("PressWin","Result/Victory",t));
   Enable("Result/Victory",false);Enable("Result/Defeat");Frames(39,t=>Play("PressLoss","Result/Defeat",t));
   WipeTo("Title");Frames(20,t=>Play("TitleIdle","Title",t+.8f));
   report.Add("Native samples "+number+" @30fps, faults "+report.Count(r=>r.StartsWith("FAIL")));
   File.WriteAllLines(Path.Combine(output,"片段校验.txt"),report);Debug.Log(report.Last());
   CloseProof();
 }
}
