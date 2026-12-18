// Offline authoring in an isolated Unity project. Only the native prefab is published.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using Object=UnityEngine.Object;
public static class RC1Press {
 const string U="Assets/Resources/Backbeat/UI/";
 static void AddStreet(Transform lane,string name,string icon,string label,string color){
  var go=new GameObject("RouteVisual",typeof(RectTransform));var r=(RectTransform)go.transform;r.SetParent(lane,false);r.sizeDelta=new Vector2(1334,524);
  Image(r,"Plate","TourBoard",new Vector2(0,0),new Vector2(1260,490),"FFFFFF");
  Image(r,"Texture","TourCity",new Vector2(0,0),new Vector2(1170,430),"95D5DBB0");
  Image(r,"Wing",name=="TIDE"?"TourWingTide":"TourWingSky",new Vector2(0,-124),new Vector2(1010,100),color);
  Image(r,"Icon",icon,new Vector2(-345,40),new Vector2(214,214),"FFFFFF");
  var font=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/BackbeatSans.ttf");
  Text(r,"Name",label,new Vector2(100,36),new Vector2(820,122),90,font,"FFF6DF");
  Text(r,"Channel","BACKBEAT   /   CITY SIGNAL",new Vector2(120,-100),new Vector2(730,65),44,font,color);
  r.gameObject.SetActive(false);
 }
 static RectTransform Rect(Transform p,string n,Vector2 at,Vector2 sz){var go=new GameObject(n,typeof(RectTransform));var r=(RectTransform)go.transform;r.SetParent(p,false);r.anchoredPosition=at;r.sizeDelta=sz;return r;}
 static Color C(string v){Color c;if(!ColorUtility.TryParseHtmlString("#"+v,out c))throw new Exception(v);return c;}
 static void Image(Transform p,string n,string sprite,Vector2 at,Vector2 sz,string col){var t=Rect(p,n,at,sz);var im=t.gameObject.AddComponent<Image>();im.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+sprite+".png");if(!im.sprite)throw new Exception(sprite);im.color=C(col);im.raycastTarget=false;}
 static void Text(Transform p,string n,string value,Vector2 at,Vector2 sz,int size,Font font,string col){var t=Rect(p,n,at,sz);var label=t.gameObject.AddComponent<Text>();label.font=font;label.text=value;label.fontSize=size;label.color=C(col);label.alignment=TextAnchor.MiddleCenter;label.raycastTarget=false;label.resizeTextForBestFit=true;label.resizeTextMinSize=size-18;label.resizeTextMaxSize=size;label.horizontalOverflow=HorizontalWrapMode.Wrap;label.verticalOverflow=VerticalWrapMode.Truncate;}
 public static void Run(){
  var path=U+"BackbeatUI.prefab";var pf=PrefabUtility.LoadPrefabContents(path);
  try{
   var pending=pf.transform.Find("CityMap/Pending");if(!pending)throw new Exception("Pending");
   // The serialized value is a truthful fallback even before data arrives.
   pending.Find("Name").GetComponent<Text>().text="暂选唱片";pending.Find("State").GetComponent<Text>().text="未装入 · ESC 可改选";
   var fallback=new GameObject("Fallback",typeof(RectTransform));var fb=(RectTransform)fallback.transform;fb.SetParent(pending,false);fb.sizeDelta=new Vector2(427,86);
   Image(fb,"Badge","AirBeat",new Vector2(-162,0),new Vector2(67,52),"25F6ED");
   Text(fb,"Notice","路线预览  /  未装入",new Vector2(35,0),new Vector2(272,50),24,AssetDatabase.LoadAssetAtPath<Font>(U+"Type/BackbeatSans.ttf"),"FFF6DF");
   foreach(var side in new[]{"A","B"}){var lane=pf.transform.Find("Wipe/Lane"+side);if(lane.Find("RouteVisual"))throw new Exception("already patched");AddStreet(lane,side=="A"?"TIDE":"SKY",side=="A"?"TourPin05":"TourPin06",side=="A"?"霓潮码头":"霓虹高架",side=="A"?"25F6ED":"FFC58D");}
   if(!PrefabUtility.SaveAsPrefabAsset(pf,path))throw new Exception("save failed");AssetDatabase.SaveAssets();Debug.Log("RC1_PREFAB_PRESSED");
  }finally{PrefabUtility.UnloadPrefabContents(pf);}
 }
}
