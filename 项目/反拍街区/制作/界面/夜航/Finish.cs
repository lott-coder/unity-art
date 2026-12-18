using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using O=UnityEngine.Object;
public partial class Booth{

 static void Coast(){
 // Keep the night district art, camera movement and every branch timing.
 const string pending="CityMap/Pending/";
 Txt(pending+"Name",42,17,268,40,32,amber,null,26);
 Txt(pending+"State",42,-22,283,46,25,paper,null,21);
 Txt(pending+"Fallback/Notice",36,0,312,66,31,paper,null,24);
 Pic(pending+"Fallback/Badge","AirBeat",-140,0,74,39,cyan);
 R(pending+"Icon",-132,0,78,78);
 foreach(string n in new[]{"AirCity0","AirCity1","AirTitleCity","AirFightCity","AirPauseCity","AirResultCity"}){
 var clip=C("Radio"+n);float l=clip.length;
 if(n.StartsWith("AirCity"))Curve(clip,"Body/Disc","a",0,1,l,1);
 else Curve(clip,"Body/Disc","a",0,0,l*.27f,0,l*.48f,1,l,1);
 }
 for(int j=0;j<2;j++){
 var v="Wipe/Lane"+(j==0?"A":"B")+"/RouteVisual/";float x=j==0?-172:172;
 Pic(v+"Plate","Jacket",x,7,1011,588);
 Pic(v+"Scenery","RouteScene"+lanes[j],x,56,969,472);
 Pic(v+"Wing","FMLane",x,-191,934,162);
 Pic(v+"NamePlate","Sulfur",x,-133,606,114);
 Txt(v+"Name",x,-133,592,134,76,dark,j==0?"涂鸦后巷":"深夜站台");
 Txt(v+"Channel",x,-239,592,67,34,paper,"CITY 01    /    NIGHT FM");
 }
 const string a="CoastMap/";
 Pic(a+"Backdrop","Stock",0,0,5500,2600).SetAsFirstSibling();
 Pic(a+"Night","Stock",0,0,1920,1080);
 Pic(a+"Day","FMCoast",0,49,1920,733,"C6CEDE");
 F(a+"Day").SetSiblingIndex(2);
 // Atmospheric details are on their own clock. Pins and rail links remain locked to the input plane.
 var ambient=Make("FMHarbor");
 var air=a+"Day/Sea";Pos(Add(air),0,0,1920,733);
 Pic(air+"/Gulls","FMGulls",-734,193,207,57,"FFFFFFCC");
 Curve(ambient,"Gulls","x",0,-856,4,-691,8,-493);
 Curve(ambient,"Gulls","y",0,193,2,211,4,178,6,221,8,207);
 Curve(ambient,"Gulls","rz",0,0,3,-7,6,4,8,0);
 Group(air+"/Gulls");Curve(ambient,"Gulls","a",0,0,1,1,6,1,8,0);
 for(int i=0;i<7;i++){
 string part="Wake"+i;Pic(air+"/"+part,"FMFlash",-870+i*140,-135-(i%3)*65,38,42);Group(air+"/"+part);
 var t=.41f+i*.91f;
 Curve(ambient,part,"a",0,0,t,0,t+.22f,1,t+.62f,0,8,0);
 Sc(ambient,part,0,.15f,t,.15f,t+.17f,1,t+.54f,.2f,8,.15f);}
 Ctrl(air,ambient,true);
 Pic(a+"Skirt","Stock",0,-408,1920,303,"FFFFFFF6").SetSiblingIndex(3);
 for(int i=0;i<5;i++){
 var h=a+"Chapter"+(8+i);int x=new[]{-794,-414,-15,367,739}[i];
 Pic(h+"/Tab","FMFlag",0,0,175,54).SetAsFirstSibling();
 // Draw the tab under its own label.
 F(h+"/Tab").SetParent(F(a.TrimEnd('/')),false);
 var tab=F(a+"Tab");tab.name="Band"+i;tab.anchoredPosition=new Vector2(x,316);tab.SetSiblingIndex(F(h).GetSiblingIndex());
 Txt(h,x,316,165,49,25,paper,null,21);}
 Txt(a+"Serial",285,434,210,57,32,amber,"CITY 02");
 R(a+"Detail",-342,-355,1100,166);R(a+"Legend",634,-355,516,166);
 Txt(a+"Detail/Name",-301,42,418,71,39,cyan,null,28);
 Txt(a+"Detail/State",283,46,414,52,28,lime,null,23);
 Txt(a+"Detail/Tactic",0,-4,1005,50,26,paper,null,18);
 Txt(a+"Detail/Next",0,-52,1010,43,25,amber,null,17);
 Txt(a+"Legend/Title",0,46,454,49,27,paper,"SIGNAL   /   地点状态");
 Txt(a+"Legend/States",0,2,465,48,25,cyan);
 Txt(a+"Legend/Other",0,-42,442,44,24,"CCD1E7");
 var ids=new[]{"Sunpier","Market","Ridge","Sail","Surf","Depot","Bloom","Parade","Corona"};
 Vector2[] pos={new Vector2(-791,3),new Vector2(-422,141),new Vector2(-422,-117),new Vector2(-23,210),new Vector2(-23,79),new Vector2(-23,-52),new Vector2(-23,-183),new Vector2(365,15),new Vector2(736,62)};
 var beacon=Make("FMBeacon");Curve(beacon,"Beacon/Ring","rz",0,-48,.12f,7,.23f,0);
 Sc(beacon,"Beacon/Stamp",0,.4f,.11f,1.25f,.23f,1);
 Curve(beacon,"Tick","x",0,-112,.13f,-47,.23f,-57);
 for(int i=0;i<9;i++){
 string p=a+"Nodes/"+ids[i];var xy=pos[i];R(p,xy.x,xy.y,243,93);Art(p,"FMFlag","FFFFFF00");Pic(p+"/Opaque","FMFlag",0,0,252,103).SetAsFirstSibling();
 Pic(p+"/Icon","FMPin"+i,-79,0,64,69);
 Txt(p+"/Label",28,18,160,57,31,paper,null,25);
 Txt(p+"/State/Label",0,0,166,44,22,cyan,null,19);R(p+"/State",26,-20,166,35);
 Hide(p+"/Code");
 var k=p+"/Mark";Pic(k,"Picked",0,0,250,102);Pic(k+"/Tick","Meter",-57,38,56,13);
 Pos(Add(k+"/Beacon"),0,0,200,103);Group(k+"/Beacon");
 Pic(k+"/Beacon/Ring","Orbit",-78,2,97,88);Pic(k+"/Beacon/Stamp","FMFlash",-117,0,36,43);
 Ctrl(k,beacon);
 }
 foreach(RectTransform link in F(a+"Edges")){
 var keys=link.name.Split('_');var start=pos[Array.IndexOf(ids,keys[0])];var end=pos[Array.IndexOf(ids,keys[1])];
 var delta=end-start;var mid=(start+end)/2;float deg=Mathf.Atan2(delta.y,delta.x)*Mathf.Rad2Deg;
 Pos(link,mid.x,mid.y,delta.magnitude,35,deg);
 foreach(string state in new[]{"Dim","Open","Taken","Legal"}){
 string p=a+"Edges/"+link.name+"/"+state;var active=state=="Taken"||state=="Legal";
 var r=R(p,0,0,delta.magnitude,active?19:14);Art(p,"Ramp",dark+"F6");
 Pic(p+"/Rail","Ramp",0,0,delta.magnitude,active?9:5,state=="Taken"?lime:state=="Legal"?cyan:state=="Open"?paper:"98A5BF");
 if(active)Pic(p+"/Arrow","FMArrow",0,0,30,32,state=="Taken"?lime:cyan);
 }}
 var arrival=Make("CoastArrival");float tEnd=1.15f;
 Curve(arrival,"Day","x",0,0,tEnd,0);Curve(arrival,"Day","y",0,49,tEnd,49);
 foreach(string k in new[]{"Nodes","Edges","Detail","Legend"}){
 Group(a+k);float t=k=="Edges"?.08f:k=="Nodes"?.15f:.24f;
 Curve(arrival,k,"a",0,0,t,0,t+.18f,1,tEnd,1);}
 for(int i=0;i<9;i++){
 float t=.14f+new[]{0,1,1,2,2,2,2,3,4}[i]*.041f;var part="Nodes/"+ids[i];
 Sc(arrival,part,0,.68f,t,.68f,t+.13f,1.046f,t+.215f,1,tEnd,1);
 Curve(arrival,part,"y",0,pos[i].y-27,t,pos[i].y-27,t+.138f,pos[i].y+6,t+.22f,pos[i].y,tEnd,pos[i].y);}
 // Night departure, rail viaduct, then the sunlit port with the old record continuously in front.
 const string cross="DawnCross/";
 Pic(cross+"Night","FMNight",0,0,2550,1080);
 Pic(cross+"Horizon","FMCoast",0,0,2540,1080);
 Pic(cross+"Pass","FMExpress",0,0,2060,1160);
 Pic(cross+"Bridge","FMBridge",0,-532,2760,118,"FFFFFF",4);Group(cross+"Bridge");
 Pic(cross+"Local","FMTrain",0,-215,1920,640);
 Pic(cross+"Gulls","FMGulls",-559,234,352,95);
 Pic(cross+"Destination","FMInk",0,-339,948,161);
 Txt(cross+"Destination/Words",0,10,860,92,50,paper,"逐日海岸     /     朝阳栈桥");
 foreach(var k in new[]{"Night","Horizon","Pass","Local","Gulls","Destination"})Group(cross+k);
 var s=Make("DawnCrossScene");
 Curve(s,"Night","a",0,1,.57f,1,.73f,0,1.55f,0);
 Curve(s,"Night","x",0,230,.68f,-254,1.55f,-254);
 Curve(s,"Pass","a",0,0,.426f,0,.54f,1,.738f,1,.934f,0,1.55f,0);
 Curve(s,"Pass","x",0,65,.35f,63,.93f,-65,1.55f,-65);
 Curve(s,"Horizon","a",0,0,.47f,0,.7f,1,1.55f,1);
 Curve(s,"Horizon","x",0,302,.71f,302,1.25f,10,1.55f,-14);
 Curve(s,"Local","x",0,-2340,.3f,-214,.53f,2360,1.55f,2360);
 Curve(s,"Local","y",0,-379,.3f,-230,.53f,-50,1.55f,-50);
 Curve(s,"Local","rz",0,4,1.55f,4);
 Curve(s,"Bridge","a",0,1,.446f,1,.537f,0,1.55f,0);
 Curve(s,"Gulls","a",0,0,.81f,0,1.02f,1,1.55f,1);
 Curve(s,"Gulls","x",0,-975,.73f,-975,1.55f,-523);
 Curve(s,"Gulls","y",0,185,.86f,194,1.15f,235,1.55f,292);
 foreach(var k in new[]{"CloudLeft","CloudRight"}){
 var side=k=="CloudLeft"?-1:1;
 Curve(s,k,"x",0,side*970,.33f,side*560,.71f,side*960,1.55f,side*960);
 Curve(s,k,"y",0,-side*230,.33f,-side*134,.74f,-side*115,1.55f,-side*115);}
 Curve(s,"Destination","a",0,0,.86f,0,1.04f,1,1.55f,1);
 Curve(s,"Destination","y",0,-692,.85f,-692,1.07f,-317,1.19f,-350,1.55f,-350);
 Curve(s,"Destination","rz",0,-8,.86f,-8,1.1f,4,1.23f,1,1.55f,1);
 }
 static void Info(){
 const string h="HUD/",p="HUD/Player/",t="TourCrate/",r="TourResult/History/";
 Pic(p+"RinWeapon/Back","FMRound",0,0,156,121);
 foreach(string key in new[]{"Blade","Gun"}){
 var path=p+"RinWeapon/"+key;
 Pic(path+"/Gear","FM"+key,0,14,83,83).SetAsFirstSibling();
 Txt(path+"/Label",0,-28,91,48,26,paper,key=="Blade"?"长刀":"双枪",21);
 var cue=Make("FM"+key+"Draw");float s=key=="Blade"?1:-1;
 Curve(cue,"Gear","rz",0,43*s,.09f,-6*s,.17f,0);Curve(cue,"Gear","x",0,-17*s,.084f,6*s,.18f,0);Ctrl(path,cue);
 }
 Pic(p+"HalfCost/Safe","Marker",81,0,251,39).SetAsFirstSibling();Txt(p+"HalfCost/Label",80,0,208,35,22,ice,"I  半格换武");R(p+"BeatKey",-102,-41,114,45);TextSize(F(p+"BeatKey").GetComponent<Text>(),25,19);
 // The live fill itself stays continuous, the divisions belong only to Rin.
 for(int i=0;i<2;i++)Pic(p+"HalfCost/Notch"+i,"Ramp",1+i*152,33,6,26,dark);
 R(h+"MioBeat",-649,91,510,94);R(h+"Ninth",-649,91,510,94);
 Pic(h+"MioBeat/Back","FMFlag",0,0,536,101);Pic(h+"Ninth/Back","FMFlag",0,0,536,100);
 Txt(h+"MioBeat/Title",-173,21,128,48,27,pink,null,22);
 Txt(h+"MioBeat/State",-44,21,121,42,25,paper);
 Txt(h+"MioBeat/Input",125,21,206,42,27,amber);
 Txt(h+"MioBeat/Age",177,-20,105,36,23,paper,null,19);
 Pic(h+"MioBeat/Track","Ramp",-43,-20,320,20,"424768");
 var fill=Pic(h+"MioBeat/Fill","Ramp",-43,-20,312,16,cyan);fill.GetComponent<Image>().type=Image.Type.Filled;
 Txt(h+"Ninth/State",36,-19,372,44,25,amber,null,20);
 Txt(h+"Ninth/Label",36,17,372,54,29,paper,"九局下半",24);
 Txt(h+"Ninth/Key",-184,0,86,101,54,lime,"O",36);
 Pic(h+"RivalNotice/Back","FMFlag",0,0,512,84);
 Txt(h+"RivalNotice/Kind",-175,0,113,60,30,amber,null,24);
 Txt(h+"RivalNotice/Name",46,0,309,59,32,paper,null,24);
 var proc=Make("FMWarning");Curve(proc,"Back","sx",0,.74f,.083f,1.05f,.17f,1);Curve(proc,"Kind","x",0,-222,.08f,-166,.16f,-175);
 Ctrl(h+"RivalNotice",proc);
 // Keep original 9-up crate, pressing and buttons. Frame only the live page indicator.
 foreach(var path in new[]{t+"Page",r+"Page"}){
 var label=F(path);Txt(path,label.anchoredPosition.x,label.anchoredPosition.y,150,51,29,lime);
 Pic(path+"/Lamp","Meter",-88,0,49,19,cyan);
 }
 R(t+"Previous",579,-457,210,64);R(t+"Next",579,-457,210,64);
 Txt(r+"ReleaseSummary",12,-291,973,50,29,cyan,null,23);
 R(r+"Progress",0,-216,890,42);Pic(r+"InfoStrip","FMFlag",9,-242,985,113).SetAsFirstSibling();Group(r+"InfoStrip");
 for(int i=10;i<=14;i++){
 var q="History/Stop"+i;var from="History/Stop"+(i-9);
 foreach(var name in new[]{"TourResultWin","TourResultLoss"}){
 var clip=C(name);
 foreach(var binding in AnimationUtility.GetCurveBindings(clip).Where(x=>x.path==from)){
 var b=binding;b.path=q;AnimationUtility.SetEditorCurve(clip,b,AnimationUtility.GetEditorCurve(clip,binding));}
 Curve(clip,"History/InfoStrip","a",0,0,.78f,0,1,1,1.5f,1);Curve(clip,"History/ReleaseSummary","a",0,0,.86f,0,1.12f,1,1.5f,1);
 Curve(clip,"History/Page","a",0,0,.92f,0,1.18f,1,1.5f,1);
 }}
 Group(r+"ReleaseSummary");Group(r+"Page");
 }
}
