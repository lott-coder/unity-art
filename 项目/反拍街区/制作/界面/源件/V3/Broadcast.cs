using UnityEngine;
using UnityEditor;
using System;
using System.Collections.Generic;
using System.Linq;
using T=UnityEngine.RectTransform;
public static partial class Studio{
 // Sheet coordinates use +Y up. A clip owns every moving property, even if that part folds away.
 class DeckState {
  public float x,y,z,s,pitch,yaw,wings,lift,shade,sweep,phase,pocket,top,radio,face,disc,brand,flash,spin,glow,strip,peak,rail,trail,echo,point,dir,aim,lean;
  public int tag=-1;public string badge="";
  public DeckState(float x,float y,float scale,string badge,float turn=0){this.x=x;this.y=y;s=scale;this.badge=badge;phase=turn;face=1;glow=1;}
  public DeckState Copy(){return (DeckState)MemberwiseClone();}
 }
 static DeckState State(string page,int i){
  DeckState v;
  switch(page){
   case "Title":{
    v=new DeckState(420,15,.991f,new[]{"Start","Keys","Off"}[i],i*45);
    v.z=new[]{3,-7,9}[i];v.tag=i;v.strip=1;v.shade=i==2?1:0;v.top=i==1?1:0;v.lift=i==2?.7f:0;
    v.wings=i==1?.42f:0;v.pocket=i==1?.47f:0;v.radio=i==0?1:0;v.face=i==0?0:1;
    v.peak=0;v.flash=i==1?1:0;v.spin=i==2?5:i==0?0:-8;v.glow=i==2?.45f:1;
    v.s=i==0?.992f:i==1?.91f:.877f;v.yaw=i==0?0:i==1?15:-18;v.pitch=i==2?12:0;break;
   }
   case "Pause":{
    v=new DeckState(456,277,.474f,new[]{"Start","Keys","Crate","Rewind","Home"}[i],-i*54);
    v.z=new[]{-7,11,-2,9,-8}[i];v.strip=1;v.tag=i+3;v.peak=i==1?0:1;v.wings=new[]{.61f,.26f,.2f,.83f,.51f}[i];
    v.pocket=i==2?1:0;v.top=i==1?1:0;v.shade=i==3?1:0;v.flash=i==4?1:0;
    v.disc=i==2?1:0;v.face=i==2?0:1;v.radio=0;v.yaw=new[]{-12,14,-19,13,0}[i];
    v.pitch=i==3?13:-3;v.spin=i==3?-18:2;v.lean=i==3?16:0;break;
   }
   case "Draft":v=new DeckState((i-1)*596,167,.393f,"",new[]{-24,8,42}[i]);v.disc=1;v.face=0;v.spin=9;v.glow=0;break;
   case "Route":v=new DeckState(33,423,.217f,"",i==0?-20:30);v.wings=1;v.face=0;v.disc=1;v.yaw=i==0?-14:14;v.z=i==0?7:-7;v.point=1;v.dir=i==0?1:-1;v.aim=i==0?33:147;v.spin=0;break;
   case "Moves":v=new DeckState(422,431,.202f,i==0?"Keys":new[]{"Keys","Start","Keys","Rewind","Home"}[i],i*43);v.wings=.8f;v.top=1;v.z=-4;v.peak=1;v.lean=i==0?8:i*3;v.pitch=i*3;v.yaw=i==0?5:i*5-9;break;
   case "Collection":v=new DeckState(422,429,.215f,"Crate",i*58);v.face=0;v.disc=1;v.pocket=1;v.wings=.7f;v.z=5;v.spin=i*5-5;v.lean=-11;v.yaw=8;break;
   case "Result":v=new DeckState(i==0?-716:716,-382,.30f,i==0?"Rewind":"Home",i==0?-33:48);v.wings=.46f;v.z=i==0?-9:8;v.yaw=i==0?13:-13;v.brand=1;v.lean=i==0?10:-10;break;
   default:throw new Exception(page);
  }
  return v;
 }
 static void Score(){
  foreach(var set in selectable)for(int j=0;j<set.Length-1;j++)Browse(set[0],j);
  IntroRelay();
  Bridge("Launch","Title",0,"Draft",0,1.5f,0);
  Bridge("Manual","Title",1,"Moves",0,.60f,1);
  Bridge("Guide","Pause",1,"Moves",0,.60f,2);
  Bridge("Crate","Pause",2,"Collection",0,.60f,3);
  for(int i=0;i<3;i++){Bridge("Fork"+i,"Draft",i,"Route",0,.64f,4);Bridge("Fork"+i+"B","Draft",i,"Route",1,.64f,4);}
  Bridge("Encore","Result",0,"Draft",0,.64f,5);Bridge("Return","Result",1,"Title",0,.64f,6);
  Bridge("Reset","Pause",3,"Draft",0,.64f,5);Bridge("Retune","Pause",4,"Title",0,.64f,6);
 }
 static void Browse(string page,int i){
  var v=State(page,i);var a=v.Copy();var b=v.Copy();var d=v.Copy();var f=v.Copy();
  float sign=(i%2==0?1:-1);float len=page=="Draft"?.15f:page=="Route"?.19f:page=="Pause"?.255f:page=="Title"?.29f:.22f;
  bool big=page=="Title"||page=="Pause";
  a.s*=big?.93f:.91f;a.yaw*=.22f;a.pitch=0;a.z*=.16f;a.wings*=.37f;a.pocket*=.45f;a.phase-=sign*37;a.strip=0;a.peak*=.42f;
  b.phase+=sign*14;b.wings=Math.Min(1,v.wings*1.06f);b.s*=1.045f;b.peak*=1.23f;b.y+=big?6:2;b.echo=1;b.lean-=sign*9;
  d.phase-=sign*3;d.s*=.987f;d.wings*=.92f;d.pitch-=5;d.z+=sign*3;
  if(page=="Title"||page=="Pause"){
   a.spin=v.spin-sign*24;a.shade*=.13f;a.lift=0;a.top=0;a.radio*=.9f;a.sweep=-15;
   b.sweep=7;b.lift=v.lift+.15f;b.shade=v.shade*1.18f;b.top=v.top*1.14f;b.pocket=v.pocket*1.12f;
   if(v.badge=="Off"){a.z=-7;b.pitch=26;b.peak=.25f;b.shade=1.65f;b.s*=.9f;d.shade=.88f;}
   if(v.badge=="Start"){b.spin=8;b.yaw=-16;b.flash=1;d.s*=1.027f;}
   if(v.badge=="Keys"){a.face=1;a.yaw=-24;b.spin=15;b.yaw=18;b.lean=-5;b.flash=1;b.trail=0;}
   if(v.badge=="Rewind"){a.phase=v.phase+145;b.phase=v.phase+44;b.yaw=-27;b.lean=30;b.wings=1;}
   if(v.badge=="Crate"){a.pitch=33;a.spin=-59;b.pocket=1.18f;b.yaw=8;b.z=12;}
   if(v.badge=="Home"){a.z=-20;b.glow=1;b.wings=.87f;b.flash=1;b.peak=1.45f;}
  }else if(page=="Draft"){
   a.y-=14;a.spin=0;a.s*=.97f;a.yaw=-10+10*i;b.s=v.s*1.019f;b.y+=1;b.glow=1;d.glow=.55f;d.s=v.s;
  }else if(page=="Route"){
   a.dir=v.dir*.3f;a.point=.35f;a.z=-v.z;a.aim=v.aim-21*sign;b.z=v.z*1.55f;b.aim+=sign*10;b.lean=sign*12;
  }else if(page=="Collection"){a.spin=-51;a.pitch=24;b.pocket=1.22f;b.yaw=-13;b.spin+=14;}
  else if(page=="Moves"){a.yaw=-31;b.lean=-10;b.wings=1;b.peak=1.27f;}
  else {a.phase+=i==0?128:-66;b.lean=i==0?22:-22;b.wings=.72f;b.peak=i;}
  Compose("Radio"+page+i,len,(0,a),(.36f,b),(.72f,d),(1,f));
 }
 static void IntroRelay(){
  var f=State("Title",0);var a=f.Copy();a.x=869;a.y=118;a.s=.2f;a.z=-46;a.yaw=-57;a.phase=-167;a.radio=0;a.strip=0;a.peak=0;a.glow=0;
  var b=a.Copy();b.s=.43f;b.x=737;b.y=-29;b.phase=-116;b.yaw=-45;
  var d=f.Copy();d.x=363;d.y=-20;d.s=1.033f;d.phase=19;d.z=11;d.yaw=19;d.peak=0;d.strip=0;d.radio=1;d.sweep=-41;d.wings=.27f;
  var e=f.Copy();e.s=.97f;e.yaw=-8;e.z=-4;e.strip=0;e.phase=-7;
  var g=f.Copy();g.strip=1;g.peak=1.24f;g.lean=-8;g.echo=.45f;
  Compose("RadioIntro",1.46f,(0,a),(.134f,b),(.309f,d),(.459f,e),(.60f,g),(.77f,f),(1,f));
  Alpha("Body",0,0,.12f,0,.22f,1,1.46f,1);
 }
 static void Bridge(string key,string start,int from,string end,int to,float length,int mode){
  DeckState a=State(start,from),f=State(end,to),b=a.Copy(),c=a.Copy(),d=f.Copy(),e=f.Copy();
  bool fork=mode==4,crate=mode==3,launch=mode==0,home=mode==6;
  float sign=mode==1||mode==2||mode==5?-1:1;
  b.x=a.x*.84f+39*sign;b.y=a.y*.72f-18;b.pitch=-26;b.yaw=sign*32;b.s*=1.12f;b.z-=sign*13;b.phase-=sign*34;
  b.wings*=.48f;b.strip=0;b.shade=0;b.top=0;
  c.x=launch?108:fork?(a.x*.28f-91):-91*sign;c.y=launch?-45:80;c.s=launch?.94f:fork?.66f:.71f;
  c.z=-sign*33;c.pitch=launch?37:-18;c.yaw=sign*46;c.glow=1;c.wings=crate?.5f:fork?.85f:.59f;c.lean=10;c.pocket=crate?1.28f:launch?.77f:0;
  c.top=1;c.shade=1;c.lift=1;c.radio=0;c.trail=0;c.peak=1;c.strip=0;c.phase=a.phase+sign*54;c.sweep=-15;c.rail=1;c.echo=.4f;
  d.x=launch?-155:fork?85:128*sign;d.y=launch?53:22;d.s=launch?.924f:fork?.745f:.81f;d.yaw=-sign*23;d.pitch=launch?-21:29;d.z=sign*14;
  d.phase=f.phase-sign*85;d.glow=1;d.top=1;d.shade=1;d.wings=fork?1:.8f;d.pocket=crate?1.21f:launch?.72f:0;d.strip=0;d.rail=1;d.peak=1.16f;d.brand=fork?0:1;d.lean=sign*11;d.spin-=sign*25;
  e.x=f.x*.915f;e.y=f.y*.86f;e.s*=1.21f;e.z+=sign*9;e.yaw=-sign*12;e.pitch=-12;e.lean=-sign*7;e.phase=f.phase+sign*17;e.glow=1;e.peak*=1.14f;
  if(fork){b.y=a.y-58;b.x=a.x*.89f;b.point=0;c.y=20;c.lean=12;c.wings=.7f;c.pocket=0;c.peak=0;c.spin=-28;c.trail=0;c.shade=0;c.top=0;c.rail=0;
    d.z=-3;d.aim=37;d.dir=.91f;d.peak=0;d.top=0;d.shade=0;d.rail=0;d.spin=8;e.y=342;e.wings=1;e.x=19;e.aim=27;if(to==1){d.dir=-.91f;d.aim=143;e.x=51;e.aim=153;}
  }else if(launch){
   b.radio=1;b.s=.97f;b.x=464;b.y=9;b.pitch=11;b.yaw=23;c.wings=.29f;c.face=0;c.radio=1;c.peak=0;c.trail=0;c.shade=0;c.top=0;c.rail=0;c.x=169;c.yaw=40;
   d.pitch=14;d.yaw=-35;d.z=-8;d.wings=.45f;d.rail=0;d.brand=0;d.peak=0;d.shade=0;d.top=0;d.x=-75;d.spin=-69;d.s=.986f;d.y=10;e.s=.568f;e.x=-402;e.y=128;e.z=-13;e.spin=24;e.pitch=-16;
  }else if(crate){c.spin=-70;d.spin=23;e.pocket=.91f;}
  else if(home){d.radio=1;d.wings=.32f;d.strip=0;e.s=.92f;e.strip=.32f;}
  if(!fork&&!launch&&!crate){c.trail=0;d.sweep=16;}
  // Keep the original handoff in both directions. Only the paper sleeve crosses behind the deck.
  Compose("Radio"+key,length,(0,a),(.155f,b),(.376f,c),(.598f,d),(.823f,e),(1,f));
  if(launch||mode==5||home){
   // A hinged face lifts off the disk, leaving the physical rim and the axis in full view.
   float t=length;string plate=launch?"Radio":a.badge;
   Alpha("Body/"+plate,0,1,.445f*t,1,.481f*t,0,t,0);
   Rotate("Body/"+plate,"y",0,0,.31f*t,0,.438f*t,-56,.482f*t,-89,.65f*t,0,t,0);
   if(home){
    Alpha("Body/Radio",0,0,.47f*t,0,.55f*t,1,t,1);
    Rotate("Body/Radio","y",0,0,.452f*t,88,.6f*t,-4,.74f*t,0,t,0);
    Alpha("Body/Brand",0,a.brand,.39f*t,0,t,0);
   }else{
    Alpha("Body/Disc",0,0,.499f*t,0,.56f*t,1,t,1);
    Rotate("Body/Disc","y",0,0,.49f*t,84,.63f*t,-12,.761f*t,0,t,0);
   }
   Alpha("Body/Peak",0,a.peak,.25f*t,0,t,0);
   Alpha("Body/Trail",0,0,.34f*t,0,.436f*t,1,.521f*t,1,.62f*t,0,t,0);
   X("Body/Trail",0,0,.33f*t,-741,.48f*t,-8,.646f*t,766,t,0);
   Y("Body/Trail",0,-210,.37f*t,-197,.48f*t,-14,.65f*t,93,t,-210);
   EditorUtility.SetDirty(take);
  }
 }
 static void Compose(string name,float duration,params (float tick,DeckState state)[] beats){
  Track(name);var list=new List<EditorCurveBinding>();var curves=new List<AnimationCurve>();
  void Channel(string path,Type type,string attr,Func<DeckState,float> value){
   float[] data=beats.Select(v=>value(v.state)).ToArray();bool still=data.All(v=>v==data[0]);
   var cv=new AnimationCurve();for(int j=0;j<beats.Length;j++){
    if(still&&j!=0&&j!=beats.Length-1)continue;
    cv.AddKey(new Keyframe(beats[j].tick*duration,data[j]));
   }
   for(int j=0;j<cv.length;j++){
    AnimationUtility.SetKeyLeftTangentMode(cv,j,AnimationUtility.TangentMode.ClampedAuto);
    AnimationUtility.SetKeyRightTangentMode(cv,j,AnimationUtility.TangentMode.ClampedAuto);
   }
   list.Add(EditorCurveBinding.FloatCurve(path==""?"Body":"Body/"+path,type,attr));curves.Add(cv);
  }
  void Ax(string s,Func<DeckState,float> v)=>Channel(s,typeof(T),"m_AnchoredPosition.x",v);
  void Ay(string s,Func<DeckState,float> v)=>Channel(s,typeof(T),"m_AnchoredPosition.y",v);
  void W(string s,Func<DeckState,float> v)=>Channel(s,typeof(CanvasGroup),"m_Alpha",v);
  void Az(string s,Func<DeckState,float> v)=>Channel(s,typeof(Transform),"localEulerAnglesRaw.z",v);
  void Zoom(string s,Func<DeckState,float> v){foreach(string axis in new[]{"x","y"})Channel(s,typeof(Transform),"m_LocalScale."+axis,v);}
  W("",v=>1);Ax("",v=>v.x);Ay("",v=>v.y);Az("",v=>v.z);Zoom("",v=>v.s);
  Channel("",typeof(Transform),"localEulerAnglesRaw.x",v=>v.pitch);Channel("",typeof(Transform),"localEulerAnglesRaw.y",v=>v.yaw);
  W("Burn",v=>v.trail);Az("Burn",v=>-9+v.lean);Az("Dial",v=>v.phase);Az("Signal",v=>-v.phase*.76f);W("Signal",v=>v.glow);Zoom("Signal",v=>1+v.echo*.086f);
  foreach(string side in new[]{"Left","Right"}){
   int k=side=="Left"?-1:1;
   Ax(side,v=>k*(243+v.wings*274)+(v.dir*-95));Ay(side,v=>v.lean*k*5);Az(side,v=>(k==1?180:0)+k*(1-v.wings)*38+v.lean);
   W(side,v=>Mathf.Clamp01(v.wings*3));W(side+"/Stripe",v=>Mathf.Clamp01((v.wings-.5f)*2));
   Zoom(side,v=>.58f+.42f*v.wings+.1f*v.dir*-k);
  }
  W("Pocket",v=>Mathf.Clamp01(v.pocket*2));Ax("Pocket",v=>-232*v.pocket);Ay("Pocket",v=>-31+v.pocket*23);Az("Pocket",v=>v.pocket*19);
  W("Disc",v=>v.disc);Az("Disc",v=>v.spin);Zoom("Disc",v=>1+.038f*v.echo);
  foreach(string symbol in signs){W(symbol,v=>v.badge==symbol?v.face:0);Az(symbol,v=>v.spin);Zoom(symbol,v=>.99f+.065f*v.echo);}
  W("Radio",v=>v.radio);Az("Radio",v=>v.sweep);Zoom("Radio",v=>1+.05f*v.echo);
  foreach(var n in new[]{"Keys","Off","Rewind","Home","Crate","Radio","Disc","Start"})Channel(n,typeof(Transform),"localEulerAnglesRaw.y",v=>0);
  W("North",v=>Mathf.Clamp01(v.top));Ay("North",v=>335-v.lift*73+v.lean);Az("North",v=>v.lean);
  W("South",v=>Mathf.Clamp01(v.shade));Ay("South",v=>-362+v.lift*58);Az("South",v=>180-v.lean);
  W("Brand",v=>v.brand);W("Peak",v=>Mathf.Clamp01(v.peak));Channel("Peak",typeof(Transform),"m_LocalScale.y",v=>.35f+.62f*v.peak);
  W("Pointer",v=>v.point);Ax("Pointer",v=>-v.dir*592);Ay("Pointer",v=>-246+v.lean);Az("Pointer",v=>v.aim);
  W("Rail",v=>v.rail);W("Tape",v=>v.strip);Ay("Tape",v=>-345+72*v.strip);Az("Tape",v=>6-v.z*.62f+v.lean*.4f);
  for(int j=0;j<decals.Length;j++){int k=j;W("Tape/Tag"+k,v=>v.tag==k?1:0);}
  W("Pips",v=>v.flash);Az("Pips",v=>15+v.lean);W("Trail",v=>v.trail);Ax("Trail",v=>v.sweep*13);Ay("Trail",v=>-210);
  AnimationUtility.SetEditorCurves(take,list.ToArray(),curves.ToArray()); EditorUtility.SetDirty(take);
 }
}




