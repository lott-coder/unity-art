using System;
using System.Linq;
using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio{
 static readonly string[] CityPaint={"Far","Water","Blocks","Landmarks","Roof"};
 static readonly string[] CityArt={"ReelFar","ReelWater","ReelBlocks","ReelLandmarks","ReelRoof"};
 static readonly Vector2[] CityStops={new Vector2(-776,15),new Vector2(-590,-133),new Vector2(-585,136),new Vector2(-370,8),new Vector2(-185,12),new Vector2(33,-153),new Vector2(40,133),new Vector2(263,-249),new Vector2(267,-107),new Vector2(270,69),new Vector2(273,218),new Vector2(534,12),new Vector2(761,-26)};
 static readonly Vector2[] CityHighlights={new Vector2(-771,-29),new Vector2(-585,-237),new Vector2(-573,72),new Vector2(-389,-95),new Vector2(-206,-159),new Vector2(17,-243),new Vector2(16,122),new Vector2(280,-316),new Vector2(290,-152),new Vector2(277,8),new Vector2(285,126),new Vector2(546,-28),new Vector2(759,-139)};
 static void SizeAt(T t,float x,float y,float w,float h){t.anchoredPosition=new Vector2(x,-y);t.sizeDelta=new Vector2(w,h);}
 static void Paint(T o,string s,string color="FFFFFF") {var z=o.GetComponent<Image>();z.sprite=S(s);z.color=Ink(color);}
 static void Reorder(T o,int idx)=>o.SetSiblingIndex(idx);
 static void ClearImage(T t){t.GetComponent<Image>().color=Color.clear;}
 static void PlaceCity(){
   T page=F("CityMap");foreach(string k in new[]{"CityBleed","Plate","Night"})TourOff(F("CityMap/"+k));
   T atlas=N(page,"Atlas",0,0,1920,1080);atlas.SetSiblingIndex(3);
   for(int i=0;i<5;i++)I(atlas,CityPaint[i],CityArt[i],0,0,1920,1080);
   // Poster marks are behind every node and non-clickable.
   var cap=F("CityMap/Districts");F("CityMap/Districts").SetSiblingIndex(F("CityMap/Edges").GetSiblingIndex());
   foreach(var pair in new[]{("01",-679),("02",-260),("03",39),("04",270),("05",529),("06",760)}){
     var a=F("CityMap/Districts/Act"+pair.Item1);SizeAt(a,pair.Item2,-335,134,34);a.GetComponent<Text>().color=Ink("B7C4D7");
     I(cap,"Ruler"+pair.Item1,"Ramp",pair.Item2,-356,109,2,0,"9CAFC9");
   }
   SizeAt(F("CityMap/Districts/Tide"),13,-272,185,43);SizeAt(F("CityMap/Districts/Sky"),13,248,185,43);
   SizeAt(F("CityMap/Districts/Join"),540,80,137,39);
   var edgeRoot=F("CityMap/Edges");
   foreach(var l in Links){
     var a=CityStops[l.a];var b=CityStops[l.b];string path="CityMap/Edges/"+Sites[l.a]+"_"+Sites[l.b]+"/";
     float choice=l.a==4?.44f:l.b==11?.52f:.53f;
     var mid=new Vector2(Mathf.Lerp(a.x,b.x,choice),a.y);var next=new Vector2(Mathf.Lerp(a.x,b.x,choice+.19f),b.y);
     bool tide=l.b==5||l.a==5||l.a==7||l.a==8, sky=l.b==6||l.a==6||l.a==9||l.a==10;
     foreach(var st in new[]{"Dim","Open","Taken","Legal"}){
       var t=F(path+st);foreach(string k in new[]{"Start","Bridge","End"})UnityEngine.Object.DestroyImmediate(t.Find(k).gameObject);
       bool strong=st=="Taken"||st=="Legal";string color=st=="Dim"?"6B6B87":st=="Taken"?"D7FC42":st=="Legal"?"73FFE9":tide?"91D8C5":sky?"E8AE83":"9EADCB";
       Vector2[] vs={a,mid,next,b};string[] nm={"Start","Bridge","End"};
       for(int k=0;k<3;k++)MapStroke(t,"Bed"+k,vs[k],vs[k+1],strong?13:10,"111529");
       for(int k=0;k<3;k++)MapStroke(t,nm[k],vs[k],vs[k+1],strong?6:3,color);
       if(strong){float z=l.b==11?.75f:.35f;var v=Vector2.Lerp(mid,next,z);TourText(t,"Head","›",v.x,v.y,29,35,30,color,A.MiddleCenter);}
     }
   }
   for(int j=0;j<Sites.Length;j++){
     string p="CityMap/Nodes/"+Sites[j];var n=F(p);var c=CityStops[j];SizeAt(n,c.x,c.y,164,86);
     Paint(n,"TourBoard","D9DEEF");
     var m=F(p+"/Mark");Paint(m,"Picked",j==6||j==9||j==10?"FFD184":L);SizeAt(m,0,0,169,91);
     var tick=F(p+"/Mark/Tick");SizeAt(tick,-57,-31,40,10);
     SizeAt(F(p+"/Icon"),-53,-9,51,51);SizeAt(F(p+"/Label"),21,-9,110,36);
     var label=F(p+"/Label").GetComponent<Text>();label.fontSize=24;label.resizeTextMaxSize=24;
     var highlight=CityHighlights[j]-c;
     var beacon=Group(N(m,"Beacon",highlight.x,highlight.y,144,106));beacon.SetAsFirstSibling();
     I(beacon,"Ring","Orbit",0,5,169,109,7,j==6||j==9||j==10?"FFB36D":"93FFE2");
     I(beacon,"Stamp","TourPin"+j.ToString("00"),0,0,56,56,0,"FFFFFFB6");
     foreach(var k in new[]{"Visited","Current","Legal","Alternate","Ahead"}){
       var node=F(p+"/State/"+k); var lab=(T)node.Find("Label");SizeAt(lab,14,19,102,25);
       if(k=="Visited"||k=="Current"||k=="Legal"){
         var line=I(node,"Trace","Ramp",-9,35,100,2,0,k=="Visited"?L:k=="Legal"?C:"FFE9C4");
         var crest=I(node,"Echo","Orbit",highlight.x,highlight.y,132,84,4,k=="Visited"?"D7FD4363":k=="Legal"?"4BFFE34A":"FFE0A957");crest.SetAsFirstSibling();
       }
     }
     F(p+"/State").SetAsLastSibling();
   }
   Track("TourMapFocus");Scl("Tick",0,.74f,.08f,1.18f,.18f,1);X("Tick",0,-63,.08f,-53,.18f,-57);
   Alpha("Beacon",0,.23f,.082f,.83f,.19f,.64f,.30f,.62f);Scl("Beacon",0,.74f,.15f,1.05f,.26f,1);
   Angle("Beacon/Ring",false,0,-21,.27f,7);Y("Beacon/Stamp",0,-5,.095f,13,.24f,0);
   foreach(int j in Enumerable.Range(0,13)){
     T mark=F("CityMap/Nodes/"+Sites[j]+"/Mark");var an=mark.GetComponent<Animator>();an.cullingMode=AnimatorCullingMode.AlwaysAnimate;
   }
   var detail=F("CityMap/Detail");SizeAt(detail,-246,355,1240,161);Paint(detail,"TourBoard","D5DFF4");
   SizeAt(F("CityMap/Detail/Icon"),-533,-4,100,100);
   SizeAt(F("CityMap/Detail/Name"),-259,-48,394,48);
   SizeAt(F("CityMap/Detail/State"),348,-44,414,43);
   var tac=F("CityMap/Detail/Tactic");SizeAt(tac,-118,22,680,92);var tt=tac.GetComponent<Text>();tt.resizeTextForBestFit=true;tt.resizeTextMinSize=20;tt.resizeTextMaxSize=25;tt.fontSize=25;
   var nx=F("CityMap/Detail/Next");SizeAt(nx,409,22,280,82);var tx=nx.GetComponent<Text>();tx.fontSize=23;tx.resizeTextMinSize=18;tx.resizeTextMaxSize=23;
   I(detail,"Slice","Ramp",244,18,2,77,0,"667C9D");
   SizeAt(F("CityMap/Legend"),619,356,489,158);SizeAt(F("CityMap/Legend/Title"),0,-46,374,39);SizeAt(F("CityMap/Legend/States1"),0,0,373,41);SizeAt(F("CityMap/Legend/States2"),0,45,373,39);
   SizeAt(F("CityMap/Mode"),461,-427,448,52);SizeAt(F("CityMap/Pending"),470,-429,427,86);
   TourText(page,"Imprint","BACKBEAT CITY PRESS     /     FM 97.9",660,457,419,41,21,"A4BCD3",A.MiddleRight);
   SizeAt(F("CityMap/Hint"),-14,459,1138,52);
   MapPulseCity(true);MapPulseCity(false);
 }
 static void MapPulseCity(bool tide){
   string name=tide?"Tide":"Sky";Track("TourSignal"+name,true);period=1.34f;
   var a=CityStops[4];var b=CityStops[tide?5:6];
   for(int j=1;j<=3;j++){
     string part="Pulse"+j;float z=(j-1)*.077f,end=.74f+z;
     Alpha(part,0,0,z+.01f,0,z+.15f,.92f,end-.17f,.94f,end,0,period,0);
     Pose(part,0,a.x,-a.y,.28f,0,0,0,z/period,a.x,-a.y,.29f,0,0,0,(z+.30f)/period,Mathf.Lerp(a.x,b.x,.44f),-a.y,.6f,0,0,0,(z+.45f)/period,Mathf.Lerp(a.x,b.x,.63f),-b.y,.81f,0,0,0,end/period,b.x,-b.y,.66f,0,0,0,1,b.x,-b.y,.65f,0,0,0);
   }
 }
}
