using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using System;
using System.IO;
using System.Linq;
using Object=UnityEngine.Object;
public static partial class Studio {
 static string[][] data;
 static void Detail(string path,int i){
   string[] rec=data[i-1];
   F(path+"/Icon").GetComponent<Image>().sprite=S("Disc0"+i);
   foreach(var part in new[]{("Name",rec[0]),("Tag",rec[1]),("Description",rec[2]),("State",rec[3]),("Index","0"+i),("Bonus",i<=3?"主动回能 +20%":i<=6?"生命上限 +16":"U 重击 +20%")})
    if(F(path+"/"+part.Item1))Txt(path+"/"+part.Item1,part.Item2);
 }
 static void Choose(int i,float t){
  for(int j=1;j<=3;j++){string k="Draft/Card"+j;
   Enable(k+"/Mark",j==i);Play("Drop",k,0);Play("Focus",k,i==j?t:0);
  }
 }
 static void Cross(string name,string next,bool reverse=false){
   float duration=name=="Launch"?1.5f:name=="Turn"?.60f:.64f;
   int count=Mathf.CeilToInt(duration*30);Enable("Wipe");
   for(int i=0;i<=count;i++){
    float u=(float)i/count;
    if(i==(count+1)/2){Page(next);Enable("Wipe");}
    Play(name,"Wipe",(reverse?1-u:u)*duration);
    Frame((number++).ToString("D4"),false,dir);
   }
   Enable("Wipe",false);
 }
 static void Survey(){
  foreach(var z in new[]{(1280,720),(1680,720),(1024,768)}){
   Size(z.Item1,z.Item2);
   foreach(string name in new[]{"Launch","Turn","Fork","Travel","Wipe"}){
    float t=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+name+".anim").length*.5f;
    foreach(float p in new[]{t-.019f,t,t+.019f}){
     Page("Title");Enable("Wipe");Play(name,"Wipe",p);
     var v=F("Wipe/Curtain");var cg=v.GetComponent<CanvasGroup>();
     Check(cg.alpha>.999f&&v.anchorMin==Vector2.zero&&v.anchorMax==Vector2.one,"Gap "+name);
     var last=F("Wipe/Spinner").localRotation;var pos=F("Wipe/Spinner").anchoredPosition;
     Play(name,"Wipe",p+.012f);Play(name,"Wipe",p-.007f);Play(name,"Wipe",p);
     Check(Quaternion.Angle(last,F("Wipe/Spinner").localRotation)<.11f&&Vector2.Distance(pos,F("Wipe/Spinner").anchoredPosition)<.02f,"Reverse "+name);
    }
    foreach(float p in new[]{0,t*2}){
     Play(name,"Wipe",p);
     foreach(Transform c in F("Wipe"))Check(c.GetComponent<CanvasGroup>().alpha<.001f,"Residue "+name+" / "+c.name);
    }
   }
   for(int i=1;i<=9;i++){
    Page("Draft");string path="Draft/Card"+(i%3+1);Detail(path,i);Choose(i%3+1,.08f);
    Frame(null);
    Page("Acquire");Detail("Acquire",i);Play("Install","Acquire",.15f);Play("Install","Acquire",1.14f);
    Frame(null);Page("Route");Detail("Route/Pending",i);Frame(null);
    Page("Draft");Choose(i%3+1,.12f);
    Check(!F("Acquire").gameObject.activeSelf&&F(path+"/Stamp").GetComponent<CanvasGroup>().alpha==0,"False stamp "+i);
    Check(Enumerable.Range(1,3).Count(j=>F("Draft/Card"+j+"/Mark").gameObject.activeSelf)==1,"Marks");
   }
  }
  report.Add("45 covered / interrupted handoffs, 30 wipe endpoints, 27 deck samples");
 }
 static GameObject firstActor,partner,venue;
 static void RemixScene(){
  cam.transform.position=new Vector3(0,0,-10);cam.orthographicSize=5;cam.cullingMask=~0;
  var canvas=inst.GetComponent<Canvas>();canvas.planeDistance=1;canvas.sortingOrder=32760;
  venue=Orig("Stages/Street");firstActor=Orig("Hero/Apai",-1.7f,-1.8f,400);partner=Orig("Enemies/Skater",1.6f,-1.8f,401,true);
  Cut(firstActor,"Hero/Motion/Idle",.12f);Cut(partner,"Enemies/Motion/Skater_Idle",.18f);
 }
 static void DemoStage(){
  Txt("HUD/Stage","02   /   深夜站台");Txt("HUD/Player/HP","132 / 156");
  F("HUD/Player/Health").GetComponent<Image>().fillAmount=132f/156;
  Txt("HUD/Combo/Rank","A");Txt("HUD/Combo/Count","17");Txt("HUD/Level","LV 2");
  Txt("HUD/Hint","JJK   挑空       空格   追跳       空中 JJK   弹地       U   落槌");
  Object.DestroyImmediate(venue);venue=Orig("Stages/Platform");
  Enable("Acquire",false);Enable("HUD");Enable("HUD/Boss",false);
  for(int i=1;i<=4;i++){
   var k="HUD/Proc"+i;
   Detail(k,new[]{9,6,1,8}[i-1]);Enable(k+"/Ready",i<=2);
   if(i<=2)Txt(k+"/State",i==1?"下次 U":"可追加 L");
   Play("Proc",k,.28f);
  }
  Enable("HUD/Proc1");Detail("HUD/Proc2",4);Enable("HUD/Proc2/Ready",false);
  Frames(27,t=>{Cut(firstActor,"Hero/Motion/Idle",t);Cut(partner,"Enemies/Motion/Skater_Idle",t);});
  Frame("Ready");
  Enable("HUD/Proc1/Ready",false);Txt("HUD/Proc1/State","重击挑飞");
  Frames(26,t=>{Play("Proc","HUD/Proc1",t);Cut(firstActor,"Hero/Motion/Hammer",Mathf.Min(t+.17f,.62f));});
  Enable("HUD/Proc1",false);Enable("HUD/Proc2",false);
  Object.DestroyImmediate(partner);Cut(firstActor,"Hero/Motion/Run",.2f);Enable("HUD/Go");
  Frames(36,t=>{
   firstActor.transform.position=new Vector3(-1.7f+3*t,-1.8f,0);
   Play("Go","HUD/Go",t%.8f);Cut(firstActor,"Hero/Motion/Run",t);
  });
  Frame("OpenRoad");Enable("HUD/Go",false);Cut(firstActor,"Hero/Motion/Idle",.115f);
  foreach(string z in new[]{"Pause","Collection"}){
   string k=z+"/Stats/";Txt(k+"Level","LV 2");Txt(k+"HP","132 / 156");Txt(k+"Damage","+16%");Txt(k+"Energy","+0%");Txt(k+"Heavy","+36%");
  }
  Detail("Collection/Slot1",9);Detail("Collection/Slot2",4);Enable("Collection/Slot3",false);Enable("Collection/Slot4",false);
  Enable("Pause");Enable("Pause/Resume/Mark",false);Enable("Pause/Moves/Mark");Frames(18,t=>Play("Page","Pause",t));
  Cross("Turn","Moves");Frames(41,t=>{});Cross("Turn","Pause",true);Enable("HUD");Frames(13,t=>{});
  Enable("Pause/Moves/Mark",false);Enable("Pause/Records/Mark");Frames(7,t=>{});Cross("Turn","Collection");Frames(32,t=>{});
  Cross("Turn","Pause",true);Enable("HUD");Frames(9,t=>{});Enable("Pause",false);
  Object.DestroyImmediate(venue);venue=Orig("Stages/Street");partner=Orig("Enemies/Skater",1f,-1.8f,401,true);Cut(partner,"Enemies/Motion/Skater_Idle",.15f);
  firstActor.transform.position=new Vector3(-.58f,-1.8f,0);Enable("HUD/Practice");Enable("HUD/Hint",false);Enable("HUD/Level",false);
  Txt("HUD/Stage","试音    /    街口");Txt("HUD/Player/HP","140 / 140");F("HUD/Player/Health").GetComponent<Image>().fillAmount=1;
  string sequence="";int combo=0;
  foreach(var m in new[]{("J","Jab",6),("J","Elbow",7),("U","Hammer",12),("L","Slide",6),("J","RushPunch",10),("J","Jab",6),("J","Elbow",7),("K","Lift",13)}){
   sequence+=" "+m.Item1+" ";Txt("HUD/Practice/Keys",sequence);
   if(m.Item1!="L")combo++;Txt("HUD/Practice/Chain",combo.ToString());Txt("HUD/Combo/Count",combo.ToString());
   Frames(m.Item3,t=>{Cut(firstActor,"Hero/Motion/"+m.Item2,t);Play("Hit","HUD/Combo",t);});
  }
  Frame("Training");Frames(13,t=>{});
  Enable("HUD/Practice",false);Enable("HUD/Hint");Enable("HUD/Level");
  Object.DestroyImmediate(venue);Object.DestroyImmediate(partner);
  venue=Orig("Stages/Radio");partner=Orig("Enemies/Drop",1.64f,-1.8f,401,true);Cut(partner,"Enemies/Motion/Drop_TrackWindup",.23f);
  firstActor.transform.position=new Vector3(-2.16f,-1.85f,0);Cut(firstActor,"Hero/Motion/Idle",.18f);
  Txt("HUD/Stage","04    /    电台总控");Txt("HUD/Level","LV 4");Txt("HUD/Combo/Rank","SSS");Txt("HUD/Combo/Count","64");
  Txt("HUD/Player/HP","123 / 156");F("HUD/Player/Health").GetComponent<Image>().fillAmount=123f/156;
  Enable("HUD/Boss");Enable("HUD/Duet");
  Detail("HUD/Proc2",6);Enable("HUD/Proc2/Ready");Txt("HUD/Proc2/State","可追加 L");
  for(int i=1;i<=4;i++)Enable("HUD/Proc"+i);
  Frames(10,t=>{
    for(int i=1;i<=4;i++)Play("Proc","HUD/Proc"+i,Mathf.Max(0,t-(i-1)*.036f));
    Play("Duet","HUD/Duet",t);Play("Promote","HUD/Combo",Mathf.Max(0,t-.2f));
  });
  Frame("FourTriggers");
  Frames(20,t=>{
   for(int i=1;i<=4;i++)Play("Proc","HUD/Proc"+i,.333f+t-(i-1)*.036f);
   Play("Duet","HUD/Duet",t+.333f);Play("Promote","HUD/Combo",t+.13f);
  });
  for(int i=1;i<=4;i++)Enable("HUD/Proc"+i,false);Enable("HUD/Duet",false);Enable("HUD/Boss",false);
  Object.DestroyImmediate(venue);Object.DestroyImmediate(partner);venue=Orig("Stages/OnAir");Txt("HUD/Hint","");
  Enable("HUD/Clear");Frames(27,t=>{Play("Clear","HUD/Clear",t);Cut(firstActor,"Hero/Motion/Win",t);});
  Enable("HUD/Clear",false);
 }
 public static void Deliver(){Second();report.Clear();fields=rays=0;Reel();}
 public static void Reel(){
   data=File.ReadAllLines(Path.Combine(scratch,"records.txt")).Select(s=>s.Split('|')).ToArray();
   Directory.CreateDirectory(dir);OpenProof();Survey();CloseProof();OpenProof();Size(1280,720);
   Page("Title");Frames(69,t=>{Play("Intro","Title",t);Play("TitleIdle","Title",t);});
   Txt("Draft/Level","LV 1");Txt("Draft/Header","挑一张开场");Txt("Draft/Status","开场三选一    ·    仅在本局生效");
   Detail("Draft/Card1",9);Detail("Draft/Card2",2);Detail("Draft/Card3",5);
   Choose(1,.12f);Cross("Launch","Draft");Frames(23,t=>{});
   Detail("Acquire",9);Txt("Acquire/Before","出发");Txt("Acquire/Level","LV 1");Txt("Acquire/Damage","+8%");Txt("Acquire/HP","140 / 140");
   Enable("Acquire");Frames(37,t=>Play("Install","Acquire",t));
   Txt("Draft/Level","LV 1 → 2");Txt("Draft/Header","加入新唱片");Txt("Draft/Status","回复 +28     /    生命 116 / 140");
   Detail("Draft/Card1",1);Detail("Draft/Card2",4);Detail("Draft/Card3",8);
   Cross("Travel","Draft");Detail("Acquire",4);Txt("Acquire/Before","LV 1");Txt("Acquire/Level","LV 2");Txt("Acquire/Damage","+16%");Txt("Acquire/HP","132 / 156");
   foreach(int j in new[]{1,2,3,2})Frames(j==1?18:j==2?10:6,t=>Choose(j,t));
   Cross("Fork","Route");Frames(20,t=>{});Enable("Route/Alley/Mark",false);Enable("Route/Station/Mark");Frames(11,t=>{});
   Cross("Fork","Draft",true);Frames(10,t=>{});Frames(8,t=>Choose(3,t));Frames(14,t=>Choose(2,t));
   Cross("Fork","Route");Frames(16,t=>{});
   Enable("Acquire");Frames(35,t=>Play("Install","Acquire",t));Frame("Install-Hold");
   RemixScene();Cross("Travel","HUD");DemoStage();
   for(int j=1;j<=4;j++)Detail("Result/Slot"+j,new[]{9,6,1,8}[j-1]);
   Txt("Result/Route","街口热身  →  深夜站台  →  天台混战  →  电台总控");
   Cross("Travel","Result");Object.DestroyImmediate(firstActor);Object.DestroyImmediate(venue);
   foreach(bool won in new[]{true,false}){
    Enable("Result/Victory",won);Enable("Result/Defeat",!won);
    Frames(61,t=>{Play(won?"PressWin":"PressLoss",won?"Result/Victory":"Result/Defeat",t);Play("Issue","Result",t);});
   }
   Cross("Travel","Title",true);Frames(18,t=>Play("TitleIdle","Title",2.3f+t));
   report.Add(number+" native frames @30fps, "+rays+" rays, "+fields+" texts, "+report.Count(x=>x.StartsWith("FAIL"))+" errors");
   File.WriteAllLines(Path.Combine(output,"Playback.txt"),report);Debug.Log(report.Last());CloseProof();
 }
}
