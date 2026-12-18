using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 static void ReelLayers(){
   var p=F("TourRelay");
   var a=Group(N(p,"CityReveal",0,0,1920,1080),0);a.SetSiblingIndex(1);
   for(int i=0;i<5;i++)Group(I(a,CityPaint[i],CityArt[i],0,0,1920,1080));
   var t=Group(N(a,"TideGlint",0,0,1920,1080));
   for(int j=0;j<5;j++)I(t,"Foil"+j,"Ramp",-240+j*205,124+j*12,238+j*42,2,j+3,"98FFE4");
   var s=Group(N(a,"SkyTrace",0,0,1920,1080));
   for(int j=0;j<6;j++)I(s,"Foil"+j,"Ramp",-285+j*190,37-j*21,200+j*36,3,j+4,"F5BB80");
   var c=Group(N(p,"RingReveal",0,0,1920,1080),0);c.SetSiblingIndex(2);
   Group(I(c,"Stage","ReelStage",0,0,1920,1080));
   Group(I(c,"Left","ReelDeckA",-456,261,853,360));
   Group(I(c,"Right","ReelDeckM",449,261,853,360));
   Group(I(c,"Grille","ReelRoof",0,125,2110,1187));
   var q=F("TourRelay/Console");
   var source=Group(I(q,"TitleFace","Platter",0,0,903,903),0);source.SetSiblingIndex(1);
   var record=Group(I(q,"RecordEdge","Orbit",0,0,851,851),0);record.SetSiblingIndex(1);
   var stamp=Group(I(q,"Groove","AirBeam",0,0,879,879),0);stamp.SetSiblingIndex(1);
 }
 static void Al(string n,params float[] x){var v=(float[])x.Clone();for(int i=0;i<v.Length;i+=2)v[i]*=period;Alpha(n,v);}
 static void PublicReel(string key,float sec,string type,Vector2 a,float sa,Vector2 b,float sb,int dir=1){
   Track(key);period=sec;bool map=type.EndsWith("map"), title=type=="titlemap"||type=="titlecast";
   bool route=type=="routemap",cast=!map&&type!="titlemap", inCast=cast&&!type.EndsWith("out"), outCast=cast&&!inCast;
   bool sea=dir<0;
   // Independent background cover and hero object. Page replacement occurs at 50% with stable matte.
   Al("Curtain",0,0,.10f,0,.28f,.64f,.42f,1,.55f,1,.83f,0,1,0);
   Al("Curtain/Slash",0,0,.32f,.20f,.51f,.09f,.61f,0,1,0);
   Pose("Curtain/Slash",0,700*dir,32,1.2f,25,37*dir,1,.40f,159*dir,-30,1.12f,12,-6*dir,-1,.66f,-259*dir,75,1.5f,6,31*dir,17,1,-1226*dir,303,1.5f,7,28*dir,16);
   Al("CityReveal",0,0,.20f,0,.38f,1,.58f,1,.89f,0,1,0);
   Al("RingReveal",0,0,.21f,0,.41f,1,.52f,1,.77f,0,1,0);
   if(!map)Al("CityReveal",0,0,1,0);if(map)Al("RingReveal",0,0,1,0);
   int d=dir;
   if(map){
     Pose("CityReveal/Far",0,333*d,116,1.63f,0,-19*d,5*d,.40f,103*d,39,1.30f,19,-17*d,3*d,.64f,29*d,16,1.09f,7,3*d,-1*d,1,0,0,1,0,0,0);
     Pose("CityReveal/Water",0,-411*d,-530,1.8f,53,-30*d,14*d,.40f,-160*d,-141,1.48f,32,-5*d,9*d,.65f,-36*d,-12,1.14f,16,9*d,-3*d,1,0,0,1,0,0,0);
     Pose("CityReveal/Blocks",0,629*d,-340,1.65f,-55,48*d,18*d,.44f,170*d,-43,1.32f,30,12*d,-5*d,.71f,15*d,-4,1.07f,8,-7*d,2*d,1,0,0,1,0,0,0);
     Pose("CityReveal/Landmarks",0,385*d,281,.96f,59,67*d,-13*d,.47f,106*d,75,1.43f,33,-9*d,8*d,.65f,-10*d,31,1.15f,8,-7*d,-4*d,.9f,0,0,1,0,0,0,1,0,0,1,0,0,0);
     Pose("CityReveal/Roof",0,979*d,210,1.74f,-62,39*d,-12*d,.43f,243*d,-270,1.56f,27,30*d,5*d,.62f,-79*d,-103,1.25f,17,-11*d,-9*d,1,0,0,1,0,0,0);
     Al("CityReveal/Water",0,0,.27f,.31f,.44f,1,1,1);Al("CityReveal/Blocks",0,0,.32f,.21f,.49f,1,1,1);
     Al("CityReveal/Landmarks",0,0,.36f,.20f,.55f,1,1,1);Al("CityReveal/Roof",0,0,.24f,.45f,.42f,.94f,.68f,.67f,.84f,.04f,1,0);
     string q=sea?"TideGlint":"SkyTrace",off=sea?"SkyTrace":"TideGlint";
     Al("CityReveal/"+off,0,0,1,0);Al("CityReveal/"+q,0,0,.33f,0,.47f,.82f,.59f,.50f,.76f,0,1,0);
     Pose("CityReveal/"+q,0,622*d,-176,.62f,27,-49*d,6*d,.43f,112*d,-89,1.08f,18,-13*d,-12*d,.62f,-223*d,71,1.38f,2,6*d,2*d,1,-1160*d,91,1.33f,2,26*d,9*d);
   }
   if(cast){
     Pose("RingReveal/Stage",0,266*d,-265,.86f,58,-42*d,0,.37f,95*d,4,1.29f,17,14*d,-4*d,.58f,19*d,8,1.06f,3,-6*d,1,1,0,0,1,0,0,0);
     Pose("RingReveal/Left",0,-1380,-90,.81f,38,-50,14,.41f,-401,-332,1.12f,-23,21,6,.59f,-450,-242,.96f,4,-8,1,1,-456,-261,1,0,0,0);
     Pose("RingReveal/Right",0,1136,105,.65f,-11,82,-31,.46f,589,-148,1.35f,27,-35,-17,.67f,444,-262,1.01f,1,7,4,1,449,-261,1,0,0,0);
     Pose("RingReveal/Grille",0,482*d,151,1.4f,13,-40*d,0,.44f,-182*d,-189,1.24f,-39,33*d,-10*d,.62f,-751*d,-465,1.48f,19,42*d,-5*d,1,-1444*d,-642,1.3f,39,59*d,8*d);
     Al("RingReveal/Grille",0,0,.20f,.24f,.43f,.73f,.64f,.20f,.74f,0,1,0);
     if(outCast)Al("RingReveal",0,0,.20f,.18f,.40f,.94f,.55f,.81f,.84f,0,1,0);
   }
   float settle=map?.88f:.87f;
   Pose("Console",0,a.x,a.y,sa,0,0,0,.125f,a.x*.86f-42*d,a.y+11,sa*.93f,-9,23*d,-9*d,.33f,186*d,81,1.12f,38,26*d,6*d,.49f,-42*d,25,1.16f,map?54:44,-41*d,-17*d,.68f,b.x*.68f+28*d,b.y*.57f,Mathf.Lerp(.68f,sb,.43f),map?27:17,19*d,-8*d,settle,b.x+5*d,b.y-7,sb*.98f,0,-5*d,3*d,1,b.x,b.y,sb,0,0,0);
   Al("Console",0,title||route||outCast?1:0,.12f,1,.90f,1,.985f,0,1,0);
   foreach(string n in new[]{"TideWing","SkyWing","TideSignal","SkySignal","Shell"})Al("Console/"+n,0,0,1,0);
   Al("Console/Rear",0,0,.26f,.28f,.41f,.42f,.73f,.11f,.90f,0,1,0);
   Pose("Console/Rear",0,0,0,.91f,0,0,0,.44f,-34*d,21,1.64f,15,29*d,-64*d,.73f,109*d,-41,1.55f,24,-10*d,-114*d,1,0,0,.89f,0,0,-161*d);
   Al("Console/TitleFace",0,title?1:0,.19f,title?1:0,.40f,0,1,0);
   Angle("Console/TitleFace",false,0,0,sec*.4f,-73*d,sec,-141*d);
   Al("Console/Groove",0,0,.17f,.41f,.41f,.75f,.69f,.16f,.79f,0,1,0);
   Pose("Console/Groove",0,0,0,.55f,0,0,0,.38f,70*d,28,1.28f,-9,17*d,-38*d,.71f,367*d,-26,1.41f,9,-25*d,-86*d,1,409*d,19,1.5f,39,-45*d,-160*d);
   Al("Console/RecordEdge",0,0,.17f,.34f,.41f,.65f,.66f,.48f,.85f,0,1,0);
   Pose("Console/RecordEdge",0,0,0,.57f,0,0,0,.31f,19*d,0,1.06f,0,11*d,-14*d,.52f,91*d,47,1.32f,22,-9*d,23*d,.79f,473*d,40,1.49f,38,24*d,80*d,1,708*d,40,1.5f,45,8*d,128*d);
   Al("Console/Disc",0,title?0:.95f,.20f,.88f,.47f,.91f,.80f,.66f,.95f,0,1,0);
   Pose("Console/Disc",0,0,0,route?.95f:1,0,0,0,.34f,0,0,1.49f,-8,-6*d,35*d,.56f,0,0,1.18f,0,0,84*d,.88f,0,0,.96f,0,0,115*d,1,0,0,.96f,0,0,115*d);
   Pose("Console/Center",0,0,0,route?1.36f:.78f,0,0,0,.29f,0,0,.91f,0,0,-11*d,.5f,0,0,1.21f,0,0,-45*d,.72f,0,0,1.02f,0,0,-113*d,.9f,0,0,1,0,0,-144*d,1,0,0,1,0,0,-144*d);
   Al("Console/Center",0,title?0:1,.15f,title?.17f:1,.29f,1,.95f,1,1,1);
   Pose("Console/Pointer",0,238*d,183,.59f,-24,54*d,d*38,.29f,179*d,133,1.12f,13,-8*d,-29*d,.44f,126*d,88,1.08f,0,0,-6*d,.62f,253*d,-31,.78f,43,30*d,39*d,.86f,463*d,-71,.48f,60,-29*d,29*d,1,570*d,-72,.48f,60,-29*d,28*d);
   Al("Console/Pointer",0,0,.10f,0,.26f,.95f,.52f,.96f,.63f,.32f,.72f,0,1,0);
 }
 static void CompileReel(){
   var title=new Vector2(420,15);var map=new Vector2(308,429);var cast0=new Vector2(-476,114);var cast1=new Vector2(477,114);
   var close=new Vector2(462,25);var card=new Vector2(-596,142);
   PublicReel("TourTitleMap",1.23f,"titlemap",title,1,map,.31f,-1);
   PublicReel("TourPauseMap",.90f,"map",new Vector2(510,20),.56f,map,.31f,1);
   PublicReel("TourFightMap",.82f,"map",new Vector2(-664,300),.48f,map,.31f,-1);
   PublicReel("TourResultMap",1.08f,"map",new Vector2(-518,12),.59f,map,.31f,1);
   for(int j=1;j<=3;j++)foreach(int d in new[]{-1,1})PublicReel("TourDraft"+j+(d<0?"Tide":"Sky"),1.06f,"routemap",new Vector2((j-2)*596,160),1,map,.31f,d);
   PublicReel("TourTitleCast",1.18f,"titlecast",title,1,cast0,.65f,-1);
   PublicReel("TourTitleCastMio",1.18f,"titlecast",title,1,cast1,.65f,1);
   PublicReel("ReelConfirmCastApai",1.06f,"confirmcast",close,.84f,cast0,.65f,-1);
   PublicReel("ReelConfirmCastMio",1.06f,"confirmcast",close,.84f,cast1,.65f,1);
   PublicReel("TourCastApaiDeal",.83f,"castout",cast0,.66f,card,.60f,-1);
   PublicReel("TourCastMioDeal",.87f,"castout",cast1,.66f,card,.60f,1);
   PublicReel("ReelCastApaiPractice",.76f,"castout",cast0,.66f,new Vector2(-714,375),.38f,-1);
   PublicReel("ReelCastMioPractice",.80f,"castout",cast1,.66f,new Vector2(-714,375),.38f,1);
 }
 // Keys already used by the running menu. Restore channels the old tracks never owned.
 static void GuardClassicRelay(){
   foreach(string n in new[]{"TourTitleMoves","TourPauseMoves","TourPauseCrate","TourResultCrate","TourTitleConfirm"}){
     take=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+n+".anim");
     float sec=take.length;
     foreach(string p in new[]{"CityReveal","RingReveal","Console/TitleFace","Console/RecordEdge","Console/Groove"})Alpha(p,0,0,sec,0);
     foreach(string p in new[]{"Curtain/Slash","Console","Console/Disc","Console/Pointer"})Alpha(p,0,1,sec,1);
     EditorUtility.SetDirty(take);
   }
 }
 public static void CityRework(){
   Import();string file=U+"BackbeatUI.prefab";var b=PrefabUtility.LoadPrefabContents(file);root=(T)b.transform;
   try{
     if(!root.Find("TourRelay")||root.Find("CityMap/Atlas"))throw new Exception("Requires untouched public-candidate baseline");
     PlaceCity();CastSetting();ReelLayers();CompileCast();CompileReel();GuardClassicRelay();
     if(!PrefabUtility.SaveAsPrefabAsset(b,file))throw new Exception("Couldn't save");AssetDatabase.SaveAssets();
     Debug.Log("CITY PRESS APPLIED");
   }finally{PrefabUtility.UnloadPrefabContents(b);}
 }
}
