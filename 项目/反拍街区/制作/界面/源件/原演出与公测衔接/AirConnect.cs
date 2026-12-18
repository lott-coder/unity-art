using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 static DeckState AirCast(int i){
  int d=i==1?1:-1;return new DeckState(55*d,412,.168f,i==2?"Home":"",i==1?68:-28){disc=i<2?1:0,wings=i==2?.16f:.49f,point=i==2?0:1,dir=-d,aim=i==1?154:24,z=d*8};
 }
 static DeckState AirConfirm(int i)=>new DeckState(484,17,.57f,i==0?"Home":"Start",i==0?-25:25){wings=i==0?.24f:.63f,shade=i==0?.55f:0,pocket=i==0?0:.4f,pitch=i==0?-7:9,yaw=i==0?-17:12};
 static DeckState AirMap(int i){var f=State("Route",i);f.disc=0;f.face=0;return f;}
 static DeckState AirTitle(int i){var f=State("Title",0);f.radio=i==0?0:1;f.face=i==0?1:0;f.badge=i==0?"Rewind":"";f.phase=i==0?-100:49;f.tag=-1;f.strip=0;f.wings=i==0?.26f:.83f;f.pocket=i==0?1:0;f.point=i==2?1:0;f.aim=158;f.pitch=i==0?12:-9;f.s=.87f;f.z=i==0?11:-6;f.yaw=i==0?15:-14;f.peak=1;return f;}
 static DeckState AirPauseMap(){var f=State("Pause",0);f.wings=.98f;f.face=0;f.radio=.88f;f.point=.8f;f.aim=145;f.dir=-1;f.tag=-1;f.strip=0;f.pitch=-12;f.z=7;return f;}
 static DeckState AirResult(bool crate){var f=State("Result",crate?1:0);f.s=.255f;f.badge=crate?"Crate":"";f.pocket=crate?1:0;f.point=crate?0:1;f.aim=143;f.dir=-1;f.phase=crate?73:-52;f.wings=.72f;return f;}
 static void AirFocus(string id,DeckState f,float d,bool fold){
  var a=f.Copy();var b=f.Copy();int s=f.z<0?-1:1;
  a.yaw-=s*19;a.wings*=.58f;a.phase-=29;a.s*=.98f;a.glow=.48f;
  b.pitch=fold?22:-10;b.yaw+=s*12;b.phase+=13;b.wings=Mathf.Min(1,b.wings*1.15f);b.s*=1.038f;b.echo=.74f;
  Compose(id,d,(0,a),(.42f,b),(1,f));
 }
 static void AirLink(string id,float d,DeckState a,DeckState f,int s,bool atlas=false){
  var k=a.Copy();k.x-=s*69;k.y-=25;k.yaw+=s*25;k.pitch=-15;k.s*=1.03f;k.phase-=s*23;k.strip=0;k.wings*=.72f;
  var g=a.Copy();g.x=117*s;g.y=237;g.yaw=s*59;g.pitch=-24;g.z=-17*s;g.s=atlas?.5f:.35f;g.phase+=s*48;g.wings=atlas?.83f:.54f;g.strip=0;g.point=0;g.tag=-1;g.peak=0;g.disc=atlas?0:.9f;g.radio=0;g.badge="";
  var h=f.Copy();h.x-=s*(atlas?35:21);h.y-=atlas?44:31;h.yaw-=s*13;h.pitch=atlas?24:8;h.s*=1.22f;h.phase+=s*17;h.z+=s*7;
  Compose(id,d,(0,a),(.23f,k),(.49f,g),(.78f,h),(1,f));
 }
 static void AirPickup(string id,int i,DeckState to){
  var a=AirCast(i);int s=i==1?-1:1;var k=a.Copy();k.y-=45;k.yaw=s*39;k.pitch=-19;k.z=s*11;k.s=Mathf.Lerp(a.s,to.s,.41f);k.x=a.x+(to.x-a.x)*.35f;k.disc=.43f;k.radio=to.radio*.55f;k.point=0;k.phase=to.phase-33*s;
  Compose(id,.23f,(0,a),(.42f,k),(1,to));
 }
 static void AirCityLeaf(string id,float d,int s,bool fork){
  Track(id);period=d;
  // Separate skyline, water, bridge, landmarks and near roof. Route text and hit areas stay level.
  float g=fork?.52f:.56f,h=fork?.23f:.13f;
  Pose("Atlas/Far",0,s*41,28,1.09f,7,s*9,0,g,s*14,7,1.026f,3,s*4,0,1,0,0,1,0,0,0);
  Pose("Atlas/Water",0,-s*95,-83,1.18f,29,-s*17,s*9,g,-s*33,-21,1.052f,10,s*5,s,1,0,0,1,0,0,0);
  Pose("Atlas/Blocks",0,s*157,-88,1.31f,-40,s*31,s*15,g,s*29,-13,1.076f,12,-s*5,-s*3,1,0,0,1,0,0,0);
  Pose("Atlas/Landmarks",0,s*102,66,1.24f,36,s*54,-s*16,g,-s*21,13,1.06f,8,-s*9,s*3,1,0,0,1,0,0,0);
  Pose("Atlas/Roof",0,-s*435,-108,1.37f,-41,s*46,s*20,g,-s*73,-67,1.139f,13,-s*14,-s*6,1,0,0,1,0,0,0);
  Alpha("Atlas/Far",0,0,d*.07f,.26f,d*(h+.05f),1,d,1);
  Alpha("Atlas/Water",0,0,d*.08f,0,d*(h+.14f),1,d,1);
  Alpha("Atlas/Blocks",0,0,d*.12f,0,d*(h+.16f),1,d,1);
  Alpha("Atlas/Landmarks",0,0,d*.13f,0,d*(h+.20f),1,d,1);
  Alpha("Atlas/Roof",0,0,d*.11f,.27f,d*(h+.21f),.49f,d,1);
  foreach(string n in new[]{"Districts","Edges","Nodes","TopFlag","Header","Serial","Logo","Back","Mode","Pending","Detail","Legend","Hint","Imprint"}){
    if(!F("CityMap/"+n))continue;float lag=n=="Nodes"?.075f:n=="Edges"?.015f:.03f;Alpha(n,0,0,d*(h+lag),0,d*(h+lag+.135f),1,d,1);
  }
 }
 static void AirMapHandoff(){
  TourAnimator(F("CityMap")); SizeAt(F("CityMap/Districts/Act03"),101,-333,120,34);
  var serial=F("CityMap/Serial");if(serial)SizeAt(serial,-101,-478,150,35); if(serial)Type(serial,24,G);
  foreach(string n in new[]{"Atlas/Far","Atlas/Water","Atlas/Blocks","Atlas/Landmarks","Atlas/Roof","Districts","Edges","Nodes","TopFlag","Header","Serial","Logo","Back","Mode","Pending","Detail","Legend","Hint","Imprint"}){var q=F("CityMap/"+n);if(q)Group(q);else Debug.LogWarning("Map leaf absent: "+n);}
  AirCityLeaf("AirCityFromForkA",.58f,-1,true);AirCityLeaf("AirCityFromForkB",.58f,1,true);AirCityLeaf("AirCityFromMenu",.38f,-1,false);AirCityLeaf("AirCityFromFight",.38f,1,false);
 }
 static void AirDetails(){
  foreach(string k in new[]{"TourMoves","TourCrate"}){
   string src=k=="TourMoves"?"Moves":"Collection";
   TourOff(F(k+"/CityBleed"));Paint(F(k+"/Night"),"Night");PortMark(src+"/Back",k+"/Back");
   foreach(var pair in new[]{("TopFlag","Stripe"),("Header","Header"),("Back","Back")}){
    var p=F(k+"/"+pair.Item1);var q=F(src+"/"+pair.Item2);p.anchoredPosition=q.anchoredPosition;p.localRotation=q.localRotation;
   }
   if(k=="TourMoves"){
    var b=F(k+"/Apai");SizeAt(b,682,-425,135,66);var m=F(k+"/Mio");SizeAt(m,828,-425,135,66);
    foreach(var w in new[]{b,m}){SizeAt((T)w.Find("Mark"),-4,0,146,74);SizeAt((T)w.Find("Label"),-3,0,116,59);}
   }
  }
 }
 static void AirTracks(){
  AirFocus("RadioAirTitleContinue",AirTitle(0),.26f,true);AirFocus("RadioAirTitleMap",AirTitle(2),.26f,false);AirFocus("RadioAirPauseMap",AirPauseMap(),.23f,false);
  for(int i=0;i<3;i++)AirFocus("RadioAirCast"+i,AirCast(i),.2f,i==1);
  for(int i=0;i<2;i++){AirFocus("RadioAirConfirm"+i,AirConfirm(i),.18f,i==0);AirFocus("RadioAirCity"+i,AirMap(i),.2f,i==1);}
  AirFocus("RadioAirResultMap",AirResult(false),.21f,false);AirFocus("RadioAirResultCrate",AirResult(true),.21f,true);
  for(int i=5;i<=9;i++)AirFocus("RadioAirCrate"+i,State("Collection",(i-1)%4+1),.22f,i%2==0);
  AirLink("RadioAirTitleConfirm",.48f,State("Title",0),AirConfirm(0),1);
  AirLink("RadioAirPauseConfirm",.48f,State("Pause",3),AirConfirm(0),1);
  AirLink("RadioAirTitleCity",.64f,AirTitle(2),AirMap(0),1,true);
  AirLink("RadioAirPauseCity",.60f,AirPauseMap(),AirMap(0),-1,true);
  AirLink("RadioAirFightCity",.56f,new DeckState(887,390,.086f,"",41){radio=1},AirMap(0),-1,true);
  AirLink("RadioAirResultCity",.60f,AirResult(false),AirMap(0),1,true);
  AirLink("RadioAirResultCrateOpen",.60f,AirResult(true),State("Collection",0),-1);
  for(int i=0;i<2;i++){
   int d=i==0?1:-1;var f=AirCast(i);
   AirLink("RadioAirTitleCast"+i,.58f,State("Title",0),f,d);AirLink("RadioAirConfirmCast"+i,.54f,AirConfirm(1),f,d);
   AirLink("RadioAirResultCast"+i,.54f,State("Result",0),f,d);AirLink("RadioAirPauseCast"+i,.54f,State("Pause",3),f,d);
   AirPickup("RadioAirCastLaunch"+i,i,State("Title",0));AirPickup("RadioAirCastReset"+i,i,State("Pause",3));AirPickup("RadioAirCastEncore"+i,i,State("Result",0));
   AirLink("RadioAirCastPractice"+i,.50f,f,new DeckState(d*870,294,.045f,"",38*d){disc=1,wings=.35f,yaw=d*31},d);
  }
 }
 public static void RestorePublicShow(){
  var file=U+"BackbeatUI.prefab";var p=PrefabUtility.LoadPrefabContents(file);root=(T)p.transform;
  try{
   if(root.Find("Title/TourNav/RehearsalStamp")||!root.Find("CityMap/Atlas"))throw new Exception("requires City and Cast baseline");
   Import(); NativeSwitches();NewDiscMarks();ClassicResultArt();AirDetails();AirMapHandoff(); AirTracks(); SevenMap(); SevenPages();
   PublicPress("TourResultWin");PublicPress("TourResultLoss");
   F("TourRelay").SetAsLastSibling();F("Wipe").SetAsLastSibling();F("Relay").SetAsLastSibling();
   if(!PrefabUtility.SaveAsPrefabAsset(p,file))throw new Exception("Prefab write failed");AssetDatabase.SaveAssets();Debug.Log("PUBLIC LEGACY SHOW SAVED");
  }finally{PrefabUtility.UnloadPrefabContents(p);}
 }
}



