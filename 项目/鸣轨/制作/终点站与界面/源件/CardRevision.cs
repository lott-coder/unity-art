using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;

public static class CardRevision{
 public static void Replace(){
 const string path=Station.dir+"RailHud.prefab";
 var old=Station.dir+"RailSpanner.png";var revised=Station.dir+"RailKatana.png";
 if(AssetDatabase.LoadAssetAtPath<Sprite>(old)){
 string msg=AssetDatabase.MoveAsset(old,revised);if(!string.IsNullOrEmpty(msg))throw new Exception(msg);
 }
 var p=PrefabUtility.LoadPrefabContents(path);
 try{
 var xi=p.transform.Find("Select/Xi");
 xi.Find("Style").GetComponent<Text>().text="单刀控距";
 xi.Find("Tactic").GetComponent<Text>().text="快斩接双手横斩";
 if(xi.Find("Crest").GetComponent<Image>().sprite!=AssetDatabase.LoadAssetAtPath<Sprite>(revised))throw new Exception("Unexpected crest");
 PrefabUtility.SaveAsPrefabAsset(p,path);
 }finally{PrefabUtility.UnloadPrefabContents(p);}
 AssetDatabase.SaveAssets();Review.Render();
 }
}

