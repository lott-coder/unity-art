using System;
using System.Linq;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public static partial class Studio {
 static void MarkTour(string path,params string[] options){
   foreach(var n in options)Enable(n+"/Mark",n==path);
 }
 static readonly string[] TouchRoots={"Title/TourNav/","Pause/TourNav/"};
 static void TourOld(string rootPath,bool on,params string[] parts){foreach(string q in parts)Enable(rootPath+"/"+q,on);}
 static void TourTitleProof(bool save){
   Page("Title");TourOld("Title",false,"Start","Moves","Quit","Hint","Practice");Enable("Title/TourNav");
   Enable("Title/TourNav/Checkpoint",save);Enable("Title/TourNav/NoSave",!save);
   F("Title/TourNav/Continue").GetComponent<Button>().interactable=save;
   string[] paths={"Continue","Start","Map","Moves","Quit"};MarkTour("Title/TourNav/"+(save?"Continue":"Start"),paths.Select(n=>"Title/TourNav/"+n).ToArray());
 }
 static void TourPauseProof(){
   Page("Pause");TourOld("Pause",false,"Resume","Moves","Records","Restart","Title","Hint");Enable("Pause/TourNav");
 }
 static void TourCas(int sel,float sec=.30f){
   Page("Cast");MarkTour(sel==0?"Cast/Apai":"Cast/Mio","Cast/Apai","Cast/Mio");Play(sel==0?"TourCastApai":"TourCastMio","Cast",sec);
   foreach(var artist in new[]{"Apai","Mio"})Play("Tour"+artist+"Portrait","Cast/"+artist+"/Plaque/Portrait",artist==(sel==0?"Apai":"Mio")?.56f:0);
 }
 static void TourMapProof(string focus,string mode){
   Page("CityMap");Enable("CityMap/Pending",mode=="Route");Enable("CityMap/Mode",mode!="Route");
   var label=mode=="Route"?"J 确认可选出口   /   ESC 回唱片":mode=="Preview"?"标题预览   /   方向键看地点":mode=="History"?"路线复盘   /   只读":"巡演地图   /   方向键看地点";
   Txt("CityMap/Mode",label);Txt("CityMap/Hint",mode=="Route"?"方向键  看地点      J  确认可选出口      ESC  重选唱片":"方向键  看地点      ESC  返回");
   string[] visited={"Street","Alley","Roof","Drop","Pier","ColdCourt","Confluence","Zero"};
   var route=new[]{"Pier","Viaduct"};
   foreach(var k in Sites){
     string v=mode=="Preview"?"Ahead":mode=="Route"?(k=="Drop"?"Current":route.Contains(k)?"Legal":visited.Take(3).Contains(k)?"Visited":k=="Station"?"Alternate":"Ahead"):
       mode=="History"?(k=="Zero"?"Current":visited.Contains(k)?"Visited":"Alternate"):(k=="Pier"?"Current":visited.Take(4).Contains(k)?"Visited":k=="Station"||k=="Viaduct"||k=="MirrorStudio"||k=="AerialTheater"?"Alternate":"Ahead");
     foreach(var q in new[]{"Visited","Current","Legal","Alternate","Ahead"})Enable("CityMap/Nodes/"+k+"/State/"+q,q==v);
     Enable("CityMap/Nodes/"+k+"/Mark",focus==k);
   }
   foreach(var l in Links){
     string v="Dim";if(mode!="Preview"){
        var a=Array.IndexOf(visited,Sites[l.a]);var b=Array.IndexOf(visited,Sites[l.b]);
        if(a>=0&&b==a+1&&b<(mode=="History"?8:mode=="Route"?4:5))v="Taken";
        if(mode=="Route"&&Sites[l.a]=="Drop")v="Legal";
     }
     foreach(var q in new[]{"Dim","Open","Taken","Legal"})Enable("CityMap/Edges/"+Sites[l.a]+"_"+Sites[l.b]+"/"+q,q==v);
   }
   int i=Array.IndexOf(Sites,focus);Txt("CityMap/Detail/Name",PlaceNames[i]);
   Txt("CityMap/Detail/State",mode=="Route"&&route.Contains(focus)?"▷  可选出口":mode=="History"?"✓  巡演复盘":"地点情报");
   Txt("CityMap/Detail/Tactic",focus=="Pier"?"错线骗出钩索，趁收钩打出反击。":focus=="Viaduct"?"切光手会锁住脚下，离开光标再反扑。":focus=="Zero"?"留一次位移应对 ZERO 的穿线回冲。":Area[i]);
   Txt("CityMap/Detail/Next","去向  /  "+string.Join(" · ",Links.Where(x=>x.a==i).Select(x=>PlaceNames[x.b]).DefaultIfEmpty("巡演终点")));
   F("CityMap/Detail/Icon").GetComponent<Image>().sprite=S("TourPin"+i.ToString("00"));
 }
 static void TourRareProof(){
   Page("Draft");Txt("Draft/Hint","A / D  选片      J  暂选");Enable("Draft/Card2/Rare");
   string key="Draft/Card2/";F(key+"Icon").GetComponent<Image>().sprite=S("Disc20");Txt(key+"Index","20");Txt(key+"Name","返场秀");Txt(key+"Tag","O 末击后按空格");Txt(key+"Description","末击打实后可以跳起追打。");Txt(key+"Bonus","生命上限 +12");
   MarkTour("Draft/Card2","Draft/Card1","Draft/Card2","Draft/Card3");Play("Focus","Draft/Card2",.12f);
 }
 static void TourInstalledProof(){
   Page("Acquire");Enable("Acquire/Rare");F("Acquire/Icon").GetComponent<Image>().sprite=S("Disc20");Txt("Acquire/Name","返场秀");Txt("Acquire/Tag","O 末击后按空格");Txt("Acquire/Description","末击打实后可以跳起追打。");Txt("Acquire/Bonus","生命上限 +12");
   Play("Install","Acquire",.72f);
 }
 static void TourHudProof(bool mio,string timing){
   Page("HUD");Enable("HUD/Overdrive");Enable("HUD/Overdrive/Ready",mio);Enable("HUD/Timing",timing!=null);Enable("HUD/Practice",mio);
   Txt("HUD/Player/Name",mio?"弥音":"阿拍");Txt("HUD/Player/BeatKey",mio?"I  返场":"I  反拍");Txt("HUD/Overdrive/Name",mio?"满贯终场":"全频反拍");Txt("HUD/Overdrive/Value",mio?"100 / 100":"72 / 100");F("HUD/Overdrive/Fill").GetComponent<Image>().fillAmount=mio?1:.72f;
   foreach(var k in new[]{"Early","OnBeat","Late","Charging","Full","Sweet"})Enable("HUD/Timing/"+k,k==timing);
   Enable("HUD/Player/MioBadge",mio);Enable("HUD/Player/Headset",!mio);
   Txt("HUD/Stage",mio?"试音  /  弥音":"第 02 关  /  电台总控");Txt("HUD/Combo/Count","128");Txt("HUD/Combo/Rank","SSS");
   Enable("HUD/Practice/Tip",!mio);Enable("HUD/Practice/MioTip",mio);Enable("HUD/Boss",!mio);Enable("HUD/Go",!mio);Enable("HUD/RelayBreak",false);
 }
 static void TourSettle(bool win,float t){
   Page("TourResult");Enable("TourResult/Defeat",!win);Txt("TourResult/Header",win?"全城开麦":"演出断播");Txt("TourResult/History/Verdict",win?"终章  /  天穹总台击败 ZERO":"巡演中止  /  船坞擂台");
   for(int j=1;j<=8;j++)Enable("TourResult/History/Stop"+j,win||j<=6);
   Play(win?"TourResultWin":"TourResultLoss","TourResult",t);
 }
 static void Drift(string id,float sec,string art){Enable("TourRelay");F("TourRelay/Console/Center").GetComponent<Image>().sprite=S(art);Play(id,"TourRelay",sec);}
 public static void PublicProof(){
   Import();OpenProof();int sample=0,poses=0;
   foreach(string key in new[]{"TourMapFocus","TourChoice","TourOFull","TourCrateFocus","TourApaiPortrait","TourMioPortrait","TourSignalTide","TourSignalSky"}){
     var bank=AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(U+"Motion/"+key+".controller");
     Check(bank&&bank.layers.Length>0&&bank.layers[0].stateMachine.defaultState&&bank.layers[0].stateMachine.defaultState.motion,key+" controller default motion");
   }
   foreach(var a in new[]{(1920,1080),(1280,720),(1024,768),(1280,800),(1680,720)}){
    Size(a.Item1,a.Item2);bool print=a.Item1==1280&&a.Item2==720;
    TourTitleProof(true);Frame(print?"01-继续巡演":null);TourTitleProof(false);Frame(print?"02-暂无存档":null);
    Page("ConfirmNew");Frame(print?"03-可取消的覆盖确认":null);
    TourCas(0);Frame(print?"04-阿拍":null);TourCas(1);Frame(print?"05-弥音":null);
    TourMapProof("Street","Preview");Frame(print?"06-城市频图-预览":null);
    TourMapProof("Pier","Route");Frame(print?"07-城市频图-潮汐待确认":null);
    TourMapProof("Viaduct","Route");Frame(print?"08-城市频图-天际待确认":null);
    TourMapProof("Pier","Fight");Frame(print?"09-城市频图-局内":null);
    TourMapProof("Zero","History");Frame(print?"10-城市频图-复盘":null);
    TourRareProof();Frame(print?"11-稀有盘候选":null);TourInstalledProof();Frame(print?"12-正式落针":null);
    TourPauseProof();Frame(print?"13-暂停":null);Page("TourMoves");Frame(print?"14-阿拍招式":null);Enable("TourMoves/ApaiPanel",false);Enable("TourMoves/MioPanel");MarkTour("TourMoves/Mio","TourMoves/Apai","TourMoves/Mio");Frame(print?"15-弥音招式":null);Enable("TourMoves/ApaiPanel");Enable("TourMoves/MioPanel",false);
    Page("TourCrate");Frame(print?"16-八张唱片":null);
    TourHudProof(false,null);Frame(print?"17-战斗HUD":null);
    foreach(var k in new[]{"Early","OnBeat","Late","Charging","Full","Sweet"}){TourHudProof(true,k);Frame(print?"试音-"+k:null);}
    TourHudProof(false,null);Enable("HUD/RelayBreak");Enable("HUD/Boss",false);Enable("HUD/Go",false);Play("TourRebroadcast","HUD/RelayBreak",.53f);Frame(print?"18-DROP中途转播":null);
    TourSettle(true,1.43f);Frame(print?"19-ZERO全城开麦":null);TourSettle(false,1.26f);Frame(print?"20-断播":null);
    foreach(var f in Directory.GetFiles(U+"Motion","Tour*.anim")){
      var path=f.Replace('\\','/');var ac=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);if(!AnimationUtility.GetCurveBindings(ac).Any(b=>b.path.StartsWith("Console")))continue;
      Page("CityMap");Enable("TourRelay");var fwd=new[]{0f,.13f,.36f,.5f,.64f,.85f,1};
      var center=F("TourRelay/Console/Center");var body=F("TourRelay/Console");var veil=F("TourRelay/Curtain").GetComponent<CanvasGroup>();
      foreach(var b in AnimationUtility.GetCurveBindings(ac))Check(b.path==""||F("TourRelay/"+b.path),ac.name+" missing binding "+b.path);
      foreach(var v in fwd){
         Drift(ac.name,ac.length*v,"Disc20");sample++;
         Check(center.gameObject.activeInHierarchy&&center.GetComponent<CanvasGroup>().alpha>=.98f,ac.name+" lost center at "+v);
         Check(center.GetComponent<Image>().sprite.name=="Disc20",ac.name+" replaced selected disc");
         if(v==.5f)Check(veil.alpha>.999f,ac.name+" no eclipse at .50");
         Vector3 orig=body.localPosition;Quaternion rot=body.localRotation;
         Drift(ac.name,ac.length,"Disc20");Drift(ac.name,ac.length*v,"Disc20");poses++;
         Check((body.localPosition-orig).sqrMagnitude<.0001f&&Quaternion.Angle(rot,body.localRotation)<.02f,ac.name+" reversal drift");
      }
    }
   }
   report.Add("Public native independent canvas. Sizes 1920x1080 1280x720 1024x768 1280x800 1680x720.");
   report.Add("Capture values are fixture data. No retail input, persistence, audio, official scene or raster timing.");
   report.Add("Edge "+Links.Length+" / node "+Sites.Length+" / rays "+rays+" / text "+fields+" / crossing samples "+sample+" / reversals "+poses);
   var fails=report.Count(q=>q.StartsWith("FAIL"));report.Add("Failures "+fails);
   File.WriteAllLines(Path.Combine(output,"Unity校样.txt"),report);CloseProof();if(fails!=0)throw new Exception("PUBLIC UI proof failures "+fails);
   Debug.Log("PUBLIC UI PROOF COMPLETE");
 }
}
