using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 // Screen positions follow the original art IDs. Runtime enum order is independent.
 static string[] SevenSites=>Sites.Concat(new[]{"Sluice","Spire"}).ToArray();
 static string[] SevenNames=>PlaceNames.Concat(new[]{"泄洪音闸","云上棱塔"}).ToArray();
 static (int a,int b)[] SevenLinks=>Links.Where(p=>p.b!=11).Concat(new[]{(7,13),(8,13),(9,14),(10,14),(13,11),(14,11)}).OrderBy(p=>p.Item1).ToArray();
 static readonly Vector2[] SevenStops={new Vector2(-779,32),new Vector2(-623,-134),new Vector2(-614,146),new Vector2(-450,32),new Vector2(-272,32),new Vector2(-91,-145),new Vector2(-89,150),new Vector2(117,-243),new Vector2(120,-100),new Vector2(127,58),new Vector2(130,219),new Vector2(577,32),new Vector2(774,12),new Vector2(365,-153),new Vector2(364,163)};
 static readonly Vector2[] SevenGlow={new Vector2(-782,4),new Vector2(-622,-265),new Vector2(-620,78),new Vector2(-451,-87),new Vector2(-272,-169),new Vector2(-91,-262),new Vector2(-91,111),new Vector2(122,-318),new Vector2(121,-168),new Vector2(127,-11),new Vector2(131,149),new Vector2(577,-50),new Vector2(774,-171),new Vector2(362,-231),new Vector2(364,51)};
 static bool SeventhTide(int a)=>a==5||a==7||a==8||a==13;
 static bool SeventhSky(int a)=>a==6||a==9||a==10||a==14;
 static void SevenMap(){
   var atlas=F("CityMap/Atlas/Landmarks");Paint(atlas,"AirCityLandmarks");
   var nodes=F("CityMap/Nodes");
   for(int i=0;i<SevenSites.Length;i++){
     string name=SevenSites[i], key="CityMap/Nodes/"+name;var pos=SevenStops[i];
     if(i>=13){
       var q=Object.Instantiate(F("CityMap/Nodes/"+(i==13?"Pier":"Viaduct")).gameObject,nodes,false);
       q.name=name;
     }
     var node=F(key);SizeAt(node,pos.x,pos.y,155,82);Txt(key+"/Label",SevenNames[i]);
     SizeAt(F(key+"/Mark"),0,0,161,86);SizeAt(F(key+"/Icon"),-52,-8,45,45);
     SizeAt(F(key+"/Label"),19,-10,107,34);Type(F(key+"/Label"),24);
     var icon="TourPin"+i.ToString("00");Paint(F(key+"/Icon"),icon);
     var spot=SevenGlow[i]-pos;var beacon=F(key+"/Mark/Beacon");SizeAt(beacon,spot.x,spot.y,144,106);Paint(F(key+"/Mark/Beacon/Stamp"),icon,"D8FFFB98");
     foreach(var st in new[]{"Visited","Current","Legal"}){
       SizeAt(F(key+"/State/"+st+"/Echo"),spot.x,spot.y,130,82);SizeAt(F(key+"/State/"+st+"/Trace"),-8,34,102,2);
     }
     if(i>=13){
        var col=i==13?"8DEAD2":"FDC487";
        TourText(node,"BossName",i==13?"怒潮 SURGE":"折光 PRISM",3,54,199,32,22,col,A.MiddleCenter);
        var a=F(key+"/Icon");a.SetAsLastSibling();F(key+"/Label").SetAsLastSibling();
     }
   }
   var edgesRoot=F("CityMap/Edges");
   foreach(var edge in Links.Where(p=>p.b==11))TourOff(F("CityMap/Edges/"+Sites[edge.a]+"_Confluence")); // Inactive paths keep the older binders from throwing during the staggered rollout.
   foreach(var edge in SevenLinks){
     int a=edge.a,b=edge.b;string name=SevenSites[a]+"_"+SevenSites[b];
     var branch=(T)edgesRoot.Find(name);if(!branch)branch=N(edgesRoot,name,0,0,1920,1080);
     var va=SevenStops[a];var vb=SevenStops[b];float t=.51f;
     var mid=new Vector2(Mathf.Lerp(va.x,vb.x,t-.11f),va.y);var next=new Vector2(Mathf.Lerp(va.x,vb.x,t+.11f),vb.y);
     bool tide=SeventhTide(a)||SeventhTide(b), sky=SeventhSky(a)||SeventhSky(b);
     foreach(string st in new[]{"Dim","Open","Taken","Legal"}){
       var z=(T)branch.Find(st);if(z)Object.DestroyImmediate(z.gameObject);z=N(branch,st,0,0,1920,1080);
       bool hi=st=="Taken"||st=="Legal";string color=st=="Dim"?"777687":st=="Taken"?"D7FC42":st=="Legal"?"73FFE9":tide?"91D8C5":sky?"E8AE83":"A6B7D1";
       Vector2[] vs={va,mid,next,vb};
       for(int k=0;k<3;k++)MapStroke(z,"Bed"+k,vs[k],vs[k+1],hi?13:10,"111529");
       for(int k=0;k<3;k++)MapStroke(z,new[]{"Start","Bridge","End"}[k],vs[k],vs[k+1],hi?6:3,color);
       if(hi){var h=Vector2.Lerp(mid,next,.53f);TourText(z,"Head","›",h.x,h.y,30,35,30,color,A.MiddleCenter);}
       z.gameObject.SetActive(st=="Open");
     }
   }
   var dir=F("CityMap/Districts");
   if(!dir.Find("Act07")){
     var c=Object.Instantiate(dir.Find("Act06").gameObject,dir,false);c.name="Act07";
     var r=Object.Instantiate(dir.Find("Ruler06").gameObject,dir,false);r.name="Ruler07";
   }
   var act=new[]{-714,-351,-91,124,363,578,780};
   for(int i=1;i<=7;i++){
     string n=i.ToString("00");SizeAt(F("CityMap/Districts/Act"+n),act[i-1],-333,i==3?108:120,34);Txt("CityMap/Districts/Act"+n,"第 "+n+" 关");
     SizeAt(F("CityMap/Districts/Ruler"+n),act[i-1],-357,i==3?92:111,2);
   }
   SizeAt(F("CityMap/Districts/Tide"),-99,-273,189,38);SizeAt(F("CityMap/Districts/Sky"),-93,266,184,40);
   SizeAt(F("CityMap/Districts/Join"),574,98,161,42);Txt("CityMap/Districts/Join","双线汇合");
   SevenWave(5,true,"AirSignalTide");SevenWave(6,false,"AirSignalSky");
 }
 static void SevenWave(int target,bool tide,string key){
   // Runtime may sample these in place of the earlier 13-location pulse.
   Track(key,true);period=1.34f;var a=SevenStops[4];var b=SevenStops[target];
   for(int j=1;j<=3;j++){
     string p="Pulse"+j;float lag=(j-1)*.077f;
     Alpha(p,0,0,lag+.03f,0,lag+.16f,.88f,lag+.57f,.91f,lag+.75f,0,1.34f,0);
     Pose(p,0,a.x,-a.y,.26f,0,0,0,(lag+.29f)/period,Mathf.Lerp(a.x,b.x,.4f),-a.y,.58f,0,0,0,(lag+.51f)/period,Mathf.Lerp(a.x,b.x,.62f),-b.y,.75f,0,0,0,(lag+.75f)/period,b.x,-b.y,.68f,0,0,0,1,b.x,-b.y,.68f,0,0,0);
   }
   var root=F("CityMap/Signals/"+(tide?"Tide":"Sky"));var animator=root.GetComponent<Animator>();
   var file=U+"Motion/"+key+".controller";
   var ctl=AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(file);
   if(!ctl)ctl=UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(file,take);
   animator.runtimeAnimatorController=ctl;
 }
 static void SevenPages(){
   var p=F("TourCrate");var ninth=Object.Instantiate(F("TourCrate/Slot8").gameObject,p,false);ninth.name="Slot9";
   ninth.transform.SetSiblingIndex(F("TourCrate/Slot8").GetSiblingIndex()+1); ninth.SetActive(false);
   Txt("TourCrate/Slot9/Name","街垒");Txt("TourCrate/Slot9/Tag","横飞撞击");Paint(F("TourCrate/Slot9/Icon"),"Disc21");
   for(int i=0;i<9;i++){
     string k="TourCrate/Slot"+(i+1);var t=F(k);SizeAt(t,-585+(i%3)*583,-274+(i/3)*176,548,162);
     SizeAt(F(k+"/Mark"),0,0,550,173);SizeAt(F(k+"/Icon"),-190,0,115,115);
     SizeAt(F(k+"/Name"),38,-40,308,55);SizeAt(F(k+"/Tag"),38,13,308,52);
     SizeAt(F(k+"/Rare"),154,57,142,36);SizeAt(F(k+"/Mark/Tick"),135,-50,91,14);
   }
   SizeAt(F("TourCrate/Detail"),0,334,1805,146);SizeAt(F("TourCrate/Detail/Effect"),297,-35,1064,64); SizeAt(F("TourCrate/Back"),-685,452,294,72);
   p=F("TourResult/History");var last=Object.Instantiate(F("TourResult/History/Stop8").gameObject,p,false);last.name="Stop9";last.SetActive(false);last.transform.SetSiblingIndex(F("TourResult/History/Stop8").GetSiblingIndex()+1);
   for(int i=0;i<9;i++){
     string path="TourResult/History/Stop"+(i+1);SizeAt(F(path),-266+(i%3)*282,-18+(i/3)*68,283,62);
     SizeAt(F(path+"/Label"),0,0,243,51);Type(F(path+"/Label"),28);
   }
   Txt("TourResult/History/Stop9/Label","09   天穹总台");
   SizeAt(F("TourResult/History/Records"),12,194,835,55);Type(F("TourResult/History/Records"),28);
   SizeAt(F("TourResult/History/Progress"),12,243,835,43);Txt("TourResult/History/Progress","7 / 7 关   ·   到访 9 / 15 地点");
   Txt("Pause/TourNav/Progress","第 05 / 07 关    ·    泄洪音闸");
 }
}


