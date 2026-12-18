using System;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using System.Linq;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 static void PublicPolish(){
   var map=F("CityMap");var d=F("CityMap/Districts");
   TourText(d,"Tide","≈  潮 汐 线",-20,-296,209,45,28,C,A.MiddleCenter);
   TourText(d,"Sky","⌁  天 际 线",-20,168,209,45,28,TA,A.MiddleCenter);
   TourText(d,"Join","四线汇合",535,28,164,38,21,P,A.MiddleCenter);
   var air=N(map,"Signals",0,0,1920,1080);air.SetSiblingIndex(F("CityMap/Nodes").GetSiblingIndex());
   foreach(bool tide in new[]{true,false}){
     string name=tide?"Tide":"Sky";var track=N(air,name,0,0,1920,1080);string co=tide?C:TA;
     for(int j=1;j<=3;j++)Group(I(track,"Pulse"+j,tide?"TourPin05":"TourPin06",0,0,38,38,0,co));
     TourOff(track);
   }
   var hold=TourPanel(map,"Pending",469,-428,426,88);
   I(hold,"Icon","Disc10",-162,1,67,67);
   TourText(hold,"Name","暂选  /  过载",35,-12,272,39,25,TA);
   TourText(hold,"State","未装入 · ESC 可改选",35,20,272,33,21,P);
   TourOff(hold);
   var p=F("TourResult");var x=F("TourResult/Pressing");var loss=Group(N(p,"Defeat",0,0,1920,1080));
   var hot=Group(I(loss,"Stamp","Fire",-569,-427,735,117,3));
   Group(TourText(loss,"Label","本次断播",-569,-428,622,93,64,INK,A.MiddleCenter));
   TourOff(loss);
   var n=TourText(F("TourCrate/Detail"),"PagingHint","← / →  逐张听盘",674,40,356,52,22,C,A.MiddleRight);TourOff(n);
   Btn(F("TourCrate"),"Previous","上页",495,457,false,208,59,25).gameObject.SetActive(false);
   Btn(F("TourCrate"),"Next","下页",740,457,false,208,59,25).gameObject.SetActive(false);
   foreach(var row in F("TourCrate").Cast<T>().Where(t=>t.name.StartsWith("Slot"))){
      var mark=F("TourCrate/"+row.name+"/Mark");I(mark,"Tick","Meter",132,-69,94,16,7);
   }
   var ov=F("HUD/Overdrive");var r=F("HUD/Overdrive/Ready");
   var chip=Group(I(ov,"Readout","TourWingSky",-43,61,311,62,1));
   TourText(chip,"Label","O  满槽可发动",1,-1,247,44,24,TA,A.MiddleCenter); TourOff(chip);
   var re=F("HUD/RelayBreak");foreach(T item in re)Group(item);
   foreach(string n0 in new[]{"ConfirmNew","TourMoves","TourCrate"})TourAnimator(F(n0));
 }
 static void PublicLocalMotion(){
   Track("TourCrateFocus");X("Tick",0,123,.095f,152,.18f,132);Scl("Tick",0,.48f,.086f,1.11f,.18f,1);
   for(int j=1;j<=8;j++)TourMarkMotor(F("TourCrate/Slot"+j+"/Mark"),"TourCrateFocus");
   MapPulse(true);MapPulse(false);
   Track("TourResultLoss");period=1.26f;
   Pose("Pressing/Disc",0,-184,32,1.04f,11,-48,68,.33f,31,20,1.01f,31,25,16,.61f,0,24,.98f,0,0,8,1,0,24,1,0,0,0);
   Scl("Pressing/Rank",0,.72f,.42f,.99f,.69f,1,.85f,1,1.26f,1);
   Pose("Defeat/Stamp",0,-777,430,.51f,-29,-51,26,.39f,-548,430,1.06f,4,5,-9,.68f,-569,427,1,0,0,3,1,-569,427,1,0,0,3);
   Alpha("Defeat/Label",0,0,.20f,0,.43f,1,1.26f,1);
   for(int j=1;j<=8;j++){var o="History/Stop"+j;float delay=.27f+j*.052f;float x=j<=4?-238:234;Alpha(o,0,0,delay,0,delay+.16f,1,1.26f,1);X(o,0,x+37,delay,x+37,delay+.19f,x,1.26f,x);}
   PublicCross("TourTitleMoves",.61f,0,7);
   PublicCross("TourPauseMoves",.60f,7,8);
   PublicCross("TourPauseCrate",.65f,7,8);
   PublicCross("TourResultCrate",.65f,8,7);
   PublicCross("TourTitleConfirm",.61f,0,7);
 }
 static void MapPulse(bool tide){
   string name=tide?"Tide":"Sky";Track("TourSignal"+name,true);period=1.38f;
   var a=SitePos[4];var b=SitePos[tide?5:6];
   for(int j=1;j<=3;j++){
     string part="Pulse"+j;float z=(j-1)*.07f, end=.70f+z;
     Alpha(part,0,0,z+.01f,0,z+.12f,.95f,end-.14f,.98f,end,0,period,0);
     Pose(part,0,a.x,-a.y,.53f,0,0,0,z/period,a.x,-a.y,.53f,0,0,0,(z+.31f)/period,Mathf.Lerp(a.x,b.x,.52f),-a.y,.98f,0,0,tide?-24:17,(z+.44f)/period,Mathf.Lerp(a.x,b.x,.72f),-b.y,1.06f,0,0,tide?27:-16,end/period,b.x,-b.y,.65f,0,0,0,1,b.x,-b.y,.65f,0,0,0);
   }
   TourMarkMotor(F("CityMap/Signals/"+name),"TourSignal"+name,true);
 }
 static void PublicPortraits(){
   foreach(string tag in new[]{"Apai","Mio"}){
     string prefix="Tour"+tag;var rootPortrait=F("Cast/"+tag+"/Plaque/Portrait");
     var all=System.IO.Directory.GetFiles(U+"Art",prefix+"??.png").OrderBy(p=>p,StringComparer.Ordinal).ToArray();
     if(all.Length<18)throw new Exception("Missing 96-frame select poses for "+tag);
     Track(prefix+"Portrait",true);
     var keys=all.Select(f=>new ObjectReferenceKeyframe{time=int.Parse(System.IO.Path.GetFileNameWithoutExtension(f).Substring(prefix.Length))/60f,value=S(System.IO.Path.GetFileNameWithoutExtension(f))}).ToList();
     keys.Add(new ObjectReferenceKeyframe{time=96/60f,value=keys[0].value});
     AnimationUtility.SetObjectReferenceCurve(take,EditorCurveBinding.PPtrCurve("Still",typeof(Image),"m_Sprite"),keys.ToArray());
     TourMarkMotor(rootPortrait,prefix+"Portrait");
   }
 }
}
