// Offline Unity 2021.3 authoring. Publish only the native prefab and the animation asset.
using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 const string ZeroOrange="FFC58D", ZeroPale="FFF6DF", ZeroPink="FF658A", ZeroQuiet="70E8DF", ZeroMuteInk="B2B6D0";
 static T ZeroInk(T p,string name,string sprite,float x,float y,float w,float h,string color,float z=0)=>I(p,name,sprite,x,y,w,h,z,color);
 static T Display(T p,string n,string txt,float x,float y,float w,float h,int s,string c=ZeroPale,A align=A.MiddleCenter,bool latin=false)=>Write(p,n,txt,x,y,w,h,s,c,align,latin);
 static void ZeroFill(T parent,string id,float x,float y,float width,float height,string tint,float init){
  ZeroInk(parent,id+"Bed","Ramp",x,y,width+6,height+5,"4F4867");
  ZeroInk(parent,id+"Empty","Ramp",x,y,width,height,"221D31");
  var m=ZeroInk(parent,id,"Ramp",x,y,width,height,tint).GetComponent<Image>();
  m.type=Image.Type.Filled;m.fillMethod=Image.FillMethod.Horizontal;m.fillOrigin=0;m.fillAmount=init;
 }
 static void ZeroPhaseTab(T p,string n,string heading,string sub,bool p2,bool active){
  var t=N(p,n,p2?164:-164,0,310,47);
  ZeroInk(t,"Ink","ChipCue",0,0,312,54,active?(p2?"FF8BAE":"94F0EF"):"5C587C");
  ZeroInk(t,p2?"MarkTwo":"MarkOne","Ramp",-133,0,5,16,active?(p2?ZeroPink:ZeroQuiet):ZeroMuteInk,-15);
  if(p2)ZeroInk(t,"MarkOne","Ramp",-142,0,4,16,active?ZeroPink:ZeroMuteInk,-15);
  Display(t,"Name",heading,-51,-1,148,41,24,active?(p2?ZeroPink:ZeroQuiet):ZeroPale,A.MiddleLeft);
  Display(t,"Caption",sub,85,1,113,33,19,active?ZeroPale:ZeroMuteInk,A.MiddleRight);
 }
 static T ZeroLabels(T f,string id,bool second){
  var p=N(f,id,0,0,678,167);var tabs=N(p,"Forms",0,-61,651,48);
  ZeroPhaseTab(tabs,"One","Ⅰ  静默",second?"已击破":"当前",false,!second);
  ZeroPhaseTab(tabs,"Two","Ⅱ  绝响",second?"当前":"待切换",true,second);
  Display(p,"Name",second?"绝响 ZERO":"静默 ZERO",-166,-24,306,44,32,ZeroPale,A.MiddleLeft);
  Display(p,"HP",second?"700 / 700":"520 / 520",202,-24,224,43,25,ZeroPale,A.MiddleRight,true);
  ZeroFill(p,"Health",2,10,638,24,second?ZeroPink:"FF655E",1);
  int k=0;foreach(float x in new[]{-157f,2f,161f})ZeroInk(p,"Notch"+(++k),"Ramp",x,10,2,24,"120B23A8");
  Display(p,"StanceLabel","架势",-274,42,80,34,21,ZeroOrange,A.MiddleLeft);
  ZeroFill(p,"Poise",-10,42,440,12,ZeroOrange,1);
  Display(p,"PoiseValue",second?"155 / 155":"135 / 135",278,42,118,35,20,ZeroOrange,A.MiddleRight,true);
  var broken=N(p,"Broken",-10,42,440,29);
  ZeroInk(broken,"Tape","ChipCue",0,0,432,28,"FFAA691C");
  Display(broken,"Label","破势",0,0,117,34,24,ZeroOrange);
  broken.gameObject.SetActive(false);p.gameObject.SetActive(false);return p;
 }
 static void ZeroAssembly(){
  var h=F("HUD");var old=F("HUD/Boss");
  var f=N(h,"ZeroFinal",old.anchoredPosition.x,-old.anchoredPosition.y,678,171);f.SetSiblingIndex(old.GetSiblingIndex()+1);
  var cg=f.gameObject.AddComponent<CanvasGroup>();cg.interactable=false;cg.blocksRaycasts=false;
  ZeroInk(f,"Backing","Marker",0,0,754,192,"FFFFFF");
  ZeroLabels(f,"PhaseOne",false);ZeroLabels(f,"PhaseTwo",true);
  var tr=N(f,"Shift",0,0,686,168);Group(tr,0);BindTrack(tr);
  var r=Group(ZeroInk(tr,"Rim","Orbit",0,-7,158,124,"FFB8CE"),0);
  var ray=Group(ZeroInk(tr,"Cut","AirRail",-28,1,658,52,"FF879B"),0);
  var a=Group(ZeroInk(tr,"APlate","ChipCue",-173,-7,284,66,"7DCDD3"),0);
  var b=Group(ZeroInk(tr,"BPlate","ChipCue",173,-7,284,66,"FFAFC4"),0);
  var p1=Group(Display(tr,"From","Ⅰ  静默已击破",-172,-8,224,47,27,ZeroPale),0);
  var p2=Group(Display(tr,"To","Ⅱ  绝响 ZERO",173,-8,232,47,32,ZeroPink),0);
  var sign=Group(Display(tr,"Notice","形态切换",0,53,187,36,24,ZeroOrange),0);
  tr.gameObject.SetActive(false);f.gameObject.SetActive(false);
  // The map alternative shares the existing Detail slot. Its size and the old node paths do not change.
  var detail=F("CityMap/Detail");var tactic=F("CityMap/Detail/Tactic");
  var n=N(detail,"ZeroFinalNote",tactic.anchoredPosition.x,-tactic.anchoredPosition.y,tactic.sizeDelta.x,tactic.sizeDelta.y);
  int z=tactic.GetSiblingIndex();n.SetSiblingIndex(z+1);
  Display(n,"Route","升空梯  →  断讯廊  →  零号天井",0,-27,676,31,25,ZeroPale,A.MiddleLeft);
  Display(n,"Forms","Ⅰ 静默  →  Ⅱ 绝响  /  两段首领战",0,2,676,30,24,ZeroPink,A.MiddleLeft);
  Display(n,"Tactic","万籁禁区进安全带；归零崩拍起跳。",0,30,676,29,22,ZeroMuteInk,A.MiddleLeft);
  n.gameObject.SetActive(false);
  Track("ZeroHudShift");const float end=1.30f;
  Alpha("",0,0,.10f,1,1.23f,1,end,1);
  Alpha("Rim",0,0,.13f,.34f,.46f,.9f,.69f,.37f,1.05f,.17f,end,.17f);
  Tilt("Rim",0,12,66,-45,.24f,5,29,-11,.48f,-9,-16,36,.84f,0,8,70,end,0,0,75);
  Scl("Rim",0,.49f,.38f,1.08f,.60f,.83f,.84f,.66f,end,.66f);
  Alpha("Cut",0,0,.19f,0,.37f,.66f,.63f,.42f,.91f,.13f,end,.13f);
  Y("Cut",0,28,.31f,8,.60f,-23,.93f,-41,end,-41);
  Scl("Cut",0,.35f,.27f,.75f,.48f,1.025f,.71f,.98f,end,.98f);
  Alpha("APlate",0,0,.14f,.87f,.44f,.81f,end,.81f);
  Alpha("From",0,0,.07f,0,.17f,1,end,1);
  X("APlate",0,-280,.20f,-161,.33f,-173,end,-173);
  X("From",0,-266,.22f,-165,.35f,-172,end,-172);
  Rotate("APlate","y",0,34,.22f,-9,.37f,0,end,0);
  Alpha("BPlate",0,0,.45f,0,.63f,.92f,.91f,.81f,end,.81f);
  Alpha("To",0,0,.44f,0,.60f,1,end,1);
  X("BPlate",0,250,.43f,250,.63f,161,.81f,173,end,173);
  X("To",0,228,.44f,228,.65f,170,.83f,173,end,173);
  Rotate("BPlate","x",0,-39,.43f,-39,.61f,10,.82f,0,end,0);
  Alpha("Notice",0,0,.32f,0,.47f,1,end,1);
  Y("Notice",0,-32,.32f,-33,.51f,-55,.66f,-53,end,-53);
  EditorUtility.SetDirty(take);
 }
 public static void PressZeroHud(){
  cn=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/BackbeatSans.ttf"); en=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/Anton.ttf");
  if(!cn||!en)throw new Exception("UI fonts were not loaded.");
  const string file=U+"BackbeatUI.prefab";var prefab=PrefabUtility.LoadPrefabContents(file);root=(T)prefab.transform;
  try{
   if(F("HUD/ZeroFinal")||F("CityMap/Detail/ZeroFinalNote"))throw new Exception("Use the unchanged seven-chapter baseline.");
   ZeroAssembly();if(!PrefabUtility.SaveAsPrefabAsset(prefab,file))throw new Exception("Could not save UI prefab.");
   AssetDatabase.SaveAssets();Debug.Log("ZERO HUD SAVED");
  }finally{PrefabUtility.UnloadPrefabContents(prefab);}
 }
}


