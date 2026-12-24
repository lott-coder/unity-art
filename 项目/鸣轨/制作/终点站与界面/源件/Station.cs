using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using System.IO;
using System;
using Obj=UnityEngine.Object;

// Offline typesetting and clip authoring. Execute in a disposable production project only.
public static class Station {
 public const string dir="Assets/Game/Content/RailStation/";
 const string paper="#FFF5D9",ink="#10101E",sun="#FFCD42",hot="#FF623B",cold="#32D9FF";
 static Font gothic,sprint;
 static Color C(string hex){Color c;if(!ColorUtility.TryParseHtmlString(hex,out c))throw new Exception(hex);return c;}
 static RectTransform R(Transform p,string n,float x=0,float y=0,float w=0,float h=0){
 var r=(RectTransform)new GameObject(n,typeof(RectTransform)).transform;
 if(p)r.SetParent(p,false);r.gameObject.layer=5;r.anchorMin=r.anchorMax=new Vector2(.5f,.5f);
 r.sizeDelta=new Vector2(w,h);r.anchoredPosition=new Vector2(x,y);return r;}
 static Image I(Transform p,string n,string s,float x,float y,float w,float h,string hex="#FFFFFF"){
 var i=R(p,n,x,y,w,h).gameObject.AddComponent<Image>();i.raycastTarget=false;i.color=C(hex);
 if(s!=""){i.sprite=AssetDatabase.LoadAssetAtPath<Sprite>(dir+s+".png");if(!i.sprite)throw new Exception(s);}return i;}
 static Text T(Transform p,string n,string txt,float x,float y,int fs,string hex=paper,bool alt=false,float width=250){
 var t=R(p,n,x,y,width,fs*1.85f).gameObject.AddComponent<Text>();t.raycastTarget=false;t.alignByGeometry=true;t.alignment=TextAnchor.MiddleCenter;t.horizontalOverflow=HorizontalWrapMode.Overflow;t.verticalOverflow=VerticalWrapMode.Overflow;t.font=alt?sprint:gothic;t.fontSize=fs;t.color=C(hex);t.text=txt;t.supportRichText=false;foreach(char c in txt)if(!t.font.HasCharacter(c))throw new Exception("missing: "+c);return t;}
 static void Off(Transform p){p.gameObject.SetActive(false);}
 static void Save(Transform p){PrefabUtility.SaveAsPrefabAsset(p.gameObject,dir+p.name+".prefab");Obj.DestroyImmediate(p.gameObject);}
 static void Keys(Transform p,string id,float x,string key,string desc,float w=52,float span=61){
 var q=R(p,id,x,0);I(q,"Key","RailKey",0,0,w,39,sun);T(q,"Binding",key,-1,1,23,ink,true,w);T(q,"Label",desc,w*.5f+12+span*.5f,0,23,paper,false,span);}
 static void Footer(Transform p){
 var q=R(p,"Controls",0,-392);I(q,"Plate","RailFooter",0,5,1600,120);
 Keys(q,"Move",-703,"A / D","移动",84);Keys(q,"Jump",-518,"W","跳跃");Keys(q,"Light",-354,"J","轻击");Keys(q,"Heavy",-191,"K","重击");Keys(q,"Air",-10,"J / K","空中跳攻",82,105);
 var m=R(q,"Guard",350,0);I(m,"Key","RailKey",-102,0,100,39,sun);T(m,"Label","防御",-104,1,22,ink);T(m,"Hold","按住远离对手方向",60,0,23);
 Keys(q,"Quit",642,"ESC","退出",77);}
 static void Choice(Transform p,bool left){
 var q=R(p,left?"Jin":"Xi",left?-345:345,146);
 I(q,"Ticket","RailCard",0,0,460,120);
 I(q,"Paint","RailStripe",0,0,460,120,left?hot:cold);
 I(q,"Crest",left?"RailKnuckle":"RailKatana",-152,0,76,70);
 T(q,"Name",left?"烬":"汐",-57,7,57);
 T(q,"Style",left?"贴身快拳":"单刀控距",60,15,30);
 T(q,"Tactic",left?"重拳踏步抢攻":"快斩接双手横斩",56,-17,20,paper);
 var f=R(q,"Focus",0,-2);I(f,"Outline","RailFocus",0,-4,470,144);T(f,"Claim","P1",0,53,23,ink,true);if(!left)Off(f);
 }
 static void HudSide(Transform p,bool left){
 var q=R(p,left?"Player":"Cpu",left?-415:415,383);int a=left?1:-1;
 I(q,"Frame","RailGauge",0,0,680,91).transform.localScale=new Vector3(a,1,1);
 var i=I(q,"Health","RailLife",a*2,13,605,26,left?hot:cold);i.type=Image.Type.Filled;i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=left?0:1;i.fillAmount=1;
 I(q,"Ticks","RailMarks",a*2,13,605,26);
 T(q,"Side",left?"P1":"CPU",a*-279,-27,25,sun,true);T(q,"Role",left?"玩家":"电脑",a*-222,-27,21);
 Shadow(T(q,"Name",left?"烬":"汐",a*-139,-31,34));
 Shadow(T(q,"Hp","100",a*273,-30,34,paper,true));
 }
 static void Shadow(Text t){var o=t.gameObject.AddComponent<Outline>();o.effectColor=C(ink);o.effectDistance=new Vector2(2.6f,-2.6f);}
 static void Curve(AnimationClip c,string path,Type type,string key,params float[] vals){
 var curve=new AnimationCurve();for(int i=0;i<vals.Length;i+=2)curve.AddKey(new Keyframe(vals[i],vals[i+1]));
 c.SetCurve(path,type,key,curve);}
 static void Play(Transform p,AnimationClip c){
 var name=dir+c.name+".anim";var prev=AssetDatabase.LoadAssetAtPath<AnimationClip>(name);
 if(prev){EditorUtility.CopySerialized(c,prev);c=prev;EditorUtility.SetDirty(c);}else AssetDatabase.CreateAsset(c,name);
 var a=p.gameObject.AddComponent<Animation>();a.clip=c;a.AddClip(c,c.name);a.playAutomatically=true;a.cullingType=AnimationCullingType.AlwaysAnimate;a.wrapMode=c.wrapMode;}
 static void Pop(Transform q,string name,float scale){
 var c=new AnimationClip{name=name,legacy=true,wrapMode=WrapMode.Once,frameRate=60};
 foreach(var dim in new[]{"x","y"})Curve(c,"",typeof(Transform),"localScale."+dim,0,scale,.085f,1.035f,.165f,1f,.21f,1);
 Play(q,c);}
 static void Hud(){
 gothic=AssetDatabase.LoadAssetAtPath<Font>(dir+"RailGothic.ttf");sprint=AssetDatabase.LoadAssetAtPath<Font>(dir+"RailSprint.ttf");
 var root=R(null,"RailHud",0,0,1600,900);var cv=root.gameObject.AddComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceOverlay;cv.sortingOrder=12;
 var sc=root.gameObject.AddComponent<CanvasScaler>();sc.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;sc.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;sc.referenceResolution=new Vector2(1600,900);
 var sel=R(root,"Select");I(sel,"Shade","RailShade",0,264,1600,372,"#FFFFFFC0");I(sel,"Title","RailLogo",0,337,520,198);
 Shadow(T(sel,"Route","R A I L   C L A S H",0,243,24,sun,true));Choice(sel,true);Choice(sel,false);
 var nav=R(sel,"Navigation",0,-283);I(nav,"Tab","RailDispatch",0,0,310,72);T(nav,"Enter","ENTER",-40,4,32,ink,true);T(nav,"Play","开战",56,4,30,ink);
 var arrows=R(sel,"Pick",0,150);I(arrows,"KeyA","RailKey",-82,0,48,40);T(arrows,"A","A",-83,1,24,ink,true);
 I(arrows,"KeyD","RailKey",82,0,48,40);T(arrows,"D","D",81,1,24,ink,true);Shadow(T(arrows,"Hint","选人",0,1,26));Footer(sel);
 var b=R(root,"Battle");HudSide(b,true);HudSide(b,false);
 I(b,"Frame","RailClock",0,382,202,122);T(b,"Timer","60",0,385,74,paper,true);
 var mark=R(b,"Marker",-345,52);I(mark,"Pin","RailPip",0,0,54,44);T(mark,"P1","P1",0,4,21,ink,true);
 var combo=R(b,"Combo",-610,208);I(combo,"Ink","RailSlash",0,0,256,70);T(combo,"Hits","2 HIT",0,1,43,sun,true);Off(combo);Footer(b);Off(b);
 var start=R(root,"Fight",0,119);I(start,"Burst","RailSlash",0,0,780,185);T(start,"Call","开战",0,6,108);Pop(start,"RailStartCall",1.26f);Off(start);
 var result=R(root,"Result");I(result,"Shade","RailShade",0,173,1600,555,"#FFFFFF88");
 I(result,"Banner","RailSlash",0,138,960,222);T(result,"Cause","K.O.",0,235,45,ink);
 I(result,"Tag","RailKey",0,235,190,64,sun).transform.SetSiblingIndex(2);T(result,"Verdict","胜利",0,131,103);
 I(result,"Band","RailFooter",0,-387,1600,126);
 var actions=R(result,"Actions",0,-390);Keys(actions,"Retry",-329,"ENTER","再战",104);Keys(actions,"Pick",-52,"TAB","换人",85);Keys(actions,"Quit",210,"ESC","退出",85);Pop(result.Find("Banner"),"RailFinish",.72f);Off(result);
 Save(root);}
 static void Stage(){
 var r=R(null,"Terminus",0,0,1600,900);
 var plate=I(r,"Platform","Seventh",0,0,1600,900);plate.type=Image.Type.Sliced;plate.pixelsPerUnitMultiplier=.713f;
 var clip=new AnimationClip{name="RailGust",legacy=true,frameRate=30,wrapMode=WrapMode.Loop};
 string[] lights={"TailA","TailB","Mast"};
 for(int k=0;k<3;k++){
 string n=lights[k];bool b=k==2;
 I(r,n,"RailSignal",b?472.7f:(k==0?-676.6f:-663.6f),b?92f:-46.6f,b?17:28,b?17:21);
 if(b)Curve(clip,n,typeof(Image),"m_Color.a",0,0,1.9f,0,2.05f,.95f,2.4f,0,5.2f,0,5.3f,1,5.7f,0,8,0);
 else Curve(clip,n,typeof(Image),"m_Color.a",0,.62f,.9f,.22f,2.4f,.78f,4,.26f,7,.15f,8,.62f);
 }
 for(int k=0;k<8;k++){
 bool paper=k<3;var n=(paper?"Ticket":"Gale")+k;float t=k*.89f;
 float w=paper?new[]{29,18,38}[k]:220+(k%3)*70;float y=new[]{-139,-101,163,114,203,-145,77,-85}[k];
 I(r,n,paper?"RailStub":"RailWind",0,y,w,paper?w*.54f:29,"#FFFFFF00");
 float h=paper?1.65f:.96f;
 Curve(clip,n,typeof(RectTransform),"m_AnchoredPosition.x",0,-910,t+.03f,-910,t+h,920,8,920);
 Curve(clip,n,typeof(RectTransform),"m_AnchoredPosition.y",0,y,t+.01f,y,t+h*.5f,y+38,t+h,y+121,8,y+121);
 Curve(clip,n,typeof(Image),"m_Color.a",0,0,t+.08f,0,t+h*.32f,paper?.76f:.38f,t+h*.74f,paper?.7f:.19f,t+h,0,8,0);
 if(paper){Curve(clip,n,typeof(Transform),"localScale.y",0,1,t+.07f,1,t+.42f,-.3f,t+.71f,1,t+1.17f,-.48f,t+1.5f,1,8,1);
 Curve(clip,n,typeof(Transform),"localEulerAnglesRaw.z",0,0,t+.12f,0,t+.74f,112,t+1.49f,238,8,238);}
 }
 Play(r,clip);
 I(r,"PlayerShadow","RailShadow",-345,-236,231,36);I(r,"CpuShadow","RailShadow",345,-236,231,36);Save(r);
 }
 public static void Bake(){
 foreach(string f in Directory.GetFiles(dir,"*.png")){
 var imp=(TextureImporter)AssetImporter.GetAtPath(f.Replace('\\','/'));imp.textureType=TextureImporterType.Sprite;imp.spriteImportMode=SpriteImportMode.Single;imp.alphaIsTransparency=true;imp.mipmapEnabled=false;imp.npotScale=TextureImporterNPOTScale.None;imp.textureCompression=TextureImporterCompression.Uncompressed;imp.wrapMode=TextureWrapMode.Clamp;imp.maxTextureSize=4096;
 var st=new TextureImporterSettings();imp.ReadTextureSettings(st);st.spriteMeshType=SpriteMeshType.FullRect;imp.SetTextureSettings(st);
 if(f.EndsWith("Seventh.png"))imp.spriteBorder=new Vector4(0,207,0,0);
 if(f.EndsWith("Seventh.png")||f.EndsWith("RailSlash.png")||f.EndsWith("RailFooter.png")||f.EndsWith("RailGauge.png")){var set=imp.GetPlatformTextureSettings("Standalone");set.overridden=true;set.format=TextureImporterFormat.BC7;set.compressionQuality=80;imp.SetPlatformTextureSettings(set);} imp.SaveAndReimport();}
 Stage();Hud();AssetDatabase.SaveAssets();Debug.Log("STATION_READY");
 }
}



