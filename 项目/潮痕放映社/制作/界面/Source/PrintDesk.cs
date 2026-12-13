using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.Animations;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using System;
using Object=UnityEngine.Object;
public static class PrintDesk {
 [Serializable] public class Book { public Leaf[] pages; }
 [Serializable] public class Leaf { public string name; public int order; public Item[] items; }
 [Serializable] public class Item {public string q,s,t,c,style,a,at,skin,kind;public float w,h,x,y,r,op,val;public int f; public bool on,enabled;}
 public const string art="Assets/Tide/Art/UI/",res="Assets/Resources/TideUI/";
 static Book book;
 static Font body,fig;
 static Sprite S(string name){var s=AssetDatabase.LoadAssetAtPath<Sprite>(art+"Sprites/"+name+".png"); if(s==null)throw new Exception(name);return s;}
 static RectTransform R(Transform p,string name) {
  GameObject go=new GameObject(name,typeof(RectTransform));go.layer=5;
  var t=(RectTransform)go.transform;t.SetParent(p,false);return t;
 }
 static void Anchor(RectTransform r,Item v) {
  float x=v.x,y=v.y;
  r.pivot=new Vector2(.5f,.5f);
  if(v.at=="paper"){
   r.anchorMin=Vector2.zero;r.anchorMax=Vector2.up;r.sizeDelta=new Vector2(v.w,0);
   r.anchoredPosition=new Vector2(v.w/2,0);
  } else if(v.at=="edgeL"||v.at=="edgeR"){
   r.anchorMin=r.anchorMax=new Vector2(v.at=="edgeL"?0:1,.5f);
   r.anchoredPosition=new Vector2(v.at=="edgeL"?27:-27,0);r.sizeDelta=new Vector2(v.w,v.h);
  } else if(v.at=="stretch"){
   r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.sizeDelta=new Vector2(v.w-1920,v.h-1080);
   r.anchoredPosition=new Vector2(x+(v.w/2)-960,540-y-v.h/2);
  } else {
   if(v.at.Length==0&&r.parent.GetComponent<Canvas>())v.at="cc";
   float u=0,b=1;
   if(v.at.Length!=0){
    u=v.at.Contains("l")?0:v.at.Contains("r")?1:.5f;
    b=v.at.Contains("t")?1:v.at.Contains("b")?0:.5f;
    x-=1920*u;y-=1080*(1-b);
   }
   r.anchorMin=r.anchorMax=new Vector2(u,b);r.sizeDelta=new Vector2(v.w,v.h);
   r.anchoredPosition=new Vector2(x+v.w/2,-y-v.h/2);
  }
  r.localRotation=Quaternion.Euler(0,0,v.r);
 }
 static void Add(Transform root, Item i){
  int j=i.q.LastIndexOf('/');var p=j<0?root:root.Find(i.q.Substring(0,j));
  if(!p)throw new Exception(i.q);
  RectTransform r=R(p,i.q.Substring(j+1));
  GameObject g=r.gameObject;Anchor(r,i);
  if(!ColorUtility.TryParseHtmlString(i.c,out var color))throw new Exception(i.c);
  color.a=i.op;
  if(i.f>0){
   Text t=g.AddComponent<Text>();t.font=i.style=="n"?fig:body;t.fontSize=i.f;t.color=color;
   t.fontStyle=i.style=="reg"||i.style=="n"?FontStyle.Normal:FontStyle.Bold;
   t.supportRichText=false;t.raycastTarget=false;t.lineSpacing=1.0f;
   t.alignByGeometry=true;
   t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;
   t.resizeTextForBestFit=true;t.resizeTextMaxSize=i.f;t.resizeTextMinSize=Math.Min(i.f,Math.Max(16,(int)(i.f*.54f)));
   if((i.q=="Body" && (root.name=="Memory"||root.name=="Ending"||root.name=="Result"))||i.q=="Story"||i.q=="Tutorial/Body"){
    t.resizeTextForBestFit=false;t.lineSpacing=1.18f;
   }
   t.alignment=i.a=="r"?TextAnchor.MiddleRight:i.a=="m"?TextAnchor.MiddleCenter:TextAnchor.MiddleLeft;
   t.text=i.t;
   if(i.style=="shadow"){var sd=g.AddComponent<Outline>();sd.effectColor=new Color(.025f,.08f,.14f,.94f);sd.effectDistance=new Vector2(3,-3);}
  } else if(i.s.Length>0){
   var im=g.AddComponent<Image>();im.sprite=S(i.s);im.color=color;
   im.raycastTarget=i.kind=="blocker"||i.skin.Length>0;
   if(i.kind=="fill"){im.type=Image.Type.Filled; im.fillMethod=Image.FillMethod.Horizontal;im.fillOrigin=0;im.fillAmount=i.val;}
  }
  if(i.skin.Length>0){
   Selectable a=i.kind=="toggle"?(Selectable)g.AddComponent<Toggle>():i.kind=="slider"?(Selectable)g.AddComponent<Slider>():g.AddComponent<Button>();
   a.transition=Selectable.Transition.SpriteSwap;
   a.targetGraphic=g.GetComponent<Image>();
   a.spriteState=new SpriteState{highlightedSprite=S(i.skin+"Over"),pressedSprite=S(i.skin+"Down"),selectedSprite=S(i.skin+"Focus"),disabledSprite=S(i.skin+"Off")};
   a.interactable=i.enabled;
  }
  g.SetActive(i.on);
 }
 static void Link(Transform root, Item i) {
  if(i.kind=="toggle") {
   var sw=root.Find(i.q).GetComponent<Toggle>();sw.graphic=sw.transform.Find("Check").GetComponent<Image>();
   sw.SetIsOnWithoutNotify(i.val>0);sw.graphic.canvasRenderer.SetAlpha(i.val);
  }
  if(i.kind=="slider"){
   var s=root.Find(i.q).GetComponent<Slider>();bool a=i.q=="Calibration";
   s.minValue=a?-150:0;s.maxValue=a?150:1;s.wholeNumbers=a;
   var fill=s.transform.Find("Area/Fill").GetComponent<RectTransform>();var h=s.transform.Find("Rail/Handle").GetComponent<RectTransform>();
   fill.offsetMin=fill.offsetMax=Vector2.zero;fill.sizeDelta=Vector2.zero;fill.anchoredPosition=Vector2.zero;
   h.anchorMin=h.anchorMax=Vector2.zero; h.sizeDelta=new Vector2(34,0);h.anchoredPosition=Vector2.zero;
   s.fillRect=fill;s.handleRect=h;s.SetValueWithoutNotify(i.val);
  }
 }
 static AnimationClip Clip(string name,bool loop=false){return new AnimationClip{name=name,legacy=true,frameRate=60,wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever};}
 static void Curve(AnimationClip clip,string path,string prop,params float[] v){
  AnimationCurve curve=new AnimationCurve();
  for(int i=0;i<v.Length;i+=2)curve.AddKey(new Keyframe(v[i],v[i+1]));
  clip.SetCurve(path,prop=="m_Alpha"?typeof(CanvasGroup):typeof(RectTransform),prop,curve);
 }
 static void Scale(AnimationClip c,string path,params float[] v){
  foreach(string a in new[]{"x","y"})Curve(c,path,"m_LocalScale."+a,v);
 }
 static void Bind(GameObject g,AnimationClip c,bool auto=false) {
  string path=art+"Motion/"+c.name+".anim";
  var saved=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
  if(saved){EditorUtility.CopySerialized(c,saved);Object.DestroyImmediate(c);EditorUtility.SetDirty(saved);c=saved;}
  else AssetDatabase.CreateAsset(c,path);
  var a=g.GetComponent<Animation>();if(!a)a=g.AddComponent<Animation>();
  a.AddClip(c,c.name); if(a.clip==null)a.clip=c;
  if(auto)a.clip=c;
  a.playAutomatically=auto;a.cullingType=AnimationCullingType.AlwaysAnimate;
 }
 const string X="m_AnchoredPosition.x",Y="m_AnchoredPosition.y",Alpha="m_Alpha";
 static void Animate(GameObject g){
  var rt=g.transform;
  if(g.name=="Title"||g.name=="Ending"){
   var c=Clip(g.name+"Idle",true);var birds=rt.Find("Gulls").GetComponent<RectTransform>();Vector2 p=birds.anchoredPosition;
   Curve(c,"Gulls",X,0,p.x,2.4f,p.x+17,5.7f,p.x-6,8,p.x);
   Curve(c,"Gulls",Y,0,p.y,1.8f,p.y+9,4.2f,p.y-5,6.9f,p.y+1,8,p.y);
   if(g.name=="Title"){
    var tape=rt.Find("FilmLeader").GetComponent<RectTransform>().anchoredPosition;
    Curve(c,"FilmLeader",X,0,tape.x,1.65f,tape.x,1.82f,tape.x-19,4.8f,tape.x-19,4.92f,tape.x-9,7.8f,tape.x-9,8,tape.x);
    Scale(c,"Star",0,1,1.7f,.72f,2.05f,1.07f,2.65f,1,8,1);
    Scale(c,"Starlight",0,1,3.2f,1,3.95f,.25f,4.2f,1.15f,5.3f,1,8,1);
   }
   Bind(g,c,true);
  } else if(g.name=="Changeover"){
   var group=g.AddComponent<CanvasGroup>();
   foreach(bool outward in new[]{false,true}){
    var c=Clip(outward?"Return":"Enter");float s=outward?-1:1,len=outward?.44f:.56f;
    Curve(c,"Shutter",X,0,-3800*s,len*.41f,-35*s,len*.59f,35*s,len,3800*s);
    Curve(c,"Coil",X,0,-3800*s,len*.41f,-35*s,len*.59f,35*s,len,3800*s);
    Curve(c,"Guide",X,0,-3800*s,len*.41f,-35*s,len*.59f,35*s,len,3800*s);
    Scale(c,"Coil",0,.8f,len/2,1.04f,len,1.16f);
    Curve(c,"Coil","localEulerAnglesRaw.z",0,74*s,len/2,5*s,len,-78*s);
    Curve(c,"",Alpha,0,1,len,1);
    Bind(g,c);
   }
   var low=Clip("Dissolve");
   foreach(string p in new[]{"Shutter","Coil","Guide"})Curve(low,p,X,0,0,.26f,0);
   Scale(low,"Coil",0,1,.26f,1);Curve(low,"Coil","localEulerAnglesRaw.z",0,0,.26f,0);
   Curve(low,"",Alpha,0,0,.085f,1,.18f,1,.26f,0);Bind(g,low);
  } else if(g.name=="BattleHUD"){
   GameObject panel=rt.Find("Commands").gameObject;
   var start=panel.GetComponent<RectTransform>().anchoredPosition.y;
   panel.AddComponent<CanvasGroup>();
   foreach(bool reveal in new[]{true,false}){
    var c=Clip(reveal?"Deal":"Stow");float end=reveal?.18f:.12f;
    Curve(c,"",Y,0,reveal?start-82:start,end,reveal?start:start-82);
    Curve(c,"",Alpha,0,reveal?0:1,end,reveal?1:0);Bind(panel,c);
   }
   var clock=Clip("Converge");
   foreach(var axis in new[]{"x","y"})clock.SetCurve("Closing",typeof(RectTransform),"m_LocalScale."+axis,AnimationCurve.Linear(0,2.45f,1,1));
   Bind(rt.Find("Defence/Contact").gameObject,clock);
   foreach(string p in new[]{"Number","Feedback","Notice","Tutorial"}){
    GameObject t=rt.Find(p).gameObject;t.AddComponent<CanvasGroup>();
    var hit=Clip("Show"+p);
    Scale(hit,"",0,.82f,.075f,1.046f,.132f,1);
    if(p=="Tutorial")Curve(hit,"",Alpha,0,0,.11f,1);
    else{float end=p=="Notice"?1.33f:.41f;Curve(hit,"",Alpha,0,1,end-.105f,1,end,0);}
    Bind(t,hit);
   }
  } else {
   g.AddComponent<CanvasGroup>();
   foreach(bool open in new[]{true,false}){
    var fade=Clip(open?"PageIn":"PageOut");
    Curve(fade,"",Alpha,0,open?0:1,open?.13f:.095f,open?1:0);
    Bind(g,fade);
   }
  }
 }
 static void Save(Leaf leaf) {
  var root=R(null,leaf.name);
  var g=root.gameObject;var canv=g.AddComponent<Canvas>();
  canv.renderMode=RenderMode.ScreenSpaceOverlay;canv.sortingOrder=leaf.order;
  var cs=g.AddComponent<CanvasScaler>();cs.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;
  cs.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;
  cs.referenceResolution=new Vector2(1920,1080);
  if(leaf.name!="Changeover")g.AddComponent<GraphicRaycaster>();
  foreach(var item in leaf.items)Add(root,item);
  foreach(var item in leaf.items)Link(root,item);
  Animate(g);
  var result=PrefabUtility.SaveAsPrefabAsset(g,res+leaf.name+".prefab",out var ok);
  if(!ok || result==null)throw new Exception("save "+leaf.name);
  Object.DestroyImmediate(g);
 }
 static void Setup(){
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  book=JsonUtility.FromJson<Book>(File.ReadAllText("Layout.json"));
  body=AssetDatabase.LoadAssetAtPath<Font>(art+"Type/Body.ttf");fig=AssetDatabase.LoadAssetAtPath<Font>(art+"Type/Pier.ttf");
 }
 public static void Align(){
  Setup();
  foreach(string name in new[]{"Title","BattleHUD"}){
   var entry=book.pages.First(p=>p.name==name);
   string path=res+name+".prefab";var root=PrefabUtility.LoadPrefabContents(path);
   try{
    foreach(var q in name=="Title"?new[]{"HintBand","Hint"}:new[]{"Feedback","Enemy1/Mark","Enemy2/Mark"}){
     var r=(RectTransform)root.transform.Find(q);Anchor(r,entry.items.First(i=>i.q==q));
    }
    PrefabUtility.SaveAsPrefabAsset(root,path);
   }finally{PrefabUtility.UnloadPrefabContents(root);}
  }
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
 }
 public static void Make(){
  AssetDatabase.Refresh();
  foreach(string name in Directory.GetFiles(art+"Sprites","*.png")){
   var imp=(TextureImporter)AssetImporter.GetAtPath(name.Replace('\\','/'));
   if(imp.textureType==TextureImporterType.Sprite && imp.spriteImportMode==SpriteImportMode.Single&&imp.textureCompression==TextureImporterCompression.Uncompressed)continue;
   imp.textureType=TextureImporterType.Sprite;imp.spriteImportMode=SpriteImportMode.Single;imp.filterMode=FilterMode.Bilinear;
   imp.textureCompression=TextureImporterCompression.Uncompressed;imp.wrapMode=TextureWrapMode.Clamp;imp.npotScale=TextureImporterNPOTScale.None;
   imp.isReadable=false;imp.alphaIsTransparency=true;imp.mipmapEnabled=false;imp.spritePixelsPerUnit=100;
   imp.SaveAndReimport();
  }
  Setup();
  foreach(var leaf in book.pages)Save(leaf);
  AssetDatabase.SaveAssets();AssetDatabase.Refresh(); Debug.Log("PRINT SAVED "+book.pages.Length);
 }
}
