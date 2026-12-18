// Isolated Prefab inspection. Never saved in the target project.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using Object=UnityEngine.Object;
using R=UnityEngine.RectTransform;
public partial class Bind{
 static Camera lens;static string output;static EventSystem es;static Canvas canvas;
 static List<string> checks=new List<string>();
 static string[] keys={"Coffin/Open","Cinema","Alert","Title/Continue","Pause/Resume","Settings/Shake","Rest/Grow","Growth/Stamina","Arts/Alt","Inscription/Back","Death/Retry","Chain/Cancel","Offering/Inherit","Commit/Cancel","Confirm/Cancel","Seal","Chapter/Continue","HUD"};
 static void Size(int w,int h){
  if(lens.targetTexture){var old=lens.targetTexture;lens.targetTexture=null;old.Release();Object.DestroyImmediate(old);}
  lens.targetTexture=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);
  lens.orthographicSize=Mathf.Max(540,960f*h/w);lens.aspect=(float)w/h;
  root.sizeDelta=new Vector2(lens.orthographicSize*2*w/h,lens.orthographicSize*2);
 }
 static void Capture(string name,bool check=false){
  Canvas.ForceUpdateCanvases();lens.Render();Canvas.ForceUpdateCanvases();lens.Render();
  if(check)foreach(var t in root.GetComponentsInChildren<Text>()){
    var g=t.cachedTextGenerator;var total=t.text.Count(z=>z!='\n'&&z!='\r');
    if(g.characterCountVisible<total-1)checks.Add("CLIP "+name+" "+t.name+" "+g.characterCountVisible+"/"+total+" "+t.text);
    foreach(var ch in t.text)if(!char.IsWhiteSpace(ch)&&!t.font.HasCharacter(ch))checks.Add("MISSING "+ch);
  }
  var rt=lens.targetTexture;RenderTexture.active=rt;
  var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
  tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
  File.WriteAllBytes(Path.Combine(output,name+".jpg"),tex.EncodeToJPG(94));RenderTexture.active=null;Object.DestroyImmediate(tex);
 }
 static void Toggle(R b,string n,bool on=true){b.Find(n).gameObject.SetActive(on);}
 static R Open(string k){
  es.SetSelectedGameObject(null);
  foreach(R child in root)child.gameObject.SetActive(child.name=="Board"||child.name==k.Split('/')[0]);
  var p=(R)root.Find(k.Split('/')[0]);if(k.Contains("/"))es.SetSelectedGameObject(root.Find(k).gameObject);
  Canvas.ForceUpdateCanvases();return p;
 }
 static void Checks(R b){
  Canvas.ForceUpdateCanvases();var ray=root.GetComponent<GraphicRaycaster>();
  foreach(var bt in b.GetComponentsInChildren<Button>()){
   var rt=(R)bt.transform;
   var ps=lens.WorldToScreenPoint(rt.position);
   var pd=new PointerEventData(es){button=PointerEventData.InputButton.Left,position=ps};
   var list=new List<RaycastResult>();ray.Raycast(pd,list);
   checks.Add((list.Count!=0&&list[0].gameObject==bt.gameObject?"HIT ":"MISS ")+b.name+"/"+bt.name+" "+(list.Count>0?list[0].gameObject.name:"none"));
   es.SetSelectedGameObject(bt.gameObject);
   if(bt.image.overrideSprite!=bt.spriteState.selectedSprite) checks.Add("BAD SELECT "+bt.name);
   bt.OnPointerDown(pd);
   if(bt.image.overrideSprite!=bt.spriteState.pressedSprite)checks.Add("BAD PRESS "+bt.name);
   bt.OnPointerUp(pd);es.SetSelectedGameObject(null);bt.OnPointerEnter(pd);
   if(bt.image.overrideSprite!=bt.spriteState.highlightedSprite)checks.Add("BAD HOVER "+bt.name);
   bt.OnPointerExit(pd);bt.interactable=false;
   if(bt.image.overrideSprite!=bt.spriteState.disabledSprite)checks.Add("BAD OFF "+bt.name);
   bt.interactable=true;
  }
 }
 static void Sample(R b,string n,float t){
  var ac=b.GetComponent<Animator>().runtimeAnimatorController;
  var clip=ac.animationClips.First(x=>x.name==b.name+n);clip.SampleAnimation(b.gameObject,t);
 }
 public static void Test(){
  if(Environment.GetEnvironmentVariable("PALL_REMAKE")=="1")Make();
  output=Environment.GetEnvironmentVariable("PALL_OUT");
  root=(R)Object.Instantiate(Resources.Load<GameObject>("Procession/UI/ProcessionUI")).transform;
  es=new GameObject("EventSystem").AddComponent<EventSystem>();
  lens=new GameObject("Lens").AddComponent<Camera>();lens.clearFlags=CameraClearFlags.SolidColor;
  lens.backgroundColor=C("302b30");lens.orthographic=true;lens.transform.position=new Vector3(0,0,-100);
  canvas=root.GetComponent<Canvas>();root.GetComponent<CanvasScaler>().enabled=false;
  canvas.renderMode=RenderMode.WorldSpace;canvas.worldCamera=lens;root.position=Vector3.zero;root.localScale=Vector3.one;
  Size(1920,1080);
  foreach(var a in root.GetComponentsInChildren<Animator>(true))a.enabled=false;
    int channels=0;
  foreach(var a in root.GetComponentsInChildren<Animator>(true)){
   foreach(var c in a.runtimeAnimatorController.animationClips){
    foreach(var curve in AnimationUtility.GetCurveBindings(c)){
     var obj=AnimationUtility.GetAnimatedObject(a.gameObject,curve);
     if(!obj)checks.Add("UNRESOLVED "+a.name+"/"+curve.path+" "+curve.propertyName);else channels++;
    }
   }
  }
  checks.Add("CURVES "+channels);
  var bg=new Texture2D(2,2);bg.LoadImage(File.ReadAllBytes(Environment.GetEnvironmentVariable("PALL_BG")));
  var scenic=Box(root,"Board",0,0,0,0);Stretch(scenic);scenic.SetAsFirstSibling();
  var img=scenic.gameObject.AddComponent<RawImage>();img.texture=bg;img.raycastTarget=false;
  img.uvRect=new Rect(0,0,1,1);
  foreach(string k in keys){
    var b=Open(k);
    if(k=="Rest"||k=="HUD")bg.LoadImage(File.ReadAllBytes(Environment.GetEnvironmentVariable("PALL_BG").Replace("Cathedral_07",k=="Rest"?"Cathedral_00":"Cathedral_07")));if(k=="HUD"){
     foreach(var n in new[]{"Borrow","Star","Step","Boss","Lock"})Toggle(b,n);
     Toggle(b,"Gear/Sword",false);Toggle(b,"Gear/Staff");b.Find("Gear/Weapon").GetComponent<Text>().text="法杖";
     b.Find("Gear/Art").GetComponent<Text>().text="挽星";
    }
    Capture(b.name,true);Checks(b);
  }
  Size(1280,720);var h=Open("HUD");foreach(string n in new[]{"Step","Boss","Star","Gear/Staff"})Toggle(h,n,false);
  foreach(string n in new[]{"Gear/Knife","Gear/Empty","Enemy","Toast"}) Toggle(h,n);
  h.Find("Gear/Weapon").GetComponent<Text>().text="短刀";h.Find("Gear/Art").GetComponent<Text>().text="缝影";
  Toggle(h,"Gear/Flask",false);h.Find("Gear/Flasks").GetComponent<Text>().text="0 / 3";h.Find("Purse/Embers").GetComponent<Text>().text="99999999";
  Capture("Enemy720",true);
  foreach(string n in new[]{"Lock","Enemy","Borrow","Toast","Gear","Purse","Vitals"})Toggle(h,n,false);
  foreach(string n in new[]{"Hint","Prompt"})Toggle(h,n);
  h.Find("Prompt/Key").GetComponent<Text>().text="A";h.Find("Prompt/Label").GetComponent<Text>().text="拾回遗烬    175";
  Capture("Prompt720",true);
  var off=Open("Offering/Profane");
  off.Find("Hint").GetComponent<Text>().text="十字键  选择       A  查看确认       B  暂离，保留遗骸";
  Capture("Pad720",true);
  Size(1280,960);var title=Open("Title/NewGame");title.Find("Continue").GetComponent<Button>().interactable=false;
  Capture("Title43",true);
  Size(2520,1080);Capture("TitleWide",true);title.Find("Continue").GetComponent<Button>().interactable=true;
  var cm=Open("Commit/Confirm");Toggle(cm,"Bury",false);Toggle(cm,"Profane");
  cm.Find("Heading").GetComponent<Text>().text="交出遗骸，亵渎奥铎？";
  cm.Find("Body").GetComponent<Text>().text=effect[2];cm.Find("Warning").GetComponent<Text>().text="交出后，无法再安葬或继承这具遗骸。";
  cm.Find("Confirm/Label").GetComponent<Text>().text="交出并亵渎";
  Capture("CommitWide",true);
  Size(1280,720);Sample(cm,"Enter",.1f);Capture("Transition10");checks.Add("IN_TRANSIT "+cm.Find("Heading").GetComponent<CanvasGroup>().alpha);
  Sample(cm,"Enter",.32f);Capture("Transition32");
  checks.Add("clip xscale "+cm.Find("Filigree").localScale.x+" alpha "+cm.GetComponent<CanvasGroup>().alpha);
  if(Environment.GetEnvironmentVariable("PALL_MOTION")=="1")Movie();
  File.WriteAllLines(Path.Combine(output,"Checks.txt"),checks);
  Debug.Log("PROCESSION CHECKS DONE");
 }
 static void Movie(){
  string old=output; output=Directory.GetParent(Application.dataPath).Parent.FullName+"/reel";Directory.CreateDirectory(output);
  var title=Open("Title/Continue");
  for(int j=0;j<=250;j++){Sample(title,"Tide",j/24f);Capture("T"+j.ToString("000"));}
  var sel=Open("Offering/Bury");
  var card=(R)root.Find("Commit");var stamp=(R)root.Find("Seal");
  foreach(var p in new[]{card,stamp}){Toggle(p,"Bury",false);Toggle(p,"Profane");}
  stamp.Find("Heading").GetComponent<Text>().text="奥铎的遗骸已遭亵渎";
  stamp.Find("Body").GetComponent<Text>().text=effect[2];
  card.Find("Hint").GetComponent<Text>().text="十字键  选择       A  确定       B  取消";
  for(int j=0;j<204;j++){
   float t=j/30f;
   bool seal=t>=5.24f;
   float u=(t<3.48f?t-1.17f:t-3.48f);
   bool reveal=(t>=1.17f&&t<2.8f||t>=3.48f)&&!seal;
   bool close=t>=2.575f&&t<2.8f;
   bool press=t>=4.88f;
   string target=t<.35f?"Bury":t<.72f?"Inherit":"Profane";
   es.SetSelectedGameObject(null);
   sel.gameObject.SetActive(!seal);card.gameObject.SetActive(reveal);stamp.gameObject.SetActive(seal);
   if(seal)Sample(stamp,"Enter",Mathf.Min(.48f,t-5.24f));
   else{
    var row=sel.Find(target);sel.GetComponent<CanvasGroup>().interactable=true;
    Toggle(sel,"Profane/Icon",!reveal);
    es.SetSelectedGameObject(row.gameObject);
    if(reveal){
     Sample(card,close?"Return":"Enter",close?t-2.575f:Mathf.Min(.32f,u));
     var focus=card.Find(t>4.36f?"Confirm":"Cancel");
     es.SetSelectedGameObject(focus.gameObject);
     if(press)focus.GetComponent<Button>().OnPointerDown(new PointerEventData(es){button=PointerEventData.InputButton.Left});
    }
   }
   Capture("R"+j.ToString("000"));
  }
  output=old;
  es.SetSelectedGameObject(null);
  offChecks(sel,card);
 }
 static void offChecks(R sel,R card){
  Open("Offering/Profane");card.gameObject.SetActive(true);
  sel.GetComponent<CanvasGroup>().blocksRaycasts=false;
  sel.GetComponent<CanvasGroup>().interactable=false;
  Toggle(sel,"Profane/Icon",false);
  Sample(card,"Enter",.1f);Capture("HandoffWith");Toggle(card,"Profane",false);Capture("HandoffWithout");Toggle(card,"Profane");
  Sample(card,"Enter",.32f);Checks(card);
  for(int i=0;i<3;i++){
   foreach(string key in names)Toggle(card,key,key==names[i]);
   foreach(float at in new[]{.03f,.12f,.19f,.285f}){
    var mark=(R)card.Find(names[i]);Sample(card,"Enter",at);Vector2 p=mark.anchoredPosition;float z=mark.localScale.x;
    Sample(card,"Enter",Mathf.Min(.32f,at+.03f));Sample(card,"Enter",at);
    if(Vector2.Distance(p,mark.anchoredPosition)>.01f||Math.Abs(z-mark.localScale.x)>.001f)throw new Exception("Discontinuous");
    Sample(card,"Enter",0);var expected=new Vector2((i-1)*550,105);
    if(Vector2.Distance(mark.anchoredPosition,expected)>.01f) throw new Exception("Wrong source");
    Sample(card,"Enter",.32f);if(Vector2.Distance(mark.anchoredPosition,new Vector2(0,287))>.01f)throw new Exception("Wrong destination");
    Sample(card,"Return",.225f);if(Vector2.Distance(mark.anchoredPosition,expected)>.01f)throw new Exception("Wrong return");
    checks.Add("REVERSE "+names[i]+" "+at+" ok");
   }
  }
  var tit=Open("Title/Continue");
  foreach(var k in new[]{"Continue","NewGame","Settings","Quit"}){
   var bt=tit.Find(k).GetComponent<Button>();es.SetSelectedGameObject(bt.gameObject);ChecksFocus(tit,k);
  }
  var a=tit.Find("Continue").GetComponent<Button>();es.SetSelectedGameObject(a.gameObject);
  var pd=new PointerEventData(es){button=PointerEventData.InputButton.Left};
  a.OnPointerDown(pd);Capture("Pressed");a.OnPointerUp(pd);es.SetSelectedGameObject(null);a.OnPointerEnter(pd);Capture("Hover");a.OnPointerExit(pd);a.interactable=false;Capture("Disabled");
 }
 static void ChecksFocus(R tit,string key){
  int count=tit.GetComponentsInChildren<Button>().Count(b=>b.image.overrideSprite==b.spriteState.selectedSprite);
  if(count!=1)throw new Exception("Unexpected focus count "+count+" "+key);checks.Add("FOCUS "+key+" ok");
 }

}






