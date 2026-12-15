// Offline Unity 2021.3.53f1 art-workbench authoring source. Only prefab, graphics, font, motion assets ship.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static partial class RiverMount
{
 const string R="Assets/Resources/RiverUI/", NewUI="Assets/Resources/RiverAfterUI/", A=NewUI+"Art/";
 const string milk="fff1d3",gold="f4c77e",teal="98d9cc",gray="c3d0c9",ink="193437",rust="923929";
 static string folder=File.ReadAllText("work.txt").Trim()+"/Preview/";
 static RectTransform root;
 static Font regular,brush;
 static readonly Dictionary<string,Sprite> sprites=new Dictionary<string,Sprite>();
 static Color C(string c){Color v;if(!ColorUtility.TryParseHtmlString("#"+c,out v))throw new Exception(c);return v;}
 static Sprite S(string n){
    if(!sprites.ContainsKey(n))sprites[n]=AssetDatabase.LoadAssetAtPath<Sprite>(A+n+".png");
    if(!sprites[n])sprites[n]=AssetDatabase.LoadAssetAtPath<Sprite>(R+"Art/"+n+".png"); if(!sprites[n])throw new Exception(n);return sprites[n];
 }
 static void Assets(){
   AssetDatabase.StartAssetEditing();
   try {
    foreach(var f in Directory.GetFiles(A,"*.png")){
      string n=Path.GetFileNameWithoutExtension(f);
      var t=(TextureImporter)AssetImporter.GetAtPath(f.Replace('\\','/'));
      if(t.userData=="River7")continue;
      t.textureType=TextureImporterType.Sprite;t.spriteImportMode=SpriteImportMode.Single;
      t.wrapMode=TextureWrapMode.Clamp;t.filterMode=FilterMode.Bilinear;t.mipmapEnabled=false;t.isReadable=false;t.alphaIsTransparency=true;
      t.maxTextureSize=2048;t.npotScale=TextureImporterNPOTScale.None;t.textureCompression=TextureImporterCompression.Uncompressed;
      var settings=new TextureImporterSettings();t.ReadTextureSettings(settings);settings.spriteMeshType=SpriteMeshType.FullRect;t.SetTextureSettings(settings);
      t.userData="River7";t.SaveAndReimport();
    }
   } finally {AssetDatabase.StopAssetEditing();}
   AssetDatabase.Refresh();
   regular=AssetDatabase.LoadAssetAtPath<Font>(R+"Fonts/LXGWWenKai-Medium.ttf");
   brush=AssetDatabase.LoadAssetAtPath<Font>(R+"Fonts/MaShanZheng-Regular.ttf");
   if(!regular||!brush)throw new Exception("Missing font");
 }
 // x and y denote centre, measured down from the top left of each panel.
 static RectTransform Box(Transform par,string n,float x,float y,float w,float h,string anchor="CC"){
    var t=(RectTransform)new GameObject(n,typeof(RectTransform)).transform;
    t.gameObject.layer=5;if(par)t.SetParent(par,false);
    Vector2 a=new Vector2(anchor[0]=='L'?0:anchor[0]=='R'?1:.5f,anchor[1]=='T'?1:anchor[1]=='B'?0:.5f);
    t.anchorMin=t.anchorMax=a;t.sizeDelta=new Vector2(w,h);
    var size=par&&(par!=root||root.anchorMin==root.anchorMax)?((RectTransform)par).sizeDelta:new Vector2(1920,1080);
    t.anchoredPosition=new Vector2(x-a.x*size.x,(1-a.y)*size.y-y);
    return t;
 }
 static void Full(RectTransform r){r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.sizeDelta=r.anchoredPosition=Vector2.zero;}
 static Image Art(Transform p,string n,string s,float x,float y,float w,float h,string col="ffffff",string a="CC"){
    var t=Box(p,n,x,y,w,h,a);var g=t.gameObject.AddComponent<Image>();
    g.raycastTarget=false;g.color=C(col);
    if(s!=null){g.sprite=S(s);if(g.sprite.border.sqrMagnitude>0){g.type=Image.Type.Sliced;g.pixelsPerUnitMultiplier=2;}}
    return g;
 }
 static Text T(Transform p,string n,string v,float x,float y,float w,float h,int size,string c=milk,int align=4,bool call=false,string anchor="CC",int min=0){
    var t=Box(p,n,x,y,w,h,anchor).gameObject.AddComponent<Text>();
    t.font=call?brush:regular;t.raycastTarget=false;t.supportRichText=false;
    t.fontSize=size;t.alignment=(TextAnchor)align;t.color=C(c);t.text=v;
    t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;
    t.resizeTextForBestFit=true;t.resizeTextMaxSize=size;t.resizeTextMinSize=min>0?min:Mathf.Max(18,Mathf.RoundToInt(size*.64f));
    return t;
 }
 static RectTransform B(Transform p,string n,string label,float x,float y,float w=360,float h=78,int size=37,bool detail=false,bool value=false){
    Image g=Art(p,n,"Rest",x,y,w,h);g.raycastTarget=true;
    var b=g.gameObject.AddComponent<Button>();b.transition=Selectable.Transition.SpriteSwap;b.targetGraphic=g;
    b.spriteState=new SpriteState{highlightedSprite=S("Hover"),pressedSprite=S("Down"),disabledSprite=S("Locked"),selectedSprite=S("Focus")};
    var t=g.rectTransform;
    T(t,"Label",label,value?w*.35f:w*.5f,detail?h*.34f:h*.49f,value?w*.4f:w-108,detail?h*.48f:h*.77f,size,milk,4,!detail&&!value);
    return t;
 }
 static void Begin(string name,bool veil=false){
    root=Box(null,name,960,540,1920,1080);Full(root);
    if(veil){var sh=Art(root,"Veil",null,960,540,1920,1080,"041116ad");Full(sh.rectTransform);sh.raycastTarget=true;}
 }
 static void End(){
    // Match shared InkHud's 1600x900 reference without touching the scene or the shared canvas.
    const float units=5f/6;
    foreach(var rt in root.GetComponentsInChildren<RectTransform>(true)){
      rt.sizeDelta*=units;rt.anchoredPosition*=units;
      var text=rt.GetComponent<Text>();
      if(text){text.fontSize=Mathf.RoundToInt(text.fontSize*units);text.resizeTextMaxSize=text.fontSize;text.resizeTextMinSize=Mathf.RoundToInt(text.resizeTextMinSize*units);}
      var image=rt.GetComponent<Image>();
      if(image&&image.type==Image.Type.Sliced)image.pixelsPerUnitMultiplier/=units;
    }
    string path=NewUI+root.name+".prefab";
    PrefabUtility.SaveAsPrefabAsset(root.gameObject,path,out bool ok);if(!ok)throw new Exception(path);
    Object.DestroyImmediate(root.gameObject);
 }
}

