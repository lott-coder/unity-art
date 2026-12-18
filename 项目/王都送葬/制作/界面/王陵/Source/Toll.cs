// Offline continuation of ProcessionUI. Keep serialized IDs from the in-use prefab.
using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using Object=UnityEngine.Object;
using R=UnityEngine.RectTransform;
public partial class Bind {
 static string[] fates={"Stay","Sea"};
 static string[] endingNames={"留钟王都","送钟黑海"};
 static string[] effects={"丧钟留在王都，十二名巨人就此停步。","丧钟随日棺入海，活人留在城中。"};
 static string[] codas={"最后一声钟，在城里回荡。","下街静了。钟声向海上远去。"};
 static void RiverHud(){
  var h=(R)root.Find("HUD");var boss=(R)h.Find("Boss");
  var on=Group(boss,"Borrow",-359,-43,333,64);
  I(on,"Ground","Shade",0,0,378,65);
  I(on,"Mark","LastCrash",-108,0,60,60);
  T(on,"Label","无昼借步",24,0,181,55,29,"ffc5a6",0,23);
  on.gameObject.SetActive(false);
  var star=Group(boss,"EnemyStar",242,-42,140,59);
  I(star,"Ground","Shade",0,0,207,58);I(star,"Mark","LastEnemyStar",-40,0,52,52);
  T(star,"Label","敌星",27,0,73,48,26,Red);star.gameObject.SetActive(false);
  var elite=Group(h,"Elite",0,-96,794,137,.5f,0);
  I(elite,"Bed","Shadow",0,0,1203,250);
  I(elite,"Ground","Shade",0,-23,875,98,.75f);
  T(elite,"Name","守闸者 · 摆渡人",0,-40,548,68,34);
  T(elite,"Break","破势",284,-36,139,58,28,Gold).gameObject.SetActive(false);
  I(elite,"Well","Well",0,6,771,26);
  Fill(elite,"HP","Blood",0,6,741,16,.7f);
  I(elite,"Poise","Well",0,35,588,16);
  Fill(elite,"Strain","Strain",0,35,556,9,.43f);
  elite.gameObject.SetActive(false);
  var ground=Group(h,"Terrain",-274,198,430,65,1,1);
  I(ground,"Ground","Shade",0,0,490,70);
  foreach(string k in new[]{"High","Low","Dry"}) I(ground,k,"Last"+k,-124,0,64,64).gameObject.SetActive(k=="High");
  T(ground,"Label","高台稳固",37,0,243,56,28,Paper,0,23);
  ground.gameObject.SetActive(false);
 }
 static void Passage(){
  var b=P("Passage");
  Full(b,"Veil","Black",.45f).raycastTarget=true;
  Full(b,"Smoke","Margins",.96f);
  int x=-482;
  I(b,"Emblem","Candle",x,-329,196,196);
  T(b,"Kicker","悬 钟 教 区   ·   陵 门 灵 烛",x,-177,850,66,27,Gold);
  Rule(b,x,-118,655);
  T(b,"Heading","前往墓河",x,-20,812,130,75);
  T(b,"Body","门后传来水声。越过墓河，便是日棺。\n身后的钟楼仍能通回教区。",x,115,813,144,31,Paper,0,25).lineSpacing=1.3f;
  B(b,"Enter","进入墓河",x,256,530,83,34);B(b,"LookBack","回望教区",x,348,530,83,34);
  Hint(b,"↑ ↓  选择       E  确定",453,x,720);
  Motion(b);b.gameObject.SetActive(false);
  b=P("Sluice");Panel(b,"打开墓河水闸？","LastDry",1264,804);
  T(b,"Body","水下的石路将通往日棺，也能绕回陵门。",0,-45,1050,135,35,Paper,0,25);
  T(b,"Warning","开闸后，墓河将永久退水。",0,85,1010,110,32,Red,0,24);
  B(b,"Cancel","暂不开闸",-252,211,460,85,32);B(b,"Confirm","开闸退水",252,211,460,85,32);
  Hint(b,"← →  选择       E  确定       Esc  取消",319,0,1030);
  Motion(b);b.gameObject.SetActive(false);
 }
 static Image Landscape(R b,int j,string k,float x,float y,float w){
  return I(b,k,j==0?"LastCity":"LastSea",x,y,w,w*244f/640);
 }
 static void BellDecision(){
  var b=P("BellChoice");
  Full(b,"Veil","Black",.88f).raycastTarget=true;
  T(b,"Kicker","日 棺 之 前",0,-450,908,60,28,Gold);
  T(b,"Heading","最后一声钟",0,-352,1254,120,73);
  Rule(b,0,-273,1105);
  for(int j=0;j<2;j++){
   var c=B(b,fates[j],endingNames[j],(j*2-1)*411,37,805,546,48,0,47);
   Landscape(c,j,"Icon",0,-116,619);
   T(c,"Effect",effects[j],0,146,670,83,30,Paper,0,25);
   T(c,"Coda",codas[j],0,208,660,68,27,j==0?Gold:Blue,0,24);
  }
  B(b,"Back","暂不决定",0,380,468,75,31);
  Hint(b,"← →  比较       E  查看后果       Esc  离开日棺",466,0,1494);
  TollMotion(b);b.gameObject.SetActive(false);
  b=P("BellConfirm");
  Full(b,"Veil","Black",.97f).raycastTarget=true;
  I(b,"Tablet","Cloth",0,0,1370,911);
  T(b,"Heading","将丧钟留在王都？",0,-123,1130,105,55,Paper,0,43);
  Rule(b,0,-43,1126);
  T(b,"Body",effects[0]+"\n"+codas[0],0,48,1100,139,34,Paper,0,27).lineSpacing=1.19f;
  T(b,"Warning","本轮结局将定为「留钟王都」，无法再改选。",0,172,1160,86,30,"ffc7a1",0,25);
  B(b,"Cancel","返回比较",-270,282,483,89,32);B(b,"Confirm","留钟王都",270,282,483,89,32);
  Hint(b,"← →  选择       E  确定       Esc  取消",384,0,1110);
  for(int j=0;j<2;j++)Landscape(b,j,fates[j],0,-291,459).gameObject.SetActive(j==0);
  TollMotion(b);b.gameObject.SetActive(false);
 }
 static void EndScreens(){
  var b=P("Ending");
  foreach(int i in new[]{0,1}){
   var band=I(b,i==0?"Lower":"Upper","Black",0,0,0,i==0?114:68,1).rectTransform;
   band.anchorMin=new Vector2(0,i);band.anchorMax=new Vector2(1,i);band.pivot=new Vector2(.5f,i);
  }
  R cap=T(b,"Label","巨人停下了脚步。",0,-57,960,92,35,Paper,0,25).rectTransform;
  cap.anchorMin=cap.anchorMax=new Vector2(.5f,0);
  var skip=B(b,"Skip","跳过",-215,-57,293,70,28);
  skip.anchorMin=skip.anchorMax=new Vector2(1,0);
  var key=T(b,"Hint","E",-407,-57,72,60,27,Gold,0,19).rectTransform;
  key.anchorMin=key.anchorMax=new Vector2(1,0);
  TollMotion(b);b.gameObject.SetActive(false);
  b=P("Afterword");Full(b,"Veil","Black",.33f).raycastTarget=true;Full(b,"Smoke","Margins");
  const int x=-497;
  for(int j=0;j<2;j++)Landscape(b,j,fates[j],x,-336,508).gameObject.SetActive(j==0);
  T(b,"Kicker","本 轮 结 局",x,-182,748,69,26,Gold);
  T(b,"Heading","留钟王都",x,-92,769,112,65);
  Rule(b,x,-15,700);
  T(b,"Body",codas[0],x,48,786,84,29,Pale,0,24);
  B(b,"Roam","继续游历",x,146,479,74);
  B(b,"Replay","重温本轮结局",x,226,479,74);
  B(b,"NewGame","另开新一轮",x,306,479,74);
  B(b,"ToTitle","回到标题",x,386,479,74);
  Hint(b,"↑ ↓  选择       E  确定",473,x,775);
  TollMotion(b);b.gameObject.SetActive(false);
 }
 static void TollMotion(R b){
  string path=M+b.name+".controller";
  var ac=AnimatorController.CreateAnimatorControllerAtPath(path);
  var sm=ac.layers[0].stateMachine;
  bool pick=b.name=="BellChoice",confirm=b.name=="BellConfirm",film=b.name=="Ending";
  if(confirm||film)foreach(R o in b){
   if(fates.Contains(o.name))continue;
   if(!o.GetComponent<CanvasGroup>())o.gameObject.AddComponent<CanvasGroup>();
  }
  Action<AnimationClip,bool> pose=(c,rev)=>{
   float t=rev?(confirm?.27f:.18f):confirm?.42f:pick?.33f:film?.56f:.45f;
   if(film){
    foreach(R o in b){
     bool txt=o.name=="Label";
     F(c,o.name,typeof(CanvasGroup),"m_Alpha",0,rev?1:0,t*.45f,rev?.62f:txt?0:.9f,t,rev?0:1);
    }
    return;
   }
   if(confirm)foreach(R o in b){
    if(fates.Contains(o.name))continue;
    bool panel=o.name=="Tablet"||o.name=="Veil";
    F(c,o.name,typeof(CanvasGroup),"m_Alpha",0,rev?1:0,t*.33f,rev?.76f:panel?.86f:0,t*.75f,rev?panel?.51f:0:1,t,rev?0:1);
   }else F(c,"",typeof(CanvasGroup),"m_Alpha",0,rev?1:.15f,t*.73f,rev?.27f:1,t,rev?0:1);
   F(c,"Filigree",typeof(Transform),"m_LocalScale.x",0,rev?1:.23f,t,rev?.23f:1);
   for(int j=0;j<2;j++){
    var n=fates[j];var dir=2*j-1;
    if(confirm){
     X(c,n,0,rev?0:411*dir,t*.5f,(rev?162:249)*dir,t,rev?411*dir:0);
     F(c,n,typeof(R),"m_AnchoredPosition.y",0,rev?291:79,t*.45f,rev?247:224,t,rev?79:291);
     Scale(c,n,0,rev?1:619f/459f,t,rev?619f/459f:1);
    }else if(pick)X(c,n+"/Icon",0,rev?0:dir*55,t,rev?dir*55:0);
    else Scale(c,n,0,rev?1:.93f,t,rev?.93f:1);
   }
  };
  sm.defaultState=Clip(ac,"Enter",c=>pose(c,false));Clip(ac,"Return",c=>pose(c,true));
  EditorUtility.SetDirty(sm);EditorUtility.SetDirty(ac);
  var a=b.gameObject.AddComponent<Animator>();a.runtimeAnimatorController=ac;a.updateMode=AnimatorUpdateMode.UnscaledTime;
 }
 static void AddToll(){
  Import();
  var path=U+"ProcessionUI.prefab";
  var obj=PrefabUtility.LoadPrefabContents(path);
  try{
   root=(R)obj.transform;
   if(root.Find("Passage"))throw new Exception("Only run this overlay on a clean first-chapter prefab");
   RiverHud();Passage();BellDecision();EndScreens();
   root.Find("Chapter/Kicker").GetComponent<Text>().text="悬 钟 教 区    ·    王 陵 入 口";
   root.Find("Chapter/Heading").GetComponent<Text>().text="陵门初火";
   root.Find("Confirm/Heading").GetComponent<Text>().text="覆盖存档，另开新一轮？";
   root.Find("Confirm/Body").GetComponent<Text>().text="本轮的进度和成长将被清除。已达成的结局也会失去。";
   root.Find("Confirm/Warning").GetComponent<Text>().text="覆盖后无法恢复，也无法再重温本轮结局。";
   root.Find("Confirm/Cancel/Label").GetComponent<Text>().text="取消";
   root.Find("Confirm/Confirm/Label").GetComponent<Text>().text="覆盖并重开";
   root.Find("Confirm").SetAsLastSibling();root.Find("Alert").SetAsLastSibling();
   AssetDatabase.SaveAssets();PrefabUtility.SaveAsPrefabAsset(obj,path);
  }finally{PrefabUtility.UnloadPrefabContents(obj);}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
 }
 static void ConstrainCaptions(){
  var path=U+"ProcessionUI.prefab";
  var obj=PrefabUtility.LoadPrefabContents(path);
  try{
   var cap=(R)obj.transform.Find("Ending/Label");cap.sizeDelta=new Vector2(960,92);
   ((R)obj.transform.Find("Ending/Hint")).sizeDelta=new Vector2(72,60);
   obj.transform.Find("Confirm/Cancel/Label").GetComponent<Text>().text="取消";
   obj.transform.Find("BellConfirm/Veil").GetComponent<Image>().color=C("ffffff",.97f);
   obj.transform.Find("Confirm/Body").GetComponent<Text>().text="本轮的进度和成长将被清除。已达成的结局也会失去。";
   PrefabUtility.SaveAsPrefabAsset(obj,path);
  }finally{PrefabUtility.UnloadPrefabContents(obj);}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
 }
}
