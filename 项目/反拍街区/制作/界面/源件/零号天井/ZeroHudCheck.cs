using System;
using System.Linq;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 const string FinalHUD="HUD/ZeroFinal";
 const string FinalMap="CityMap/Detail/ZeroFinalNote";
 static void SetZeroSample(int state,float t=0){
  Page("HUD");Enable("HUD/Practice",false);Enable("HUD/Duet",false);Enable("HUD/Clear",false);Enable("HUD/Go",false);
  Enable("HUD/Boss",state<0);Enable(FinalHUD,state>=0);
  Enable(FinalHUD+"/PhaseOne",state==0);Enable(FinalHUD+"/PhaseTwo",state>=2);Enable(FinalHUD+"/Shift",state==1);
  Enable("HUD/Overdrive",true);Enable("HUD/Overdrive/Ready",false);Enable("HUD/Timing",false);Enable("HUD/RelayBreak",false);
  Txt("HUD/Stage",state<0?"第 02 关 / 电台总控":"第 07 关 / 零号天井");Txt("HUD/Hint",state<0?"WASD 走位   L 滑步   I 反拍":"");
  Txt("HUD/Player/HP","94 / 156");Txt("HUD/Level","LV 9");Txt("HUD/Combo/Rank","A");Txt("HUD/Combo/Count","17");
  if(state<0){Txt("HUD/Boss/Name","总控 DROP");return;}
  if(state==1){Play("ZeroHudShift",FinalHUD+"/Shift",t);return;}
  string p=FinalHUD+(state==0?"/PhaseOne":"/PhaseTwo");
  SetZeroNumbers(p,state==0?356:state==2?700:141,state==0?520:700,state==0?94:state==2?155:0,state==0?135:155,state==3);
 }
 static void SetZeroNumbers(string p,int hp,int max,int poise,int maxPoise,bool broken){
  Txt(p+"/HP",hp+" / "+max);Txt(p+"/PoiseValue",poise+" / "+maxPoise);
  F(p+"/Health").GetComponent<Image>().fillAmount=(float)hp/max;
  F(p+"/Poise").GetComponent<Image>().fillAmount=(float)poise/maxPoise;
  Enable(p+"/Broken",broken);
 }
 static float ZeroAlpha(string p)=>F(p).GetComponent<CanvasGroup>().alpha;
 static void ProveZeroMap(){
  Page("CityMap");
  int count=0;foreach(Transform node in F("CityMap/Nodes")){
   var touched=node.name=="Zero";((T)node.Find("Mark")).gameObject.SetActive(touched);
   if(touched)Play("TourMapFocus","CityMap/Nodes/Zero/Mark",2);
   count++;
  }
  Check(count==15,"wrong node count "+count);
  Check(F("CityMap/Edges").Cast<Transform>().Count(x=>x.gameObject.activeSelf)==18,"wrong visible edge count");
  Txt("CityMap/Detail/Name","天穹总台");Txt("CityMap/Detail/State","第 07 关 · 最终夺台");Txt("CityMap/Detail/Next","来路  汇流广场\n出口  巡演终点");
  F("CityMap/Detail/Icon").GetComponent<Image>().sprite=S("TourPin12");
  Txt("CityMap/Mode","全城预览");Txt("CityMap/Hint","方向键  查地点     ESC  返回");Enable("CityMap/Detail/Tactic",false);Enable(FinalMap);
 }
 static void CheckZeroRect(string p,float reserveBottom,float minX=-10,float maxX=2000){
  var r=F(p);var xy=new Vector3[4];r.GetWorldCorners(xy);
  var projected=xy.Select(z=>RectTransformUtility.WorldToScreenPoint(cam,z)).ToArray();
  Check(projected.Min(z=>z.y)>=reserveBottom,p+" intrudes into playfield");
  Check(projected.Min(z=>z.x)>=minX&&projected.Max(z=>z.x)<=maxX,p+" outside horizontal viewport");
 }
 public static void VerifyZeroHud(){
  OpenProof();int binds=0,shift=0,staticStates=0;
  var cl=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/ZeroHudShift.anim");
  Check(cl&&Mathf.Abs(cl.length-78f/60f)<.0001f,"78 frame shift length");
  foreach(var b in AnimationUtility.GetCurveBindings(cl)){
   var target=b.path==""?F(FinalHUD+"/Shift"):F(FinalHUD+"/Shift/"+b.path);
   Check(target&&target.GetComponent(b.type),"shift binding "+b.path+" "+b.propertyName);binds++;
  }
  var def=AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab").transform;
  Check(!def.Find(FinalHUD).gameObject.activeSelf&&!def.Find(FinalMap).gameObject.activeSelf,"zero root defaults");
  foreach(var g in F(FinalHUD).GetComponentsInChildren<Graphic>(true))Check(!g.raycastTarget,"raycast-target "+g.name);
  foreach(var p in new[]{(1920,1080),(1280,720),(1024,768),(1280,800),(1680,720)}){
   Size(p.Item1,p.Item2);bool still=p.Item1==1280&&p.Item2==720; SetZeroSample(-1); Canvas.ForceUpdateCanvases(); var hudPlate=new Vector3[4]; F("HUD/Boss/Backing").GetWorldCorners(hudPlate); float limit=hudPlate.Min(q=>RectTransformUtility.WorldToScreenPoint(cam,q).y)-6;
   foreach(int state in new[]{-1,0,1,2,3}){
    SetZeroSample(state,state==1?68/60f:0);Check(F("HUD/Boss").gameObject.activeSelf==(state<0),"old boss overlap");
    if(state>=0){Canvas.ForceUpdateCanvases();CheckZeroRect(FinalHUD+"/Backing",limit,0,p.Item1);}
    Frame(still?new[]{"前关-原HUD","第一体-静默","切换-绝响展开","第二体-独立满槽","第二体-破势"}[state+1]:null);staticStates++;
   }
   for(int i=0;i<=78;i++){
    SetZeroSample(1,i/60f);var cg=F(FinalHUD+"/Shift");
    foreach(var n in new[]{"PhaseOne","PhaseTwo"})Check(!F(FinalHUD+"/"+n).gameObject.activeSelf,"life fell through shift");
    foreach(var n in new[]{"From","To","Notice"})CheckZeroRect(FinalHUD+"/Shift/"+n,limit,0,p.Item1);
    if(i>=36){Check(ZeroAlpha(FinalHUD+"/Shift/From")>.995f&&ZeroAlpha(FinalHUD+"/Shift/To")>.995f,"continuous identity at "+i);}
    Check(!F("HUD/Clear").gameObject.activeSelf,"premature victory");shift++;
   }
   SetZeroSample(2);Check(F(FinalHUD+"/PhaseTwo/Health").GetComponent<Image>().fillAmount==1&&F(FinalHUD+"/PhaseTwo/Poise").GetComponent<Image>().fillAmount==1,"independent health/poise");
   ProveZeroMap();Frame(still?"全图-第七关终点":null);staticStates++;
   Enable(FinalMap,false);Enable("CityMap/Detail/Tactic");Txt("CityMap/Detail/Tactic","汇流广场：沿主路前往总台。");Frame(null);staticStates++;
  }
  File.WriteAllLines(Path.Combine(output,"Unity回读.txt"),report.Concat(new[]{"Five aspect ratios; "+staticStates+" rendered states; "+shift+" transformation frame samples; "+binds+" animation bindings; "+rays+" button-center rays; "+fields+" text fields.","Manual fixture data and SampleAnimation in isolated Unity. Footprint compared to the original boss HUD backing in each format. No gameplay, final arena shot, combat VFX or sound.","Failures "+report.Count(v=>v.StartsWith("FAIL"))}));
  CloseProof();int err=report.Count(x=>x.StartsWith("FAIL"));if(err>0)throw new Exception("ZERO HUD PROOF "+err);Debug.Log("ZERO HUD PROOF PASS");
 }
 public static void FilmZeroHud(){
  OpenProof();Size(1280,720);number=0;
  SetZeroSample(0);Frames(24,t=>SetZeroSample(0));
  Frames(23,t=>{SetZeroSample(0);SetZeroNumbers(FinalHUD+"/PhaseOne",Mathf.RoundToInt(Mathf.Lerp(356,0,t/.73f)),520,94,135,false);});
  Frames(39,t=>SetZeroSample(1,t));
  Frames(30,t=>SetZeroSample(2));
  Frames(28,t=>SetZeroSample(3));
  CloseProof();Debug.Log("ZERO HUD FILM "+number+" frames");
 }
}
