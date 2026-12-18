using System;
using System.Linq;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 static void PublicRelay(){
   var p=Sheet("TourRelay",false);
   var veil=Group(Stretch(N(p,"Curtain",0,0,0,0)),0);
   Stretch(I(veil,"Ink","Stock",0,0,0,0));
   var rip=Group(I(veil,"Slash","Frequency",0,0,2300,1700,9, "C0D9FF90"));
   var q=Group(N(p,"Console",126,-422,860,612));
   Group(I(q,"Rear","Orbit",0,0,780,780,0,"93B3F5"));
   Group(I(q,"TideWing","TourWingTide",-225,0,360,144));
   Group(I(q,"SkyWing","TourWingSky",225,0,360,144));
   Group(I(q,"Shell","TourBoard",0,0,641,427));
   Group(I(q,"Disc","Platter",0,0,338,338));
   Group(I(q,"Center","TourPhones",0,0,217,217));
   Group(I(q,"TideSignal","TourPin05",-222,0,100,100));
   Group(I(q,"SkySignal","TourPin06",222,0,100,100));
   Group(I(q,"Pointer","Needle",184,-161,176,183,18));
   TourAnimator(p);
   // Ordered above both page faces and the previous transition. Runtime activates a single relay.
   p.SetAsLastSibling();
 }
 // Transforms are expressed at start, approach, full eclipse, reveal, settle and end.
 static void PublicCross(string id,float sec,int source,int dest,int route=0){
   // dock 0 = title, 1 / 2 = headliners, 3..5 = draft cards, 6 = city, 7 = pause/outside map
   Vector2[] pos={new Vector2(496,25),new Vector2(-593,55),new Vector2(596,55),new Vector2(-596,142),new Vector2(0,142),new Vector2(596,142),new Vector2(141,420),new Vector2(524,30),new Vector2(-516,12)};
   float[] scale={.83f,.56f,.56f,.48f,.48f,.48f,.33f,.82f,.80f};
   float d=route!=0?route:pos[dest].x>=pos[source].x?1:-1;
   var a=pos[source];var b=pos[dest];
   Track(id);period=sec;
   Alpha("Curtain",0,0,sec*.125f,0,sec*.365f,1,sec*.61f,1,sec*.92f,0,sec,0);
   Pose("Curtain/Slash",0,-1080*d,-310,1.4f,16,46*d,10,.34f,115*d,14,1.12f,-8,12*d,-2*d,.6f,225*d,-15,1.15f,15,-8*d,0,1,1280*d,451,1.6f,-14,-49*d,-17*d);
   Pose("Console",0,a.x,a.y,scale[source],0,0,0,.20f,a.x*.7f+14*d,a.y*.81f+6,.64f,-23,42*d,-12*d,.40f,70*d,17,1.02f,9,63*d,12*d,.56f,-32*d,43,.87f,16,-37*d,-8*d,.79f,b.x*.89f,b.y*.92f,scale[dest]*1.26f,-19,-18*d,4*d,1,b.x,b.y,scale[dest],0,0,0);
   Pose("Console/Rear",0,0,0,.70f,0,0,0,.31f,-97*d,8,1.19f,-34,3,-52*d,.73f,86*d,19,.88f,21,-7,75*d,1,0,0,.72f,0,0,123*d);
   Alpha("Console/Rear",0,.57f,sec*.29f,.89f,sec*.72f,.79f,sec,.52f);
   bool mapA=source==6,mapB=dest==6;
   foreach(int dt in new[]{-1,1}){
     var k=dt<0?"TideWing":"SkyWing";string signal=dt<0?"TideSignal":"SkySignal";
     float stage=dt==d?1:.72f, openA=mapA?1:.32f,openB=mapB?1:.32f;
     Pose("Console/"+k,0,dt*(145+93*openA),0,openA,0,0,0,.23f,dt*105,-32*dt,.43f,-32,65*dt,-13*dt,.48f,dt*293,15*dt,stage,19,17*dt,15*dt,.77f,dt*375,45*dt,stage,10,-12*dt,-6*dt,1,dt*(145+93*openB),0,openB,0,0,0);
     Alpha("Console/"+k,0,mapA?1:0,sec*.22f,.12f,sec*.52f,1,sec*.78f,1,sec,mapB?1:0);
     Pose("Console/"+signal,0,dt*271,0,.77f,0,0,0,.44f,dt*168,-39,.58f,12,42*dt,0,.76f,dt*394,29*dt,1.28f,-12,29*dt,3*dt,1,dt*310,0,.82f,0,0,0);
     Alpha("Console/"+signal,0,mapA?1:0,sec*.49f,0,sec*.67f,1,sec,mapB?1:0);
   }
   Pose("Console/Shell",0,0,0,.77f,0,0,0,.24f,-29*d,-8,.86f,-21,42*d,9,.61f,69*d,-26,.91f,32,-29*d,-9,1,0,0,.77f,0,0,0);
   Pose("Console/Disc",0,0,0,1,0,0,0,.26f,14*d,6,1.11f,12,-19*d,-32*d,.50f,-7*d,10,1.22f,-12,-34*d,36*d,.73f,14*d,-9,1.13f,8,18*d,65*d,1,0,0,1,0,0,90*d);
   Pose("Console/Center",0,0,0,1,0,0,0,.28f,14*d,6,1.11f,12,-19*d,-32*d,.50f,-7*d,10,1.22f,-12,-34*d,36*d,.73f,14*d,-9,1.13f,8,18*d,65*d,1,0,0,1,0,0,90*d);
   Alpha("Console/Center",0,1,sec,1);
   Pose("Console/Pointer",0,126,114,.62f,0,0,-22,.25f,105,103,.52f,-9,66*d,-38,.54f,149,118,.86f,8,11*d,15,.81f,133,81,.73f,-17,-12*d,-2,1,123,100,.62f,0,0,-22);
 }
 static void PublicCastMotion(){
   foreach(bool m in new[]{false,true}){
     Track(m?"TourCastMio":"TourCastApai");period=.30f;
     foreach(int j in new[]{0,1}){
       bool k=j==1,live=k==m;float d=k?1:-1;string n=k?"Mio":"Apai";
       Pose(n+"/Plaque",0,d*144,38,live?.83f:1.02f,0,live?-33*d:9*d,-3*d,.39f,d*(live?110:161),live?61:37,live?1.13f:.91f,live?-15:10,live?25*d:-23*d,live?8*d:-5*d,1,d*(live?138:153),live?48:34,live?1.04f:.94f,0,live?0:-20*d,-3*d);
       Pose(n+"/Gates/Far",0,d*101,93,.76f,-19,48*d,0,.56f,d*202,136,1.17f,-11,-7*d,-15*d,1,d*(live?170:102),live?126:90,live?1:.72f,0,live?0:43*d,-12*d);
       Pose(n+"/Gates/Near",0,-d*94,-113,.82f,6,-37*d,d*10,.50f,-d*158,-163,1.1f,12,14*d,14*d,1,-d*(live?117:85),live?-137:-106,live?1:.72f,0,live?0:-32*d,12*d);
       Angle(n+"/Plaque/Station",false,0,live?-16*d:5*d,.18f,live?10*d:0,.3f,0);
     }
   }
 }
 static void TourMarkMotor(T t,string key,bool loop=false){
   var path=U+"Motion/"+key+".controller";
   var ac=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
   if(!ac)ac=AnimatorController.CreateAnimatorControllerAtPath(path);
   if(ac.layers.Length==0)ac.AddLayer("Base Layer");
   var state=ac.layers[0].stateMachine.defaultState;
   if(!state)state=ac.layers[0].stateMachine.AddState(key);
   state.motion=take;ac.layers[0].stateMachine.defaultState=state;
   EditorUtility.SetDirty(state);EditorUtility.SetDirty(ac.layers[0].stateMachine);EditorUtility.SetDirty(ac);
   TourAnimator(t);var an=t.GetComponent<Animator>();an.runtimeAnimatorController=ac;an.updateMode=AnimatorUpdateMode.UnscaledTime;an.cullingMode=AnimatorCullingMode.AlwaysAnimate;
 }
 public static void RepairTourBanks(){
   foreach(string n in new[]{"TourMapFocus","TourChoice","TourOFull","TourCrateFocus"}){
     string path=U+"Motion/"+n;var ac=AssetDatabase.LoadAssetAtPath<AnimatorController>(path+".controller");
     if(ac.layers.Length==0)ac.AddLayer("Base Layer");
     var sm=ac.layers[0].stateMachine;var st=sm.defaultState;
     if(!st)st=sm.AddState(n);
     st.motion=AssetDatabase.LoadAssetAtPath<AnimationClip>(path+".anim");sm.defaultState=st;
     EditorUtility.SetDirty(sm);EditorUtility.SetDirty(st);EditorUtility.SetDirty(ac);
   }
   AssetDatabase.SaveAssets();
 }
 static void PublicSignals(){
   Track("TourMapFocus");Scl("Tick",0,.56f,.075f,1.17f,.18f,1);X("Tick",0,-72,.084f,-50,.18f,-59);
   foreach(var k in Sites){var mark=F("CityMap/Nodes/"+k+"/Mark");I(mark,"Tick","Meter",-59,-36,54,12,9);TourMarkMotor(mark,"TourMapFocus");}
   Track("TourChoice");Scl("Strobe",0,.65f,.078f,1.1f,.18f,1);Angle("Strobe",false,0,29,.08f,-8,.18f,4);
   foreach(var n in new[]{"Title/TourNav/Continue","Title/TourNav/Start","Title/TourNav/Map","Title/TourNav/Moves","Title/TourNav/Quit","ConfirmNew/Cancel","ConfirmNew/Replace","Pause/TourNav/Resume","Pause/TourNav/Moves","Pause/TourNav/Records","Pause/TourNav/Map","Pause/TourNav/Restart","Pause/TourNav/Title","TourResult/Restart","TourResult/Map","TourResult/Records","TourResult/Title","TourMoves/Apai","TourMoves/Mio","Cast/Apai","Cast/Mio"}){
     var z=F(n+"/Mark");I(z,"Strobe",n.EndsWith("Mio")||n.EndsWith("Replace")?"TourWingSky":"Meter",n.StartsWith("Cast/")?309:138,n.StartsWith("Cast/")?-271:-19,n.StartsWith("Cast/")?102:62,18);TourMarkMotor(z,"TourChoice");
   }
   Track("TourOFull",true);period=1.12f;
   Pose("Wing",0,119,-42,.97f,0,-12,2,.18f,119,-43,1.02f,0,6,-2,.38f,119,-42,1,0,0,2,1,119,-42,.97f,0,-12,2);
   Alpha("Spark",0,.33f,.15f,1,.31f,.53f,1.12f,.33f);
   TourMarkMotor(F("HUD/Overdrive/Ready"),"TourOFull",true);
   Track("TourRebroadcast");period=1.46f;
   Alpha("",0,0,.08f,1,1.12f,1,1.46f,0);
   Pose("Wing",0,-482,43,.56f,28,72,9,.145f,-243,7,1.18f,-8,23,-5,.32f,-200,0,1,0,0,0,.81f,-200,0,1,0,0,0,1,195,62,.95f,13,-52,-14);
   Pose("Disc",0,600,61,.56f,14,-49,0,.25f,196,16,1.14f,5,17,-49,.43f,226,13,1,0,0,-82,1,529,21,.7f,-26,-52,-172);
   Scl("Card",0,.55f,.17f,1.04f,.35f,1,1.46f,1);
   Track("TourResultWin");period=1.43f;
   Pose("Pressing/Disc",0,-290,141,.68f,19,72,81,.31f,-35,46,.95f,-11,26,27,.57f,0,24,1.04f,0,-11,-14,1,0,24,1,0,0,0);
   Pose("Pressing/Label",0,78,22,.36f,37,-87,-59,.22f,72,21,.61f,-19,-65,-38,.46f,-3,22,1.13f,6,8,4,1,-3,22,1,0,0,5);
   Scl("Pressing/Rank",0,.44f,.52f,.44f,.71f,1.16f,.88f,1,1.43f,1);
   for(int j=1;j<=8;j++){var o="History/Stop"+j;Group(F("TourResult/"+o));float delay=.21f+j*.063f;float x=j<=4?-238:234;Alpha(o,0,0,delay,0,delay+.16f,1,1.43f,1);X(o,0,x+52,delay,x+52,delay+.24f,x,1.43f,x);}
 }
 public static void PublicUI(){
   Import();
   var file=U+"BackbeatUI.prefab";var src=PrefabUtility.LoadPrefabContents(file);root=(T)src.transform;
   try{
     if(root.Find("TourRelay"))throw new Exception("Requires the untouched third-edition prefab.");
     PublicTitle();PublicCast();PublicMap();PublicRare();PublicManual();PublicCrate();PublicHeaders();PublicHUD();PublicRelay();PublicPolish();
     foreach(string n in new[]{"Wipe","Relay","TourRelay"})F(n).SetAsLastSibling();
     PublicCastMotion();PublicSignals();PublicLocalMotion();PublicPortraits();
     PublicCross("TourTitleCast",.82f,0,1);
     PublicCross("TourTitleCastMio",.82f,0,2);
     PublicCross("TourCastApaiDeal",.76f,1,3);PublicCross("TourCastMioDeal",.76f,2,3);
     foreach(int j in Enumerable.Range(1,3)){
       PublicCross("TourDraft"+j+"Tide",.68f,j+2,6,-1);
       PublicCross("TourDraft"+j+"Sky",.68f,j+2,6,1);
     }
     PublicCross("TourTitleMap",.69f,0,6);PublicCross("TourPauseMap",.64f,7,6);
     PublicCross("TourFightMap",.68f,7,6);PublicCross("TourResultMap",.74f,8,6);
     if(!PrefabUtility.SaveAsPrefabAsset(src,file))throw new Exception("Tour prefab save failed");AssetDatabase.SaveAssets();
     Debug.Log("PUBLIC UI SAVED "+Links.Length+" edges "+Sites.Length+" nodes "+src.GetComponentsInChildren<Transform>(true).Length+" transforms");
   }finally {PrefabUtility.UnloadPrefabContents(src);}
 }
}
