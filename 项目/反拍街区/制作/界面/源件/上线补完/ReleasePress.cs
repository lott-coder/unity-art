using System;using System.Linq;using UnityEngine;using UnityEngine.UI;using UnityEditor;using UnityEditor.Animations;using Object=UnityEngine.Object;
public static class ReleasePress{
 const string U="Assets/Resources/Backbeat/UI/";static Transform root;static Font font;
 static Transform F(string p)=>root.Find(p)??throw new Exception(p);
 static Color C(string s){Color v;if(!ColorUtility.TryParseHtmlString("#"+s,out v))throw new Exception(s);return v;}
 static RectTransform N(Transform p,string n,float x,float y,float w,float h){var q=new GameObject(n,typeof(RectTransform));q.layer=5;var t=(RectTransform)q.transform;t.SetParent(p,false);t.anchoredPosition=new Vector2(x,y);t.sizeDelta=new Vector2(w,h);return t;}
 static Image I(Transform p,string n,string sprite,float x,float y,float w,float h,string co="FFFFFF"){var t=N(p,n,x,y,w,h);var im=t.gameObject.AddComponent<Image>();im.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+sprite+".png");if(!im.sprite)throw new Exception(sprite);im.color=C(co);im.raycastTarget=false;return im;}
 static Text T(Transform p,string n,string text,float x,float y,float w,float h,int size,string co="FFF6DF"){var q=N(p,n,x,y,w,h);var t=q.gameObject.AddComponent<Text>();t.font=font;t.text=text;t.fontSize=size;t.color=C(co);t.alignment=TextAnchor.MiddleCenter;t.resizeTextForBestFit=true;t.resizeTextMinSize=Mathf.Max(14,size-8);t.resizeTextMaxSize=size;t.raycastTarget=false;return t;}
 static void Key(AnimationClip c,string path,Type type,string prop,params float[] v){var a=new AnimationCurve();for(int i=0;i<v.Length;i+=2)a.AddKey(v[i],v[i+1]);for(int i=0;i<a.length;i++){AnimationUtility.SetKeyLeftTangentMode(a,i,AnimationUtility.TangentMode.ClampedAuto);AnimationUtility.SetKeyRightTangentMode(a,i,AnimationUtility.TangentMode.ClampedAuto);}AnimationUtility.SetEditorCurve(c,EditorCurveBinding.FloatCurve(path,type,prop),a);}
 static AnimationClip Clip(string n){var a=new AnimationClip{name=n,frameRate=60};AssetDatabase.CreateAsset(a,U+"Motion/"+n+".anim");return a;}
 static void Rin(){
  var p=F("Cast/Rin/Plaque/Portrait");var im=p.Find("Still").GetComponent<Image>();var c=Clip("RinSelectUILoop");
  var keys=Enumerable.Range(0,24).Select(k=>new ObjectReferenceKeyframe{time=k*4f/60f,value=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/TourRin"+(k*4).ToString("00")+".png")}).ToArray();
  AnimationUtility.SetObjectReferenceCurve(c,EditorCurveBinding.PPtrCurve("Still",typeof(Image),"m_Sprite"),keys);var loop=AnimationUtility.GetAnimationClipSettings(c);loop.loopTime=true;AnimationUtility.SetAnimationClipSettings(c,loop);var bank=AnimatorController.CreateAnimatorControllerAtPathWithClip(U+"Motion/RinSelectUI.controller",c);var an=p.gameObject.AddComponent<Animator>();an.runtimeAnimatorController=bank;an.updateMode=AnimatorUpdateMode.UnscaledTime;
  var cast=F("Cast");foreach(var s in new[]{"Apai","Mio","Rin"}){var q=cast.Find(s);var clip=Clip("CastBrowse"+s);Key(clip,"",typeof(RectTransform),"m_AnchoredPosition.x",0,0,.16f,0,.30f,0);Key(clip,"",typeof(Transform),"m_LocalScale.x",0,.63f,.18f,1.04f,.30f,1);Key(clip,"",typeof(Transform),"m_LocalScale.y",0,.63f,.18f,1.04f,.30f,1);}
 }
 static void Library(){
  var source=F("TourCrate");var p=Object.Instantiate(source.gameObject,root,false).transform;p.name="ReleaseCrate";p.gameObject.SetActive(false);
  for(int i=10;i<=13;i++){var q=Object.Instantiate(p.Find("Slot9").gameObject,p,false).transform;q.name="Slot"+i;q.gameObject.SetActive(false);}
  var res=Object.Instantiate(F("TourResult").gameObject,root,false).transform;res.name="ReleaseResult";res.gameObject.SetActive(false);
  var hist=res.Find("History");for(int i=10;i<=14;i++){var q=Object.Instantiate(hist.Find("Stop9").gameObject,hist,false).transform;q.name="Stop"+i;q.gameObject.SetActive(false);}
  var summary=N(res,"ReleaseSummary",430,-315,720,160);I(summary,"Plate","TourBoard",0,0,720,160);T(summary,"Progress","地点  14 / 14    ·    唱片  13 / 13",0,48,660,40,26,"25F6ED");T(summary,"Records","本局唱片  /  13 张",0,0,660,40,25);T(summary,"Paging","路线与唱片翻页  /  ←  →",0,-47,660,40,22,"FFBE64");
 }
 static void Info(){
  var b=F("HUD/LaunchInfo");var c=Clip("LaunchInfoPulse");Key(c,"",typeof(Transform),"m_LocalScale.x",0,.93f,.12f,1.04f,.24f,1);Key(c,"",typeof(Transform),"m_LocalScale.y",0,.93f,.12f,1.04f,.24f,1);
  var h=F("HUD");var p=N(h,"EnemyNotice",0,300,620,92);I(p,"Plate","TourBoard",0,0,620,92);T(p,"Kind","精英",-215,0,120,48,25,"FFBE64");T(p,"Name","锚王 ANCHOR",45,0,440,52,30);p.gameObject.SetActive(false);
  var x=N(h,"ReleaseRecordProc",570,-205,550,76);I(x,"Plate","TourBoard",0,0,550,76);I(x,"Icon","Disc22",-218,0,64,64);T(x,"Name","背拍",-72,0,180,40,25,"DCFF14");T(x,"Status","已触发",120,0,185,40,22);x.gameObject.SetActive(false);
 }
 static void Cross(){
  var p=N(root,"CoastTransition",0,0,1920,1080);p.gameObject.AddComponent<CanvasGroup>();p.gameObject.AddComponent<Animator>();I(p,"Night","Night",0,0,1920,1080);I(p,"CloudBack","Frequency",0,0,2300,1300,"B6BEDD88");I(p,"Sun","Orbit",300,0,950,950,"FFBE64");I(p,"Day","RouteSceneMarket",0,0,1920,1080);I(p,"CloudFront","Frequency",0,0,2500,1400,"FFF6DFCC");T(p,"Title","逐日海岸  /  电波继续",0,-325,1000,100,52,"FFF6DF");p.gameObject.SetActive(false);
  var a=Clip("CoastCloudPass");Key(a,"CloudBack",typeof(RectTransform),"m_AnchoredPosition.x",0,-850,.4f,-220,1.15f,950,1.55f,1500);Key(a,"CloudFront",typeof(RectTransform),"m_AnchoredPosition.x",0,-1300,.4f,-360,1.15f,1100,1.55f,1650);
  Key(a,"Sun",typeof(RectTransform),"m_AnchoredPosition.y",0,-600,.45f,-350,1.05f,70,1.55f,60);
  Key(a,"Day",typeof(Image),"m_Color.a",0,0,.48f,0,.9f,1,1.55f,1);Key(a,"Night",typeof(Image),"m_Color.a",0,1,.45f,1,1.02f,0,1.55f,0);Key(a,"Title",typeof(Text),"m_Color.a",0,0,.82f,0,1.12f,1,1.55f,1);
 }
 public static void Run(){font=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/BackbeatSans.ttf");string path=U+"BackbeatUI.prefab";var p=PrefabUtility.LoadPrefabContents(path);root=p.transform;try{Rin();Library();Info();Cross();if(!PrefabUtility.SaveAsPrefabAsset(p,path))throw new Exception("save");AssetDatabase.SaveAssets();Debug.Log("RELEASE_PRESS_OK");}finally{PrefabUtility.UnloadPrefabContents(p);}}
}
