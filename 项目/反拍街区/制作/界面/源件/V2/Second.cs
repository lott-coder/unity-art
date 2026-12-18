// Print this revision over the untouched first edition prefab. Isolated Unity editor only.
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio{
 static T Place(T t,float x,float y,float w=0,float h=0){
   t.anchoredPosition=new Vector2(x,-y);if(w>0)t.sizeDelta=new Vector2(w,h);return t;
 }
 static T Pos(string path,float x,float y,float w=0,float h=0)=>Place(F(path),x,y,w,h);
 static T Group(T t,float a=1){var cg=t.GetComponent<CanvasGroup>();if(!cg)cg=t.gameObject.AddComponent<CanvasGroup>();cg.alpha=a;return t;}
 static void BindTrack(T t){
  if(!t.TryGetComponent<Animator>(out _))t.gameObject.AddComponent<Animator>();
 }
 static T Type(T t,int s,string color=null){
  var x=t.GetComponent<Text>();x.fontSize=s;x.resizeTextMaxSize=s;x.resizeTextMinSize=(int)(s*.68f);if(color!=null)x.color=Ink(color);return t;
 }
 static void SecondTitle(){
  var p=F("Title");
  var pract=N(p,"Practice",-122,286,312,120,8);
  I(pract,"Back","Marker",0,0,308,105);
  I(pract,"Tape","Signal",-81,2,94,72);
  Write(pract,"Key","T",-81,2,73,58,40,INK,A.MiddleCenter,true);
  Write(pract,"Label","试音",33,-10,126,56,38,P);
  Write(pract,"Sub","F R E E    J A M",34,26,155,26,16,C,A.MiddleCenter,true);
  foreach(var s in new[]{"Start","Moves","Quit","Practice","Nameplate","Seal","Radio","Blast","Logo","Station","Meter","Hint","Platter","Spray"})Group((T)p.Find(s));
 }
 static void SecondDeal(){
  var p=F("Draft");
  Type(Pos("Draft/Header",-572,-417,564,99),63);
  Pos("Draft/Kicker",-67,-451,217,44);Type(F("Draft/Kicker"),22);Txt("Draft/Kicker","M I X    /    L E V E L");
  I(p,"GainPlate","Marker",62,-391,561,91);
  Write(p,"Level","LV 1",-77,-392,211,65,34,L);
  Write(p,"Boost","全伤害  +8%",165,-391,249,66,32,P);
  Type(Pos("Draft/Status",582,-414,540,99),30);
  Pos("Draft/Sign",820,425,116,59);
  string[] gains={"主动回能  +20%","生命上限  +16","U 重击  +20%"};
  for(int j=1;j<=3;j++){
   string path="Draft/Card"+j;var b=F(path);
   Pos(path+"/Icon",0,-158,265,265);Pos(path+"/IndexPlate",-199,-190,99,77);Pos(path+"/Index",-199,-190,78,64);
   Pos(path+"/Pressure",0,-154,530,356);
   Type(Pos(path+"/Name",0,18,442,73),50);
   Type(Pos(path+"/Tag",0,84,405,52),32);
   I(b,"GainPlate","Sulfur",0,141,402,66,1);
   Write(b,"Bonus",gains[j-1],0,138,354,53,29,INK,A.MiddleCenter,false,1);
   Type(Pos(path+"/Description",0,222,414,104),28);
   I(b,"Groove","Meter",-190,-114,81,17);
   Group(b);
  }
  p=F("Route");
  Pos("Route/Sign",799,-412,123,58);
  var pending=I(p,"Pending","Chip",420,-414,510,122,1);
  I(pending,"Icon","Disc04",-151,-1,100,100);
  Write(pending,"Sign","暂选",-53,0,78,53,26,C);
  Write(pending,"Name","升调",85,-3,190,66,34,P);
  foreach(string s in new[]{"Alley","Station"}){
   var row=Group((T)p.Find(s));Write(row,"Forecast","末段阵容",-245,135,188,53,28,C,A.MiddleLeft);Type(Place((T)row.Find("Enemies"),80,136,509,63),30);
  }
 }
 static void SecondMoves(){
  var p=F("Moves");
  // Replace only the printed lists, retaining all navigation controls.
  foreach(string s in new[]{"Set1","Set2","Echo"})Object.DestroyImmediate(p.Find(s).gameObject);
  var rows=new[]{
   new[]{
   new[]{"W A S D","沿街走位","A / D 左右走，W / S 里外换线。"},
   new[]{"J  /  JJ","刺拳  ·  回肘","J 是拳系起手，连按只会短打。"},
   new[]{"K","低扫","脚系起手。接 J 再 K 可破防。"},
   new[]{"空格","跳跃","挑空后立刻起跳，跟上对手。"},
   new[]{"L","滑步  ·  掠步","单按滑避，空中按 L 掠步。"}},
   new[]{
   new[]{"J J K","撑地上踢","挑空后按空格追跳，接空中 JJK。"},
   new[]{"J K K","倒立风车","下潜卷起身边敌人，再甩开。"},
   new[]{"K J K","破防侧踹","转身肩撞，再踹破正面防御。"},
   new[]{"空中 JJ","交替踢","双脚轮踢。空中 K 单独下砸。"},
   new[]{"空中 JJK","弹地追打","踢两脚后砸落，弹起时可追击。"}},
   new[]{
   new[]{"U","落槌","重挫破绽目标。挥空收招慢。"},
   new[]{"J / JJ → U","重挫追身","同一真连首次 U 命中可 L 追。"},
   new[]{"空中 U","重锤","向下砸实，快速落地收尾。"},
   new[]{"滑步中 J","抢拍","冲拳追上后贴身接 JJK。"},
   new[]{"滑步中 K","抄底","滑铲捞起低空或弹地对手，可追跳。"}}};
  for(int n=0;n<3;n++){
   var panel=Group(N(p,"Set"+(n+1),(n-1)*587,-67,575,572));
   var clr=new[]{C,P,L}[n];
   Write(panel,"Title",new[]{"01    /    起手与走位","02    /    派生与空连","03    /    落槌与滑步追击"}[n],0,-244,531,65,35,clr,A.MiddleLeft);
   for(int i=0;i<5;i++){
    var msg=rows[n][i];var b=I(panel,"Step"+(i+1),"Board",0,-157+i*96,578,98);
    I(b,"Tape",n==0?"Signal":"Sulfur",-178,-5,173,61,2);
    Write(b,"Keys",msg[0],-178,-6,147,46,26,INK,A.MiddleCenter,false,2);
    Write(b,"Name",msg[1],83,-22,324,40,27,clr,A.MiddleLeft);
    Write(b,"Usage",msg[2],89,14,337,51,21,P,A.MiddleLeft,false,0,true);
   }
  }
  var g=Group(I(p,"Echo","Board",0,275,1769,143));
  I(g,"Stamp","Signal",-686,-4,283,91,4);
  Write(g,"Keys","I   反拍",-688,-8,232,65,39,INK,A.MiddleCenter,false,4);
  Write(g,"Rule","命中后耗一格换位，分身留在原处收招。变招命中或精准滑避可回能。",134,-27,1308,51,30,P,A.MiddleLeft);
  Write(g,"Chain","试试   JJ → I 换边 → 追跳       /       JJ → U → L → 抢拍 J → JJK",136,25,1308,51,28,C,A.MiddleLeft);
 }
 static void Stats(T p,bool pause){
  T b=pause?I(p,"Stats","Deck",462,175,838,484,-1):I(p,"Stats","Board",0,-270,1746,138);
  if(pause){
   Write(b,"Caption","本局混音    /    LIVE SET",-53,-149,557,60,34,L,A.MiddleLeft);
   Write(b,"Explain","主动回能不含固定返格    /    U 总值已含全伤害",6,108,708,50,25,G);
  }
  string[] key={"Level","HP","Damage","Energy","Heavy"},lab={"盘面等级","当前生命","全伤害","主动回能","U 总增伤"},val={"LV 3","145 / 156","+24%","+20%","+44%"};
  for(int j=0;j<5;j++){
   float x=pause?-275+139*j:-630+315*j;
   Write(b,key[j]+"Sign",lab[j],x,pause?-59:-28,pause?142:233,47,pause?24:25,G);
   Write(b,key[j],val[j],x,pause?11:20,pause?144:254,62,pause?31:33,j%2==0?L:P);
  }
 }
 static void SecondPause(){
  Pos("Pause/Platter",455,-226,498,498);
  Pos("Pause/Radio",457,-267,327,327);
  Pos("Pause/Side",468,-131,347,108);
  Stats(F("Pause"),true);Stats(F("Collection"),false);
  Txt("Collection/Stats/Level","LV 4");Txt("Collection/Stats/Damage","+32%");Txt("Collection/Stats/Heavy","+32%");Txt("Collection/Stats/Energy","+60%");Txt("Collection/Slot3/Description","每关首次与分身夹击成功，固定返还一格反拍能量。");
  for(int i=1;i<=4;i++){
   string k="Collection/Slot"+i;
   var b=Pos(k,0,-137+(i-1)*138,1742,143);
   Pos(k+"/Icon",-734,0,118,118);Type(Pos(k+"/Name",-536,-26,245,56),33);
   Type(Pos(k+"/Tag",-539,23,243,49),25);
   Type(Pos(k+"/Description",348,-3,807,105),27);
   Write(b,"Bonus",i<4?"主动回能 +20%":"生命上限 +16",-242,-4,330,65,28,L);
  }
 }
 static void MakeSecond(){
   SecondTitle();SecondDeal();SecondMoves();SecondPause();Acquire();Feedback();SpaceLayers();
   foreach(string s in new[]{"Title","Draft","Route","Result","Moves","Pause","Collection","HUD/Go","HUD/Combo","HUD/Duet","HUD/Clear","Draft/Card1","Draft/Card2","Draft/Card3","Acquire","Wipe"})BindTrack(F(s));
   foreach(string s in new[]{"Rank","PeakInk","Peak","ComboInk","Best","Unit","Route","Crate","Slot1","Slot2","Slot3","Slot4","Restart","Title","Hint"})Group(F("Result/"+s));
   foreach(string s in new[]{"Victory","Defeat"})foreach(string child in new[]{"Track","Label","Seal","Burst","Backing","Platter","LabelFace"})Group(F("Result/"+s+"/"+child));
 }
 public static void Second(){
   Import();
   var file=U+"BackbeatUI.prefab";
   var instance=PrefabUtility.LoadPrefabContents(file);root=(T)instance.transform;
   try{
    MakeSecond();SecondMotion();
    var asset=PrefabUtility.SaveAsPrefabAsset(instance,file);if(!asset)throw new Exception("Save second");
   }finally{PrefabUtility.UnloadPrefabContents(instance);}
   AssetDatabase.SaveAssets();Debug.Log("SECOND PRESS SAVED");SecondChecks();
 }
}
