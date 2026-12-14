using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine.EventSystems;
using Object=UnityEngine.Object;
#pragma warning disable 0649
public static partial class Apricot {
 [Serializable] public class Doc {public Page[] pages;}
 [Serializable] public class Page {public string name,motion;public int w,h;public Item[] nodes;}
 [Serializable] public class Item {public string name,s,parent,kind,color,text,style,align,anchor;public float x,y,w,h,val,rotation;public int size;public bool brush,pivotTop,inactive,disabled;}
 const string root="Assets/SpringUI/", pre="Assets/Resources/SpringUI/",mo=root+"Motion/";
 static string desk=File.ReadAllText("desk.txt").Trim();
 static Doc data=>JsonUtility.FromJson<Doc>(File.ReadAllText(desk+"/Source/Layout.json"));
 static readonly Dictionary<string,Sprite> all=new Dictionary<string,Sprite>();
 static Sprite S(string n){
  if(!all.ContainsKey(n))all[n]=AssetDatabase.LoadAssetAtPath<Sprite>(pre+"Art/"+n+".png");
  if(!all[n])throw new Exception("Missing "+n);return all[n];
 }
 static Font regular,brush;
 static void Import(){
  if(AssetDatabase.IsValidFolder(root+"Art")&&!AssetDatabase.IsValidFolder(pre+"Art")){
   var err=AssetDatabase.MoveAsset(root+"Art",pre+"Art");if(err!="")throw new Exception(err);
  }
  AssetDatabase.StartAssetEditing();
  try{
   foreach(var path in Directory.GetFiles(pre+"Art","*.png")){
    var ti=(TextureImporter)AssetImporter.GetAtPath(path.Replace('\\','/'));
    var n=Path.GetFileNameWithoutExtension(path);
    if(ti.textureType==TextureImporterType.Sprite && ti.spriteImportMode==SpriteImportMode.Single && ti.userData=="Apricot03") continue;
    ti.textureType=TextureImporterType.Sprite;ti.spriteImportMode=SpriteImportMode.Single;
    ti.alphaIsTransparency=true;ti.mipmapEnabled=false;ti.isReadable=false;ti.filterMode=FilterMode.Bilinear;
    ti.maxTextureSize=2048;ti.textureCompression=TextureImporterCompression.Uncompressed;
    ti.npotScale=TextureImporterNPOTScale.None;ti.wrapMode=TextureWrapMode.Clamp;
    ti.spritePixelsPerUnit=100;
    var set=new TextureImporterSettings();ti.ReadTextureSettings(set);set.spriteMeshType=SpriteMeshType.FullRect;
    if(new[]{"Pine","Vermilion","Night","Leaflet"}.Any(prefix=>n.StartsWith(prefix)))set.spriteBorder=new Vector4(46,19,46,19);
    if(n=="HudPlate")set.spriteBorder=new Vector4(22,22,22,22);
    if(" Ink Dark Blank Mint Health Tea Verdure Frost Thin Ivory Key Mark ".Contains(" "+n+" "))set.spriteBorder=new Vector4(15,14,15,14);
    ti.SetTextureSettings(set);ti.userData="Apricot03";ti.SaveAndReimport();
   }
  }finally{AssetDatabase.StopAssetEditing();}
  AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
  regular=AssetDatabase.LoadAssetAtPath<Font>(root+"Fonts/LXGWWenKai-Medium.ttf");
  brush=AssetDatabase.LoadAssetAtPath<Font>(root+"Fonts/MaShanZheng-Regular.ttf");
  if(!regular||!brush)throw new Exception("Fonts");
  var fontImport=(TrueTypeFontImporter)AssetImporter.GetAtPath(root+"Fonts/MaShanZheng-Regular.ttf");
  if(fontImport.fontNames.Length<2){fontImport.fontNames=new[]{brush.fontNames[0],regular.fontNames[0]};fontImport.fontReferences=new[]{regular};fontImport.SaveAndReimport();brush=AssetDatabase.LoadAssetAtPath<Font>(root+"Fonts/MaShanZheng-Regular.ttf");}
 }
 static RectTransform New(string n,Transform p=null){
  var r=new GameObject(n,typeof(RectTransform)).GetComponent<RectTransform>();r.gameObject.layer=5;
  if(p)r.SetParent(p,false);return r;
 }
 const float unit=5f/6;
 static void Full(RectTransform r){r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.sizeDelta=Vector2.zero;r.anchoredPosition=Vector2.zero;}
 static void Place(RectTransform r,Item it,float w,float h){
  if(it.anchor=="stretch"){Full(r);return;}
  var anch=it.anchor??"";float ax=anch.EndsWith("l")?0:anch.EndsWith("r")?1:.5f;
  float ay=anch.StartsWith("t")?1:anch.StartsWith("b")?0:.5f;
  r.anchorMin=r.anchorMax=new Vector2(ax,ay);
  r.pivot=new Vector2(.5f,it.pivotTop?1:.5f);
  r.sizeDelta=new Vector2(it.w,it.h)*unit;
  r.anchoredPosition=new Vector2(it.x+it.w*.5f-ax*w,(1-ay)*h-it.y-it.h*(1-r.pivot.y))*unit;
  r.localRotation=Quaternion.Euler(0,0,it.rotation);
 }
 static void Make(Page p){
  var rt=New(p.name);if(p.w<1920){rt.sizeDelta=new Vector2(p.w,p.h)*unit;rt.anchorMax=rt.anchorMin=new Vector2(.5f,1);rt.anchoredPosition=new Vector2(0,-80);}else Full(rt);
  var cg=rt.gameObject.AddComponent<CanvasGroup>();
  if(!p.nodes.Any(i=>i.kind=="button"||i.kind=="slider")){cg.blocksRaycasts=false;cg.interactable=false;}
  var map=new Dictionary<string,RectTransform>{{"",rt}};
  foreach(var it in p.nodes){
   var parent=map[it.parent];var r=New(it.name,parent);map[it.name]=r;var g=r.gameObject;
   float w=parent==rt?p.w:parent.sizeDelta.x/unit,h=parent==rt?p.h:parent.sizeDelta.y/unit;
   Place(r,it,w,h);ColorUtility.TryParseHtmlString(it.color,out Color col);
   if(it.kind=="text"){
    var t=g.AddComponent<Text>();t.raycastTarget=false;t.color=col;
    bool handwritten=it.brush&&!it.text.Contains("·")&&!it.text.Contains("狛")&&!(p.name=="Trial"&&it.name.StartsWith("Name"))&&!(p.name=="Boss"&&it.name=="Name");
    if(p.name=="Trial"&&it.name=="Heading")handwritten=false;
    t.font=handwritten?brush:regular;t.fontSize=Mathf.RoundToInt(it.size*unit);t.text=it.text;
    t.alignment=(TextAnchor)Enum.Parse(typeof(TextAnchor),"Middle"+it.align);t.supportRichText=false;t.alignByGeometry=true;
    t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;
    t.resizeTextForBestFit=true;t.resizeTextMinSize=Mathf.Min(t.fontSize,Mathf.Max(17,Mathf.FloorToInt(t.fontSize*.7f)));t.resizeTextMaxSize=t.fontSize;
   }else if(it.kind=="slider"){
    var sl=g.AddComponent<Slider>();sl.transition=Selectable.Transition.ColorTint;sl.minValue=it.name=="Volume"?0:.1f;sl.maxValue=it.name=="Volume"?1:10;sl.value=it.val;
   }else{
    var v=g.AddComponent<Image>();v.color=col;v.raycastTarget=false;v.sprite=S(it.s);
    if(v.sprite.border!=Vector4.zero)v.type=Image.Type.Sliced;
    if(it.kind=="shield")v.raycastTarget=true;
    if(it.kind=="fill"){v.type=Image.Type.Filled;v.fillMethod=Image.FillMethod.Horizontal;v.fillOrigin=0;v.fillAmount=it.val;}
    if(it.kind=="button"||it.kind=="iconbutton"){
     var b=g.AddComponent<Button>();b.interactable=!it.disabled;b.targetGraphic=v;v.raycastTarget=true;b.transition=Selectable.Transition.SpriteSwap;
     if(it.kind=="button"){
      b.spriteState=new SpriteState{highlightedSprite=S(it.style+"Hover"),pressedSprite=S(it.style+"Press"),selectedSprite=S(it.style+"Focus"),disabledSprite=S(it.style+"Off")};
     }else{
      v.type=Image.Type.Simple;v.preserveAspect=true;v.sprite=S("Blank");v.type=Image.Type.Sliced;
      v.color=new Color(1,1,1,.98f);
      b.spriteState=new SpriteState{highlightedSprite=S("Mint"),pressedSprite=S("Tea"),selectedSprite=S("Ivory"),disabledSprite=S("Thin")};
     }
    }
    if(it.kind=="toggle"){var t=g.AddComponent<Toggle>();t.toggleTransition=Toggle.ToggleTransition.None;t.targetGraphic=v;v.raycastTarget=true;}
   }
   g.SetActive(!it.inactive);
  }
  if(p.name=="Settings"){
   var tg=map["Shake"].GetComponent<Toggle>();tg.graphic=map["ShakeCheck"].GetComponent<Image>();tg.isOn=true;
   foreach(var n in new[]{"Volume","Sensitivity"}){
    var g=map[n];var sl=g.GetComponent<Slider>();var h=map[n+"Knob"];var tr=map[n+"Track"].GetComponent<Image>();
    tr.raycastTarget=true;tr.raycastPadding=new Vector4(-4,-13,-4,-13);var knob=h.GetComponent<Image>();knob.raycastTarget=true;
    var area=New(n+"Area",g);Full(area);area.sizeDelta=new Vector2(-30,0);
    var fillArea=New(n+"FillArea",g);Full(fillArea);fillArea.sizeDelta=new Vector2(-19,-30);fillArea.SetSiblingIndex(1);
    var f=map[n+"Progress"];f.SetParent(fillArea,false);Full(f);
    h.SetParent(area,false);h.anchoredPosition=Vector2.zero;h.sizeDelta=new Vector2(40,0);
    sl.targetGraphic=knob;sl.fillRect=f;sl.handleRect=h;sl.value=sl.value;
   }
  }
  if(!string.IsNullOrEmpty(p.motion)&&p.motion!="Instant"){
   var ani=rt.gameObject.AddComponent<Animator>();ani.runtimeAnimatorController=Controller(p.motion,map);
   ani.updateMode=AnimatorUpdateMode.UnscaledTime;ani.cullingMode=AnimatorCullingMode.AlwaysAnimate;
  }
  var saved=PrefabUtility.SaveAsPrefabAsset(rt.gameObject,pre+p.name+".prefab");if(!saved)throw new Exception(p.name);
  Object.DestroyImmediate(rt.gameObject);
 }
 static void Curve(AnimationClip c,string p,Type typ,string prop,params float[] values){
  var a=new AnimationCurve();
  for(int i=0;i<values.Length;i+=2)a.AddKey(new Keyframe(values[i],values[i+1],0,0));
  if(c.name=="Title"&&p.StartsWith("Petal")){
   for(int j=1;j<a.length-1;j++)a.SmoothTangents(j,0);
  }
  AnimationUtility.SetEditorCurve(c,EditorCurveBinding.FloatCurve(p,typ,prop),a);
 }
 static void Store(AnimationClip c,bool loop=false){
  c.frameRate=60;
  var s=AnimationUtility.GetAnimationClipSettings(c);s.loopTime=loop;AnimationUtility.SetAnimationClipSettings(c,s);
  var path=mo+c.name+".anim";var old=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
  if(old){EditorUtility.CopySerialized(c,old);EditorUtility.SetDirty(old);Object.DestroyImmediate(c);}
  else AssetDatabase.CreateAsset(c,path);
 }
 static AnimationClip Clip(string n)=>AssetDatabase.LoadAssetAtPath<AnimationClip>(mo+n+".anim");
 static HashSet<string> built=new HashSet<string>();
 static RuntimeAnimatorController Controller(string n,Dictionary<string,RectTransform> map){
  string path=mo+n+".controller";
  var ac=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
  if(built.Contains(n))return ac;built.Add(n);
  var a=new AnimationClip{name=n};
  if(n=="Title"){
   Curve(a,"Tassel",typeof(Transform),"localEulerAnglesRaw.z",0,4,1.4f,-5,2.85f,2.5f,4.3f,-3,6,4);
   for(int i=1;i<6;i++){
    var id="Petal"+i;var r=map[id];var xy=r.anchoredPosition;
    float phase=i*.94f;
    foreach(var k in new[]{"x","y","r"}){
     var f=new List<float>();
     for(int j=0;j<=24;j++){
      var u=j/24f;float w=2*Mathf.PI*u;float b=w+phase;
      float v=k=="x"?xy.x+33*Mathf.Cos(b)+12*Mathf.Sin(2*b):k=="y"?xy.y+39*Mathf.Sin(b)+17*Mathf.Cos(2*b):i*37+38*Mathf.Sin(b);
      f.Add(u*6);f.Add(v);
     }
     Curve(a,id,k=="r"?typeof(Transform):typeof(RectTransform),k=="r"?"localEulerAnglesRaw.z":"m_AnchoredPosition."+k,f.ToArray());
    }
   }
   Store(a,true);
  }else{
   float dur=n=="Page"?.145f:n=="Dialog"?.175f:n=="Prize"?.34f:n=="Acquire"?.26f:n=="Notice"?.11f:.195f;
   if(n=="Dialog"){
    Curve(a,"",typeof(CanvasGroup),"m_Alpha",0,1,dur,1);
    Curve(a,"Shade",typeof(UnityEngine.UI.Image),"m_Color.a",0,.37f,dur*.53f,.78f,dur,.78f);
   }else Curve(a,"",typeof(CanvasGroup),"m_Alpha",0,n=="Page"?.98f:.68f,dur*.58f,1,dur,1);
   string target=n=="Page"?"Scene":n=="Acquire"?"Banner/Icon":n=="Prize"?"Scene":"";
   if(n=="Page"){
    target="Selection";
    Curve(a,"PageCurl",typeof(Transform),"m_LocalScale.x",0,.25f,.065f,1.24f,.145f,1);
    Curve(a,"PageCurl",typeof(Transform),"m_LocalScale.y",0,.25f,.075f,1.15f,.145f,1);
    Curve(a,"TabBloom",typeof(Transform),"localEulerAnglesRaw.z",0,48,.145f,0);
   }
   if(n=="Acquire"||n=="Page"||n=="Prize"){
    foreach(string k in new[]{"x","y"})Curve(a,target,typeof(Transform),"m_LocalScale."+k,0,n=="Page"?.88f:.72f,dur*.68f,1.056f,dur,1);
   }
   else if(n=="Dialog"){
    foreach(string k in new[]{"x","y"})Curve(a,"Paper",typeof(Transform),"m_LocalScale."+k,0,.972f,dur*.64f,1.012f,dur,1);
   }
   Store(a);
  }
  if(!ac){
   ac=AnimatorController.CreateAnimatorControllerAtPath(path);var sm=ac.layers[0].stateMachine;
   var st=sm.AddState(n);st.motion=Clip(n);sm.defaultState=st;
   if(n!="Title"){
    var back=sm.AddState("Return");back.motion=Clip("Return");
    var still=sm.AddState("Rest");still.motion=Clip("Rest");
   }
   EditorUtility.SetDirty(ac);
  }
  return ac;
 }
 public static void Bake(){
  Import();
  var c=new AnimationClip{name="Return"};Curve(c,"",typeof(CanvasGroup),"m_Alpha",0,1,.05f,.8f,.13f,0);Store(c);
  c=new AnimationClip{name="Rest"};Curve(c,"",typeof(CanvasGroup),"m_Alpha",0,1,.01667f,1);Store(c);
  foreach(var p in data.pages)Make(p);
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  Debug.Log("APR build complete");
  Proof();
 }
}


