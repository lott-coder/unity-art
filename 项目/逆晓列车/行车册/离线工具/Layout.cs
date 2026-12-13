using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
public static partial class RailArt {
 const string root="Assets/DawnRail/Art/UI/",pages=root+"Pages/",entry=root+"Resources/DawnRail/UI/RailUI.prefab";
 const string ivory="FFF5DF", gold="FFD17C",ink="162849", red="B22E29", cyan="94F4FF",gray="616270", pale="BDD3EC",white="FFFFFF",dark="0A142A";
 static readonly string[] names={"灯港始发","断桥折返","云腹货场","风眼高架","倒时回廊","零点天门"},lands={"Harbour","SeaCloud","Corona"}, tickets={"第一班船","桥工的灯","未寄出的伞","逆风邮简","停走的表","交班证"};
 static List<string> list=new List<string>();
 static Color col(string hex){Color c;ColorUtility.TryParseHtmlString("#"+hex,out c);return c;}
 static void Prep(){
 Directory.CreateDirectory(pages);Directory.CreateDirectory(Path.GetDirectoryName(entry));AssetDatabase.Refresh();
 if(!File.Exists(root+"RailSans.fontsettings"))AssetDatabase.MoveAsset("Assets/RailSans.fontsettings",root+"RailSans.fontsettings");
 UI=AssetDatabase.LoadAssetAtPath<Font>(root+"RailSans.fontsettings");
 Debug.Log("RailCheck font "+UI.material+" "+UI.HasCharacter('晓'));
 AssetDatabase.StartAssetEditing();
 try{foreach(var p0 in Directory.GetFiles(root+"Sprites","*.png")){
 var p=p0.Replace('\\','/');var s=Path.GetFileNameWithoutExtension(p);
 var ti=AssetImporter.GetAtPath(p) as TextureImporter;
 var edge=new Vector4();
 if(" Enamel Plate Paper GoldFocus Selected Key Slot Tile ".Contains(" "+s+" "))edge=Vector4.one*18;
 if(s=="Slant")edge=new Vector4(11,0,11,0);
 if(ti.textureType==TextureImporterType.Sprite&&ti.spriteBorder==edge&&ti.isReadable==false&&ti.textureCompression==TextureImporterCompression.Uncompressed)continue;
 ti.textureType=TextureImporterType.Sprite;ti.spriteImportMode=SpriteImportMode.Single;ti.alphaIsTransparency=true;ti.mipmapEnabled=false;ti.isReadable=false;ti.npotScale=TextureImporterNPOTScale.None;ti.textureCompression=TextureImporterCompression.Uncompressed;ti.maxTextureSize=2048;ti.spritePixelsPerUnit=100;ti.wrapMode=TextureWrapMode.Clamp;ti.spriteBorder=edge;
 var st=new TextureImporterSettings();ti.ReadTextureSettings(st);st.spriteMeshType=SpriteMeshType.FullRect;ti.SetTextureSettings(st);ti.SaveAndReimport();
 }}finally{AssetDatabase.StopAssetEditing();}
 AssetDatabase.Refresh();
 }
 static T N(T p,string name,float x,float y,float w,float h){
 var g=new GameObject(name,typeof(T));g.layer=5;T t=(T)g.transform;
 t.SetParent(p,false);t.anchorMax=t.anchorMin=new Vector2(0,1);t.pivot=new Vector2(.5f,.5f);t.sizeDelta=new Vector2(w,h);
 t.anchoredPosition=new Vector2(x+w/2,-y-h/2);return t;}
 static T Pin(T r,float x=.5f,float y=.5f){
 var a=new Vector2(x,y);var d=r.anchoredPosition;r.anchorMin=r.anchorMax=a;r.anchoredPosition=d-new Vector2(1920*x,1080*(y-1));return r;}
 static T Fit(T r){r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.offsetMin=r.offsetMax=Vector2.zero;return r;}
 static T Show(T t,bool on){t.gameObject.SetActive(on);return t;}
 static T Turn(T t,float a){t.localRotation=Quaternion.Euler(0,0,a);return t;}
 static T I(T p,string n,string id,float x,float y,float w,float h,string color=white){
 T t=N(p,n,x,y,w,h);var a=t.gameObject.AddComponent<Image>();a.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(root+"Sprites/"+id+".png");
 if(!a.sprite)throw new System.Exception(id);
 a.raycastTarget=false;a.color=col(color);if(a.sprite.border.sqrMagnitude>0)a.type=Image.Type.Sliced;return t;}
 static T Icon(T p,string id,float x,float y,float size,string name=null,string color=white){return I(p,name??("Art_"+id),id,x,y,size,size,color);}
 static T Solid(T p,string n,float x,float y,float w,float h,string c){return I(p,n,"Solid",x,y,w,h,c);}
 static T Gauge(T p,string n,float x,float y,float w,float h,string c,float v,bool radial=false){
 var t=I(p,n,radial?"Ring":"Solid",x,y,w,h,c);var a=t.GetComponent<Image>();a.type=Image.Type.Filled;a.fillMethod=radial?Image.FillMethod.Radial360:Image.FillMethod.Horizontal;a.fillOrigin=radial?2:0;a.fillAmount=v;return t;}
 static T Txt(T p,string n,string value,float x,float y,float w,float h,int font=28,string c=ivory,int align=0,bool bold=false,bool shade=false){
 T t=N(p,n,x,y,w,h);var a=t.gameObject.AddComponent<Text>();a.raycastTarget=false;a.font=UI;a.fontSize=font;a.color=col(c);
 a.fontStyle=bold?FontStyle.Bold:FontStyle.Normal;a.alignment=align==0?TextAnchor.MiddleCenter:(align<0?TextAnchor.MiddleLeft:TextAnchor.MiddleRight);
 a.supportRichText=true;a.text=value;a.resizeTextForBestFit=true;a.resizeTextMinSize=Mathf.Max(14,Mathf.Min(20,font-6));a.resizeTextMaxSize=font;
 if(shade){var s=t.gameObject.AddComponent<Shadow>();s.effectColor=col("050D22ED");s.effectDistance=new Vector2(1,-2);}
 return t;}
 static T Click(T t){var a=t.gameObject.AddComponent<Button>();a.targetGraphic=t.GetComponent<Image>();a.targetGraphic.raycastTarget=true;
 var c=a.colors;c.colorMultiplier=2;c.normalColor=col("80808080");c.highlightedColor=col("FFE8A380");c.pressedColor=col("A56C4580");c.selectedColor=col("DBA46680");c.disabledColor=col("3A495F65");if(a.targetGraphic.GetComponent<Image>().sprite.name=="Tile"||a.targetGraphic.GetComponent<Image>().sprite.name=="Paper"){c.highlightedColor=col("94725580");c.selectedColor=col("886F5280");}c.fadeDuration=.09f;a.colors=c;return t;}
 static T Btn(T p,string name,string label,float x,float y,float w=320,float h=76,string symbol=null,bool primary=false,int font=30){
 T t=Click(I(p,name,primary?"RedTicket":"Enamel",x,y,w,h));
 if(primary){Icon(t,"Arrow",w*.825f,h*.28f,h*.44f);Txt(t,"Label",label,w*.04f,0,w*.72f,h,font,ivory,0,true);}
 else{if(symbol!=null)Icon(t,symbol,24,(h-42)/2,42);Txt(t,"Label",label,symbol==null?10:80,0,w-(symbol==null?20:102),h,font,ivory,symbol==null?0:-1,true);}
 return t;}
 static T Key(T p,string title,float x,float y,float w=42,float h=39){T t=I(p,"Cap_"+title,"Key",x,y,w,h);Txt(t,"Key",title,1,0,w-2,h,23,ink,0,true);return t;}
 static T Page(string n,bool hud=false){
 list.Add(n);var t=N(null,n,0,0,1920,1080);t.anchorMin=t.anchorMax=new Vector2(.5f,.5f);t.anchoredPosition=Vector2.zero;
 if(hud)Fit(t);return t;}
 static void Done(T t){PrefabUtility.SaveAsPrefabAsset(t.gameObject,pages+t.name+".prefab");Object.DestroyImmediate(t.gameObject);}
 static T Dim(T p,string c="07152AC2",bool block=true){var r=Solid(p,"Backdrop",-1400,-800,4720,2680,c);r.GetComponent<Image>().raycastTarget=block;return r;}
 static T Header(T t,string label,string subtitle,string icon="Train",bool counter=false,bool back=true){
 Dim(t,"0819338F");
 T h=I(t,"Header","Enamel",96,58,1728,110);Icon(h,icon,30,18,74);Txt(h,"Heading",label,125,4,326,99,48,ivory,-1,true);
 Solid(h,"Divider",480,29,2,52,"9A835F");Txt(h,"Deck",subtitle,510,8,655,94,27,gold,-1);
 if(counter){if(t.name=="Cabin"){Icon(h,"Ticket",1280,30,52);Txt(h,"Tickets","0 / 6",1342,8,130,94,29,ivory,-1,true);}else Txt(h,"Wallet","可用铆钉",1240,8,220,94,26,gold,1);Icon(h,"Rivet",1480,30,50);Txt(h,"Rivets","0",1542,8,130,94,29,ivory,-1,true);}
 else I(h,"Crest","Horizon",1270,37,392,32);
 if(back)Btn(t,"Back","返回",96,938,220,76,"Back");
 return h;}
 static void Root(){
 var r=N(null,"RailUI",0,0,1920,1080);var c=r.gameObject.AddComponent<Canvas>();c.renderMode=RenderMode.ScreenSpaceOverlay;c.sortingOrder=60;
 var s=r.gameObject.AddComponent<CanvasScaler>();s.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;s.referenceResolution=new Vector2(1920,1080);s.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;
 r.gameObject.AddComponent<GraphicRaycaster>();
 foreach(string n in list){
 var v=AssetDatabase.LoadAssetAtPath<GameObject>(pages+n+".prefab");
 T t=(T)((GameObject)PrefabUtility.InstantiatePrefab(v,r)).transform;
 if(n=="HUD")Fit(t);else t.anchoredPosition=Vector2.zero;
 Show(t,n=="Title");PrefabUtility.RecordPrefabInstancePropertyModifications(t.gameObject);PrefabUtility.RecordPrefabInstancePropertyModifications(t);}
 PrefabUtility.SaveAsPrefabAsset(r.gameObject,entry);Object.DestroyImmediate(r.gameObject);AssetDatabase.SaveAssets();
 }
 public static void Import(){Prep();}
}


