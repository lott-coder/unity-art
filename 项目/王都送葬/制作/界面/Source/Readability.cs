// Same prefab, local changes after comparison with project camera views.
using System;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using R=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public partial class Bind {
 static void Refine(){
  string path=U+"ProcessionUI.prefab";
  var go=PrefabUtility.LoadPrefabContents(path);
  try {
   var hud=(R)go.transform.Find("HUD");
   ((R)hud.Find("Hint")).anchoredPosition=new Vector2(0,81);
   ((R)hud.Find("Prompt")).anchoredPosition=new Vector2(0,174);
   var num=(R)hud.Find("Vitals");
   if(!num.Find("ShadeHP")){
    I(num,"ShadeHP","Shadow",193,-48,300,74,.96f).transform.SetSiblingIndex(1);
    I(num,"ShadeSP","Shadow",222,20,231,82,.96f).transform.SetSiblingIndex(2);
   }
   foreach(string k in new[]{"HealthValue","StaminaValue"}){
    var t=num.Find(k).GetComponent<Text>();t.fontSize=25;t.resizeTextMaxSize=25;t.color=C(Paper);
   }
   foreach(var key in new[]{"Chapter/Body","Rest/Summary","Coffin/Body","HUD/Enemy/Status"}){
    var o=go.transform.Find(key).gameObject;
    if(!o.GetComponent<Shadow>()){var sh=o.AddComponent<Shadow>();sh.effectColor=C("000000",.82f);sh.effectDistance=new Vector2(1.4f,-1.8f);}
   }
   var empty=(R)hud.Find("Gear/Empty");
   if(!empty.Find("Strike")){
    var flask=empty.GetComponent<Image>();flask.sprite=S("Flask");flask.color=C("928b81");empty.sizeDelta=new Vector2(64,64);
    I(empty,"Strike","Empty",0,0,64,64);

   }
   PrefabUtility.SaveAsPrefabAsset(go,path);
  }finally{PrefabUtility.UnloadPrefabContents(go);}
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
 }
 static void Compare(string suffix){
  output=Environment.GetEnvironmentVariable("PALL_OUT");
  root=(R)Object.Instantiate(Resources.Load<GameObject>("Procession/UI/ProcessionUI")).transform;
  lens=new GameObject("Probe").AddComponent<Camera>();lens.clearFlags=CameraClearFlags.SolidColor;
  lens.backgroundColor=C("fff2cf");lens.orthographic=true;lens.transform.position=new Vector3(0,0,-100);
  canvas=root.GetComponent<Canvas>();root.GetComponent<CanvasScaler>().enabled=false;
  canvas.renderMode=RenderMode.WorldSpace;canvas.worldCamera=lens;root.position=Vector3.zero;root.localScale=Vector3.one;
  Size(960,540);
  var b=(R)root.Find("HUD");Toggle(root,"Title",false);Toggle(root,"HUD");Toggle(b,"Gear",false);Toggle(b,"Purse",false);
  Capture("Bright"+suffix);
  Toggle(b,"Vitals",false);Toggle(b,"Hint");b.Find("Hint/Label").GetComponent<Text>().text="落足时躲入青环，或翻滚，或瞬按 C 借步";
  var bg=new Texture2D(2,2);bg.LoadImage(File.ReadAllBytes(Path.Combine(output,"Route/04-shield.png")));
  var scenic=Box(root,"Board",0,0,0,0);Stretch(scenic);scenic.SetAsFirstSibling();scenic.gameObject.AddComponent<RawImage>().texture=bg;
  Capture("Sightline"+suffix);
  var rt=lens.targetTexture;lens.targetTexture=null;rt.Release();Object.DestroyImmediate(rt);Object.DestroyImmediate(bg);
  Object.DestroyImmediate(root.gameObject);Object.DestroyImmediate(lens.gameObject);
 }
 public static void Recheck(){
  Compare("Before");Refine();Compare("After");Test();
 }
}

