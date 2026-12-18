using System;using System.Linq;using UnityEngine;using UnityEngine.UI;using UnityEditor;using Object=UnityEngine.Object;
public static class CastResultPress {
 const string U="Assets/Resources/Backbeat/UI/";static Transform root;
 static Transform F(string p)=>root.Find(p)??throw new Exception(p);
 static AnimationClip Load(string n){var c=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+n+".anim");if(!c)throw new Exception(n);return c;}
 static void Write(AnimationClip c,string name){AssetDatabase.CreateAsset(c,U+"Motion/"+name+".anim");}
 static void Keys(AnimationClip c,EditorCurveBinding b,float a,float z){var q=AnimationCurve.EaseInOut(0,a,.23f,z);AnimationUtility.SetEditorCurve(c,b,q);}
 static EditorCurveBinding Ren(EditorCurveBinding b,string from,string to){b.path=to+b.path.Substring(from.Length);return b;}
 static float Value(AnimationClip c,EditorCurveBinding b){var a=AnimationUtility.GetEditorCurve(c,b);if(a==null)throw new Exception("missing binding "+b.path+" "+b.propertyName);return a.Evaluate(c.length);}
 static void Cast(){
  var cast=F("Cast");var people=new[]{"Apai","Mio","Rin"};var still=F("Cast/Rin/Plaque/Portrait");var anim=still.GetComponent<Animator>();if(!anim)anim=still.gameObject.AddComponent<Animator>();anim.runtimeAnimatorController=AssetDatabase.LoadAssetAtPath<RuntimeAnimatorController>(U+"Motion/RinSelectUI.controller");if(!anim.runtimeAnimatorController)throw new Exception("Rin controller");anim.updateMode=AnimatorUpdateMode.UnscaledTime;
  // Preserve existing two-person animations. The three-person layout uses explicit new pose transitions.
  F("Cast/Broadcast").GetComponent<Text>().text="三 人 擂 台  /  HEADLINERS";F("Cast/Bands").gameObject.SetActive(false);F("Cast/Apai/Copy/Overdrive").GetComponent<Text>().text="O  街区合围  /  双侧夹收";F("Cast/Mio/Copy/Overdrive").GetComponent<Text>().text="O  九局下半  /  再按 O 正拍";
  var old=new[]{Load("ReelSwitchApai"),Load("ReelSwitchMio")};
  foreach(int from in Enumerable.Range(0,3))foreach(int to in Enumerable.Range(0,3)){if(from==to)continue;var clip=new AnimationClip{name="TrioSwitch"+from+to,frameRate=60};
   for(int p=0;p<3;p++){string dest=people[p],src=p==2?"Mio":dest;var bindings=AnimationUtility.GetCurveBindings(old[0]).Where(b=>b.path==src||b.path.StartsWith(src+"/"));
    foreach(var b in bindings){var mapped=Ren(b,src,dest);int sf=(from==p)?(p==0?0:1):(p==0?1:0);int st=(to==p)?(p==0?0:1):(p==0?1:0);Keys(clip,mapped,Value(old[sf],b),Value(old[st],b));}
    var x=EditorCurveBinding.FloatCurve(dest,typeof(RectTransform),"m_AnchoredPosition.x");Keys(clip,x,(p-1)*570,(p-1)*570);
    foreach(var prop in new[]{"m_LocalScale.x","m_LocalScale.y"}){var b=EditorCurveBinding.FloatCurve(dest,typeof(Transform),prop);Keys(clip,b,from==p?.73f:.62f,to==p?.73f:.62f);}
   }Write(clip,clip.name);
  }
  // New third-person pickup ends at the original launch's exact end state.
  var focus=Load("RadioAirCast2");var pickup=Load("RadioAirCastLaunch1");var bridge=new AnimationClip{name="RadioAirCastLaunch2",frameRate=60};
  foreach(var b in AnimationUtility.GetCurveBindings(pickup)){var v=AnimationUtility.GetEditorCurve(pickup,b);var fc=AnimationUtility.GetEditorCurve(focus,b);float shift=fc==null?0:fc.Evaluate(focus.length)-v.Evaluate(0);var k=v.keys;for(int i=0;i<k.Length;i++)k[i].value+=shift*(1-Mathf.Clamp01(k[i].time/pickup.length));AnimationUtility.SetEditorCurve(bridge,b,new AnimationCurve(k));}
  Write(bridge,bridge.name);
 }
 static void Pages(){
  var crate=F("TourCrate");for(int i=10;i<=13;i++){var q=Object.Instantiate(crate.Find("Slot"+(i-9)).gameObject,crate,false);q.name="Slot"+i;q.SetActive(false);}
  var h=F("TourResult/History");for(int i=10;i<=14;i++){var q=Object.Instantiate(h.Find("Stop"+(i-9)).gameObject,h,false);q.name="Stop"+i;q.SetActive(false);}for(int i=1;i<=14;i++){var r=(RectTransform)h.Find("Stop"+i);r.anchoredPosition+=new Vector2(0,15);}
  var records=(RectTransform)h.Find("Records");records.anchoredPosition=new Vector2(12,-157);var progress=(RectTransform)h.Find("Progress");progress.anchoredPosition=new Vector2(12,-190);
  var source=h.Find("Progress").gameObject;var line=Object.Instantiate(source,h,false);line.name="ReleaseSummary";var rect=(RectTransform)line.transform;rect.anchoredPosition=new Vector2(12,-222);rect.sizeDelta=new Vector2(850,40);var text=line.GetComponent<Text>();text.text="难度  —    ·    票根  —    ·    新解锁  —";text.fontSize=27;text.resizeTextForBestFit=true;text.resizeTextMinSize=20;text.resizeTextMaxSize=27;text.raycastTarget=false;line.SetActive(false);
  var paging=Object.Instantiate(source,h,false);paging.name="Page";rect=(RectTransform)paging.transform;rect.anchoredPosition=new Vector2(349,-152);rect.sizeDelta=new Vector2(150,33);text=paging.GetComponent<Text>();text.text="01 / 02";text.fontSize=23;text.raycastTarget=false;paging.SetActive(false);
 }
 public static void Run(){var file=U+"BackbeatUI.prefab";var go=PrefabUtility.LoadPrefabContents(file);root=go.transform;try{Cast();Pages();if(!PrefabUtility.SaveAsPrefabAsset(go,file))throw new Exception("save");AssetDatabase.SaveAssets();Debug.Log("CAST_RESULT_PRESS_OK");}finally{PrefabUtility.UnloadPrefabContents(go);}}
}



