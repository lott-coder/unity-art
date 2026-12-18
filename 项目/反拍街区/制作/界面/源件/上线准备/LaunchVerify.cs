using System;using System.IO;using System.Linq;using UnityEngine;using UnityEngine.UI;using UnityEditor;
public static class LaunchVerify{
 const string U="Assets/Resources/Backbeat/UI/";static GameObject root;static Camera cam;static RenderTexture rt;static int failures;static string dir=>Environment.GetEnvironmentVariable("LAUNCH_OUT");
 static Transform F(string p)=>root.transform.Find(p)??throw new Exception(p);
 static void Check(bool x,string s){if(!x){failures++;Debug.LogError("LAUNCH FAIL "+s);}}
 static void Page(string p){foreach(Transform c in root.transform)c.gameObject.SetActive(c.name==p);}
 static void Capture(string name){Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();RenderTexture.active=null;File.WriteAllBytes(Path.Combine(dir,name+".jpg"),t.EncodeToJPG(94));UnityEngine.Object.DestroyImmediate(t);}
 public static void Run(){
  Directory.CreateDirectory(dir);root=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));root.GetComponent<CanvasScaler>().enabled=false;
  cam=new GameObject("UI proof").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;
  var canvas=root.GetComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;
  int states=0;foreach(var size in new[]{(1280,720),(1920,1080),(1024,768),(1680,720),(1280,800)}){
   rt=new RenderTexture(size.Item1,size.Item2,24);rt.antiAliasing=2;cam.targetTexture=rt;canvas.scaleFactor=Mathf.Min(size.Item1/1920f,size.Item2/1080f);
   foreach(var p in new[]{"CoastMap","Difficulty","MasterStudio"}){Page(p);Canvas.ForceUpdateCanvases();foreach(var text in root.GetComponentsInChildren<Text>()){Check(text.font!=null,p+" font "+text.name);foreach(var c in text.text.Where(c=>!char.IsWhiteSpace(c)))Check(text.font.HasCharacter(c),p+" glyph "+c);}
    if(size.Item1==1280&&size.Item2==720)Capture(p);states++;}
   Check(F("CoastMap/Nodes").childCount==9,"coast nodes");Check(F("CoastMap/Edges").childCount==11,"coast edges");Check(F("Cast/Rin/Locked")!=null,"locked Rin");
   cam.targetTexture=null;UnityEngine.Object.DestroyImmediate(rt);
  }
  var textout="Unity 2021.3.53f1 isolated UI component render; "+states+" page-size combinations, nine locations, eleven internal edges, glyph and required-node checks, errors "+failures+". No actual routing, real input, sound or performance measured.";
  File.WriteAllText(Path.Combine(dir,"Unity回读.txt"),textout);Debug.Log("LAUNCH VERIFIED "+textout);if(failures>0)throw new Exception("verification failed "+failures);
 }
}
