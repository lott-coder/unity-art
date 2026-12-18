using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEngine.EventSystems;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using System;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 static Camera cam;static RenderTexture rt;static EventSystem ev;
 static string output=>Environment.GetEnvironmentVariable("PRESS_OUT");
 static string scratch=>Environment.GetEnvironmentVariable("PRESS_TMP");
 static List<string> report=new List<string>();
 static int rays,fields;static GameObject inst;
 static T F(string p)=>(T)root.Find(p);
 static void Enable(string path,bool on=true)=>F(path).gameObject.SetActive(on);
 static void Txt(string path,string val)=>F(path).GetComponent<Text>().text=val;
 static Dictionary<string,AnimationClip> clips=new Dictionary<string,AnimationClip>();
 static void Play(string name,string path,float t){
  if(!clips.TryGetValue(name,out var clip))clips[name]=clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+name+".anim");
  clip.SampleAnimation(F(path).gameObject,Mathf.Clamp(t,0,clip.length));
 }
 static void Size(int w,int h){
  if(rt){cam.targetTexture=null;Object.DestroyImmediate(rt);}
  rt=new RenderTexture(w,h,24);rt.antiAliasing=2;cam.targetTexture=rt;
  var c=inst.GetComponent<Canvas>();c.renderMode=RenderMode.ScreenSpaceCamera;c.worldCamera=cam;c.planeDistance=10;
  c.scaleFactor=Mathf.Min(w/1920f,h/1080f);Canvas.ForceUpdateCanvases();
 }
 static void Page(string name){
  foreach(T p in root)p.gameObject.SetActive(p.name==name);
 }
 static void Check(bool success,string msg){if(!success)report.Add("FAIL "+msg);}
 static void Frame(string id,bool audit=true,string path=null){
  Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();
  if(audit){
   var ray=inst.GetComponent<GraphicRaycaster>();
   foreach(var text in inst.GetComponentsInChildren<Text>()){
    if(text.text.Length<1)continue;
    var gen=text.cachedTextGenerator;fields++;
    Check(gen.characterCountVisible>=text.text.Count(c=>!char.IsWhiteSpace(c)),id+" missing "+text.name+" = "+text.text);
    int f=gen.fontSizeUsedForBestFit;
    if(f<text.fontSize*inst.GetComponent<Canvas>().scaleFactor*.82f||gen.lineCount>1)report.Add("FIT "+id+" "+text.name+" "+f+" lines="+gen.lineCount+" "+text.text);
    foreach(var c in text.text.Where(c=>!char.IsWhiteSpace(c)))Check(text.font.HasCharacter(c),id+" glyph "+c);
   }
   foreach(var b in inst.GetComponentsInChildren<Button>()){
    if(!b.IsInteractable())continue;
    var pos=RectTransformUtility.WorldToScreenPoint(cam,b.transform.position);
    var results=new List<RaycastResult>();ray.Raycast(new PointerEventData(ev){position=pos},results);
    Check(results.Count>0&&results[0].gameObject==b.gameObject,id+" ray "+b.name+" "+pos+" "+(results.Count>0?results[0].gameObject.name:"none"));rays++;
   }
  }
  if(id==null)return;
  RenderTexture.active=rt;var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
  tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();RenderTexture.active=null;
  File.WriteAllBytes(Path.Combine(path??output,id+".jpg"),tex.EncodeToJPG(96));Object.DestroyImmediate(tex);
 }
 static void OpenProof(){
   inst=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));root=(T)inst.transform;
   inst.GetComponent<CanvasScaler>().enabled=false;
   cam=new GameObject("Press camera").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Ink("39395B");
   ev=new GameObject("Proof EventSystem").AddComponent<EventSystem>();
 }
 static void CloseProof(){
   cam.targetTexture=null;Object.DestroyImmediate(rt);Object.DestroyImmediate(cam.gameObject);
   Object.DestroyImmediate(inst);Object.DestroyImmediate(ev.gameObject);
 }
 static void Test(){
   OpenProof();
   foreach(var t in inst.GetComponentsInChildren<Transform>(true))Check(t.GetComponents<Component>().All(o=>o),"Missing script "+t.name);
   foreach(var i in inst.GetComponentsInChildren<Image>(true))Check(i.sprite,"Image "+i.name);
   foreach(var t in inst.GetComponentsInChildren<Text>(true))Check(t.font,"Font "+t.name);
   foreach(var f in Directory.GetFiles(U+"Motion","*.anim")){
    var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(f.Replace('\\','/'));report.Add(clip.name+" "+clip.length+"s "+AnimationUtility.GetCurveBindings(clip).Length+" curves");
   }
   foreach(var size in new[]{(1920,1080),(1280,720),(1280,800),(1680,720),(1024,768)}){
    Size(size.Item1,size.Item2);string prefix=size.Item1+"x"+size.Item2+"-";
    Page("Title");Play("TitleIdle","Title",1.45f);Frame(prefix+"Title");
    Page("Draft");Play("Focus","Draft/Card1",.12f);Frame(prefix+"Draft");
    Play("Drop","Draft/Card1",.136f);Frame(prefix+"Drop");
    Play("Drop","Draft/Card1",0);Play("Focus","Draft/Card1",0);
    Page("Route");Frame(prefix+"Route");
    Page("Pause");Frame(prefix+"Pause");
    Page("Collection");
    for(int j=1;j<=4;j++){
     string k="Collection/Slot"+j;
     Txt(k+"/Name",new[]{"倒带","升调","浮游","黑胶旋风"}[j-1]);
     Txt(k+"/Tag",new[]{"I  反拍","JJK → 空格 → J","空中换招 → L","JKK"}[j-1]);
     Txt(k+"/Description",new[]{"每场首次与分身前后夹击成功，返还一格反拍能量。","挑空后立刻跳起追击，第一脚会让对手在空中多停一拍。","在空中换招打中对手后，可以再掠步一次。","倒立风车收招时，把卷中的人拉回你脚边。"}[j-1]);
     F(k+"/Icon").GetComponent<Image>().sprite=S("Disc0"+new[]{3,4,6,8}[j-1]);
    }
    Frame(prefix+"Collection");Page("Moves");Frame(prefix+"Moves");
    Page("Result");Enable("Result/Victory");Enable("Result/Defeat",false);Frame(prefix+"Victory");
    Enable("Result/Victory",false);Enable("Result/Defeat");Frame(prefix+"Defeat");
    Page("HUD");Enable("HUD/Boss");Enable("HUD/Duet");Enable("HUD/Clear",false);
    Txt("HUD/Boss/Name","总控 DROP   双拍");Txt("HUD/Combo/Count","168");Txt("HUD/Combo/Rank","SSS");
    Txt("HUD/Stage","04   /   电台总控");Txt("HUD/Hint","JJK 挑空    JKK 风车    KJK 破防    I 反拍");
    Play("Duet","HUD/Duet",.13f);Play("Hit","HUD/Combo",0);Play("Promote","HUD/Combo",.064f);Frame(prefix+"HUD");
    Enable("HUD/Duet",false);Enable("HUD/Clear");Play("Clear","HUD/Clear",.23f);Play("Hit","HUD/Combo",.1f);Play("Promote","HUD/Combo",.28f);Frame(prefix+"Clear");
    Page("Wipe");Play("Wipe","Wipe",.2f);Frame(prefix+"Wipe");
   }
   report.Add("rays "+rays+" / texts "+fields);
   File.WriteAllLines(Path.Combine(output,"Unity校样.txt"),report);
   Debug.Log("PROOF COMPLETE "+report.Count(q=>q.StartsWith("FAIL"))+" faults");
   CloseProof();
 }
}
