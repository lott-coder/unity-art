// Offline asset authoring in the staging project only. Native UGUI components survive export.
using System;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using Obj=UnityEngine.Object;
public static class HudExport {
 public const string path="Assets/Game/Art/ForgeHud/";
 static Vector2 LT=new Vector2(0,1),LB=Vector2.zero,T=new Vector2(.5f,1),B=new Vector2(.5f,0),C=new Vector2(.5f,.5f);
 static Font serif,brush;
 static RectTransform panel(Transform p,string name,float x,float y,float w,float h,Vector2? a=null){
  var r=(RectTransform)new GameObject(name,typeof(RectTransform)).transform;r.gameObject.layer=5;
  if(p)r.SetParent(p,false);r.anchorMin=r.anchorMax=a??C;r.sizeDelta=new Vector2(w,h);r.anchoredPosition=new Vector2(x,y);return r;}
 static Image art(Transform p,string name,string spr,float x,float y,float w,float h,Vector2? a=null,bool fill=false){
  var t=panel(p,name,x,y,w,h,a);var i=t.gameObject.AddComponent<Image>(); i.raycastTarget=false;i.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(path+spr+".png");
  if(i.sprite==null)throw new Exception("no sprite "+spr);
  if(fill){i.type=Image.Type.Filled;i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=0;i.fillAmount=name=="Health"?1:0;}
  return i;}
 static void stretch(RectTransform r){r.anchorMin=LB;r.anchorMax=Vector2.one;r.offsetMin=r.offsetMax=Vector2.zero;}
 static void shade(Transform p,string spr,float y,float h,Vector2 a){
  var r=art(p,spr,spr,0,y,0,h,a).rectTransform;r.anchorMin=new Vector2(0,a.y);r.anchorMax=new Vector2(1,a.y);}
 const string bone="#FFF2D6",gold="#FFD08B",ember="#FFB75D";
 static Text word(Transform p,string name,string s,float x,float y,float w,int size,string tint=bone,bool script=false,TextAnchor anchor=TextAnchor.MiddleCenter){
  var t=panel(p,name,x,y,w,Mathf.Ceil(size*1.72f));var tx=t.gameObject.AddComponent<Text>();tx.raycastTarget=false;tx.font=script?brush:serif;tx.fontSize=size;
  Color color;ColorUtility.TryParseHtmlString(tint,out color);tx.color=color;tx.alignment=anchor;tx.alignByGeometry=true;tx.supportRichText=true;
  tx.horizontalOverflow=HorizontalWrapMode.Overflow;tx.verticalOverflow=VerticalWrapMode.Overflow;tx.text=s;
  var sh=t.gameObject.AddComponent<Shadow>();sh.effectDistance=new Vector2(1,-2);sh.effectColor=new Color(0,0,0,.85f);return tx;}
 static void bars(RectTransform q,bool self){
  int width=self?400:720,h=self?16:14;float y=self?9:0;var tag=self?"Self":"Boss";
  art(q,"HealthSocket",tag+"Frame",0,y,width+70,h+34);art(q,"Health","Blood",0,y,width,h,null,true);art(q,"Divisions",tag+"Notches",0,y,width,h);
  int pw=self?282:468;int x=self?15:0;
  art(q,"PostureSocket","GuardFrame",x,-26,pw+70,44);art(q,"Posture","GuardBand",x,-26,pw,10,null,true);
  if(self){word(q,"HealthTitle","生命",-264,y,65,23);word(q,"PostureTitle","架势",-190,-25,65,22,gold);}
  else{
   art(q,"WarmShadow","Notice",-305,-26,100,40);art(q,"DarkShadow","Notice",-425,0,100,40);
   word(q,"PostureTitle","架势",-305,-26,64,22,gold);
   word(q,"HealthTitle","生命",-425,y,64,22);
  }
 }
 static void hide(Transform r){r.gameObject.SetActive(false);}
 public static void Bake(){
  foreach(string f in Directory.GetFiles(path,"*.png")){
   var imp=(TextureImporter)AssetImporter.GetAtPath(f.Replace('\\','/'));imp.textureType=TextureImporterType.Sprite;imp.spriteImportMode=SpriteImportMode.Single;imp.alphaIsTransparency=true;
   imp.mipmapEnabled=false;imp.npotScale=TextureImporterNPOTScale.None;imp.textureCompression=TextureImporterCompression.Uncompressed;imp.wrapMode=TextureWrapMode.Clamp;imp.SaveAndReimport();
  }
  serif=AssetDatabase.LoadAssetAtPath<Font>(path+"EmberSerif.ttf");brush=AssetDatabase.LoadAssetAtPath<Font>(path+"EmberBrush.ttf");
  RectTransform root=panel(null,"ForgeHud",0,0,1920,1080);var canvas=root.gameObject.AddComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceOverlay;canvas.sortingOrder=15;
  var sc=root.gameObject.AddComponent<CanvasScaler>();sc.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;sc.referenceResolution=new Vector2(1920,1080);sc.matchWidthOrHeight=.55f;
  var boss=panel(root,"Boss",0,-92,0,0,T);
  art(boss,"Vignette","Veil",0,-22,3100,270);
  word(boss,"Name","玄砧",0,44,180,54,bone,true);
  art(boss,"LeftFiligree","Divider",-200,42,200,14);art(boss,"RightFiligree","Divider",200,42,200,14);
  bars(boss,false);hide(boss);
  var hero=panel(root,"Player",333,143,0,0,LB);
  var corner=art(hero,"SoftShadow","Corner",17,41,700,368);corner.rectTransform.localScale=new Vector3(1,-1,1);
  bars(hero,true);
  art(hero,"Socket1","Coal",-243,-77,60,66);art(hero,"Socket2","Coal",-189,-77,60,66);
  hide(art(hero,"Ember1","Ember",-243,-77,60,66).transform);hide(art(hero,"Ember2","Ember",-189,-77,60,66).transform);
  var charge=panel(hero,"Charging",-115,-77,0,0);word(charge,"Label","火种",0,0,80,25);
  var ready=panel(hero,"Ready",-74,-77,0,0);word(ready,"Label","E  附魔",-13,0,180,31,gold);hide(ready);
  var fire=panel(hero,"Burning",-69,-77,0,0);word(fire,"Label","焰刃",-42,0,95,29,ember);word(fire,"Count","2 刀",43,0,92,26);hide(fire);hide(hero);
  var intro=panel(root,"Intro",0,0,0,0);stretch(intro);
  art(intro,"TopShadow","Corner",368,-164,736,328,LT);
  var stamp=panel(intro,"Masthead",227,-111,0,0,LT);
  word(stamp,"Title","炉前一剑",0,0,450,85,bone,true);art(stamp,"Signet","Seal",197,-10,47,47);
  art(stamp,"Line","Divider",1,-62,321,16);word(stamp,"Rival","守炉人  ·  玄砧",0,-101,386,27,gold);
  shade(intro,"Haze",135,270,B);
  var strip=panel(intro,"Commands",0,100,0,0,B);
  word(strip,"Move","<color=#FFD292>WASD</color>  走位",-575,0,245,27);
  word(strip,"Slash","<color=#FFD292>左键</color>  斩击",-349,0,200,27);
  word(strip,"Guard","<color=#FFD292>按住右键</color>  防御",-102,0,267,27);
  word(strip,"Parry","<color=#FFD292>临击点右键</color>  弹反",191,0,290,27);
  word(strip,"Enchant","两次弹反后  <color=#FFD292>E  附魔</color>",531,0,361,27);
  for(int j=0;j<4;j++)art(strip,"Stud"+j,"Divider",new float[]{-453,-240,33,352}[j],0,26,12);
  word(strip,"Begin","任一战斗输入开战",0,-53,400,23,gold);
  art(strip,"Left","Divider",-235,-53,200,12);art(strip,"Right","Divider",235,-53,200,12);
  var fin=panel(root,"Execute",0,104,0,0,B);
  art(fin,"Wash","Notice",0,0,602,97);art(fin,"Seal","Seal",-180,0,44,44);
  word(fin,"Prompt","近身 · 左键终结",26,0,408,37,gold);hide(fin);
  var reaction=panel(root,"Notice",0,121,0,0,B);art(reaction,"Brush","Notice",0,0,415,71);word(reaction,"Label","弹反",0,0,330,31,gold);hide(reaction);
  var margin=art(fin,"Remaining","GuardBand",20,-32,294,6,null,true);margin.fillAmount=1;hide(margin.transform);
  foreach(bool won in new[]{true,false}){
   var msg=panel(root,won?"Victory":"Defeat",0,0,0,0);stretch(msg);stretch(art(msg,"Backdrop","Cinder",0,0,0,0).rectTransform);
   word(msg,"Verdict",won?"胜":"败",0,55,320,163,won?gold:"#FF826F",true);
   art(msg,"Rule","Divider",0,-61,516,23);word(msg,"Retry","R  再战",-108,-125,192,31);word(msg,"Quit","Esc  退出",108,-125,192,31);hide(msg);
  }
  PrefabUtility.SaveAsPrefabAsset(root.gameObject,path+"ForgeHud.prefab");Obj.DestroyImmediate(root.gameObject);
  AssetDatabase.SaveAssets();Check();
 }
 public static void Check(){
  var hud=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(path+"ForgeHud.prefab")).transform;
  foreach(var tx in hud.GetComponentsInChildren<Text>(true)){
   string str=System.Text.RegularExpressions.Regex.Replace(tx.text,"<[^>]+>","");
   if(!tx.font)throw new Exception(tx.name+" missing font");tx.font.RequestCharactersInTexture(str,tx.fontSize);
   foreach(var c in str)if(!tx.font.HasCharacter(c))throw new Exception(tx.name+" missing glyph "+c);
   if(tx.preferredWidth>tx.rectTransform.rect.width+2)Debug.LogWarning(tx.name+" prefer "+tx.preferredWidth+" in "+tx.rectTransform.rect.width);
  }
  foreach(var im in hud.GetComponentsInChildren<Image>(true))if(!im.sprite||im.raycastTarget)throw new Exception("invalid sprite "+im.name);
  Debug.Log("HUD_PASS "+hud.GetComponentsInChildren<Text>(true).Length+" texts "+hud.GetComponentsInChildren<Image>(true).Length+" images");
  Obj.DestroyImmediate(hud.gameObject);
 }
}


