using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 static void Bar(T p,string n,float x,float y,float w,float h,string color,float amount){
   I(p,n+"Bed","Ramp",x,y,w+6,h+6,0,"40435A");
   var i=I(p,n,"Ramp",x,y,w,h,0,color).GetComponent<Image>();i.type=Image.Type.Filled;
   i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=0;i.fillAmount=amount;
 }
 static void Battle(){
  T p=Sheet("HUD",false);
  var a=N(p,"Player",-639,-430,590,164);
  I(a,"Backing","Marker",0,0,624,193);
  I(a,"Headset","Headset",-214,0,108,108);
  Write(a,"Name","阿拍",-87,-44,108,48,32,L,A.MiddleLeft);
  Write(a,"HP","140 / 140",141,-45,209,49,30,P,A.MiddleRight);
  Bar(a,"Health",49,-2,398,30,L,1);
  Write(a,"BeatKey","I   反拍",-96,41,126,47,25,C,A.MiddleLeft);
  Bar(a,"Beat1",25,39,135,19,C,1);
  Bar(a,"Beat2",177,39,135,19,C,0);
  var b=N(p,"Boss",21,-430,678,164);
  I(b,"Backing","Marker",0,0,731,191);
  Write(b,"Name","总控 DROP",0,-44,553,49,34,P);
  Bar(b,"Health",0,0,565,29,R,.74f);Bar(b,"Poise",30,42,493,14,"FFA957",.46f);
  Write(b,"PoiseSign","破势",-249,43,75,47,24,"FFB259");b.gameObject.SetActive(false);
  I(p,"StageInk","Marker",668,-463,505,92);
  Write(p,"Stage","01   /   街口热身",668,-464,421,61,30);
  var g=N(p,"Combo",692,-326,399,174);
  var fx=I(g,"Flare","Promote",0,0,440,198);fx.gameObject.AddComponent<CanvasGroup>().alpha=0;
  I(g,"Backing","ComboPlate",0,0,420,176);
  Write(g,"Count","08",-68,-22,163,109,72,P,A.MiddleCenter,true,4);
  Write(g,"Unit","连击",-69,40,164,40,24,C,A.MiddleCenter,false,4);
  var rank=Write(g,"Rank","B",94,6,151,126,85,L,A.MiddleCenter,true,9);
  var outline=rank.gameObject.AddComponent<Outline>();outline.effectColor=Ink(INK);outline.effectDistance=new Vector2(3,-3);
  I(g,"Promoted","Up",154,72,157,72,9).gameObject.AddComponent<CanvasGroup>().alpha=0;
  var e=N(p,"Duet",-695,-276,430,105);e.gameObject.AddComponent<CanvasGroup>();
  I(e,"Ink","Clap",0,0,447,121);
  Write(e,"Label","反拍夹击",8,-3,265,72,40,C,A.MiddleCenter,false,3);e.gameObject.SetActive(false);
  Write(p,"Hint","",0,469,1400,65,28);
  var hint=p.Find("Hint").gameObject.AddComponent<Outline>();hint.effectColor=Ink(INK);hint.effectDistance=new Vector2(2,-2);
  e=N(p,"Clear",0,-258,990,253,0);e.gameObject.AddComponent<CanvasGroup>();
  I(e,"Ink","WinCut",0,0,1024,256,4);
  Write(e,"Label","街区拿下",8,-7,611,139,95,L,A.MiddleCenter,false,5);
  Write(e,"Sub","S I D E    /    C L E A R",55,88,415,61,27,P,A.MiddleCenter,true,5);
  e.gameObject.SetActive(false);
 }
 static void Break(){
  var p=Sheet("Pause",false);
  I(p,"Shade","Stock",0,0,5500,2600,0,"FFFFFFDE");
  I(p,"Platter","Platter",514,-8,815,815);
  I(p,"Radio","Boom",480,-48,564,564,-7);
  I(p,"Side","Side",457,268,513,160,6);
  I(p,"Flag","Sulfur",-366,-375,715,143,4);
  Write(p,"Header","暂停演出",-358,-382,574,110,75,INK,A.MiddleCenter,false,4);
  string[] keys={"Resume","Moves","Records","Restart","Title"},labs={"继续演出","招式表","本局唱片","重新开始","回到标题"};
  for(int j=0;j<5;j++)Btn(p,keys[j],labs[j],-357-j*19,-196+j*119,j==0,536,103,40);
  Write(p,"Hint","W / S    选择      J    确认      ESC    继续",-427,428,903,65,28);
  p=Sheet("Moves");Head(p,"招式表","B-SIDE    /    MOVES","ESC    返回",true);
  string[][][] cols={
   new[]{
    new[]{"W A S D","沿街走位","A / D 左右走，W / S 往里外换线。"},
    new[]{"J   /   JJ","刺拳  ·  回肘","连续按 J 只会短打。K 单按是低扫。"},
    new[]{"空格","跳跃","挑飞后立刻跳起，可以接空中连招。"},
    new[]{"L","滑步  ·  掠步","地面贴身滑过，空中掠步追击或脱身。"}
   },new[]{
    new[]{"J J K","撑地上踢","最后一脚挑空，跳起追打。"},
    new[]{"J K K","倒立风车","下潜卷起身边敌人，再把他们甩开。"},
    new[]{"K J K","破防侧踹","转身肩撞，接一脚踹破正面防御。"},
    new[]{"空中 J J K","交替踢  ·  下砸","JJ 双脚轮踢，接 K 弹地。单按 K 下砸。"}
   }};
  for(int col=0;col<2;col++){
   var t=N(p,"Set"+(col+1),col==0?-434:434,-65,841,490);
   Write(t,"Title",col==0?"01    /    基本动作":"02    /    派生连段",0,-233,786,63,36,col==0?C:L,A.MiddleLeft);
   int j=0;
   foreach(var rs in cols[col]){
    var row=I(t,"Step"+(++j),"Board",0,-277+j*117,843,114);
    I(row,"Tape",col==0?"Signal":"Sulfur",-287,0,219,65,3);
    Write(row,"Keys",rs[0],-287,-3,186,53,29,INK,A.MiddleCenter,false,3);
    Write(row,"Name",rs[1],103,-23,542,47,29,P,A.MiddleLeft);
    Write(row,"Usage",rs[2],103,19,542,43,25,G,A.MiddleLeft);
   }
  }
  var hit=I(p,"Echo","Board",0,259,1717,173);
  I(hit,"Tape","Signal",-622,0,360,100,3);
  Write(hit,"Keys","I    反拍",-622,-4,283,73,46,INK,A.MiddleCenter,false,3);
  Write(hit,"Intro","命中后消耗一格反拍，配合方向换位。留在原地的分身替你收招。",189,-31,1176,67,33,P,A.MiddleLeft);
  Write(hit,"Example","试试 JJ 命中后按 I 换到对侧，让分身挑飞。变招命中和精准滑避可以回能。",189,29,1176,59,28,C,A.MiddleLeft);
  p=Sheet("Collection");Head(p,"本局唱片","CRATE    /    MIX","ESC    返回",true);
  for(int j=0;j<4;j++){
   var b=I(p,"Slot"+(j+1),"Board",0,-236+162*j,1670,165);
   I(b,"Icon","Disc0"+(j+1),-676,0,140,140);
   Write(b,"Name",new[]{"双采样","跨轨","倒带","升调"}[j],-426,-3,303,79,42,P,A.MiddleLeft);
   Write(b,"Tag",j==3?"JJK → 空格 → J":"I  反拍",-153,-1,255,77,29,C,A.MiddleCenter);
   Write(b,"Description",new[]{"你和分身先后打中同一人，触发一次近距离冲击。","分身的收尾一击也能打到相邻音轨上的人。","每场首次与分身前后夹击成功，返还一格反拍能量。","挑空后立刻跳起追击，第一脚会让对手在空中多停一拍。"}[j],374,-2,750,110,29,P,A.MiddleLeft,false,0,true);
  }
 }
 static void Single(){
   T p=Sheet("Result");
   
   for(int j=0;j<2;j++){
    var a=N(p,j==0?"Victory":"Defeat",0,0,1920,1080);
    I(a,"Burst",j==0?"Encore":"Scratch",-452,-31,1069,970);
    I(a,"Platter","Platter",-492,-78,762,762);
    I(a,"Backing","Board",339,-100,1069,660);
    I(a,"Label",j==0?"Reclaim":"CutOff",308,-363,893,270,2);
    I(a,"Seal",j==0?"OnAir":"OffAir",-770,115,181,181,14);
    Write(a,"Track",j==0?"ON AIR   /   街区重新响起":"OFF AIR   /   本次断播",362,-216,856,61,31,j==0?L:R,A.MiddleLeft);
    I(a,"LabelFace",j==0?"Sulfur":"Fire",-484,-74,390,156,6);
    a.gameObject.SetActive(j==0);
   }
   Write(p,"Rank","SSS",-485,-82,252,158,112,INK,A.MiddleCenter,true,6);
   I(p,"PeakInk","Marker",-494,-208,335,88,6);Write(p,"Peak","最高评级",-492,-207,246,62,33,P,A.MiddleCenter,false,6);
   I(p,"ComboInk","Marker",-497,93,459,144,4);
   Write(p,"Best","128",-564,86,224,119,69,P,A.MiddleCenter,true,4);
   Write(p,"Unit","最高连击",-375,82,182,62,31,C,A.MiddleCenter,false,4);
   Write(p,"Route","街口热身  →  涂鸦后巷  →  天台混战  →  电台总控",350,-139,856,87,31,P,A.MiddleLeft);
   Write(p,"Crate","本局混音    /    阿拍",90,-65,340,53,26,G,A.MiddleLeft);
   for(int j=0;j<4;j++){
    var b=N(p,"Slot"+(j+1),23+j*215,67,200,215);
    I(b,"Icon","Disc0"+(j==3?8:j+1),0,-34,140,140);
    Write(b,"Name",new[]{"双采样","跨轨","倒带","黑胶旋风"}[j],0,64,209,65,30,P);
   }
   Btn(p,"Restart","再来一局",-273,322,true,472,103,40);Btn(p,"Title","回到标题",281,322,false,472,103,40);
   Write(p,"Hint","A / D    选择          J    确认",0,454,1450,63,29,P);
 }
 static void Transit(){
   var p=Stretch(Sheet("Wipe",false));
   var q=Stretch(N(p,"Curtain",0,0,0,0));
   Stretch(I(q,"Block","Stock",0,0,0,0));
   foreach(int k in new int[]{-1,1}){
    var t=I(q,k<0?"Tail":"Lead","Splice",0,0,292,0,k<0?180:0);
    float x=k==1?1:0;t.anchorMin=new Vector2(x,0);t.anchorMax=new Vector2(x,1);t.anchoredPosition=new Vector2(140*k,0);
   }
   I(q,"Spinner","Platter",0,0,652,652);
   I(q,"Title","Lettering",0,0,800,334);
 }
}


