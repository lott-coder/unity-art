using System;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using System.IO;
using Obj=UnityEngine.Object;
public static class Proof {
 static Camera c; static Transform hud;
 static string export=Path.GetFullPath("Proofs/");
 static void Show(string name,bool visible){hud.Find(name).gameObject.SetActive(visible);}
 static void Value(string name,float v){hud.Find(name).GetComponent<Image>().fillAmount=v;}
 static void Shot(string name,int w=1600,int h=900,float yaw=0,float dz=-7.5f,float y=2.68f,float pitch=12.5f,int phase=0){
  c.transform.position=Quaternion.Euler(0,yaw,0)*new Vector3(0,y,dz);c.transform.rotation=Quaternion.Euler(pitch,yaw,0);c.fieldOfView=(phase==0?38:42);
  var rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
  c.targetTexture=rt;c.aspect=(float)w/h;var cv=hud.GetComponent<Canvas>();cv.scaleFactor=Mathf.Pow(w/1920f,.45f)*Mathf.Pow(h/1080f,.55f);
  bool fight=phase>=1&&phase<=4;
  Show("Notice",false);Show("Intro",phase==0);Show("Boss",fight);Show("Player",fight);Show("Execute",phase==4);Show("Victory",phase==5);Show("Defeat",phase==6);
  Show("Player/Ember1",phase!=4);Show("Player/Ember2",phase==2); Show("Player/Charging",phase==1||phase==4);Show("Player/Ready",phase==2);Show("Player/Burning",phase==3);
  hud.Find("Player/Burning/Count").GetComponent<Text>().text="1 刀";
  Value("Boss/Health",phase==4?.05f:.65f);Value("Boss/Posture",phase==4?1:.61f);
  Value("Player/Health",phase==3?.12f:.82f);Value("Player/Posture",phase==3?.96f:.26f);
  Canvas.ForceUpdateCanvases();c.Render();Canvas.ForceUpdateCanvases();c.Render();
  RenderTexture.active=rt; var tx=new Texture2D(w,h,TextureFormat.RGB24,false);tx.ReadPixels(new Rect(0,0,w,h),0,0);tx.Apply();
  File.WriteAllBytes(Path.Combine(export,name+".png"),tx.EncodeToPNG());RenderTexture.active=null;c.targetTexture=null;RenderTexture.ReleaseTemporary(rt);Obj.DestroyImmediate(tx);
 }
 public static void Render(){
  Directory.CreateDirectory(export);HudExport.Check();
  var world=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/ForgeArena/ForgeArena.prefab");
  GameObject instance=null;if(world)instance=Obj.Instantiate(world);
  RenderSettings.fog=false;RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.35f,.39f,.48f);
  c=new GameObject("Inspection").AddComponent<Camera>();c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.31f,.36f,.43f);c.farClipPlane=110;c.nearClipPlane=.05f;
  hud=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(HudExport.path+"ForgeHud.prefab")).transform;
  hud.GetComponent<CanvasScaler>().enabled=false;var cv=hud.GetComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceCamera;cv.worldCamera=c;cv.planeDistance=.8f;
  Shot("Entry",1920,1080,-39.76f,-6.471f,2.397f,12.02f);Shot("Cross",1280,720,0,-5,2.5f,16,1);Shot("Ready",1366,768,80,-7.5f,2.75f,12,2);
  Shot("Burn",1024,768,195,-12.8f,2.4f,11,3);Shot("Break",1680,720,296,-4.9f,2.3f,14,4);
  Shot("Win",1280,720,38,-6,2.8f,11,5);Shot("Loss",1280,720,185,-7,2.8f,12,6);Shot("Narrow",1024,768,-39.76f,-6.94f,2.397f,11.22f);
  if(world)for(int j=0;j<12;j++)Shot("Outer"+j.ToString("00"),960,540,j*30,-12.9f,2.7f,13,7);
  if(instance){var heat=instance.transform.Find("Coals").GetComponent<Animation>();for(int j=0;j<96;j++){heat.clip.SampleAnimation(heat.gameObject,j/30f); Shot("Flicker"+j.ToString("00"),640,360,-39.76f,-6.471f,2.397f,12.02f,7);}}
  Obj.DestroyImmediate(hud.gameObject);Obj.DestroyImmediate(c.gameObject);if(instance)Obj.DestroyImmediate(instance);Debug.Log("PROOFS_SAVED");
 }
}



