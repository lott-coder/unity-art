using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
public static partial class RailArt {
 static void Render(int w=1920,int h=1080,string suffix=""){
 var loaded=Resources.Load<GameObject>("DawnRail/UI/RailUI");
 if(!loaded)throw new System.Exception("Bad resource path");
 T r=(T)Object.Instantiate(loaded).transform;
 Check(r);var c=r.GetComponent<Canvas>();
 var cam=new GameObject("Inspector").AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=col("445774");cam.allowHDR=false;cam.allowMSAA=false;
 var rt=new RenderTexture(w,h,24);cam.targetTexture=rt;cam.enabled=false;
 c.renderMode=RenderMode.ScreenSpaceCamera;c.worldCamera=cam;c.planeDistance=10;
 var scale=r.GetComponent<CanvasScaler>();scale.enabled=false;c.scaleFactor=Mathf.Min(w/1920f,h/1080f);
 Canvas.ForceUpdateCanvases();Debug.Log("RailCheck "+r.rect+" scale "+c.scaleFactor+" page count "+r.childCount+" / "+string.Join(" ",r.Cast<T>().Where(x=>x.gameObject.activeSelf).Select(x=>x.name)));
 foreach(var row in r.Cast<T>())row.gameObject.SetActive(false);
 foreach(var row in r.Cast<T>()){
 if(suffix.StartsWith("_HUD")&&row.name!="HUD")continue;if(suffix=="_Scene"){if(!new[]{"Cabin","HUD","Ending"}.Contains(row.name))continue;if(row.name!="Ending")State(r,row.name);if(row.name=="HUD"){Show(Find(row,"Enemy"),false);Show(Find(row,"Interaction"),false);Find(row,"LockOn").anchoredPosition=new Vector2(89,120);}Stage(row.name,rt);cam.clearFlags=CameraClearFlags.Depth;}if(suffix=="_Start"){if(row.name!="Ending")continue;Stage("Start",rt);cam.clearFlags=CameraClearFlags.Depth;}if(suffix.StartsWith("_Final")&&row.name!="Ending")continue;if(suffix=="_State"){if(!new[]{"Cabin","HUD","Album","Growth"}.Contains(row.name))continue; State(r,row.name);}row.gameObject.SetActive(true);Canvas.ForceUpdateCanvases();Canvas.ForceUpdateCanvases();cam.Render();
 if(suffix=="_Ray"){RayTest(r,row,cam);row.gameObject.SetActive(false);continue;}RenderTexture.active=rt;var tex=new Texture2D(w,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();
 File.WriteAllBytes(Path.Combine(src,"Proof",row.name+(suffix=="_Final"||suffix=="_HUD"?"":suffix=="_Final720"||suffix=="_HUD720"?"_720":suffix)+".png"),tex.EncodeToPNG());Object.DestroyImmediate(tex);RenderTexture.active=null;
 foreach(var v in row.GetComponentsInChildren<Text>(true)){
 if(v.isActiveAndEnabled&&v.cachedTextGenerator.characterCountVisible<v.text.Length&&!v.text.Contains("\n"))Debug.Log("RailError Truncated "+row.name+" "+v.name+" "+v.text);
 if(v.isActiveAndEnabled&&v.cachedTextGenerator.fontSizeUsedForBestFit<13&&v.cachedTextGenerator.fontSizeUsedForBestFit>0)Debug.Log("RailError Small "+row.name+" "+v.name+" "+v.text);
 }
 row.gameObject.SetActive(false);}
 Debug.Log("RailCheck "+r.GetComponentsInChildren<Text>(true).Length+" texts "+r.GetComponentsInChildren<Button>(true).Length+" buttons "+r.GetComponentsInChildren<Image>(true).Length+" images");
 Object.DestroyImmediate(r.gameObject);cam.targetTexture=null;rt.Release();Object.DestroyImmediate(rt);Object.DestroyImmediate(cam.gameObject);
 }
 public static void Sample(){Prep();Menus();Root();Render();}
}



