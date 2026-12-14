using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEngine.EventSystems;
using Object=UnityEngine.Object;
public static partial class Apricot {
 static Camera cam;static Canvas canvas;static RenderTexture rt;static Texture2D tmp;
 static RawImage bg;static EventSystem es;static GraphicRaycaster ray;
 static string dest;static string report;
 static Dictionary<string,Texture2D> cache=new Dictionary<string,Texture2D>();
 static void Init(int w,int h){
  cam=new GameObject("Proof camera",typeof(Camera)).GetComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.gray;cam.cullingMask=1<<5;
  rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
  cam.targetTexture=rt;tmp=new Texture2D(w,h,TextureFormat.RGB24,false);
  canvas=New("Preview").gameObject.AddComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;
  canvas.scaleFactor=Mathf.Min(w/1600f,h/900f);
  ray=canvas.gameObject.AddComponent<GraphicRaycaster>();es=new GameObject("Proof pointer",typeof(EventSystem)).GetComponent<EventSystem>();
  var r=New("Set reference",canvas.transform);Full(r);bg=r.gameObject.AddComponent<RawImage>();bg.raycastTarget=false;
  Canvas.ForceUpdateCanvases();Debug.Log("APR "+w+"x"+h+" "+((RectTransform)canvas.transform).rect+" "+cam.pixelRect);
 }
 static void Clear(){
  cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);
  foreach(var o in new[]{es.gameObject,canvas.gameObject,cam.gameObject})Object.DestroyImmediate(o);Object.DestroyImmediate(tmp);
 }
 static void BG(string b){
  if(!cache.ContainsKey(b)){
   var tex=new Texture2D(2,2);tex.LoadImage(File.ReadAllBytes(desk+"/Proof/"+b+".jpg"));cache[b]=tex;
  }
  bg.texture=cache[b];
 }
 static GameObject Add(string n){
  var pr=AssetDatabase.LoadAssetAtPath<GameObject>(pre+n+".prefab");
  var o=Object.Instantiate(pr,canvas.transform,false);o.name=n;
  if(o.TryGetComponent<Animator>(out var an))an.enabled=false;
  return o;
 }
 static void Shot(string path,bool small=false){
  Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;
  tmp.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tmp.Apply();RenderTexture.active=null;
  File.WriteAllBytes(dest+path+".jpg",tmp.EncodeToJPG(small?83:94));
 }
 static Transform Find(GameObject p,string n)=>p.GetComponentsInChildren<Transform>(true).First(b=>b.name==n);
 static void Set(GameObject p,string n,string v)=>Find(p,n).GetComponent<Text>().text=v;
 static void Pic(GameObject p,string n,string v)=>Find(p,n).GetComponent<Image>().sprite=S(v);
 static void Inspect(GameObject p){
  var g=p.GetComponentsInChildren<Graphic>(true);var sb=p.GetComponentsInChildren<Selectable>(true);Canvas.ForceUpdateCanvases();
  int hit=0;foreach(var b in sb){
   if(!b.gameObject.activeInHierarchy)continue;
   var r=(RectTransform)b.transform;
   var pt=RectTransformUtility.WorldToScreenPoint(cam,r.TransformPoint(r.rect.center));
   var hits=new List<RaycastResult>();ray.Raycast(new PointerEventData(es){position=pt},hits);
   if(hits.Count==0||hits[0].gameObject.GetComponentInParent<Selectable>()!=b)report+="MISS "+p.name+"/"+b.name+" "+pt+"\n";else hit++;
  }
  foreach(var t in p.GetComponentsInChildren<Text>(true)){
   if(!t.font){report+="NO FONT "+p.name+"/"+t.name+"\n";continue;}
   foreach(char c in t.text)if(c!='\n'&&c!=' '&&!t.font.HasCharacter(c))report+="GLYPH "+p.name+"/"+t.name+" "+c+"\n";
   if(!t.gameObject.activeInHierarchy)continue;
   var gen=t.cachedTextGenerator;var count=gen.characterCountVisible;
   if(count<t.text.TrimEnd().Length)report+="CUT "+p.name+"/"+t.name+" "+count+" / "+t.text.Length+" "+t.text+"\n";
   if(gen.fontSizeUsedForBestFit<t.fontSize*canvas.scaleFactor-3)report+="SHRINK "+p.name+"/"+t.name+" "+gen.fontSizeUsedForBestFit+" "+t.fontSize+"\n";
  }
  foreach(var im in p.GetComponentsInChildren<Image>(true))if(!im.sprite)report+="MISSING "+p.name+"/"+im.name+"\n";
  report+=p.name+"  graphics="+g.Length+"  controls="+sb.Length+"  hits="+hit+"\n";
 }
 static void Combat(string fname,bool mob=false){
  BG("Valley");var hud=Add("HUD");
  var others=new List<GameObject>();
  if(mob){
   for(int j=0;j<3;j++){
    var m=Add("Enemy");others.Add(m);((RectTransform)m.transform).anchoredPosition=new Vector2((j-1)*260,-106);
    if(j==1)continue;
    Set(m,"Name","雪雀");Set(m,"Life","38 / 38");Set(m,"ShellCount","无壳");Find(m,"Shell1").gameObject.SetActive(false);Find(m,"Locked").gameObject.SetActive(false);
   }
  }else{
   var b=Add("Boss");others.Add(b);((RectTransform)b.transform).anchoredPosition=new Vector2(0,-96);
   Shot(fname);
   Find(b,"Exposure").gameObject.SetActive(true);
   Shot(fname+"_Exposed");
  }
  if(mob)Shot(fname);
  foreach(var o in others)Object.DestroyImmediate(o);Object.DestroyImmediate(hud);
 }
 public static void Proof(){
  dest=desk+"/Proof/Unity/";Directory.CreateDirectory(dest);report="Apricot UI • "+Application.unityVersion+"\n";
  Init(1920,1080);
  foreach(var p in data.pages){
   BG(p.name=="Title"?"Town":p.name=="Subtitle"?"Eyes":p.name=="Epilogue"?"Travel":p.name=="HUD"||p.name=="Enemy"||p.name=="Boss"?"Valley":"Home");
   var go=Add(p.name);Shot(p.name);Inspect(go);if(p.name=="Subtitle"){BG("Offer");Shot("Subtitle_Offer");}
   if(p.name=="Title"){
    var bt=Find(go,"Continue").GetComponent<Button>();
    bt.OnSelect(new BaseEventData(es));Shot("Title_Focus");
    bt.OnPointerDown(new PointerEventData(es){button=PointerEventData.InputButton.Left});Shot("Title_Press");
    bt.OnPointerUp(new PointerEventData(es){button=PointerEventData.InputButton.Left});bt.interactable=false;Shot("Title_Off");
   }
   if(p.name=="Journey"){
    Set(go,"Heading","风知道回家的路");Set(go,"Topic","风筝垭   /   断线鸢");Pic(go,"Scene","Scene2");
    Set(go,"Objective","沿晾线坡登上放飞台，解开冻线");Set(go,"Condition","带回杏溪埠的春脉后开放");Set(go,"Detail","首通   守种 +1   生命 +10   露珠 +3");
    Set(go,"Token","阿绫的燕尾筝  ·  尚未寻到");Pic(go,"TokenIcon","Kite");Set(go,"ActionLabel","尚未开放");Find(go,"Action").GetComponent<Button>().interactable=false;
    Find(go,"Selection").GetComponent<RectTransform>().anchoredPosition+=Vector2.down*131*unit;
    Pic(go,"Entry1","PineRest");Pic(go,"Entry2","VermilionRest");Set(go,"Status1","可前往");Set(go,"Status2","未开放");Set(go,"PageNote","春脉   0 / 3");
    Shot("Journey_Locked");Inspect(go);
   }
   Object.DestroyImmediate(go);
  }
  Combat("Battle");Combat("Three",true);Extra();Clear();
  Init(1280,720);BG("Home");foreach(var n in new[]{"Stitches","Settings","Help","Journey","Dialogue","Title","Trial","Errands","HUD"}){
   BG(n=="Title"?"Town":"Home");var go=Add(n);Shot(n+"_720");Inspect(go);Object.DestroyImmediate(go);
  }
  Clear();
  Init(2100,900);BG("Valley");var wide=Add("HUD");Shot("Wide");Inspect(wide);Object.DestroyImmediate(wide);Clear();
  File.WriteAllText(dest+"Report.txt",report);Debug.Log("APR proof complete");
 }
}
