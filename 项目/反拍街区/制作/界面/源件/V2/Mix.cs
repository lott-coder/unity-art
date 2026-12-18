using UnityEngine;
using UnityEditor;
using System;
using System.Linq;
using T=UnityEngine.RectTransform;
public static partial class Studio{
 static void Rotate(string path,string axis,params float[] v)=>Curve(path,typeof(Transform),"localEulerAnglesRaw."+axis,false,v);
 static void Tilt(string path,params float[] f){
  for(int i=1;i<4;i++){
   float[] v=new float[f.Length/2];for(int k=0;k<f.Length;k+=4){v[k/2]=f[k];v[k/2+1]=f[k+i];}
   Rotate(path,new[]{"","x","y","z"}[i],v);
  }
 }
 static void FloatIn(string at,string path,float start,float span,float dx,float dy,float xx,float yy,float zz,float s=.8f){
  var t=F(at+"/"+path);Vector2 end=t.anchoredPosition;float r=t.localEulerAngles.z;if(r>180)r-=360;
  Alpha(path,0,0,start,0,start+span*.29f,1,start+span,1);
  X(path,0,end.x+dx,start,end.x+dx,start+span*.78f,end.x-dx*.031f,start+span,end.x);
  Y(path,0,end.y+dy,start,end.y+dy,start+span*.76f,end.y-dy*.036f,start+span,end.y);
  Scl(path,0,s,start,s,start+span*.71f,1.043f,start+span,1);
  Tilt(path,0,xx,yy,r+zz,start,xx,yy,r+zz,start+span*.8f,-xx*.035f,-yy*.035f,r-zz*.05f,start+span,0,0,r);
 }
 static void SecondMotion(){
   Track("Page");Alpha("",0,0,.058f,.82f,.125f,1,.16f,1);
   Track("Focus");Y("Icon",0,158,.071f,178,.12f,175);Scl("Icon",0,1,.085f,1.087f,.12f,1.06f);Angle("Icon",false,0,0,.12f,9);
   Track("Proc");Alpha("",0,0,.042f,1,.64f,1,.84f,0);Scl("",0,.85f,.081f,1.045f,.15f,1,.84f,1);
   Tilt("Icon",0,-31,66,-52,.13f,1,-3,6,.25f,0,0,0,.84f,0,0,0);
   X("Icon",0,-189,.11f,-134,.2f,-140,.84f,-140);
   Track("Go",true);
   X("Arrow",0,-5,.14f,12,.25f,0,.34f,9,.49f,-5,.8f,-5);Scl("Cue",0,1,.148f,1.13f,.31f,.97f,.49f,1,.8f,1);
   Angle("Cue",false,0,1,.15f,-6,.31f,5,.49f,1,.8f,1);
   Track("Intro");
   // TitleIdle owns the beat of Radio, Meter, Seal, Platter, and Blast.
   FloatIn("Title","Spray",.016f,.49f,365,-270,11,-39,15,.19f);
   Alpha("Platter",0,0,.12f,1);X("Platter",0,1380,.37f,370,.56f,420,1.46f,420);
   Scl("Platter",0,.26f,.35f,1.11f,.6f,1,1.46f,1);
   Alpha("Radio",0,0,.17f,0,.31f,1);X("Radio",0,980,.18f,856,.47f,340,.62f,398);
   Scl("Radio",0,.25f,.21f,.25f,.43f,1.18f,.63f,1);
   FloatIn("Title","Nameplate",.245f,.50f,-643,190,16,69,-17,1.43f);
   Alpha("Blast",0,0,.44f,0,.51f,1);
   Alpha("Seal",0,0,.5f,0,.59f,1);Scl("Seal",0,2.3f,.49f,2.3f,.64f,.81f,.74f,1);
   FloatIn("Title","Logo",.59f,.23f,-194,0,12,40,15);
   FloatIn("Title","Station",.61f,.24f,-133,0,10,36,-6);
   Alpha("Meter",0,0,.61f,0,.82f,1);
   int i=0;foreach(var item in new[]{"Start","Moves","Quit","Practice","Hint"}){
    FloatIn("Title",item,.65f+.083f*i,.32f,item=="Practice"?238:-175,-62,48,19,8,.73f);i++;
   }
   RecordMotion();Release();Crossings();
 }
 static void RecordMotion(){
   Track("Install");
   Alpha("Veil",0,0,.106f,.94f,.2f,1,1.14f,1);
   FloatIn("Acquire","Wall",.022f,.35f,-268,-209,-19,46,26,.7f);
   FloatIn("Acquire","Case",.014f,.35f,-777,176,42,-71,-27,1.22f);
   FloatIn("Acquire","Sheet",.059f,.28f,726,-139,7,75,19,.65f);
   Alpha("Icon",0,0,.033f,1);
   Tilt("Icon",0,-59,41,112,.172f,-29,-26,45,.293f,4,4,3,.362f,0,0,-9,.85f,0,0,-14,1.14f,0,0,-14);
   X("Icon",0,-43,.134f,-363,.276f,-488,.361f,-460,1.14f,-460);
   Y("Icon",0,-177,.132f,120,.288f,-9,.365f,13);
   Scl("Icon",0,.27f,.153f,1.23f,.29f,.949f,.36f,1.026f,.45f,1);
   Alpha("Orbit",0,0,.09f,0,.19f,1,.345f,1,.69f,.67f,1.14f,.67f);
   Scl("Orbit",0,.23f,.25f,1.18f,.45f,1);Angle("Orbit",true,0,0,1.14f,-127);
   Alpha("Flare",0,0,.276f,0,.293f,1,.403f,.9f,.68f,.17f,1.14f,.17f);
   Scl("Flare",0,.23f,.277f,.31f,.37f,1.14f,.69f,1);
   X("Needle",0,162,.16f,-45,.298f,-171,.37f,-160);Y("Needle",0,333,.19f,272,.298f,151,.37f,163);
   Tilt("Needle",0,42,-36,-59,.189f,11,0,-42,.295f,-6,2,11,.346f,0,0,1,.43f,0,0,6);
   Alpha("Needle",0,0,.128f,0,.196f,1);
   FloatIn("Acquire","Stamp",.294f,.26f,-88,-146,32,-36,-19,1.61f);
   foreach(var n in new[]{"Cap","Name","InputTape","Tag","Description","Rail","Before","Arrow"}){
    float t=n=="Name"?.117f:n=="Cap"?.081f:n=="Description"?.233f:n=="InputTape"||n=="Tag"?.17f:.24f;
    FloatIn("Acquire",n,t,.215f,196,31,9,-35,5);
   }
   int i=0;
   foreach(var n in new[]{"Level","Total","Damage","Bonus","HpSign","HP","Hint"}){
    FloatIn("Acquire",n,.353f+i*.027f,.205f,16,-65,-65,5,3,n=="Level"||n=="Damage"?1.47f:.86f);i++;
   }
 }
 static void Release(){
   foreach(bool won in new[]{true,false}){
    Track(won?"PressWin":"PressLoss");string p="Result/"+(won?"Victory":"Defeat");
    float g=won?1:-1;
    FloatIn(p,"Burst",.06f,.48f,-413,g*157,-16,g*27,18,.28f);
    FloatIn(p,"Backing",.09f,.48f,847,-165,21,-70,-8,.51f);
    Alpha("Platter",0,0,.094f,1);
    Tilt("Platter",0,67,-43,162,.18f,12,43,87,.4f,-4,-9,-10,.56f,0,0,0,1.5f,0,0,0);
    X("Platter",0,-1270,.31f,-443,.57f,-492);
    Y("Platter",0,g*385,.32f,51,.57f,78);
    Scl("Platter",0,.24f,.289f,1.32f,.48f,.97f,.58f,1);
    FloatIn(p,"LabelFace",.266f,.255f,-457,0,7,-53,-8);
    FloatIn(p,"Label",.325f,.378f,g*334,g*241,-28,48*g,g*-18,won?1.48f:.52f);
    FloatIn(p,"Track",.48f,.261f,306,26,0,-32,6);
    FloatIn(p,"Seal",.736f,.365f,-78,121,12,-29,-64,1.94f);
   }
   Track("Issue");
   foreach(var name in new[]{"Rank","PeakInk","Peak","ComboInk","Best","Unit"}){
    float t=name=="Rank"?.309f:name.StartsWith("Peak")?.42f:.508f;
    FloatIn("Result",name,t,.289f,-94,22,19,-29,9,name=="Rank"?1.81f:.66f);
   }
   FloatIn("Result","Route",.58f,.267f,316,40,-18,-36,6);
   FloatIn("Result","Crate",.653f,.276f,146,57,-12,22,4);
   for(int j=1;j<=4;j++)FloatIn("Result","Slot"+j,.657f+j*.055f,.253f,-112,-64,-47,68,-15,.41f);
   FloatIn("Result","Restart",.866f,.26f,-198,-79,-58,18,6);
   FloatIn("Result","Title",.911f,.26f,198,-79,-58,-18,-6);
   Alpha("Hint",0,0,.95f,0,1.089f,1,1.5f,1);
 }
}
