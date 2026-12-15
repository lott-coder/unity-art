using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 static Camera cam;static RenderTexture rt;static Canvas canvas;static GraphicRaycaster ray;static EventSystem es;
 static Texture2D frame;static string evidence="";static int w,h;
 static void Init(int width,int height){
   w=width;h=height;cam=new GameObject("QA",typeof(Camera)).GetComponent<Camera>();cam.orthographic=true;
   cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=C("a0bdb8");cam.cullingMask=1<<5;
   rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
   cam.targetTexture=rt;frame=new Texture2D(w,h,TextureFormat.RGB24,false);
   canvas=Box(null,"Canvas",0,0,1600,900).gameObject.AddComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;
   canvas.scaleFactor=Mathf.Min(w/1600f,h/900f);
   ray=canvas.gameObject.AddComponent<GraphicRaycaster>();es=new GameObject("Input",typeof(EventSystem)).GetComponent<EventSystem>();
   var bg=Art(canvas.transform,"Example","Crossing",0,0,1600,900);Full(bg.rectTransform);
   Canvas.ForceUpdateCanvases();
 }
 static void Clear(){
    cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);
    Object.DestroyImmediate(frame);Object.DestroyImmediate(canvas.gameObject);Object.DestroyImmediate(cam.gameObject);Object.DestroyImmediate(es.gameObject);
 }
 static void Draw(){Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;frame.ReadPixels(new Rect(0,0,w,h),0,0);frame.Apply();RenderTexture.active=null;}
 static void Shot(string name){Draw();File.WriteAllBytes(folder+name+".jpg",frame.EncodeToJPG(94));}
}

