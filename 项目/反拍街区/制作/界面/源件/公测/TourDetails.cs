using System;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 static readonly string[] NewDiscs={"过载","破浪","滑垒","返调","延音","低切","回场券","响板","放大器","余响","返场秀","街垒"};
 static readonly string[] RareInputs={"地面蓄 U 松手","L 滑步中按 U","L 滑步中按 U","正拍挑月后按 U"};
 static void PublicRare(){
   foreach(int j in Enumerable.Range(1,3)){
     var p=F("Draft/Card"+j);
     var z=I(p,"Rare","TourBoard",109,-292,220,71,3);TourText(z,"Label","稀有 · 解锁新招",0,0,192,48,21,TA,A.MiddleCenter);TourOff(z);
   }
   var a=F("Acquire");var q=I(a,"Rare","TourBoard",570,-394,353,86,3);
   TourText(q,"Label","稀有唱片  /  新招解锁",0,-1,280,72,29,TA,A.MiddleCenter);TourOff(q);
 }
 static string[][] PubMoves(bool m){
   return m?new[]{
     new[]{"J · JJ · JJK","握柄、回抽与上挑","JJK 后按空格追跳。"},new[]{"K · KJ · KJK","低扫、近压、破防挥击","普通 JK 横扫。"},
     new[]{"LJ · LK","滑入点打、低空捞起","自由滑步只按 L。"},new[]{"空 J / JJ · K · JJK","连敲、下砸、弹地","空中 U 重砸收尾。"},
     new[]{"J 或 LJ → K","正拍·挑月","实际起手第 16–28 行动帧新按 K。早按走普通接招。"},new[]{"按住 U → 松手","全垒打","满 32 行动帧成强击。32–44 帧松手打正拍。"},
     new[]{"I 返场","真身换侧回抽","命中后耗一格，回身把目标捞起来。"},new[]{"O 满贯终场","踏垒、翻身、全垒长飞","独立终场能量满 100 才能打。"},
     new[]{"滑垒 · 返调","稀有盘解锁","L 中按 U 扬棒；正拍挑月后 U 直接强击。"}} :new[]{
     new[]{"J · JJ · K","刺拳、回肘与低扫","J 连按是短打。地面 U 落槌，空 U 重锤。"},new[]{"JJK · JKK · KJK","撑地挑空、风车、破防侧踹","JJK 后跳追；风车卷人；先破防再追。"},
     new[]{"LJ · LK","抢拍、抄底","跟退击追着打，或捞低空再追跳。"},new[]{"空 JJ · K · JJK","交替踢、下砸、弹地","空中掠步后换招接追击。"},
     new[]{"I 反拍","错身夹击","命中取消耗一格。分身留在原处打完收招。"},new[]{"JJ → U → L → J","追落槌退开的目标","贴身接 JJK，再跳追。"},
     new[]{"O 全频反拍","挑起、交叉夹打、落槌","独立终场能量满 100 才能打。"},new[]{"过载 · 破浪","稀有盘解锁","地面蓄 U 松手；L 滑步中按 U 旋身冲肩。"},
     new[]{"强击 · LU · O 末击","长飞与碰撞","撞人或实墙一次，可接回继续打。"}};
 }
 static void PublicManual(){
   var p=TourHead("TourMoves","拆拍手册","PLAYER GUIDE","A / D  换角色     J / ESC  返回");
   Btn(p,"Back","返回",-767,459,false,294,74,31);
   Btn(p,"Apai","阿拍",521,-420,true,246,62,28);Btn(p,"Mio","弥音",762,-420,false,218,62,28);
   F("TourMoves/Logo").gameObject.SetActive(false);
   for(int hero=0;hero<2;hero++){
     bool m=hero==1;var side=N(p,m?"MioPanel":"ApaiPanel",0,0,1920,1080);var d=PubMoves(m);
     for(int j=0;j<d.Length;j++){
       var q=TourPanel(side,"Row"+(j+1),((j/3)-1)*573,-238+(j%3)*221,552,211);
       var bar=I(q,"Tape",m?"TourWingSky":"TourWingTide",-6,-61,505,64);
       TourText(q,"Keys",d[j][0],-3,-61,473,56,29,m?TP:L);
       TourText(q,"Name",d[j][1],0,-3,466,57,30,P);
       TourText(q,"Usage",d[j][2],0,56,466,71,25,TDim,A.MiddleLeft,true);
     }
     if(m)TourOff(side);
   }
 }
 static string TourDiscSprite(int slot)=>"Disc"+slot.ToString("00");
 static void PublicCrate(){
   var p=TourHead("TourCrate","本局唱片","LIVE CRATE","方向键  浏览     ESC  返回");
   Btn(p,"Back","返回",-767,457,false,294,72,30);
   for(int j=0;j<8;j++){
     var q=I(p,"Slot"+(j+1),"TourBoard",-700+j%4*466,-240+(j/4)*230,435,219);ActionButton(q,false);TourMark(q);
     I(q,"Icon",TourDiscSprite(j<4?j+1:j+6),-121,-1,132,132);
     TourText(q,"Name",j<4?new[]{"双采样","跨轨","倒带","升调"}[j]:NewDiscs[j-4],57,-39,205,58,37,P);
     TourText(q,"Tag",j<4?"反拍与空中追击":RareInputs[j-4],57,23,207,60,25,C);
     TourText(q,"Rare","稀有 / 解锁",124,77,150,37,21,TA);if(j<4)TourOff((T)q.Find("Rare"));
   }
   var z=TourPanel(p,"Detail",0,327,1810,175);
   TourText(z,"Name","过载",-710,-43,274,66,40,TA);
   TourText(z,"Input","地面蓄 U 松手",-411,-41,306,63,34,C);
   TourText(z,"Effect","蓄满再放，重拳把敌人轰向同伴或墙面。",294,-45,1083,63,32,P);
   TourText(z,"Stats","LV 8       生命 140 / 156       全伤害 +64%       回能 +40%       U 总增伤 +88%",-2,40,1654,53,28,TDim,A.MiddleCenter);
   foreach(var n in new[]{"Empty","Page"})TourOff(TourText(p,n,n=="Empty"?"这局还没装入唱片":"01 / 02",601,459,345,51,28,C,A.MiddleRight));
 }
 static void PublicHeaders(){
   var x=F("Pause");var p=N(x,"TourNav",0,0,1920,1080);TourPanel(p,"Back",-440,96,770,655);
   var keys=new[]{"Resume","Moves","Records","Map","Restart","Title"};
   var labels=new[]{"继续演出","招式表","本局唱片","城市频图","重新开始","回到标题"};
   for(int i=0;i<keys.Length;i++)Btn(p,keys[i],labels[i],-451-i*5,-155+i*99,i==0,592,85,36);
   TourText(p,"Progress","第 03 / 06 关    ·    霓潮码头",-461,-221,625,52,30,C,A.MiddleCenter);
   TourText(p,"Hint","W / S  选择     M  地图     ESC  继续",-457,451,654,51,27,P,A.MiddleCenter);TourOff(p);
   var y=TourHead("TourResult","全城开麦","CITY ON AIR","A / D  选择     J  确认");
   var j=TourPanel(y,"Pressing",-518,12,700,673);
   I(j,"Disc","Platter",0,-24,579,579);
   I(j,"Label","Sulfur",-3,-22,340,163,5);
   TourText(j,"Rank","SSS",-5,-24,282,153,113,INK,A.MiddleCenter);
   TourText(j,"Best","最高连击  168",0,315,520,58,43,L,A.MiddleCenter);
   var r=TourPanel(y,"History",355,3,1001,675);
   TourText(r,"Artist","弥音 MIO  /  最佳巡演",4,-268,846,69,45,TP);
   TourText(r,"Verdict","终章  /  天穹总台击败 ZERO",4,-192,849,63,34,C);
   for(int k=0;k<8;k++){
     var q=TourPanel(r,"Stop"+(k+1),-238+(k/4)*472,-105+(k%4)*78,452,68);
     TourText(q,"Label",(k+1).ToString("00")+"   "+new[]{"街口热身","涂鸦后巷","天台混战","电台总控","霓潮码头","冷库球场","汇流广场","天穹总台"}[k],0,0,368,48,30,P);
   }
   TourText(r,"Records","本局唱片  8 张",5,230,846,65,32,TA);
   TourText(r,"Progress","6 / 6 关   ·   到访 8 / 13 地点",5,286,846,55,27,TDim);
   Btn(y,"Restart","再来一局",-631,398,true,340,76,33);
   Btn(y,"Map","路线复盘",-211,398,false,340,76,33);
   Btn(y,"Records","回听唱片",211,398,false,340,76,33);
   Btn(y,"Title","回到标题",634,398,false,340,76,33);
   TourAnimator(y);
 }
 static void PublicHUD(){
   var h=F("HUD");
   var o=Group(N(h,"Overdrive",-674,-277,489,129));
   I(o,"Back","TourBoard",0,0,478,108);
   TourText(o,"Key","O",-188,0,59,58,45,TA,A.MiddleCenter);
   TourText(o,"Name","全频反拍",-55,-23,188,44,26,P);
   TourText(o,"Value","72 / 100",133,-25,145,43,26,TA,A.MiddleRight);
   Bar(o,"Fill",18,18,343,16,TA,.72f);
   var ready=Group(N(o,"Ready",0,0,489,129));
   var v=Group(I(ready,"Wing","TourBoard",119,42,218,44,3));
   TourText(ready,"Label","终场就绪",114,42,171,36,23,TA,A.MiddleCenter);
   Group(I(ready,"Spark","Meter",17,44,27,14));TourOff(ready);TourAnimator(ready);
   if(F("HUD/Player/Headset")){var badge=I(F("HUD/Player"),"MioBadge","TourBat",-214,0,113,113);TourOff(badge);}
   // A strip under the meter catches first full charge without taking the center lane.
   var meter=Group(N(h,"Timing",-655,-181,508,84));
   I(meter,"Back","TourBoard",0,0,504,81);
   for(int j=0;j<6;j++){
     string key=new[]{"Early","OnBeat","Late","Charging","Full","Sweet"}[j];
     string label=new[]{"偏早","正拍 · 挑月","偏晚","蓄力中","满蓄 · 可松手","正拍 · 全垒打"}[j];
     var z=N(meter,key,0,0,503,80);
     TourText(z,"Label",label,-36,-3,207,51,29,j==1||j==5?TP:j>=3?TA:TDim);
     TourText(z,"Symbol",new[]{"◁","◎","▷","U","U","◎"}[j],-182,-2,67,50,31,j==1||j==5?TP:j>=3?TA:TDim,A.MiddleCenter);
     TourText(z,"Value",j>=3?"32 / 32":"K",156,-4,135,46,25,P,A.MiddleRight);
     if(j>=3)Bar(z,"Fill",75,28,266,8,TA,j==3?.58f:1);
     TourOff(z);
   }
   TourOff(o);TourOff(meter);
   var t=F("HUD/Practice");
   var m=TourText(t,"MioTip","J 起手 16–28 行动帧按 K 挑月     /     蓄 U 满 32 帧松手；32–44 帧正拍",0,27,1674,56,26,TP,A.MiddleCenter);TourOff(m);
   var re=Group(N(h,"RelayBreak",0,-265,1020,241));
   Group(I(re,"Wing","TourWingTide",-208,0,598,241));Group(I(re,"Disc","Platter",229,-13,236,236));
   var bk=Group(I(re,"Card","TourBoard",3,0,839,176));
   TourText(re,"Label","信号转播",-29,-32,644,82,72,C,A.MiddleCenter);
   TourText(re,"Copy","DROP 已退场  ·  追踪静音信号",-23,49,669,55,31,P,A.MiddleCenter);
   TourAnimator(re);TourOff(re);
 }
}
