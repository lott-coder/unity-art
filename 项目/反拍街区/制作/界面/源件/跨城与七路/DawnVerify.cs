using System;using System.IO;using System.Linq;using UnityEngine;using UnityEngine.UI;using UnityEditor;using Object=UnityEngine.Object;
public static class DawnVerify{
 const string U="Assets/Resources/Backbeat/UI/";static GameObject root;static Camera cam;static RenderTexture rt;static int failures;static string dir=>Environment.GetEnvironmentVariable("DAWN_OUT");
 static Transform F(string p)=>root.transform.Find(p)??throw new Exception(p);static void Page(string p){foreach(Transform x in root.transform)x.gameObject.SetActive(x.name==p);}
 static void Check(bool ok,string s){if(!ok){failures++;Debug.LogError("DAWN_FAIL "+s);}}
 static void Play(string n,string path,float t){var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+n+".anim");if(!a)throw new Exception(n);a.SampleAnimation(F(path).gameObject,Mathf.Clamp(t,0,a.length));}
 static void Capture(string name){Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();RenderTexture.active=null;File.WriteAllBytes(Path.Combine(dir,name+".jpg"),t.EncodeToJPG(92));Object.DestroyImmediate(t);}
 static string[,] roads={{"涂鸦后巷","深夜站台","Alley","Station"},{"霓潮码头","霓虹高架","Harbor","Overpass"},{"冷库球场","船坞擂台","ColdCourt","DockRing"},{"镜幕影棚","天线剧场","MirrorStudio","AerialTheater"},{"盐风市集","风机山道","Market","Ridge"},{"彩帆船坞","浪池乐园","Sail","Surf"},{"云轨车库","日镜花田","Depot","Bloom"}};
 public static void Run(){
  Directory.CreateDirectory(dir);root=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));root.GetComponent<CanvasScaler>().enabled=false;cam=new GameObject("proof").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;var cv=root.GetComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceCamera;cv.worldCamera=cam;cv.planeDistance=10;int cross=0,forks=0;
  foreach(var size in new[]{(1280,720),(1920,1080),(1024,768),(1680,720),(1280,800)}){rt=new RenderTexture(size.Item1,size.Item2,24);cam.targetTexture=rt;cv.scaleFactor=Mathf.Min(size.Item1/1920f,size.Item2/1080f);
   Page("DawnCross");F("Relay").gameObject.SetActive(true);Play("RadioRoute0","Relay",1);var label=F("Relay/Body/Disc").GetComponent<Image>();var before=label.sprite;
   for(int i=0;i<=93;i++){float t=i/60f;Play("DawnCrossScene","DawnCross",t);Play("DawnCrossRelay","Relay",t);Check(F("Relay").gameObject.activeInHierarchy,"relay hidden");Check(label.sprite==before,"disc changed");Check(F("Relay/Body/Disc").GetComponent<CanvasGroup>().alpha>.99f,"disc alpha");Check(F("Relay").GetSiblingIndex()>F("DawnCross").GetSiblingIndex(),"scene occludes relay");if(size.Item1==1280&&i%6==0)Capture("Cross-"+i.ToString("000"));cross++;}
   for(int j=0;j<7;j++)foreach(float t in new[]{.10f,.20f,.32f,.40f,.55f}){Page(t<.32f?"Draft":"CityMap");F("Wipe").gameObject.SetActive(true);F("Relay").gameObject.SetActive(true);
    foreach(var pair in new[]{("A",0,2),("B",1,3)}){var lane=F("Wipe/Lane"+pair.Item1);lane.GetComponent<Image>().enabled=false;var v=lane.Find("RouteVisual");v.gameObject.SetActive(true);v.Find("Name").GetComponent<Text>().text=roads[j,pair.Item2];v.Find("Scenery").GetComponent<Image>().sprite=AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/RouteScene"+roads[j,pair.Item3]+".png");}
    Play("Fork","Wipe",t);Play("RadioFork0","Relay",t);if(size.Item1==1280&&Mathf.Abs(t-.40f)<.001f)Capture("Fork"+(j+1));forks++;}
   cam.targetTexture=null;Object.DestroyImmediate(rt);
  }
  var report="Unity 2021.3.53f1 sampled "+cross+" crossing frames and "+forks+" fork frames across five aspect ratios. Checked relay hierarchy, sprite continuity and alpha; failures "+failures+". Real runtime and reversals not exercised.";File.WriteAllText(Path.Combine(dir,"Unity回读.txt"),report);Debug.Log("DAWN_VERIFIED "+report);if(failures>0)throw new Exception(report);
 }
}
