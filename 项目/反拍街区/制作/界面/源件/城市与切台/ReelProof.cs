using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public static partial class Studio{
 static readonly string[] Crosses={"TourTitleMap","TourPauseMap","TourFightMap","TourResultMap","TourDraft1Tide","TourDraft2Tide","TourDraft3Tide","TourDraft1Sky","TourDraft2Sky","TourDraft3Sky","TourTitleCast","TourTitleCastMio","ReelConfirmCastApai","ReelConfirmCastMio","TourCastApaiDeal","TourCastMioDeal","ReelCastApaiPractice","ReelCastMioPractice"};
 static void InitMapProof(string site,string from){
  TourMapProof(site,from);
  bool route=from=="Route";string[] lanes={"Pier","Viaduct"};
  if(route){Enable("CityMap/Pending");F("CityMap/Pending/Icon").GetComponent<Image>().sprite=S("Disc20");Txt("CityMap/Pending/Name","返场秀");Txt("CityMap/Pending/State","暂选 · 未装入");}
  if(from=="Preview")foreach(var l in Links){string path="CityMap/Edges/"+Sites[l.a]+"_"+Sites[l.b];Enable(path+"/Dim",false);Enable(path+"/Open");}
  Txt("CityMap/Detail/Tactic",site=="Pier"?"拖钩手 ×2 · 板仔 ×1\n错线骗出钩索，趁收钩打出反击。\n错线脱钩":site=="Viaduct"?"切光手 ×2 · 高音头 ×1\n切光手会锁住脚下，离开光标再反扑。\n追踪落点":site=="Zero"?"留一次位移应对 ZERO 的穿线回冲。\n终局夺台":"拿回第一段电波。试试挑飞，再跳起追击。\n热身");
  if(site=="Pier"||site=="Viaduct")Txt("CityMap/Detail/Next",site=="Pier"?"来路  电台总控\n出口  冷库球场 / 船坞擂台":"来路  电台总控\n出口  镜幕影棚 / 天线剧场");
  Txt("CityMap/Hint",route?"方向键  查节点    J  确认合法出口    ESC  回到原唱片":"方向键  查打法与来路    J / ESC  返回    局中可用 M 关闭");
 }
 static void CastProofReel(bool mio,float local=1f,float portrait=.56f){
   TourCas(mio?1:0,0);
   Play(mio?"TourCastMio":"TourCastApai","Cast",local);
   foreach(var a in MainCast){
     string k="Cast/"+a+"/Plaque/Portrait";
     Play("Tour"+a+"Portrait",k,a==(mio?"Mio":"Apai")?Mathf.Max(0,portrait)%1.6f:0);
     Txt("Cast/"+a+"/Label",a=="Mio"?"弥音 MIO":"阿拍 APAI");
     Txt("Cast/"+a+"/Role",a=="Mio"?"棒球棒  /  正拍追击":"街舞  /  反拍夹击");
     Txt("Cast/"+a+"/Copy/Beat",a=="Mio"?"J 或 LJ 后第 16–28 行动帧按 K · 蓄 U 第 32–44 帧松手":"I 反拍换边 · 稀有盘可解锁蓄 U 和 LU");
   }
 }
 static float ReelDistance(T t)=>Mathf.Abs(t.localPosition.x);
 public static void CityProof(){
   Import();OpenProof();int samples=0,reversible=0,docks=0,checkChannels=0;var rel=F("TourRelay");
   foreach(var sz in new[]{(1920,1080),(1280,720),(1024,768),(1280,800),(1680,720)}){
     Size(sz.Item1,sz.Item2);bool still=sz.Item1==1280&&sz.Item2==720;
     foreach(var spec in new[]{("Street","Preview","城市-标题全览"),("Pier","Route","城市-潮汐频段"),("Viaduct","Route","城市-天际频段"),("Zero","History","城市-八地复盘")}){
       InitMapProof(spec.Item1,spec.Item2);Frame(still?spec.Item3:null);
     }
     CastProofReel(false);Frame(still?"切台-阿拍主麦":null);CastProofReel(true);Frame(still?"切台-弥音主麦":null);
     for(int k=0;k<11;k++){
       bool m=k%2!=0;CastProofReel(m);float pos=((k*7)%11)/10f*.23f;
       Play(m?"ReelSwitchMio":"ReelSwitchApai","Cast",pos);
       Check(F("Cast/"+(m?"Mio":"Apai")+"/Mark").gameObject.activeSelf&&!F("Cast/"+(m?"Apai":"Mio")+"/Mark").gameObject.activeSelf,"focus pending");
       foreach(string n in MainCast)Check(F("Cast/"+n+"/Plaque/Portrait/Still").GetComponent<Image>().sprite,"no Select sprite");
     }
     foreach(string name in Crosses){
       var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+name+".anim");
       bool ism=name.Contains("Draft")||name.EndsWith("Map");
       if(ism)InitMapProof("Pier","Route"); else CastProofReel(name.EndsWith("Mio"));
       var cg=F("TourRelay/Curtain").GetComponent<CanvasGroup>();
       var actual=F("TourRelay/Console/Center").GetComponent<Image>();
       var target=F("TourRelay/Console");
       var tint=F("TourRelay/Console/Center").GetComponent<CanvasGroup>();
       var source=F("TourRelay/Console/TitleFace").GetComponent<CanvasGroup>();
       var bounds=new Vector3[4];
       foreach(var bind in AnimationUtility.GetCurveBindings(clip)){Check(string.IsNullOrEmpty(bind.path)||rel.Find(bind.path),name+" unknown "+bind.path);checkChannels++;}
       foreach(float f in new[]{0f,.12f,.30f,.43f,.49f,.5f,.51f,.64f,.76f,.87f,.96f,1f}){
         Drift(name,clip.length*f,"Disc20");samples++;
         QuatStamp(target,out Vector3 x0,out Quaternion q0,out float s0);
         Vector3 film0=F("TourRelay/"+(ism?"CityReveal/Landmarks":"RingReveal/Stage")).localPosition;
         float a0=cg.alpha;
         if(Math.Abs(f-.5f)<.013f)Check(a0>.999f,name+" occlusion at "+f);
         if(f==.5f){string visible=ism?"CityReveal":"RingReveal",off=ism?"RingReveal":"CityReveal";float min=name.EndsWith("Deal")||name.EndsWith("Practice")?.79f:.97f;Check(F("TourRelay/"+visible).GetComponent<CanvasGroup>().alpha>min&&F("TourRelay/"+off).GetComponent<CanvasGroup>().alpha<.01f,name+" wrong handoff layers");}
         if(f>=.12f&&f<=.87f)Check(Mathf.Max(tint.alpha,source.alpha)>.16f&&ReelDistance(target)<901,name+" continuity at "+f);
         Check(actual.sprite&&actual.sprite.name=="Disc20",name+" incorrect sprite");
         Drift(name,clip.length,"Disc20");Drift(name,clip.length*f,"Disc20");
         QuatStamp(target,out Vector3 x1,out Quaternion q1,out float s1);
         Check((x0-x1).sqrMagnitude<.0001f&&Quaternion.Angle(q0,q1)<.02f&&Mathf.Abs(s0-s1)<.0001&&Mathf.Abs(a0-cg.alpha)<.0001f&&(film0-F("TourRelay/"+(ism?"CityReveal/Landmarks":"RingReveal/Stage")).localPosition).sqrMagnitude<.0001f,name+" reverse pose "+f);reversible++;
         if(f==0||f==1){docks++;Check(cg.alpha<.001f,name+" curtain retained at "+f);}
       }
     }
     foreach(string name in new[]{"TourTitleMoves","TourPauseMoves","TourPauseCrate","TourResultCrate","TourTitleConfirm"}){
       Drift("TourDraft2Tide",.53f,"Disc20");
       Drift(name,.28f,"TourPhones");
       foreach(var k in new[]{"CityReveal","RingReveal","Console/TitleFace","Console/RecordEdge","Console/Groove"})
          Check(F("TourRelay/"+k).GetComponent<CanvasGroup>().alpha<.001f,name+" holds an old press layer "+k);
       Check(F("TourRelay/Console").GetComponent<CanvasGroup>().alpha>.999f,name+" console disappeared after a modern transition");
     }
   }
   report.Add($"Five formats. {rays} rays; {fields} fields; {samples} cross samples; {reversible} reverse comparisons; {checkChannels} binding reads; {docks} docks.");
   report.Add("Isolated Unity asset playback. Manual SampleAnimation and fixture data; no production input or audio.");
   var fail=report.Count(q=>q.StartsWith("FAIL"));report.Add("Failures "+fail);File.WriteAllLines(Path.Combine(output,"回读.txt"),report);CloseProof();if(fail!=0)throw new Exception("CITY PRESS PROOF "+fail);Debug.Log("CITY PRESS PROOF PASS");
 }
 static void QuatStamp(T t,out Vector3 p,out Quaternion q,out float s){p=t.localPosition;q=t.localRotation;s=t.localScale.x;}
}
