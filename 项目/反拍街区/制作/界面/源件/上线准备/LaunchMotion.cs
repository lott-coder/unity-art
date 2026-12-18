using System;using System.Linq;using UnityEngine;using UnityEditor;
public static class LaunchMotion{
 const string U="Assets/Resources/Backbeat/UI/Motion/";
 static void Curve(AnimationClip clip,string p,Type t,string prop,params float[] points){var c=new AnimationCurve();for(int i=0;i<points.Length;i+=2)c.AddKey(points[i],points[i+1]);for(int i=0;i<c.length;i++){AnimationUtility.SetKeyLeftTangentMode(c,i,AnimationUtility.TangentMode.ClampedAuto);AnimationUtility.SetKeyRightTangentMode(c,i,AnimationUtility.TangentMode.ClampedAuto);}AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(p,t,prop),c);}
 public static void Run(){
  var old=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"RadioAirTitleCity.anim");var radio=UnityEngine.Object.Instantiate(old);radio.name="RadioCoastCross";AssetDatabase.CreateAsset(radio,U+radio.name+".anim");
  var clip=new AnimationClip{name="CoastArrival",frameRate=60};AssetDatabase.CreateAsset(clip,U+clip.name+".anim");
  Curve(clip,"Day",typeof(RectTransform),"m_AnchoredPosition.x",0,520,.18f,380,.48f,-70,.76f,12,1.15f,0);
  Curve(clip,"Day",typeof(RectTransform),"m_AnchoredPosition.y",0,-140,.18f,-72,.48f,18,.76f,-5,1.15f,0);
  Curve(clip,"Day",typeof(Transform),"localEulerAnglesRaw.z",0,-13,.18f,-10,.52f,3,.84f,-1,1.15f,0);
  foreach(string axis in new[]{"x","y"})Curve(clip,"Day",typeof(Transform),"m_LocalScale."+axis,0,1.55f,.2f,1.48f,.58f,1.1f,.9f,.99f,1.15f,1);
  Curve(clip,"Nodes",typeof(CanvasGroup),"m_Alpha",0,0,.47f,0,.76f,1,1.15f,1);
  Curve(clip,"Edges",typeof(CanvasGroup),"m_Alpha",0,0,.4f,0,.72f,1,1.15f,1);
  Curve(clip,"Detail",typeof(CanvasGroup),"m_Alpha",0,0,.63f,0,.94f,1,1.15f,1);
  Curve(clip,"Legend",typeof(CanvasGroup),"m_Alpha",0,0,.63f,0,.94f,1,1.15f,1);
  AssetDatabase.SaveAssets();Debug.Log("LAUNCH_MOTION_SAVED");
 }
}
