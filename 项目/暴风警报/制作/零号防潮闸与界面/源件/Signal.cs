// Offline art authoring only, Unity 2021.3.53f1. Keep outside the game.
using System;
using System.IO;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;
using UnityEngine.UI;
using Object=UnityEngine.Object;

public static class Signal {
 public const string Dir="Assets/Game/Content/StormGate/";
 const string ink="#091326",sun="#FFDB26",paper="#FFF9E5",cyan="#29E9EC",hot="#FF6935",white="#FFFFFF";
 static Color C(string s){Color c;if(!ColorUtility.TryParseHtmlString(s,out c))throw new Exception(s);return c;}
 static Sprite Art(string n){var a=AssetDatabase.LoadAssetAtPath<Sprite>(Dir+"SS_"+n+".png");if(!a)throw new Exception(n);return a;}
 static void Import(){
 foreach(var f in Directory.GetFiles(Dir,"*.png")){
 string path=f.Replace('\\','/');var it=(TextureImporter)AssetImporter.GetAtPath(path);
 var nm=Path.GetFileNameWithoutExtension(f).Substring(3);
 bool world=Array.IndexOf(new[]{"Deck","Eyewall","Winch","Fascia","Scale","Rotor","Pylon","WindSockPole"},nm)>=0;
 bool large=world || nm=="Mast" || nm=="Manual" || nm=="Footer" || nm=="GateSplash" || nm=="Frame" || nm=="Spume" || nm.StartsWith("Card") || nm.StartsWith("Cloth") || nm=="Picked" || nm=="Ribbon";
 it.textureType=TextureImporterType.Sprite;it.spriteImportMode=SpriteImportMode.Single;
 var settings=new TextureImporterSettings();it.ReadTextureSettings(settings);settings.spriteMeshType=SpriteMeshType.FullRect;settings.spriteGenerateFallbackPhysicsShape=false;it.SetTextureSettings(settings);
 it.npotScale=TextureImporterNPOTScale.None;it.maxTextureSize=4096;it.wrapMode=TextureWrapMode.Clamp;
 it.filterMode=world?FilterMode.Trilinear:FilterMode.Bilinear;it.mipmapEnabled=world;it.spritePixelsPerUnit=100;
 it.alphaIsTransparency=true;it.textureCompression=TextureImporterCompression.Uncompressed;it.isReadable=false;
 if(large){var ps=it.GetPlatformTextureSettings("Standalone");ps.overridden=true;ps.name="Standalone";ps.maxTextureSize=4096;ps.format=TextureImporterFormat.BC7;ps.compressionQuality=72;it.SetPlatformTextureSettings(ps);}
 if(EditorUtility.IsDirty(it)||AssetDatabase.WriteImportSettingsIfDirty(path))it.SaveAndReimport();
 }}
 static Transform G(Transform p,string n,float x=0,float y=0,float z=0){
 var t=new GameObject(n).transform;t.SetParent(p,false);t.localPosition=new Vector3(x,y,z);return t;}
 static SpriteRenderer World(Transform p,string n,string src,float x,float y,float w,float h,int order,float z,string color=white){
 var t=G(p,n,x,y,z);var r=t.gameObject.AddComponent<SpriteRenderer>();r.sprite=Art(src);var a=r.sprite.bounds.size;
 t.localScale=new Vector3(w/a.x,h/a.y,1);r.sortingOrder=order;r.color=C(color);return r;}
 static void Save(Transform root){
 var prefab=PrefabUtility.SaveAsPrefabAsset(root.gameObject,Dir+root.name+".prefab");if(!prefab)throw new Exception(root.name);Object.DestroyImmediate(root.gameObject);}
 static AnimationClip Clip(string name,bool loop=false){
 return new AnimationClip{legacy=true,frameRate=60,wrapMode=loop?WrapMode.Loop:WrapMode.Once,name="SSGateAnim_"+name};}
 static void Play(Transform owner,AnimationClip c){
 var path=Dir+c.name+".anim";if(c.wrapMode==WrapMode.Loop){
 c.legacy=false;
 var cfg=AnimationUtility.GetAnimationClipSettings(c);cfg.loopTime=true;cfg.stopTime=12f;AnimationUtility.SetAnimationClipSettings(c,cfg);
 }
 var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
 if(!a){AssetDatabase.CreateAsset(c,path);a=c;}else if(a!=c){EditorUtility.CopySerialized(c,a);EditorUtility.SetDirty(a);}
 if(!a.legacy){
 string file=Dir+"SSGate_Tide.controller";var ac=AssetDatabase.LoadAssetAtPath<AnimatorController>(file);
 if(!ac){ac=AnimatorController.CreateAnimatorControllerAtPath(file);var sm=ac.layers[0].stateMachine;sm.defaultState=sm.AddState("Wind");}
 ac.layers[0].stateMachine.defaultState.motion=a;EditorUtility.SetDirty(ac);
 var animator=owner.gameObject.AddComponent<Animator>();animator.runtimeAnimatorController=ac;animator.applyRootMotion=false;animator.cullingMode=AnimatorCullingMode.AlwaysAnimate;
 return;
 }
 var ani=owner.gameObject.AddComponent<Animation>();ani.clip=a;ani.AddClip(a,a.name);ani.playAutomatically=true;ani.cullingType=AnimationCullingType.AlwaysAnimate;ani.wrapMode=a.wrapMode;}
 public static void Curve(AnimationClip c,string path,Type t,string field,params float[] values){
 var curve=new AnimationCurve();for(int i=0;i<values.Length;i+=2)curve.AddKey(new Keyframe(values[i],values[i+1]));
 c.SetCurve(path,t,field,curve);}
 static void Key(AnimationClip c,string path,string field,params float[] values){Curve(c,path,typeof(Transform),field,values);}
 static void Series(AnimationClip c,string path,string field,Func<float,float> f,bool color=false,int n=120){
 var a=new Keyframe[n+1];for(int i=0;i<=n;i++){float time=i==n?12f-1f/60:i*12f/n;float v=f(time);float d=(f(time+.002f)-f(time-.002f))*250;a[i]=new Keyframe(time,v,d,d);}
 c.SetCurve(path,color?typeof(SpriteRenderer):typeof(Transform),field,new AnimationCurve(a));}
 static void Cels(AnimationClip c,string path,string key,int count,int repeats,int off){
 var bind=EditorCurveBinding.PPtrCurve(path,typeof(SpriteRenderer),"m_Sprite");
 int n=count*repeats;var k=new ObjectReferenceKeyframe[n+1];
 for(int i=0;i<=n;i++){int j=(i+off)%count;k[i]=new ObjectReferenceKeyframe{time=i==n?12f-1f/60:i*12f/n,value=Art(key+j.ToString(count>10?"00":"0"))};}
 AnimationUtility.SetObjectReferenceCurve(c,bind,k);}
 static float S(float turns){return Mathf.Sin(turns*Mathf.PI*2);}
 static void Harbor(){
 var root=G(null,"StormGate");var far=G(root,"Far");
 World(far,"Eye","Eyewall",0,2.47f,13.6f,5.20f,-320,7);
 var c=Clip("Breakwater",true);
 for(int k=0;k<6;k++){
 float i=k,x=new[]{-3.08f,-2.23f,-1.65f,2.48f,3.72f,4.36f}[k],sz=new[]{1.14f,.81f,.55f,.69f,1.21f,.76f}[k];
 var a=G(far,"Mill"+k,x,1.04f+.61f*sz);
 World(a,"Tower","Pylon",0,-.295f*sz,.278f*sz,.623f*sz,-309,6.6f,"#E5F6FFCC");
 World(a,"Vanes","Rotor",0,0,.89f*sz,.89f*sz,-308,6.58f,"#E3F5FFDE");
 var p="Far/Mill"+k+"/Vanes";float sp=k%3==0?2:4;
 Series(c,p,"m_LocalRotation.z",t=>S(-t*sp/24f+i*.138f));
 Series(c,p,"m_LocalRotation.w",t=>S(-t*sp/24f+i*.138f+.25f));
 }
 for(int k=0;k<5;k++){
 float i=k,s=.179f+.039f*(k%3);string name="Tern"+k,p="Far/"+name;
 World(far,name,"Gull0",0,3,s,s*.47f,-295,6.3f);
 Cels(c,p,"Gull",6,9+k,k);
 Key(c,p,"m_LocalPosition.x",0,5.4f+i*.4f,6,-.42f+i*.29f,12,-6+i*.4f);
 Series(c,p,"m_LocalPosition.y",t=>2.51f+S(t/12+i*.084f)*.43f+.144f*i+.077f*S(t/4+i*.29f));
 Curve(c,p,typeof(SpriteRenderer),"m_Color.a",0,0,1,0,1.6f,.90f,10,.9f,11,0,12,0);
 }
 for(int k=0;k<11;k++){
 float i=k;string p="Far/Foam"+k;float x=-4.4f+.88f*i,y=.39f+.126f*(k%4);bool sp=k>=6;
 if(sp)y=1.17f+.22f*(k-6);
 var a=World(far,"Foam"+k,"Spume",x,y,1.5f,.188f,-304,6.42f);
 if(sp)a.transform.localRotation=Quaternion.Euler(0,0,14);
 Series(c,p,"m_LocalPosition.x",t=>x-.175f*S(t/6+i*.03f));
 Series(c,p,"m_LocalPosition.y",t=>y+.028f*S(t/4+i*.21f));
 Series(c,p,"m_Color.a",t=>.25f+.20f*S(t*(4+i%3)/12+i*.37f),true);
 }
 for(int k=0;k<12;k++){
 float i=k;string p="Far/Glint"+k;
 float x=-.62f+.47f*(k%4)+.13f*S(i*.3f),y=.24f+i*.064f;
 World(far,"Glint"+k,"Shine",x,y,.37f,.079f,-302,6.1f);
 Series(c,p,"m_Color.a",t=>Mathf.Pow(.5f+.5f*S(t*(6+i%5)/12f+i*.618f),4)*.92f,true);
 Series(c,p,"m_LocalPosition.x",t=>x+S(t*(3+i%2)/12f+i*.44f)*.18f);
 }
 var gate=G(root,"Gate");
 for(int k=0;k<2;k++){
 int d=k==0?-1:1;float x=d*4.145f;
 var t=World(gate,k==0?"West":"East","Winch",x,1.596f,1.174f,2.94f,-214,4.4f);
 t.flipX=k==1;
 float i=k;
 World(gate,"Beacon"+k,"Glare",x-.023f*d,2.987f,.65f,.65f,-212,4.3f);
 Series(c,"Gate/Beacon"+k,"m_Color.a",v=>.04f+.9f*Mathf.Pow(Mathf.Max(0,S(v*.5f+i*.08f)),4),true);
 }
 for(int k=0;k<4;k++){
 float x=new[]{-3.783f,-2.285f,2.38f,3.815f}[k],h=new[]{1.62f,.429f,.46f,1.61f}[k],w=(k==0?.476f:.655f)*h;
 World(gate,"Staff"+k,"WindSockPole",x,.15f+h*.5f,.152f*h,h,-211,4.16f,h<1?"#C2DFFBAF":"#FFFFFFE3");
 World(gate,"Pennant"+k,"Cloth00",x-w*.47f,.15f+h*.888f,w,w/3,-210,4.1f,h<1?"#D6EAFFB4":"#FFFFFFEA");
 Cels(c,"Gate/Pennant"+k,"Cloth",16,k%2==0?11:9,k*5);
 }
 for(int k=0;k<5;k++){
 float i=k,y=.39f+.39f*k;string p="Gate/Zephyr"+k;
 World(gate,"Zephyr"+k,"Gust",0,y,1.52f,.208f,-205,4.07f);
 Series(c,p,"m_LocalPosition.x",t=>-4.7f*S(t/6f+i*.19f));
 Series(c,p,"m_Color.a",t=>.54f*Mathf.Pow(Mathf.Max(0,S(t/6+i*.19f+.25f)),3),true);
 }
 var deck=G(root,"Apron");
 for(int k=-1;k<=1;k++){
 float x=k*10.78f;
 World(deck,"Plates"+(1+k),"Deck",x,-.542f,10.8f,1.435f,-193,3.2f).flipX=k!=0;
 World(deck,"Service"+(1+k),"Fascia",x,-2.345f,10.8f,2.32f,-188,3.1f).flipX=k!=0;
 }
 World(deck,"Gauge","Scale",0,-.155f,8,.201f,-181,3,"#FFFFFFD4");
 for(int k=0;k<4;k++){
 float i=k;string p="Apron/Reflection"+k;
 World(deck,"Reflection"+k,"Sheen",.024f-.241f*i,.04f-i*.233f,.68f,.12f,-189,3.08f);
 Series(c,p,"m_Color.a",t=>.14f+S(t*(3+i)/12+i*.313f)*.13f,true);
 }
 for(int k=0;k<2;k++)World(root,"Shadow"+(k+1),"Shadow",0,-.01f,.775f,.118f,-156,2.48f).gameObject.SetActive(false);
 Play(root,c);Save(root);
 }

 static Font heavy,number;
 static RectTransform Box(Transform p,string n,float x=0,float y=0,float w=0,float h=0){
 var r=(RectTransform)new GameObject(n,typeof(RectTransform)).transform;r.SetParent(p,false);r.gameObject.layer=5;
 r.anchorMin=r.anchorMax=new Vector2(.5f,.5f);r.anchoredPosition=new Vector2(x,-y);r.sizeDelta=new Vector2(w,h);return r;}
 static Image Img(Transform p,string n,string s,float x,float y,float w,float h,string col=white,bool flip=false){
 var r=Box(p,n,x,y,w,h);if(flip)r.localScale=new Vector3(-1,1,1);var im=r.gameObject.AddComponent<Image>();
 im.raycastTarget=false;im.sprite=Art(s);im.color=C(col);return im;}
 static Text Txt(Transform p,string n,string str,float x,float y,int size,string col=paper,bool condensed=false,float w=240){
 var v=Box(p,n,x,y,w,size*1.78f).gameObject.AddComponent<Text>();v.font=condensed?number:heavy;
 v.fontSize=size;v.text=str;v.supportRichText=false;v.alignByGeometry=true;v.alignment=TextAnchor.MiddleCenter;
 v.horizontalOverflow=HorizontalWrapMode.Overflow;v.verticalOverflow=VerticalWrapMode.Overflow;v.color=C(col);v.raycastTarget=false;return v;}
 static void Edge(Text t,float px=2.5f){var s=t.gameObject.AddComponent<Outline>();s.effectColor=C(ink);s.effectDistance=new Vector2(px,-px);}
 static void Fill(Image i,int side){i.type=Image.Type.Filled;i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=side;}
 static void Disable(Transform t){t.gameObject.SetActive(false);}
 static Transform Page(Transform parent,string n){var t=Box(parent,n,-800,-450);Disable(t);return t;}
 static void Pop(Transform p,string name,float start,float peak,float sec){
 var c=Clip(name);
 foreach(string k in new[]{"x","y"})Key(c,"","localScale."+k,0,start,.43f*sec,peak,.75f*sec,.994f,sec,1);
 Play(p,c);}
 static void Option(Transform p,string id,string label,float x,float y,bool lit,float w=350){
 var t=Box(p,id,x,y,w,88);
 Img(t,"Plate","Option",0,0,w,88);Txt(t,"Label",label,0,0,31);
 var f=Box(t,"Focus",0,0,w,88);Img(f,"Paint","Focus",0,0,w,88);
 Txt(f,"Label",label,4,1,32,ink);Pop(f,"Select",.974f,1.028f,.121f);if(!lit)Disable(f);}
 static void Hint(Transform p,string n,string key,string action,float x,float w){
 var a=Box(p,n,x,5);Img(a,"Cap","Key",0,0,w,41,sun);Txt(a,"Input",key,-2,-2,24,ink,key!="← →",w);
 Txt(a,"Action",action,w*.5f+15+action.Length*12,0,23,paper,false,action.Length*25);}
 static void Nav(Transform parent,bool cancel=true,bool backOnly=false){
 var t=Box(parent,"Hints",800,852);Img(t,"Strip","Footer",0,0,1600,100);
 if(!backOnly){Hint(t,"Move","← →","选择",cancel?-261:-150,89);Hint(t,"Enter","ENTER","确认",cancel?-49:77,98);}
 if(cancel)Hint(t,"Cancel","ESC",backOnly?"返回暂停菜单":"返回",backOnly?-78:177,72);}
 static void Title(Transform parent){
 var t=Page(parent,"Menu");t.gameObject.SetActive(true);
 Img(t,"Vignette","Shade",800,124,1600,250,"#FFFFFF75");
 var head=Box(t,"Title",800,188);
 Img(head,"Mast","Mast",-5,-7,887,296);
 Img(head,"Broadside","Tag",6,132,387,56);Txt(head,"English","S T O R M    S I G N A L",6,130,30,sun,true,330);
 Pop(head,"Masthead",1.13f,1.018f,.27f);
 var location=Box(t,"Location",800,652);
 Img(location,"Strip","Tag",0,0,428,53);
 Txt(location,"Caption","零号防潮闸   /   99 秒   两胜制",-15,-2,23);
 Option(t,"Solo","单人对电脑",612,733,true,370);Option(t,"Duo","同键盘双人",988,733,false,370);
 Nav(t,false);}
 static void Select(Transform parent){
 var t=Page(parent,"Select");Img(t,"Vignette","Shade",800,122,1600,246,"#FFFFFFA9");
 var h=Box(t,"Headline",800,94);Img(h,"Mark","Ribbon",0,-19,470,69,sun);
 Txt(h,"Choose","1P  选择角色",0,-20,40,ink);Edge(Txt(h,"Rules","对手自动使用另一名角色",0,42,24));
 Pop(h,"Headline",.9f,1.04f,.18f);
 for(int i=0;i<2;i++){
 bool a=i==0;string col=a?cyan:hot;
 var b=Box(t,a?"Ran":"Yue",a?389:1211,736);
 var f=Box(b,"Focus");Img(f,"Strike","Picked",0,0,611,162);
 var r=Box(f,"Player",a?-211:211,-112);
 Img(r,"Plate","Pointer",0,0,148,76);Txt(r,"Claim","1P",0,-11,34,ink,true);
 Pop(r,"Claim",.88f,1.048f,.157f);if(!a)Disable(f);
 var o=Box(b,"Other",a?-211:211,-106);Img(o,"Plate","Tag",0,0,124,49);Txt(o,"Tag","CPU",-3,0,28,paper,true);if(a)Disable(o);
 Img(b,"Field","Card",0,0,574,144);Img(b,"Stripe","CardTint",0,0,574,144,col);
 Txt(b,"Name",a?"岚":"岳",-169,0,82,ink);
 Txt(b,"Role",a?"巡闸人   /   超长太刀":"抢修手   /   活塞拳铠",65,-28,27,col,false,298);
 Txt(b,"Style",a?"按住蓄势，松手拔刀":"顶住一击，命中再冲",70,19,25,paper,false,285);
 }
 Nav(t);}
 static void Status(Transform t,string id,string s,int d,string col,bool meter=false){
 var r=Box(t,id,d*-57,83);
 Img(r,"Tab","Notify",0,0,345,58,col);
 Txt(r,"Label",s,3,0,22,ink,false,255);
 if(meter){
 Img(r,"Track","Solid",0,31,273,9,ink);
 Fill(Img(r,"Progress","Solid",0,31,268,5,sun),d>0?0:1);}
 Pop(r,"Signal",.91f,1.044f,.138f);Disable(r);}
 static void HudSide(Transform parent,bool a){
 int d=a?1:-1;string col=a?cyan:hot;var p=Box(parent,a?"P1":"P2",a?392:1208,62);
 Img(p,"Chassis","Frame",0,0,745,109,white,!a);
 float bx=d*15;
 Img(p,"Track","Solid",bx,-16,580,31,"#3F2437");
 Fill(Img(p,"Trail","Life",bx,-16,580,31,"#EE304D"),a?1:0);
 Fill(Img(p,"Health","Life",bx,-16,580,31,col),a?1:0);
 Img(p,"Meter","Ticks",bx,-16,580,31,white,!a);
 Img(p,"Badge","Badge",-322*d,0,109,101,col,!a);
 Txt(p,"Name",a?"岚":"岳",-321*d,1,51,ink,false,76);
 Txt(p,"Side",a?"1P":"CPU",-241*d,19,25,sun,true,69);
 Txt(p,"Hp","1000",-161*d,19,27,paper,true,85);
 for(int k=0;k<2;k++){
 float x=(-54+49*k)*d;
 Img(p,"Socket"+(k+1),"Win",x,26,47,37,white,!a);
 var badge=Img(p,"Win"+(k+1),"Lit",x,26,47,37,white,!a);Disable(badge.transform);}
 Status(p,"Charge","蓄势中  ·  按脚佯收",d,cyan,true);Status(p,"Full","蓄满  ·  松拳拔刀",d,sun);
 Status(p,"Armor","撞闸  ·  可顶一击",d,hot);Status(p,"Absorb","顶住一击  ·  护甲已用",d,paper);
 Status(p,"Follow","可二冲  ·  再按拳",d,sun,true);
 var stat=Txt(p,"Status","",d*152,39,22,paper,false,336);Edge(stat,2.1f);
 var cue=Txt(p,"Feedback","",d*-286,82,23,sun,false,115);Edge(cue);
 var comb=Box(p,"Combo",d*-262,170);
 Img(comb,"Slap","Combo",0,0,195,125);
 Txt(comb,"Count","12",1,-7,84,paper,true);
 var txt=Txt(comb,"Unit","连 击",10,35,22,ink);txt.transform.localRotation=Quaternion.Euler(0,0,8);
 Pop(comb,"Combo",1.16f,1.03f,.155f);Disable(comb);}
 static void Battle(Transform parent){
 var t=Page(parent,"Battle");
 Img(t,"Shade","Shade",800,73,1600,146,"#FFFFFFA4");
 HudSide(t,true);HudSide(t,false);
 Img(t,"Clock","Timer",800,70,190,134);
 Txt(t,"Timer","99",798,66,78,paper,true,104);
 var key=Box(t,"PauseHint",1507,866);Img(key,"Plate","Tag",0,0,150,40);
 Txt(key,"Key","ESC",-34,-1,21,sun,true);Txt(key,"Caption","暂停",19,0,19);
 var c=Page(parent,"Call");
 var r=Box(c,"Art",800,276);Img(r,"Slam","GateSplash",0,0,943,230);
 var label=Txt(c,"Label","第一回合",800,274,84,sun,false,492);
 label.horizontalOverflow=HorizontalWrapMode.Wrap;label.verticalOverflow=VerticalWrapMode.Truncate;label.rectTransform.sizeDelta=new Vector2(495,127);label.resizeTextForBestFit=true;label.resizeTextMinSize=44;label.resizeTextMaxSize=84;
 label.transform.localRotation=Quaternion.Euler(0,0,3);
 var clip=Clip("Call");
 foreach(string k in new[]{"x","y"}){
 Key(clip,"Art","localScale."+k,0,1.33f,.0667f,.973f,.112f,1.02f,.17f,1);
 Key(clip,"Label","localScale."+k,0,1.23f,.08f,.95f,.13f,1.014f,.185f,1);}
 Play(c,clip);}
 static void Pause(Transform root){
 var p=Page(root,"Pause");Img(p,"Shade","Solid",800,450,4400,3100,"#06162BB3");
 var t=Box(p,"Header",800,155);Img(t,"Stamp","GateSplash",0,0,580,159);
 Txt(t,"Label","暂  停",0,-4,62,sun);Pop(t,"Hold",.89f,1.04f,.16f);
 string[] ids={"Resume","Guide","Restart","Menu"};string[] labels={"继续比赛","按键与招式","重新比赛","返回主菜单"};
 for(int k=0;k<4;k++)Option(p,ids[k],labels[k],823-k*14,325+k*116,k==0,437);
 Nav(p);}
 static void Guide(Transform root){
 var p=Page(root,"Guide");Img(p,"Shade","Solid",800,450,4400,3100,"#060919A8");
 var h=Box(p,"Sheet",800,417);Img(h,"Field","Manual",0,0,1510,784);
 Txt(h,"Title","按键与招式",-161,-315,40,sun);
 Txt(h,"Facing","面向右侧示例   /   换边时左右互换",182,-316,24,paper,false,494);
 for(int i=0;i<2;i++){
 bool a=i==0;string col=a?cyan:hot;
 var b=Box(h,"Keys"+(i+1),0,-228+i*59);
 Img(b,"Cap","Key",-597,0,89,44,col);Txt(b,"Side",a?"1P":"2P",-601,-1,29,ink,true);
 Txt(b,"Move",a?"W A S D":"↑ ← ↓ →",-455,0,a?29:26,col,a);Txt(b,"MoveLabel","移动",-342,0,23);
 Txt(b,"Punch",a?"U   I   O":"7   8   9",-162,0,30,col,true);Txt(b,"Powers","轻中重拳",-27,0,23);
 Txt(b,"Kick",a?"J   K   L":"4   5   6",140,0,30,col,true);Txt(b,"Kicks","轻中重脚",276,0,23);
 Txt(b,"Note",a?"Esc   暂停":"主键区数字行",538,0,23,sun);
 }
 Img(h,"Divider","Rule",0,-127,1325,4,"#5F788B");
 Txt(h,"Footwork","↑  跳跃       ←  站防       ↙  蹲防       双击前或后  冲步       轻拳 + 轻脚  推摔或拆投",0,-92,26,paper,false,1333);
 Txt(h,"Guard","蹲脚和低段须蹲防，跳攻与岳的站重脚须站防。空中不能防御。",0,-43,23,"#C2DAF1",false,1333);
 for(int k=0;k<2;k++){
 bool a=k==0;string col=a?cyan:hot;
 var t=Box(h,a?"Ran":"Yue",a?-336:336,33);
 Img(t,"Tape","Ribbon",0,0,641,57,col);Txt(t,"Role",a?"岚   /   巡闸人":"岳   /   抢修手",-53,-1,30,ink);
 string[] input={"↓ ↘ →  +  拳","→ ↓ ↘  +  拳","↓ ↙ ←  +  脚"};
 string[] names=a?new[]{"断雨","挑雷","退汐"}:new[]{"撞闸","升压","铲浪"};
 string[] note=a?new[]{"按住蓄势，松开拔刀","上挑对空","后撤低切"}:new[]{"中重冲步可顶一次非低段","上勾对空","滑步攻低"};
 for(int j=0;j<3;j++){
 var row=Box(t,"Move"+(j+1),0,j==0?64:102+55*j);
 Txt(row,"Input",input[j],-211,0,25,paper);Txt(row,"Name",names[j],-69,0,27,col);
 Txt(row,"Effect",note[j],129,0,23,paper,false,308);
 Img(row,"Line","Rule",0,j==0?62:27,606,3,"#41526C");}
 Txt(t,"Detail",a?"蓄势中不能防御，按脚可佯收":"撞闸命中后，再按一次拳发动二冲",0,103,23,sun,false,618);
 }
 Txt(h,"Link","站、蹲、跳均可出六键。地面命中或被防可轻接中、中接重，轻中可接必杀。",0,322,23,paper,false,1300);
 Pop(h,"OpenBook",.98f,1.006f,.161f);Nav(p,true,true);}
 static void Result(Transform root){
 var p=Page(root,"Result");Img(p,"Shade","Shade",800,151,1600,302,"#FFFFFFBD");
 var art=Box(p,"Emblem",800,92);Img(art,"Stamp","GateSplash",0,0,719,168);
 Txt(p,"Verdict","岚获胜",800,89,64,sun,false,505);
 Img(p,"Plaque","Score",800,187,244,62);Txt(p,"Score","2 - 1",795,186,40,ink,true);
 Option(p,"Again","再战",427,725,true);Option(p,"Select","换角",800,725,false);Option(p,"Menu","返回主菜单",1173,725,false);
 Nav(p);Pop(art,"Finish",1.22f,1.036f,.224f);}
 public static void Bake(){
 Import();Harbor();
 heavy=AssetDatabase.LoadAssetAtPath<Font>(Dir+"SS_Breakwater.ttf");number=AssetDatabase.LoadAssetAtPath<Font>(Dir+"SS_Squall.ttf");
 var root=Box(null,"StormHud",0,0,1600,900);var cv=root.gameObject.AddComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceOverlay;cv.sortingOrder=30;
 var sc=root.gameObject.AddComponent<CanvasScaler>();sc.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;sc.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;sc.referenceResolution=new Vector2(1600,900);
 Title(root);Select(root);Battle(root);Pause(root);Guide(root);Result(root);Save(root);
 AssetDatabase.SaveAssets();Debug.Log("SS_BUILD_OK");}
}

