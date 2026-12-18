using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.IO;
public static class RC1Verify {
 const string U="Assets/Resources/Backbeat/UI/";
 static string Out=>Environment.GetEnvironmentVariable("RC1_OUT");
 static GameObject inst;static Camera cam;static RenderTexture rt;static int errors;
 static Transform T(string p)=>inst.transform.Find(p) ?? throw new Exception("missing "+p);
 static void Play(string n,string p,float t){var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+n+".anim");if(!a)throw new Exception(n);a.SampleAnimation(T(p).gameObject,Mathf.Clamp(t,0,a.length));}
 static void On(string p,bool x=true)=>T(p).gameObject.SetActive(x);
 static void Txt(string p,string value)=>T(p).GetComponent<Text>().text=value;
 static void Sprite(string p,string asset)=>T(p).GetComponent<Image>().sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+asset+".png");
 static void Page(string p){foreach(Transform t in inst.transform)t.gameObject.SetActive(t.name==p);}
 static void Setup(string p,string a,string b,string ai,string bi){
  Page(p);On("Wipe");On("Relay");On("TourRelay",false);
  foreach(var pair in new[]{("A",a,ai),("B",b,bi)}){
   var lane=T("Wipe/Lane"+pair.Item1);var visual=lane.Find("RouteVisual");lane.GetComponent<Image>().enabled=false;visual.gameObject.SetActive(true);
   visual.Find("Name").GetComponent<Text>().text=pair.Item2;
   visual.Find("Icon").GetComponent<Image>().sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+pair.Item3+".png");
  }
 }
 static void Capture(string name){Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();RenderTexture.active=null;File.WriteAllBytes(Path.Combine(Out,name+".jpg"),tex.EncodeToJPG(95));UnityEngine.Object.DestroyImmediate(tex);}
 static void Check(bool ok,string message){if(!ok){errors++;Debug.LogError("RC1 FAIL "+message);}}
 public static void Run(){
  Directory.CreateDirectory(Out);inst=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));inst.GetComponent<CanvasScaler>().enabled=false;
  cam=new GameObject("proof camera").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.black;
  var cv=inst.GetComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceCamera;cv.worldCamera=cam;cv.planeDistance=10;
  string[,] roads={{"涂鸦后巷","深夜站台","TourPin01","TourPin04"},{"霓潮码头","霓虹高架","TourPin05","TourPin06"},{"冷库球场","船坞擂台","TourPin07","TourPin08"},{"镜幕影棚","天线剧场","TourPin09","TourPin10"}};int states=0;
  foreach(var size in new[]{(1280,720),(1920,1080),(1024,768),(1680,720),(1280,800)}){
   rt=new RenderTexture(size.Item1,size.Item2,24);rt.antiAliasing=2;cam.targetTexture=rt;cv.scaleFactor=Mathf.Min(size.Item1/1920f,size.Item2/1080f);
   for(int i=0;i<4;i++)foreach(float time in new[]{0f,.1f,.2f,.32f,.4f,.55f,.64f}){
    Setup(time<.32f?"Draft":"CityMap",roads[i,0],roads[i,1],roads[i,2],roads[i,3]);
    if(time>=.32f){On("CityMap/Pending");On("CityMap/Pending/Fallback",false);Txt("CityMap/Pending/Name","返场秀");Txt("CityMap/Pending/State","暂选 · 未装入");Sprite("CityMap/Pending/Icon","Disc20");Play("AirCityFromForkA","CityMap",time-.32f);}
    Play("Fork","Wipe",time);Play("RadioFork0","Relay",time);Sprite("Relay/Body/Disc","Disc20");Canvas.ForceUpdateCanvases();
    foreach(string s in new[]{"A","B"}){var visual=T("Wipe/Lane"+s+"/RouteVisual");Check(visual.gameObject.activeSelf,"visual absent "+i+" "+time);Check(!T("Wipe/Lane"+s).GetComponent<Image>().enabled,"old scenery visible");var label=visual.Find("Name").GetComponent<Text>();Check(label.text==roads[i,s=="A"?0:1],"wrong name");Check(label.font&&label.font.HasCharacter(label.text[0]),"missing font");}
    if(size.Item1==1280&&size.Item2==720&&(Mathf.Abs(time-.2f)<.001f||Mathf.Abs(time-.4f)<.001f))Capture("岔路"+(i+1)+"-"+time.ToString("0.00"));states++;
   }
   Setup("Draft",roads[0,0],roads[0,1],roads[0,2],roads[0,3]);On("Wipe/LaneA",false);On("Wipe/LaneB",false);Check(!T("Wipe/LaneA").gameObject.activeSelf&&!T("Wipe/LaneB").gameObject.activeSelf,"single exit false branch");
   cam.targetTexture=null;UnityEngine.Object.DestroyImmediate(rt);
  }
  string summary="Unity 2021.3.53f1 isolated manual sampling. "+states+" fork samples across five sizes and four label pairs. Single exit hides both lane panels. Errors "+errors+". Runtime binding, reverse input, time remapping and audio are not exercised.";
  Debug.Log("RC1 VERIFIED "+summary);File.WriteAllText(Path.Combine(Out,"Unity回读.txt"),summary);if(errors>0)throw new Exception("RC1 checks failed "+errors);
 }
}
