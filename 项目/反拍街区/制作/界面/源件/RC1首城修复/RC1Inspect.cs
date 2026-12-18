using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System.IO;
using System.Linq;
public static class RC1Inspect {
 public static void Run(){
  var pf=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Resources/Backbeat/UI/BackbeatUI.prefab");
  foreach(var path in new[]{"Wipe/LaneA","Wipe/LaneB","CityMap/Pending","CityMap/Mode","Relay/Body"}){
   var t=pf.transform.Find(path);Debug.Log("INSPECT "+path);
   foreach(var c in t.GetComponentsInChildren<Transform>(true)){
    var rt=c as RectTransform;var img=c.GetComponent<Image>();var txt=c.GetComponent<Text>();var group=c.GetComponent<CanvasGroup>();
    Debug.Log("  "+AnimationUtility.CalculateTransformPath(c,pf.transform)+" act="+c.gameObject.activeSelf+" pos="+(rt?rt.anchoredPosition.ToString():"none")+" size="+(rt?rt.sizeDelta.ToString():"none")+" sprite="+(img&&img.sprite?img.sprite.name:"none")+" text="+(txt?txt.text:"none")+" alpha="+(group?group.alpha.ToString():"none"));
   }
  }
 }
}
