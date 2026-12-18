using System;using System.IO;using System.Linq;using UnityEngine;using UnityEngine.UI;using UnityEditor;
public static class ReleaseVerify{
 const string U="Assets/Resources/Backbeat/UI/";static GameObject root;static Camera cam;static RenderTexture rt;static int failures;static string dir=>Environment.GetEnvironmentVariable("RELEASE_OUT");
 static Transform F(string p)=>root.transform.Find(p)??throw new Exception(p);static void Page(string p){foreach(Transform x in root.transform)x.gameObject.SetActive(x.name==p);}
 static void Capture(string n){Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();RenderTexture.active=null;File.WriteAllBytes(Path.Combine(dir,n+".jpg"),t.EncodeToJPG(95));UnityEngine.Object.DestroyImmediate(t);}
 static void Check(bool x,string s){if(!x){failures++;Debug.LogError("RELEASE FAIL "+s);}}
 public static void Run(){
  Directory.CreateDirectory(dir);root=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));root.GetComponent<CanvasScaler>().enabled=false;cam=new GameObject("proof").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;var canvas=root.GetComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;int snapshots=0;
  foreach(var sz in new[]{(1280,720),(1920,1080),(1024,768),(1680,720),(1280,800)}){rt=new RenderTexture(sz.Item1,sz.Item2,24);cam.targetTexture=rt;canvas.scaleFactor=Mathf.Min(sz.Item1/1920f,sz.Item2/1080f);
   foreach(var page in new[]{"ReleaseCrate","ReleaseResult"}){Page(page);if(page=="ReleaseCrate")for(int i=1;i<=13;i++)F(page+"/Slot"+i).gameObject.SetActive(i<=4);if(sz.Item1==1280&&sz.Item2==720)Capture(page);snapshots++;}
   Page("CoastTransition");F("Relay").gameObject.SetActive(true);var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/CoastCloudPass.anim");var b=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/RadioCoastCross.anim");foreach(float t in new[]{0f,.3f,.55f,.8f,1.1f,1.5f}){a.SampleAnimation(F("CoastTransition").gameObject,t);b.SampleAnimation(F("Relay").gameObject,t/1.55f*b.length);if(sz.Item1==1280&&sz.Item2==720)Capture("Cross-"+t.ToString("0.00"));snapshots++;}
   for(int i=22;i<=31;i++)Check(AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/Disc"+i+".png"),"disc "+i);for(int i=0;i<24;i++)Check(AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/TourRin"+(i*4).ToString("00")+".png"),"rin "+i);
   cam.targetTexture=null;UnityEngine.Object.DestroyImmediate(rt);
  }
  string report="Unity isolated manual sample "+snapshots+" page and crossing samples across five aspect ratios, disc and Rin frame references, errors "+failures+". Visual layout, full transition continuity, real input and runtime not established by this check.";File.WriteAllText(Path.Combine(dir,"Unity回读.txt"),report);Debug.Log("RELEASE VERIFY "+report);if(failures>0)throw new Exception(report);
 }
}
