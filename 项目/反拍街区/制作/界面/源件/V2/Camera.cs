using UnityEngine;
using UnityEditor;
using System;
using System.Linq;
public static partial class Studio {
 static float period;
 static void Cue(string n,float enter,float exit,float a=1){
  float fade=Math.Min(.085f,(exit-enter)*.20f);
  if(enter>=.001f)Alpha(n,0,0,enter*period,0,(enter+fade)*period,a,(exit-fade)*period,a,exit*period,0);
  else Alpha(n,0,0,fade*period,a,(exit-fade)*period,a,exit*period,0);
 }
 // x/y in canvas units, Euler pose and scale keyed independently throughout each crossing.
 static void Pose(string n,params float[] f){
  int k=f.Length/7;var x=new float[k*2];var y=new float[k*2];var s=new float[k*2];var a=new float[k*4];
  for(int j=0;j<k;j++){
   int i=j*7;
   x[j*2]=y[j*2]=s[j*2]=a[j*4]=f[i]*period;
   x[j*2+1]=f[i+1];y[j*2+1]=f[i+2];s[j*2+1]=f[i+3];
   a[j*4+1]=f[i+4];a[j*4+2]=f[i+5];a[j*4+3]=f[i+6];
  }
  X(n,x);Y(n,y);Scl(n,s);Tilt(n,a);
 }
 static void BindSpace(string name,float seconds){
  Track(name);period=seconds;
  Alpha("Curtain",0,0,seconds*(name=="Launch"?.01f:.10f),0,seconds*(name=="Launch"?.155f:.35f),1,seconds*.65f,1,seconds*.91f,0,seconds,0);
  foreach(var n in new[]{"Lines","LaneA","LaneB","Orbit","Sleeve","Reverse","Spinner","Sticker","Zip","Stub","Letter"})
   Alpha(n,0,0,seconds,0);
 }
 static void Stages(){
  Cue("Lines",.015f,.93f,.8f);
  Pose("Lines",0,1300,-500,1.1f,0,44,11,.4f,130,-77,1.37f,21,-8,-5,1,-1550,399,2.1f,-15,-45,-19);
  Cue("Orbit",.075f,.84f);
  Pose("Orbit",0,430,50,.2f,61,62,0,.35f,90,-30,.89f,18,-14,-63,.8f,-174,15,2.72f,11,27,-170);
 }
 static void Crossings(){
  BindSpace("Launch",1.50f);Stages();
  Cue("Sleeve",.12f,.502f);
  Pose("Sleeve",.12f,1370,90,.31f,46,-60,18,.30f,269,53,.91f,-8,21,11,.38f,80,1,1.03f,-11,14,5,.5f,-35,0,1.16f,22,89,-11);
  Cue("Reverse",.464f,.91f);
  Pose("Reverse",.46f,-17,0,1.16f,23,-91,-12,.58f,-213,-22,1.09f,-9,-13,-10,.66f,-382,-39,1.03f,7,9,-9,.88f,-1550,-849,1.86f,18,53,24);
  Cue("Spinner",0,.991f);
  Pose("Spinner",0,420,15,1.02f,0,0,0,.11f,488,49,.88f,19,27,36,.25f,235,25,1.12f,-11,-17,12,.41f,50,0,.89f,4,15,-75,.49f,27,0,1f,-18,73,-118,.63f,254,4,1.02f,12,-16,-189,.731f,301,16,1.085f,-11,-8,-216,.908f,31,149,.304f,16,13,-258,1,0,163,.29f,0,0,-271);
  Cue("Sticker",0,.492f);
  Pose("Sticker",0,398,26,1.04f,0,0,0,.103f,456,75,.87f,14,26,-9,.27f,201,22,1.02f,-7,-19,11,.392f,65,80,.74f,11,16,9,.489f,-85,10,.82f,-10,89,-13);
  Cue("Stub",.52f,.875f);
  Pose("Stub",.52f,-540,-509,.89f,-66,61,-23,.619f,-415,-24,.88f,15,7,12,.691f,-387,-38,.816f,7,3,8,.87f,-1635,-530,1.7f,14,58,26);
  Cue("Zip",.68f,.91f);Pose("Zip",.68f,-1420,-340,.5f,-52,29,-9,.801f,-57,-293,.97f,-9,16,13,.92f,1856,343,1.44f,17,-67,25);
  BindSpace("Fork",.64f);
  Cue("Lines",.007f,.91f);Pose("Lines",0,-1248,-375,1f,-31,-48,-13,.45f,56,-28,1.4f,0,0,0,.97f,1182,571,1.9f,31,53,11);
  foreach(bool left in new[]{true,false}){
   float d=left?-1:1;var n=left?"LaneA":"LaneB";
   Cue(n,left?.02f:.087f,1);
   Pose(n,0,d*1266,-419,1.9f,24,d*63,13*d,.28f,540*d,10,1.32f,-19,52*d,-9*d,.487f,d*421,13,.78f,7,d*44,-2*d,.655f,d*451,137,.61f,4,d*11,3*d,.924f,d*436,149,.563f,0,0,0,1,d*436,149,.563f,0,0,0);
  }
  Cue("Zip",.11f,.785f);Pose("Zip",.11f,-1323,-260,.57f,33,63,0,.45f,58,-20,.75f,-7,-12,-4,.79f,1856,421,1.73f,-34,-44,16);
  BindSpace("Turn",.60f);
  Cue("Lines",.025f,.90f);Pose("Lines",0,924,220,1.7f,27,-61,6,.43f,153,-15,1.5f,13,10,-9,.9f,-1060,-420,1.77f,-27,48,-13);
  Cue("Sleeve",0,.486f);Pose("Sleeve",0,587,97,.25f,-53,74,21,.245f,289,33,1.02f,9,33,11,.386f,61,31,1.48f,-12,-18,-7,.491f,-61,0,1.62f,-21,-90,-9);
  Cue("Reverse",.455f,.912f);Pose("Reverse",.455f,-14,0,1.64f,-21,89,-9,.623f,-356,-17,1.15f,-5,18,8,.91f,-1526,-163,1.6f,27,-52,-39);
  Cue("Stub",.174f,.803f);Pose("Stub",.17f,963,293,.58f,21,-69,-8,.33f,225,31,.96f,-17,21,5,.451f,-70,-18,.83f,4,-7,-11,.64f,-97,7,1.05f,3,-19,-7,.82f,-348,-887,2.28f,-54,-31,26);
  Cue("Spinner",.28f,.968f);Pose("Spinner",.28f,936,222,.385f,33,86,81,.465f,535,32,.96f,-12,19,25,.645f,418,21,.898f,18,-46,-49,.976f,1427,609,2.51f,36,-32,-128);
  foreach(var id in new[]{"Travel","Wipe"}){
  BindSpace(id,id=="Travel"?.64f:.40f);Stages();
  Cue("Spinner",0,1);Pose("Spinner",0,-1230,-400,.34f,52,-72,82,.385f,-103,26,1.19f,-8,17,25,.56f,17,-7,.98f,13,-8,-46,.993f,1570,773,2.73f,51,66,-128);
  Cue("Letter",.087f,.861f);
  Pose("Letter",0,-927,-539,1.68f,47,31,-17,.342f,13,18,1.081f,-6,-4,3,.519f,0,0,.94f,0,0,0,.84f,571,669,.37f,-66,-42,26);
  }
 }
}
