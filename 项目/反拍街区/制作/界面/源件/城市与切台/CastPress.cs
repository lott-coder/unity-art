using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio{
 static readonly string[] MainCast={"Apai","Mio"};
 static void CastSetting(){
   var stage=F("Cast");TourOff(F("Cast/CityBleed"));TourOff(F("Cast/Night"));
   var backdrop=I(stage,"Arena","ReelStage",0,0,1920,1080);backdrop.SetSiblingIndex(3);
   var l=I(stage,"LeftAmp","ReelRoof",-680,158,1120,632,0,"A9D6CF");l.SetSiblingIndex(4);
   var r=I(stage,"RightAmp","ReelRoof",650,177,1250,702,0,"BB9DC8");r.SetSiblingIndex(4);
   var stamp=TourText(stage,"Broadcast","双 人 擂 台  /  HEADLINERS",419,-411,560,63,31,"E8CFE4",A.MiddleRight);
   var sub=TourText(stage,"Bands","01  ×  02",0,-148,211,112,48,"9C8CA8",A.MiddleCenter);sub.SetSiblingIndex(4);
   foreach(string n in MainCast){
     bool m=n=="Mio";int d=m?1:-1;string col=m?TP:L;
     string q="Cast/"+n;var b=F(q);ClearImage(b);SizeAt(b,d*452,-18,831,684);
     var plaque=Group(F(q+"/Plaque"));SizeAt(plaque,0,0,660,504);ClearImage(plaque);
     var s=Group(F(q+"/Plaque/Station"));SizeAt(s,0,-74,434,434);s.GetComponent<CanvasGroup>().alpha=.84f;
     var dock=Group(I(plaque,"Deck",m?"ReelDeckM":"ReelDeckA",0,163,703,282));dock.SetAsFirstSibling();
     var shadow=Group(I(plaque,"Contact","Orbit",d*5,128,304,106,0,m?"FF8BCBA8":"A7EA7AB8"));shadow.SetSiblingIndex(1);
     SizeAt(F(q+"/Plaque/Portrait"),d*26,-64,514,514);SizeAt(F(q+"/Plaque/Portrait/Still"),0,0,514,514);
     var gates=F(q+"/Gates");SizeAt(gates,0,0,830,650);
     foreach(string k in new[]{"Far","Near"}){var t=Group((T)gates.Find(k));t.GetComponent<CanvasGroup>().alpha=0;}
     var mark=F(q+"/Mark");ClearImage(mark);var old=F(q+"/Mark/Strobe");SizeAt(old,d*265,248,94,11);
     var flash=I(mark,"LiveTag",m?"TourWingSky":"TourWingTide",d*179,165,155,56,-d*5);FlashTag(flash,m);
     var accent=I(mark,"Accent","Ramp",-d*50,172,284,4,0,col);
     var copy=Group(F(q+"/Copy"));SizeAt(copy,0,267,801,170);Paint(copy,"TourBoard",m?"FFE5FC":"EAFFF0");
     SizeAt(F(q+"/Copy/Sample"),0,-48,701,49);SizeAt(F(q+"/Copy/Beat"),0,0,701,44);SizeAt(F(q+"/Copy/Overdrive"),0,47,701,43);
     foreach(var nn in new[]{"Label","Role","Index"})Group(F(q+"/"+nn));
     var namePlate=I(b,"NameStrip","TourBoard",-d*238,129,385,111,m?-3:3,m?"FAC3ED":"DEFFD2");namePlate.SetSiblingIndex(b.childCount-2);
     SizeAt(F(q+"/Label"),-d*238,107,301,62);F(q+"/Label").GetComponent<Text>().color=Ink(col);
     SizeAt(F(q+"/Role"),-d*238,148,304,42);SizeAt(F(q+"/Index"),d*288,-184,153,115);F(q+"/Index").GetComponent<Text>().color=Ink(m?"AE719C":"6D9F61");
     copy.SetAsLastSibling();F(q+"/Label").SetAsLastSibling();F(q+"/Role").SetAsLastSibling();
   }
 }
 static void FlashTag(T p,bool m){Paint(p,"TourBoard",m?"FFCAA8":"BAFFD9");TourText(p,"Label","主麦",0,-1,121,42,23,m?TA:L,A.MiddleCenter);}
 static void CastStance(string name,bool mio,bool enter){
   float sec=enter?.57f:.23f;period=sec;Track(name);
   for(int j=0;j<2;j++){
     bool m=j==1,live=m==mio;int d=m?1:-1;string n=MainCast[j];
     float endx=live?-d*24:d*30, endy=live?17:31,endS=live?1.08f:.85f;
     float fromx=enter?d*(m?292:329):live?d*30:-d*24;
     float fromy=enter?(m?23:128):live?31:17;
     float froms=enter?(m?.70f:.73f):live?.85f:1.08f;
     float knee=enter?(m?.51f:.45f):.55f;
     Pose(n+"/Plaque",0,fromx,fromy,froms,enter?(m?-4:11):0,enter?-39*d:live?-17*d:0,enter?(m?9:-12):0,
       knee,live?endx-d*29:endx+d*24,live?(m?endy-4:endy-27):endy+7,live?endS*(m?1.045f:1.035f):endS*.96f,
       live?(m?4:12):0,live?d*6:-d*17,live?(m?-4:3):d*4,
       1,endx,endy,endS,0,live?0:-d*17,0);
     Alpha(n+"/Plaque",0,enter?.10f:live?.74f:1,sec*.29f,enter?.55f:live?.91f:.88f,sec*.62f,live?1:.74f,sec,live?1:.74f);
     Pose(n+"/Plaque/Deck",0,d*(enter?98:21),-178,enter?.76f:1,enter?32:0,d*22,0,knee,-d*11,-167,1.06f,live?-9:0,d*5,0,1,0,-163,1,0,0,0);
     var body=n+"/Plaque/Portrait";float planted=live?62:71;
     Pose(body,0,d*(enter?(m?-50:73):22),enter?(m?75:103):planted,enter?.84f:1,0,enter?-d*17:0,enter?(m?-7:11):0,
       enter?(m?.47f:.31f):.48f,d*(live?7:26),live?(m?81:107):78,live?1.035f:1,0,0,0,
       enter?(m?.75f:.65f):.77f,d*22,planted-(m?2:9),live?1.02f:.99f,0,0,m?2:-1,1,d*26,planted,1,0,0,0);
     Alpha(n+"/Plaque/Contact",0,enter?.23f:.45f,sec*.60f,live?.90f:.50f,sec,live?.62f:.46f);
     Scl(n+"/Plaque/Contact",0,enter?.72f:1,sec*.57f,1.11f,sec,1);
     Angle(n+"/Plaque/Station",false,0,enter?-d*44:live?d*15:0,sec*.51f,d*9,sec,0);
     foreach(string k in new[]{"Copy","Label","Role","Index"}){
       Alpha(n+"/"+k,0,enter?(k=="Index"?.27f:0):live?.78f:1,sec*(k=="Copy"?.24f:.12f),enter?.2f:.9f,sec*(m?.82f:.73f),live?1:.80f,sec,live?1:.80f);
     }
   }
 }
 static void CompileCast(){
   CastStance("TourCastApai",false,true);CastStance("TourCastMio",true,true);
   CastStance("ReelSwitchApai",false,false);CastStance("ReelSwitchMio",true,false);
 }
}
