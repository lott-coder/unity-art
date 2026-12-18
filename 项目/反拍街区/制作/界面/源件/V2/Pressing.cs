using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.IO;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio{
 static void Acquire(){
   var p=Sheet("Acquire",false);
   Group(I(p,"Veil","Stock",0,0,5500,2600,0,"FFFFFFEF"));
   Group(I(p,"Wall","Frequency",-369,0,1390,1080,0,"FFFFFF8D"));
   Group(I(p,"Case","Jacket",-540,-13,798,798,9));
   Group(I(p,"Orbit","Orbit",-458,-11,826,826));
   Group(I(p,"Flare","Pressure",-460,0,1069,815));
   Group(I(p,"Icon","Disc04",-460,-13,681,681));
   Group(I(p,"Needle","Needle",-160,-163,328,372,6));
   Group(I(p,"Stamp","Pressed",-394,275,624,167,8));
   Group(I(p,"Sheet","Deck",437,2,937,872,-2));
   Group(Write(p,"Cap","B B    /    N E W    R E L E A S E",387,-324,644,59,27,C,A.MiddleLeft,true,2));
   Group(Write(p,"Name","升调",441,-219,744,152,112,P,A.MiddleLeft,false,2));
   Group(I(p,"InputTape","Signal",309,-96,552,94,2));
   Group(Write(p,"Tag","JJK → 空格 → J",292,-98,427,68,42,INK,A.MiddleCenter,false,2));
   Group(Write(p,"Description","挑空后立刻跳起追击，第一脚会让对手在空中多停一拍。",448,10,707,130,36,P,A.MiddleLeft,false,0,true));
   Group(I(p,"Rail","Marker",427,155,828,161));
   Group(Write(p,"Before","LV 1",190,148,183,75,41,G));
   Group(Write(p,"Arrow","→",319,149,71,80,46,P));
   Group(Write(p,"Level","LV 2",447,144,184,98,58,L));
   Group(Write(p,"Total","全伤害",669,111,205,48,26,P));
   Group(Write(p,"Damage","+16%",671,165,209,76,50,L));
   Group(Write(p,"Bonus","生命上限 +16",284,267,396,70,39,C,A.MiddleLeft));
   Group(Write(p,"HP","132 / 156",625,266,277,68,37,P,A.MiddleRight));
   Group(Write(p,"HpSign","生命",518,266,107,62,28,G));
   Group(Write(p,"Hint","J    快进",455,461,523,57,28,G));
   F("Wipe").SetAsLastSibling();
 }
 static void Feedback(){
   var h=F("HUD");
   Write(h,"Level","LV 1",-610,-475,106,44,28,C);
   Type(Pos("HUD/Player/HP",164,-45,154,49),29);
   Type(Pos("HUD/Hint",0,499,1600,56),27);
   for(int j=1;j<=4;j++){
    var b=Group(N(h,"Proc"+j,-645+(j-1)*430,435,411,96));
    I(b,"Back","ChipCue",0,0,406,90,1);
    I(b,"Icon","Disc0"+(j+3),-140,0,82,82);
    Write(b,"Name",new[]{"升调","弹簧板","浮游","破音"}[j-1],-26,0,137,58,29,P);
    Write(b,"State","已触发",108,0,151,58,26,C);
    var ready=N(b,"Ready",0,0,414,100);
    I(ready,"Tab","HotCue",110,0,185,76,1).SetAsFirstSibling();
    var state=b.Find("State");state.SetAsLastSibling();
    ready.Find("Tab").GetComponent<Image>().color=Ink("C9FFB1");
    I(ready,"Glow","Sulfur",37,37,294,11);
    I(ready,"Star","Meter",-145,-43,63,16,7);
    ready.gameObject.SetActive(false);
    BindTrack(b);b.gameObject.SetActive(false);
   }
   var g=Group(N(h,"Go",711,-87,385,188,5));
   I(g,"Arrow","Through",0,0,392,150);
   Write(g,"Label","继续向右",-25,-6,153,59,29,INK);
   Write(g,"Cue","G  O   !",44,62,192,66,34,P,A.MiddleCenter,true,1).gameObject.AddComponent<Outline>().effectDistance=new Vector2(3,-3);
   g.gameObject.SetActive(false);
   var pr=N(h,"Practice",0,462,1750,150);
   I(pr,"Rail","Marker",0,0,1910,156);
   I(pr,"LabelInk","Signal",-743,-24,194,70,2);
   Write(pr,"Caption","试音",-747,-25,152,58,35,INK);
   Write(pr,"Keys","J  J  U  L  J  J  J  K",-294,-28,646,68,38,P,A.MiddleLeft);
   Write(pr,"ComboSign","同目标连击",172,-31,192,59,27,G);
   Write(pr,"Chain","18",319,-31,121,68,42,L);
   Write(pr,"Reset","R  复位     ESC  返回",603,-32,412,66,29,P);
   Write(pr,"Tip","追击     JJ → U → L → J 抢拍 → JJK             /             JJK → 空格 → 空中 JJK → L → K 抄底",0,27,1640,56,26,C);
   pr.gameObject.SetActive(false);
 }
 static void SpaceLayers(){
   T p=F("Wipe");
   // Shared eclipse sits above the departing page. Every transition writes the same channels.
   var q=F("Wipe/Curtain");Group(q);
   foreach(string n in new[]{"Tail","Lead","Spinner","Title"})Group((T)q.Find(n),0);
   Group(I(p,"Lines","Frequency",0,0,1830,1430),0);
   Group(I(p,"LaneA","Yard",-410,0,1334,524),0);
   Group(I(p,"LaneB","Subway",410,0,1334,524),0);
   Group(I(p,"Orbit","Orbit",0,0,1400,1400),0);
   Group(I(p,"Sleeve","Jacket",0,0,982,982),0);
   Group(I(p,"Reverse","Reverse",0,0,982,982),0);
   Group(I(p,"Spinner","Platter",0,0,887,887),0);
   Group(I(p,"Sticker","Boom",0,0,730,730),0);
   Group(I(p,"Zip","Rush",0,0,1260,406),0);
   Group(I(p,"Stub","GateLabel",0,0,775,308),0);
   Group(I(p,"Letter","Lettering",0,0,980,409),0);
 }
}
