using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
using Object=UnityEngine.Object;
public static partial class Studio {
 // This authoring pass adds only public companions; none of the V3 clips is rewritten.
 static void PortMark(string old,string current){
   var a=F(old);var b=F(current);var mark=F(old+"/Mark");var previous=F(current+"/Mark");
   int ix=previous.GetSiblingIndex();bool live=previous.gameObject.activeSelf;
   var original=Object.Instantiate(mark.gameObject,b,false);original.name="Mark";
   var t=(T)original.transform;t.SetSiblingIndex(ix);
   t.localScale=new Vector3(b.sizeDelta.x/a.sizeDelta.x,b.sizeDelta.y/a.sizeDelta.y,1);
   var seal=(T)t.Find("Seal");if(seal){float h=seal.sizeDelta.y;seal.sizeDelta=new Vector2(h*t.localScale.y/t.localScale.x,h);}
   Object.DestroyImmediate(previous.gameObject);original.SetActive(live);
 }
 static void NativeSwitches(){
   foreach(string n in new[]{"Start","Moves","Quit"})PortMark("Title/"+n,"Title/TourNav/"+n);
   foreach(string n in new[]{"Resume","Moves","Records","Restart","Title"})PortMark("Pause/"+n,"Pause/TourNav/"+n);
   
   var navi=F("Title/TourNav");Group(navi);TourAnimator(navi); SizeAt(F("Title/TourNav/Series"),522,476,490,58); Type(F("Title/TourNav/Series"),34,G);
   string[] items={"Resume","Map","Moves","Records","Restart","Title"}; for(int i=0;i<items.Length;i++) SizeAt(F("Pause/TourNav/"+items[i]),-451-i*5,-155+i*99,592,85);
   var air=F("Title/TourNav/Backing");Group(air);air.GetComponent<Image>().color=Ink("A5BBC767");
   var pause=F("Pause/TourNav/Back");pause.GetComponent<Image>().color=Ink("9EAAC267");
   T practice=F("Title/Practice");var tr=Object.Instantiate(practice.gameObject,navi,false);tr.name="RehearsalStamp";var t=(T)tr.transform;
   t.anchoredPosition=practice.anchoredPosition;tr.SetActive(true);
   // Add a time-matched track for new row names, leaving Intro on the original Title unchanged.
   Track("AirPublicNavIntro");float dur=1.46f;Alpha("Backing",0,0,.62f,0,.80f,1,dur,1);
   
   foreach(string n in new[]{"Continue","Start","Map","Moves","Quit","RehearsalStamp","Checkpoint","NoSave","Hint","Series"}){
     var k=(T)navi.Find(n);Group(k);
     string source=n=="RehearsalStamp"?"Practice":n;
     if(new[]{"Start","Moves","Quit","Practice","Hint"}.Contains(source)){
       CopyTrack(AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/Intro.anim"),source,n,k);continue;
     }
     float x=k.anchoredPosition.x, y=k.anchoredPosition.y;
     float a=n=="Start"?.65f:n=="Continue"?.58f:n=="Map"?.69f:n=="Moves"?.733f:n=="Quit"?.816f:n=="RehearsalStamp"?.899f:.960f;
     float q=n=="RehearsalStamp"?1:-1;
     Alpha(n,0,0,a,0,a+.07f,1,dur,1);
     X(n,0,x+q*144,a,x+q*144,a+.148f,x-q*13,a+.28f,x,dur,x);
     Y(n,0,y-37,a,y-37,a+.17f,y+3,a+.28f,y,dur,y);
   }
 }
 static void NewDiscMarks(){
   var b=F("Cast");
   foreach(bool m in new[]{false,true}){
     var v=F("Cast/"+(m?"Mio":"Apai")+"/Mark");var col=m?"FBC1E5":"D6FF77";
     I(v,"Cue","AirPoint",m?-317:317,149,88,49,m?180:0,col);
   }
   TourOff(F("ConfirmNew/Platter"));
 }
 static void ClassicResultArt(){
   // Public result data remains in its current fields. Only the legacy prints are added in the same place and size.
   var pub=F("TourResult");var r=F("Result");
   var p=F("TourResult/Pressing");var history=F("TourResult/History");
   foreach(var path in new[]{"TourResult/Pressing/Disc","TourResult/Pressing/Label","TourResult/Defeat/Stamp","TourResult/Defeat/Label","TourResult/CityBleed"})TourOff(F(path));
   ClearImage(p);ClearImage(history);
   var oldBackground=F("Result/Night");var bg=F("TourResult/Night"); bg.GetComponent<Image>().sprite=oldBackground.GetComponent<Image>().sprite;
   foreach(string n in new[]{"Victory","Defeat"}){
     var a=Object.Instantiate(r.Find(n).gameObject,n=="Victory"?pub:F("TourResult/Defeat"),false);a.name="AirPrint"+n;if(n=="Victory")a.transform.SetSiblingIndex(3);else F("TourResult/Defeat").SetSiblingIndex(4); Object.DestroyImmediate(a.GetComponent<Animator>());
     if(n=="Victory"){var t=(T)a.transform.Find("Track");t.GetComponent<Text>().text="ON AIR   /   全城复播";}
     if(n=="Defeat"){var t=(T)a.transform.Find("Track");t.GetComponent<Text>().text="OFF AIR   /   巡演中断";a.SetActive(true);}
   }
   // Retain the suite of public labels and navigation paths in front of the original sleeve.
   SizeAt(F("TourResult/Pressing/Rank"),33,-94,252,158);
   var rank=F("TourResult/Pressing/Rank");Type(rank,112,INK);rank.localEulerAngles=new Vector3(0,0,6);
   foreach(string k in new[]{"PeakInk","Peak","ComboInk"}){
     var info=Object.Instantiate(r.Find(k).gameObject,pub,false); info.name="Air"+k; info.transform.SetSiblingIndex(p.GetSiblingIndex());
   }
   string[] keys={"Restart","Map","Records","Title"};
   for(int i=0;i<4;i++){var b=F("TourResult/"+keys[i]);SizeAt(b,-426+i*284,337,270,89);SizeAt((T)b.Find("Mark"),-7,0,303,101);SizeAt((T)b.Find("Label"),-8,-2,228,73);}
   PortMark("Result/Restart","TourResult/Restart");PortMark("Result/Title","TourResult/Title");
   SizeAt(F("TourResult/Pressing/Best"),7,158,463,71);F("TourResult/Pressing/Best").GetComponent<Text>().color=Ink(C);
   SizeAt(history,349,-30,1000,610);
   SizeAt(F("TourResult/History/Artist"),13,-135,840,56);
   SizeAt(F("TourResult/History/Verdict"),13,-83,840,50);
   for(int i=1;i<=8;i++){
     T z=F("TourResult/History/Stop"+i);SizeAt(z,-233+((i-1)/4)*465,-25+((i-1)%4)*61,438,60);
   }
   SizeAt(F("TourResult/History/Records"),12,216,841,42);SizeAt(F("TourResult/History/Progress"),12,259,841,42);
   // Old animated title artwork is restored. This heading remains available for data access.
   F("TourResult/TopFlag").gameObject.SetActive(false);F("TourResult/Header").gameObject.SetActive(false);
   F("TourResult/Serial").gameObject.SetActive(false);
 }
 // Reuse native timing curves verbatim, rebased only for public labels that were added or moved.
 static void PublicPress(string key){
   var from=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/Issue.anim");Track(key);
   string[] a={"Rank","Best","Route","Crate","Slot1","Slot2","Slot3","Slot4","Restart","Title","Hint"};
   string[] b={"Pressing/Rank","Pressing/Best","History/Verdict","History/Artist","History/Stop1","History/Stop2","History/Stop3","History/Stop4","Restart","Title","Hint"};
   for(int i=0;i<a.Length;i++)CopyIssue(from,a[i],b[i]);
   for(int j=5;j<=9;j++)CopyIssue(from,"Slot"+(1+(j-1)%4),"History/Stop"+j);
   CopyIssue(from,"Crate","History/Records");CopyIssue(from,"Crate","History/Progress");CopyIssue(from,"Restart","Map");CopyIssue(from,"Title","Records");
   foreach(var k in new[]{"PeakInk","Peak","ComboInk"})CopyIssue(from,k,"Air"+k);
   bool win=key=="TourResultWin";
   Curve("AirPrintVictory",typeof(GameObject),"m_IsActive",true,0,win?1:0,1.5f,win?1:0);
   Curve("Defeat",typeof(GameObject),"m_IsActive",true,0,win?0:1,1.5f,win?0:1);
   // Drive the genuine press curves on the added copies so skip and previous-page returns also land the stamps.
   var native=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+(win?"PressWin":"PressLoss")+".anim");
   foreach(var b0 in AnimationUtility.GetCurveBindings(native)){
     var b1=b0;b1.path=(win?"AirPrintVictory":"Defeat/AirPrintDefeat")+"/"+b0.path;
     AnimationUtility.SetEditorCurve(take,b1,AnimationUtility.GetEditorCurve(native,b0));
   }
   EditorUtility.SetDirty(take);
 }
 static void CopyIssue(AnimationClip from,string src,string dst){
   var obj=F("TourResult/"+dst);Group(obj);CopyTrack(from,src,dst,obj);
 }
 static void CopyTrack(AnimationClip from,string src,string dst,T obj){
   foreach(var binding in AnimationUtility.GetCurveBindings(from).Where(c=>c.path==src)){
     var curve=AnimationUtility.GetEditorCurve(from,binding);var outBind=binding;outBind.path=dst;var prop=binding.propertyName;
     if(prop=="m_AnchoredPosition.x"||prop=="m_AnchoredPosition.y"){
       float dest=prop.EndsWith(".x")?obj.anchoredPosition.x:obj.anchoredPosition.y;
       float shift=dest-curve.Evaluate(from.length);var keys=curve.keys;
       for(int i=0;i<keys.Length;i++)keys[i].value+=shift;
       for(int i=0;i<keys.Length;i++)curve.MoveKey(i,keys[i]);
     }
     if(prop=="localEulerAnglesRaw.z"){
       float angle=Mathf.DeltaAngle(0,obj.localEulerAngles.z);float shift=angle-curve.Evaluate(from.length);var keys=curve.keys;
       for(int i=0;i<keys.Length;i++){keys[i].value+=shift;curve.MoveKey(i,keys[i]);}
     }
     AnimationUtility.SetEditorCurve(take,outBind,curve);
   }
 }
}




