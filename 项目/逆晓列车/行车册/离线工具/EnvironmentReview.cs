using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using T=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public static partial class RailArt {
 static void Place(GameObject p,string n,float x=0,float y=0,float z=0,float yaw=0){
 var asset=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DawnRail/Art/Environment/Prefabs/"+n+".prefab");
 var prop=Object.Instantiate(asset,p.transform);prop.transform.SetPositionAndRotation(new Vector3(x,y,z),Quaternion.Euler(0,yaw,0));}
 static void Stage(string n,RenderTexture tex){
 var group=new GameObject("Environment proof");
 var v=new GameObject("Camera").AddComponent<Camera>();v.enabled=false;v.transform.SetParent(group.transform);v.clearFlags=CameraClearFlags.SolidColor;v.backgroundColor=new Color(.07f,.09f,.22f);
 v.targetTexture=tex;v.nearClipPlane=.08f;v.farClipPlane=1000;v.fieldOfView=57;v.cullingMask=~(1<<5);
 var l=new GameObject("Key").AddComponent<Light>();l.transform.SetParent(group.transform);l.type=LightType.Directional;l.transform.rotation=Quaternion.Euler(44,-32,0);
 RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Trilight;
 RenderSettings.ambientSkyColor=new Color(.62f,.69f,.94f);RenderSettings.ambientEquatorColor=new Color(.53f,.53f,.68f);RenderSettings.ambientGroundColor=new Color(.44f,.35f,.46f);
 if(n=="Cabin"){
 Place(group,"Cab");Place(group,"SkyHarbor");
 v.transform.SetPositionAndRotation(new Vector3(0,1.62f,-2.2f),Quaternion.Euler(6,0,0));l.color=new Color(1,.84f,.65f);l.intensity=.86f;
 }else if(n=="HUD"){
 Place(group,"SkyHarbor",0,0,61);Place(group,"BossArena",4,-.65f,95.5f);Place(group,"Skywalk",4,-.65f,115.5f);Place(group,"ShutterGate",4,-.65f,113.5f);
 Place(group,"StationLamp",6.1f,-.65f,117.5f,180);Place(group,"ForkPad",4,-.65f,123.5f);Place(group,"FinishBell",4,-.65f,124,180);
 var pitch=Quaternion.Euler(13,0,0);var pos=new Vector3(4,-.65f,91);v.transform.SetPositionAndRotation(pos+Vector3.up*1.34f+(pitch*new Vector3(.64f,.12f,-5.15f)).normalized*5.15f,pitch);
 l.color=new Color(.8f,.86f,1);l.intensity=.95f;
 var foe=Object.Instantiate(Resources.Load<GameObject>("DawnRail/Enemies/Stag"),group.transform);foe.transform.SetPositionAndRotation(new Vector3(5.65f,-.65f,98.4f),Quaternion.Euler(0,190,0));var action=foe.GetComponent<Animation>();if(action&&action.GetClip("P2Idle"))action.GetClip("P2Idle").SampleAnimation(foe,.4f);var player=Resources.Load<GameObject>("DawnRail/Player/Mingxia");
 if(player){var mx=Object.Instantiate(player,group.transform);mx.transform.position=pos;var anim=mx.GetComponent<Animation>();if(anim&&anim.GetClip("SunIdle"))anim.GetClip("SunIdle").SampleAnimation(mx,.6f);}
 }else{
 Place(group,"SkySunrise",0,0,82.25f);Place(group,"HeavenGate",0,4,162);Place(group,"ForkPad",0,4,166);Place(group,"FinishBell",0,4,166.5f,180);Place(group,"StationLamp",2,4,166.5f,180);Place(group,"StationLamp",-2,4,166.5f,180);
 float t=n=="Ending"?1:0;
 v.transform.SetPositionAndRotation(new Vector3(-2+t,6+3.4f*t,158.5f+5*t),Quaternion.Euler(-2-6*t,8-8*t,0));v.fieldOfView=54-8*t;
 l.color=Color.Lerp(new Color(1,.72f,.49f),new Color(1,.92f,.81f),t);l.intensity=1.05f+t*.35f;l.transform.rotation=Quaternion.Euler(12+t*18,158,0);
 }
 v.Render();v.targetTexture=null;Object.DestroyImmediate(group);
 }
 static void RayTest(T root,T row,Camera cam){
 var es=new GameObject("Inputs").AddComponent<EventSystem>();
 var caster=root.GetComponent<GraphicRaycaster>();int passed=0;
 foreach(var widget in row.GetComponentsInChildren<Selectable>()){
 if(!widget.IsInteractable())continue;var rect=(T)widget.transform;
 var center=RectTransformUtility.WorldToScreenPoint(cam,rect.TransformPoint(rect.rect.center));
 var hits=new List<RaycastResult>();caster.Raycast(new PointerEventData(es){position=center},hits);
 if(hits.Count==0||hits[0].gameObject.GetComponentInParent<Selectable>()!=widget)Debug.Log("RailError Raycast "+row.name+" "+widget.name+" "+center+" "+widget.targetGraphic.depth);
 else passed++;
 }
 File.AppendAllText(Path.Combine(src,"Proof","Raycast.txt"),cam.pixelWidth+" x "+cam.pixelHeight+" / "+row.name+" "+passed+" / "+row.GetComponentsInChildren<Selectable>().Length+"\n");
 Object.DestroyImmediate(es.gameObject);
 }
 public static void Finish(){Prep();Ending();Hud();AssetDatabase.SaveAssets();Render(1920,1080,"_HUD");Render(1280,720,"_HUD720");Render(1920,1080,"_State");Recheck();} public static void Polish(){
 UI=AssetDatabase.LoadAssetAtPath<Font>(root+"RailSans.fontsettings"); Ending();AssetDatabase.SaveAssets();Recheck();}
 public static void Recheck(){
 File.WriteAllText(Path.Combine(src,"Proof","Raycast.txt"),"Unity GraphicRaycaster / prefab in ScreenSpaceCamera after render\n");
 Render(640,480,"_Ray");Render(1920,1080,"_Ray");Render(1920,1080,"_Final");Render(1280,720,"_Final720");Render(1920,1080,"_Scene");Render(1920,1080,"_Start");}
}

