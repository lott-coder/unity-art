// 只供独立印制工程使用。用 Unity 原生序列化保存控件、片段与引用。
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
using Img=UnityEngine.UI.Image;
public static partial class Studio {
 const string U="Assets/Resources/Backbeat/UI/";
 const string INK="070918",K="171A2F", P="FFF6DF", L="DCFF14", C="25F6ED", R="FF5049", G="B6BEDD";
 static Font cn,en;
 static T root;
 static Sprite S(string n) => AssetDatabase.LoadAssetAtPath<Sprite>(U+"Art/"+n+".png") ?? throw new Exception(n);
 static Color Ink(string c){Color v;if(!ColorUtility.TryParseHtmlString("#"+c,out v))throw new Exception(c);return v;}
 static T N(T p,string n,float x,float y,float w,float h,float a=0){
   var obj=new GameObject(n,typeof(T));var t=(T)obj.transform;
   obj.layer=5;if(p)t.SetParent(p,false);
   t.sizeDelta=new Vector2(w,h);
   t.anchoredPosition=new Vector2(x,-y);
   t.localEulerAngles=new Vector3(0,0,a);return t;
 }
 static T Stretch(T t){t.anchorMin=Vector2.zero;t.anchorMax=Vector2.one;t.offsetMin=t.offsetMax=Vector2.zero;return t;}
 static T I(T p,string n,string s,float x,float y,float w,float h,float a=0,string color="FFFFFF"){
   T r=N(p,n,x,y,w,h,a);
   var i=r.gameObject.AddComponent<Img>();i.sprite=S(s);i.color=Ink(color);i.raycastTarget=false;i.maskable=false;return r;
 }
 static T Write(T p,string n,string msg,float x,float y,float w,float h,int size,string c=P,A a=A.MiddleCenter,bool latin=false,float angle=0,bool wrap=false){
   T r=N(p,n,x,y,w,h,angle);
   var t=r.gameObject.AddComponent<Text>();t.font=latin?en:cn;t.text=msg;t.fontSize=size;t.color=Ink(c);t.supportRichText=false;
   t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;t.raycastTarget=false;t.alignment=a;t.maskable=false;
   t.resizeTextForBestFit=!wrap;t.resizeTextMinSize=Mathf.Max(16,(int)(size*.62));t.resizeTextMaxSize=size;t.lineSpacing=wrap ? .96f : 1;
   t.alignByGeometry=true;return r;
 }
 static T Btn(T p,string n,string lab,float x,float y,bool active=false,float w=482,float h=104,int size=43){
   var b=I(p,n,"SwitchOff",x,y,w,h); ActionButton(b,true);
   I(b,"Mark","Current",-7,0,w*1.13f,h*1.13f).gameObject.SetActive(active);
   Write(b,"Label",lab,-8,-2,w*.69f,h*.79f,size,P);
   return b;
 }
 static void ActionButton(T t,bool swap){
   var b=t.gameObject.AddComponent<Button>();var im=t.GetComponent<Img>();im.raycastTarget=true;b.targetGraphic=im;
   if(swap){
    b.transition=Selectable.Transition.SpriteSwap;b.spriteState=new SpriteState{selectedSprite=S("SwitchOn"),highlightedSprite=S("SwitchHover"),disabledSprite=S("SwitchLock"),pressedSprite=S("SwitchPress")};
   }else{
    b.transition=Selectable.Transition.ColorTint;b.colors=new ColorBlock{normalColor=Color.white,highlightedColor=Ink("BFE7FF"),selectedColor=Color.white,pressedColor=Ink("8DB5DA"),disabledColor=Ink("838899A0"),colorMultiplier=1,fadeDuration=.035f};
   }
 }
 static T Sheet(string name,bool background=true){
   T r=N(root,name,0,0,1920,1080);r.gameObject.AddComponent<CanvasGroup>();
   if(background){
    I(r,"Stock","Stock",0,0,5500,2600);
    I(r,"Night","Night",0,0,1920,1080);
   }
   r.gameObject.SetActive(name=="Title");
   return r;
 }
 static void Head(T p,string title,string kicker,string hint,bool back=false){
   I(p,"Stripe","Sulfur",-562,-411,687,119,2);
   Write(p,"Header",title,-555,-416,562,102,68,INK,A.MiddleCenter,false,2);
   Write(p,"Kicker",kicker,-30,-410,284,57,31,C,A.MiddleLeft,true);
   I(p,"Sign","Logo",800,-407,137,68);
   Write(p,"Hint",hint,back?179:0,429,back?1160:1520,66,31,P);
   if(back)Btn(p,"Back","返回",-686,425,false,316,77,33);
 }
 static void Cover(){
   T p=Sheet("Title");
   I(p,"Spray","Frequency",330,0,1260,1080);
   I(p,"Platter","Platter",420,-15,911,911);
   I(p,"Radio","Boom",398,-24,756,756);
   I(p,"Blast","Sound",26,-2,189,219,-12);
   I(p,"Seal","Live",750,306,204,204,-14);
   I(p,"Nameplate","Lettering",-445,-246,960,401);
   I(p,"Logo","Logo",-794,-462,117,58);
   Write(p,"Station","阿拍   /   午夜地下电台",-558,-462,386,54,28,C);
   I(p,"Meter","Meter",-256,-468,158,32);
   Btn(p,"Start","开始演出",-503,42,true);
   Btn(p,"Moves","招式表",-531,164);
   Btn(p,"Quit","退出游戏",-559,286);
   Write(p,"Hint","W / S    选择      J    确认",-516,435,795,72,30);
 }
 static void Deals(){
   var p=Sheet("Draft");
   Head(p,"挑一张开场","VINYL    /    SELECT","A / D    选片          J    落针");
   Write(p,"Status","三选一   ·   仅在本局生效",408,-408,571,95,31,P);
   var data=new[]{
    new[]{"双采样","I  反拍","你和分身先后打中同一人，触发一次近距离冲击。","01"},
    new[]{"升调","JJK → 空格 → J","挑空后立刻跳起追击，第一脚会让对手在空中多停一拍。","04"},
    new[]{"黑胶旋风","JKK","倒立风车收招时，把卷中的人拉回你脚边。","08"}
   };
   for(int j=0;j<3;j++){
    var d=data[j];
    T b=I(p,"Card"+(j+1),"Sleeve",(j-1)*596,8,547,694);ActionButton(b,false);
    I(b,"Mark","Picked",0,0,547,694).gameObject.SetActive(j==0);
    I(b,"Pressure","Pressure",0,-147,585,396).gameObject.AddComponent<CanvasGroup>().alpha=0;
    I(b,"Icon","Disc"+d[3],0,-142,296,296);
    var nd=I(b,"Needle","Needle",134,-202,137,154,-37);nd.gameObject.AddComponent<CanvasGroup>().alpha=0;
    var stamp=I(b,"Stamp","DropTag",113,-29,245,101,11);stamp.gameObject.AddComponent<CanvasGroup>().alpha=0;
    I(b,"IndexPlate","Marker",-201,-222,99,77,4);
    Write(b,"Index",d[3],-201,-222,78,64,37,P,A.MiddleCenter,true);
    Write(b,"Label","0"+(j+1),127,285,58,42,22,G,A.MiddleCenter,true);
    Write(b,"Name",d[0],0,66,420,81,55);
    Write(b,"Tag",d[1],0,135,410,57,35,C);
    Write(b,"Description",d[2],0,221,418,120,29,P,A.MiddleCenter,false,0,true);
   }
   p=Sheet("Route");
   Head(p,"下一站","TRACK    /    02","A / D    选路          J    出发          ESC    重选唱片",true);
   for(int j=0;j<2;j++){
    bool y=j==0;
    T b=I(p,y?"Alley":"Station","Sleeve",y?-436:436,4,824,678);
    ActionButton(b,false);
    I(b,"View",y?"Yard":"Subway",0,-153,749,295);
    I(b,"Mark","Picked",0,0,823,680).gameObject.SetActive(y);
    Write(b,"Label",y?"涂鸦后巷":"深夜站台",-147,65,382,93,60,P,A.MiddleLeft);
    Write(b,"Pressure",y?"近身夹击":"远程封线",193,67,266,62,35,y?C:L,A.MiddleRight);
    Write(b,"Enemies",y?"板仔 ×2  ·  低音墙 ×1":"高音头 ×2  ·  低音墙 ×1",-3,137,676,64,34,P,A.MiddleLeft);
    Write(b,"Danger",y?"板仔从两头夹击。用 W / S 错开冲撞，再回身反打。":"高音头交替封线。走出预告线，或按空格跳过音波。",-58,218,566,104,30,G,A.MiddleLeft,false,0,true);
   }
 }
 static void Import(){
   foreach(var f in Directory.GetFiles(U+"Art","*.png")){
    var path=f.Replace('\\','/');var ti=AssetImporter.GetAtPath(path) as TextureImporter;
    if(ti==null)throw new Exception(path);
    if(ti.textureType==TextureImporterType.Sprite&&ti.spriteImportMode==SpriteImportMode.Single&&!ti.mipmapEnabled&&ti.textureCompression==TextureImporterCompression.Uncompressed&&ti.npotScale==TextureImporterNPOTScale.None)continue;
    ti.textureType=TextureImporterType.Sprite;ti.spriteImportMode=SpriteImportMode.Single;ti.spritePixelsPerUnit=100;ti.alphaIsTransparency=true;
    ti.npotScale=TextureImporterNPOTScale.None;ti.mipmapEnabled=false;ti.isReadable=false;ti.filterMode=FilterMode.Bilinear;ti.wrapMode=TextureWrapMode.Clamp;
    ti.textureCompression=TextureImporterCompression.Uncompressed;ti.maxTextureSize=2048;
    var opt=new TextureImporterSettings();ti.ReadTextureSettings(opt);opt.spriteMeshType=SpriteMeshType.FullRect;ti.SetTextureSettings(opt);
    ti.SaveAndReimport();
   }
   cn=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/BackbeatSans.ttf");en=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/Anton.ttf");
   if(!cn||!en)throw new Exception("Fonts");
 }
 public static void Run(){
   Import();root=N(null,"BackbeatUI",0,0,1920,1080);
   var canvas=root.gameObject.AddComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceOverlay;canvas.sortingOrder=30;
   var scaler=root.gameObject.AddComponent<CanvasScaler>();scaler.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;
   scaler.referenceResolution=new Vector2(1920,1080);scaler.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;
   root.gameObject.AddComponent<GraphicRaycaster>();
   Cover();Battle();Break();Deals();Single();Transit();Clips();
   var pf=PrefabUtility.SaveAsPrefabAsset(root.gameObject,U+"BackbeatUI.prefab");
   if(!pf)throw new Exception("Save"); Object.DestroyImmediate(root.gameObject);AssetDatabase.SaveAssets();
   Debug.Log("PRESS SAVED");Test();
 }
}


