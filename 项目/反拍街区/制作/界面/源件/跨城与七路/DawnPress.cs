using System;using UnityEngine;using UnityEngine.UI;using UnityEditor;using Object=UnityEngine.Object;
public static class DawnPress{
 const string U="Assets/Resources/Backbeat/UI/";static Transform root;
 static RectTransform N(Transform p,string name,float x,float y,float w,float h){var g=new GameObject(name,typeof(RectTransform));g.layer=5;var r=(RectTransform)g.transform;r.SetParent(p,false);r.anchoredPosition=new Vector2(x,y);r.sizeDelta=new Vector2(w,h);return r;}
 static Image I(Transform p,string name,string sprite){var r=N(p,name,0,0,1920,1080);var i=r.gameObject.AddComponent<Image>();i.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+sprite+".png");if(!i.sprite)throw new Exception(sprite);i.raycastTarget=false;return i;}
 static void Curve(AnimationClip a,string path,Type type,string property,params float[] vals){var c=new AnimationCurve();for(int i=0;i<vals.Length;i+=2)c.AddKey(vals[i],vals[i+1]);for(int i=0;i<c.length;i++){AnimationUtility.SetKeyLeftTangentMode(c,i,AnimationUtility.TangentMode.ClampedAuto);AnimationUtility.SetKeyRightTangentMode(c,i,AnimationUtility.TangentMode.ClampedAuto);}AnimationUtility.SetEditorCurve(a,EditorCurveBinding.FloatCurve(path,type,property),c);}
 static AnimationClip NewClip(string name){var path=U+"Motion/"+name+".anim";var c=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);if(c)c.ClearCurves();else{c=new AnimationClip{name=name,frameRate=60};AssetDatabase.CreateAsset(c,path);}return c;}
 public static void Run(){
  var path=U+"BackbeatUI.prefab";var pf=PrefabUtility.LoadPrefabContents(path);root=pf.transform;
  try{
   foreach(string side in new[]{"A","B"}){var v=root.Find("Wipe/Lane"+side+"/RouteVisual");v.Find("Texture").GetComponent<Image>().color=new Color(1,1,1,0);var scenery=v.Find("Scenery").GetComponent<Image>();scenery.color=Color.white;v.Find("Icon").gameObject.SetActive(false);var label=v.Find("Name").GetComponent<Text>();label.color=new Color(.04f,.06f,.12f,1);var bar=I(v,"NamePlate","Sulfur");((RectTransform)bar.transform).anchoredPosition=new Vector2(100,36);((RectTransform)bar.transform).sizeDelta=new Vector2(820,110);bar.transform.SetSiblingIndex(label.transform.GetSiblingIndex());}
   var q=N(root,"DawnCross",0,0,1920,1080);q.gameObject.AddComponent<Animator>();var cg=q.gameObject.AddComponent<CanvasGroup>();cg.blocksRaycasts=false;cg.interactable=false;
   I(q,"Night","Night");I(q,"Horizon","DawnHorizon");I(q,"CloudLeft","DawnCloudLeft");I(q,"CloudRight","DawnCloudRight");q.SetSiblingIndex(root.Find("Relay").GetSiblingIndex());q.gameObject.SetActive(false);
   var a=NewClip("DawnCrossScene");Curve(a,"Horizon",typeof(Image),"m_Color.a",0,0,.28f,0,.83f,1,1.55f,1);Curve(a,"Night",typeof(Image),"m_Color.a",0,1,.4f,1,.85f,0,1.55f,0);
   Curve(a,"CloudLeft",typeof(RectTransform),"m_AnchoredPosition.x",0,-1100,.32f,-390,.68f,80,1.16f,-620,1.55f,-1150);Curve(a,"CloudRight",typeof(RectTransform),"m_AnchoredPosition.x",0,1100,.32f,390,.68f,-80,1.16f,620,1.55f,1150);
   Curve(a,"CloudLeft",typeof(RectTransform),"m_AnchoredPosition.y",0,210,.62f,30,1.55f,-80);Curve(a,"CloudRight",typeof(RectTransform),"m_AnchoredPosition.y",0,-210,.62f,-30,1.55f,80);
   var b=NewClip("DawnCrossRelay");string pathBody="Body";
   Curve(b,pathBody,typeof(RectTransform),"m_AnchoredPosition.x",0,33,.24f,-150,.66f,55,1.14f,280,1.55f,33);
   Curve(b,pathBody,typeof(RectTransform),"m_AnchoredPosition.y",0,423,.24f,180,.66f,10,1.14f,175,1.55f,423);
   foreach(string axis in new[]{"x","y"})Curve(b,pathBody,typeof(Transform),"m_LocalScale."+axis,0,.217f,.24f,.48f,.66f,.72f,1.14f,.39f,1.55f,.217f);
   Curve(b,pathBody,typeof(Transform),"localEulerAnglesRaw.y",0,-14,.24f,31,.66f,-24,1.14f,17,1.55f,-14);Curve(b,pathBody,typeof(Transform),"localEulerAnglesRaw.z",0,7,.4f,-18,.8f,19,1.2f,-5,1.55f,7);
   Curve(b,"Body/Dial",typeof(Transform),"localEulerAnglesRaw.z",0,-20,.45f,120,1.04f,285,1.55f,340);Curve(b,"Body/Disc",typeof(CanvasGroup),"m_Alpha",0,1,1.55f,1);
   if(!PrefabUtility.SaveAsPrefabAsset(pf,path))throw new Exception("save failed");AssetDatabase.SaveAssets();Debug.Log("DAWN_PRESS_OK");
  }finally{PrefabUtility.UnloadPrefabContents(pf);}
 }
}
