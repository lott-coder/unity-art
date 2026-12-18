// Offline asset workshop. Copy into a disposable 2021.3 editor project only.
// No generated game scripts, scene objects or test components travel with the prefab.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using UnityEditor.Animations;
using Object=UnityEngine.Object;
using R=UnityEngine.RectTransform;
public static partial class Bind {
 const string U="Assets/Resources/Procession/UI/", A=U+"Art/", M=U+"Motion/";
 const string Paper="f8edd9", Pale="ddceb2", Gold="e9bd78", Red="ff9c7f", Blue="b8ecff";
 static R root; static Font font;
 static Color C(string hex,float alpha=1){Color c; ColorUtility.TryParseHtmlString("#"+hex,out c);c.a=alpha;return c;}
 static Sprite S(string n){var s=AssetDatabase.LoadAssetAtPath<Sprite>(A+n+".png"); if(!s)throw new Exception("Missing "+n);return s;}
 static void Import(){
  foreach(string file in Directory.GetFiles(A,"*.png")){
   var imp=(TextureImporter)AssetImporter.GetAtPath(file); string n=Path.GetFileNameWithoutExtension(file);
   imp.textureType=TextureImporterType.Sprite;imp.spriteImportMode=SpriteImportMode.Single;
   var set=new TextureImporterSettings();imp.ReadTextureSettings(set);set.spriteMeshType=SpriteMeshType.FullRect;
   imp.SetTextureSettings(set);imp.mipmapEnabled=false;imp.alphaIsTransparency=true;imp.isReadable=false;
   imp.textureCompression=TextureImporterCompression.Uncompressed;imp.npotScale=TextureImporterNPOTScale.None;
   imp.maxTextureSize=2048;imp.wrapMode=TextureWrapMode.Clamp;imp.filterMode=FilterMode.Bilinear;
   int x=0,y=0;
   if(n.StartsWith("Thread")||n.StartsWith("Arch")){x=49;y=16;}
   if(n=="Cloth"){x=y=84;}if(n=="Well"){x=18;y=4;}if(n=="Cap"){x=18;y=7;}
   imp.spriteBorder=new Vector4(x,y,x,y);imp.SaveAndReimport();
  }
  font=AssetDatabase.LoadAssetAtPath<Font>(U+"Type/ProcessionSerif.ttf");
  if(!font||!font.HasCharacter('铎'))throw new Exception("Font coverage");
  if(!AssetDatabase.IsValidFolder(M.TrimEnd('/')))AssetDatabase.CreateFolder(U.TrimEnd('/'),"Motion");
 }
 static R Box(Transform par,string name,float x,float y,float w,float h,float ax=.5f,float ay=.5f){
  var b=(R)new GameObject(name,typeof(R)).transform;b.gameObject.layer=5;
  if(par)b.SetParent(par,false);b.anchorMin=b.anchorMax=new Vector2(ax,ay);b.sizeDelta=new Vector2(w,h);
  b.anchoredPosition=new Vector2(x,-y);return b;
 }
 static R Stretch(R b){b.anchorMin=Vector2.zero;b.anchorMax=Vector2.one;b.offsetMin=b.offsetMax=Vector2.zero;return b;}
 static R P(string name){var b=Stretch(Box(root,name,0,0,0,0));b.gameObject.AddComponent<CanvasGroup>();return b;}
 static Image I(Transform par,string name,string art,float x,float y,float w,float h,float op=1){
  var b=Box(par,name,x,y,w,h);var i=b.gameObject.AddComponent<Image>();i.sprite=S(art);i.raycastTarget=false;
  if(i.sprite.border!=Vector4.zero)i.type=Image.Type.Sliced;i.color=C("ffffff",op);return i;
 }
 static Image Full(R par,string n,string art,float a=1){
  var i=I(par,n,art,0,0,0,0,a);Stretch(i.rectTransform);return i;
 }
 static Text T(Transform b,string n,string txt,float x,float y,float w,float h,int sz,string hex=Paper,int align=0,int min=0){
  var t=Box(b,n,x,y,w,h).gameObject.AddComponent<Text>();
  t.font=font;t.fontSize=sz;t.supportRichText=false;t.raycastTarget=false;t.color=C(hex);t.text=txt;
  t.alignment=align==0?TextAnchor.MiddleCenter:align<0?TextAnchor.MiddleLeft:TextAnchor.MiddleRight;
  t.alignByGeometry=true;t.lineSpacing=.96f;
  t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;
  if(min>0){t.resizeTextForBestFit=true;t.resizeTextMinSize=min;t.resizeTextMaxSize=sz;}
  return t;
 }
 static R B(R par,string name,string label,float x,float y,float w=470,float h=76,int size=32,float tx=0,float ty=0,float tw=0){
  string kit=h>94?"Arch":"Thread";
  var face=I(par,name,kit+"Rest",x,y,w,h);face.raycastTarget=true;
  var b=face.gameObject.AddComponent<Button>();b.targetGraphic=face;b.transition=Selectable.Transition.SpriteSwap;
  b.spriteState=new SpriteState{highlightedSprite=S(kit+"Hover"),selectedSprite=S(kit+"Focus"),pressedSprite=S(kit+"Press"),disabledSprite=S(kit+"Off")};
  T(face.transform,"Label",label,tx,ty,tw>0?tw:w-100,Mathf.Min(h-4,86),size,Paper,0,22);
  return face.rectTransform;
 }
 static Image Fill(R b,string n,string img,float x,float y,float w,float h,float f){
  var i=I(b,n,img,x,y,w,h);i.type=Image.Type.Filled;i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=0;i.fillAmount=f;return i;
 }
 static R Group(R page,string n,float x,float y,float w,float h,float ax=.5f,float ay=.5f){
  var b=Box(page,n,x,y,w,h,ax,ay);b.gameObject.AddComponent<CanvasGroup>();return b;
 }
 static void Rule(R b,float x,float y,float w){I(b,"Filigree","Fine",x,y,w,32);}
 const string Keys="↑ ↓  选择      Enter  确定      Esc  返回";
 static void Hint(R b,string txt=Keys,float y=386,float x=0,float w=1420){
  I(b,"FootShadow","Shade",x,y,w+120,64,.68f);T(b,"Hint",txt,x,y,w,60,25,Pale,0,20);
 }
 static void Panel(R b,string title,string mark="Sun",float w=1140,float h=852){
  var bg=Full(b,"Veil","Black",.76f);bg.raycastTarget=true;
  I(b,"Tablet","Cloth",0,0,w,h);
  I(b,"Emblem",mark,0,-h/2+89,112,112);
  T(b,"Heading",title,0,-h/2+187,w-160,88,52);
  Rule(b,0,-h/2+250,w-138);
 }
 static void Sea(R b,float a=1){
  var i=Full(b,"BlackSea","BlackSea",a);var frame=i.gameObject.AddComponent<AspectRatioFitter>();
  frame.aspectMode=AspectRatioFitter.AspectMode.EnvelopeParent;frame.aspectRatio=i.sprite.rect.width/i.sprite.rect.height;
 }
 static void Menu(){
  R b=P("Title");Sea(b);
  I(b,"Mist","Fume",310,318,1240,205,.38f);
  I(b,"Spindrift","Fume",621,364,900,140,.35f);
  I(b,"Ash","Sparks",110,210,830,415,.64f);
  Full(b,"Smoke","Margins",.46f);
  int x=-536;
  I(b,"Emblem","Pall",x,-376,148,148);
  T(b,"Heading","王 都 送 葬",x,-199,786,196,136,"fae8c9");
  Rule(b,x,-92,630);T(b,"Location","首 章    ·    悬 钟 教 区",x,-34,690,64,27,Gold);
  B(b,"Continue","继续旅程",x,90,482,76,34);
  B(b,"NewGame","新游戏",x,174,482,76,34);
  B(b,"Settings","设置",x,258,482,76,34);
  B(b,"Quit","退出游戏",x,342,482,76,34);
  Hint(b,"↑ ↓  选择       Enter  确定",460,x,670);
  b=P("Pause");Full(b,"Veil","Black",.48f).raycastTarget=true;Full(b,"Smoke","Margins");
  I(b,"Emblem","Pall",x,-353,150,150);
  T(b,"Heading","暂    停",x,-202,640,112,72);Rule(b,x,-131,540);
  Extra.Pause(b);T(b,"Location","悬钟教区  ·  绞盘庭",x,-80,660,70,29,Gold);
  B(b,"Resume","继续游戏",x,27);B(b,"Settings","设置",x,112);B(b,"ToTitle","回到标题",x,197);B(b,"Quit","退出游戏",x,282);
  Hint(b,Keys,414,x,782);
  b=P("Settings");Panel(b,"设    置","Pall",1152,924);
  var f=new[]{"Volume","Sensitivity","Rumble","Shake"};
  for(int j=0;j<4;j++){
   var row=B(b,f[j],new[]{"声音","镜头灵敏度","手柄震感","镜头晃动"}[j],0,-135+j*95,930,82,31,-293,0,232);
   I(row,"Track","Well",44,0,348,21);
   Fill(row,"Gauge","Strain",44,0,325,12,new[]{.7f,.5f,1,.5f}[j]);
   T(row,"Prev","〈",250,0,46,50,28,Gold);
   T(row,"Value",new[]{"7","5","开","5"}[j],306,0,94,60,29);
   T(row,"Next","〉",370,0,46,50,28,Gold);
  }
  B(b,"Back","返回",0,285,484);Hint(b,"↑ ↓  选择       ← →  调整       Esc  返回",382,0,930);
 }
 static void Camp(){
  var b=P("Rest");Full(b,"Veil","Black",.47f).raycastTarget=true;Full(b,"Smoke","Margins");
  const int x=-520;
  I(b,"Emblem","Candle",x,-365,174,174);
  T(b,"Site","绞盘庭的灵烛",x,-212,752,100,53);
  Rule(b,x,-149,678);
  I(b,"Coal","Ember",x-113,-91,56,56);
  T(b,"Embers","遗烬    175",x+64,-91,310,63,31,Gold);
  B(b,"Rest","休整",x,9);B(b,"Grow","添薪",x,93);B(b,"Arts","更换战技",x,177);B(b,"Leave","离开",x,261);
  T(b,"Summary","补满生命、耐力和药瓶，普通敌人也会复起。",x,368,768,110,26,Pale,0,21);
  Hint(b,Keys,464,x,764);
  b=P("Growth");Panel(b,"添    薪","Ember",1240,928);
  T(b,"Level","已添薪   0 / 6",0,-156,320,63,28);
  T(b,"Embers","持有遗烬    175",-353,-156,340,63,28,Gold);
  T(b,"Price","本次花费    45",353,-156,340,63,28,Gold);
  for(int j=0;j<3;j++){
   var row=B(b,new[]{"Health","Stamina","Power"}[j],new[]{"体魄","持久","锋芒"}[j],0,-51+j*100,948,88,34,-316,0,196);
   T(row,"Stat",new[]{"生命上限","耐力上限","基础伤害"}[j],-61,0,288,70,28,Pale);
   T(row,"Value",new[]{"120  →  132","100  →  108","+0%  →  +6%"}[j],249,0,302,70,30,Gold,0,23);
  }
  B(b,"Back","返回灵烛",0,276);Hint(b,"↑ ↓  选择       Enter  查看花费并确认       Esc  取消",380,0,1080);
  b=P("Arts");Panel(b,"更换战技","Sun",1460,982);
  for(int j=0;j<3;j++){
   string k=new[]{"Sword","Knife","Staff"}[j];var tab=B(b,k,new[]{"大剑","短刀","法杖"}[j],(j-1)*389,-176,350,80,31,30);
   I(tab,"Mark",k,-72,0,62,62);
  }
  T(b,"Equipped","大剑   ·   已装备「压棺」",0,-84,1170,58,27,Gold);
  for(int j=0;j<2;j++){
   var row=B(b,j==0?"Base":"Alt",j==0?"压棺":"截丧",0,19+j*143,1276,130,34,-475,0,181);
   T(row,"Effect",j==0?"蓄势下砸，击中盾面也能重削架势。":"横扫近身一圈，适合被包围时脱困，削势低于压棺。",-29,0,658,112,26,Paper,-1,22);
   T(row,"Status",j==0?"已装备":"下街拱后",443,0,244,96,26,Gold,0,22);
  }
  B(b,"Back","返回灵烛",0,308);Hint(b,"← →  切换武器       ↑ ↓  选择       Enter  装备       Esc  返回",408,0,1260);
  b=P("Inscription");Panel(b,"裂钟外沿","Pall",1298,840);
  T(b,"Site","横卧钟楼",0,-106,940,60,26,Gold);
  T(b,"Body","三十七户，三十七盏灯。\n孩子们都过来了。最后上桥的人，请把灯留下。",0,37,1084,225,34,Paper,0,26).lineSpacing=1.33f;
  B(b,"Back","合上",0,236);Hint(b,"Esc  返回",339,0,980);
 }

 static string[] names={"Bury","Inherit","Profane"};
 static string[] rites={"安葬","继承","亵渎"};
 static string[] vow={"让他睡吧。这一程，换我来守。","借我你的手，直到最后一声钟响。","只留住力量。别让我记住他的名字。"};
 static string[] effect={"每次休整多补一瓶药。","成功借步后立即回复 35 点耐力。","造成的生命伤害增加 25%，承受的生命伤害增加 20%。"};
 static void Marks(R b,float y,float size){
  for(int j=0;j<3;j++) I(b,names[j],names[j],0,y,size,size).gameObject.SetActive(j==0);
 }
 static void Crisis(){
  var b=P("Death");Full(b,"Veil","Black",.56f).raycastTarget=true;
  I(b,"Shadow","Shade",0,0,2194,368,.68f);I(b,"Emblem","Sun",0,-208,142,142).color=C(Red);
  T(b,"Heading","身    陨",0,-38,1280,166,115,"d9745b");
  Rule(b,0,69,930);T(b,"Loss","175 遗烬留在原地。再次倒下将失去它们。",0,144,1230,110,32);
  B(b,"Retry","从灵烛重试",0,282,554);Hint(b,"Enter  重试",396);
  b=P("Offering");Full(b,"Veil","Black",.89f).raycastTarget=true;
  I(b,"Emblem","Sun",0,-443,109,109);
  T(b,"Heading","执绳人·奥铎的遗骸",0,-331,1300,94,56);Rule(b,0,-261,1088);
  for(int j=0;j<3;j++){
   var row=B(b,names[j],rites[j],(j-1)*550,34,519,539,45,0,-8);
   I(row,"Icon",names[j],0,-139,189,189);
   T(row,"Vow",vow[j],0,73,399,84,24,Pale,0,22);
   I(row,"Divider","Trace",0,137,342,8);
   T(row,"Effect",effect[j],0,191,442,97,26,j==2?"ffb49b":Gold,0,23);
  }
  B(b,"Back","暂不交出",0,379,490,76,31);
  Hint(b,"← →  比较去向       Enter  查看确认       Esc  暂离，保留遗骸",473,0,1530);
  foreach(string n in new[]{"Chain","Confirm","Commit"}){
   bool commit=n=="Commit",chain=n=="Chain";b=P(n);
   Full(b,"Veil","Black",.81f).raycastTarget=true;
   I(b,"Tablet","Cloth",0,0,1250,826);
   if(commit) Marks(b,-287,180);
   else I(b,"Emblem",chain?"Chain":"Sun",0,-288,156,156);
   T(b,"Heading",commit?"交出遗骸，安葬奥铎？":chain?"解开主链？":"开始新游戏？",0,-135,1080,110,51,Paper,0,38);
   Rule(b,0,-64,1050);
   T(b,"Body",commit?effect[0]:chain?"巨人将屈膝，钟楼会倒向王陵，成为横跨裂谷的桥。":"现有旅程将被新存档覆盖。",0,15,1038,132,32,Paper,0,24);
   T(b,"Warning",commit?"交出后，无法再继承或亵渎这具遗骸。":chain?"钟楼无法复原。确认前仍可返回处理奥铎的遗骸。":"将失去本轮进度，无法撤销。",0,135,1010,101,28,Red,0,22);
   B(b,"Cancel",commit?"收回遗骸":chain?"保持原状":"取消",-257,240,464,83,32);
   B(b,"Confirm",commit?"交出并安葬":chain?"解开主链":"覆盖并开始",257,240,464,83,32);
   Hint(b,"← →  选择       Enter  确定       Esc  取消",343,0,1090);if(commit)foreach(string s in names)b.Find(s).SetAsLastSibling();
  }
  b=P("Seal");Full(b,"Veil","Black",.76f).raycastTarget=true;
  I(b,"Glow","Cinder",0,-119,692,692,.45f);I(b,"Wax","Wax",0,-119,411,411);Marks(b,-119,204);
  T(b,"Heading","奥铎已安葬",0,143,1400,115,69,Paper,0,44);
  Rule(b,0,237,1120);T(b,"Body",effect[0],0,310,1360,120,34,Gold,0,25);
  b=P("Chapter");Full(b,"Veil","Black",.67f).raycastTarget=true;
  I(b,"Emblem","Pall",0,-320,227,227);
  T(b,"Kicker","悬 钟 教 区    ·    章 末",0,-146,1030,68,31,Gold);
  T(b,"Heading","陵 门 初 火",0,-8,1470,174,95,Paper,0,54);
  Rule(b,0,99,1140);T(b,"Body","钟楼横卧在身后。陵门之内，仍有脚步声。",0,184,1240,119,30,Pale,0,25);
  B(b,"Continue","再出发",-251,317,470);B(b,"ToTitle","回到标题",251,317,470);
  Hint(b,"← →  选择       Enter  确定",436);
 }
 static void Stats(R b){
  var v=Group(b,"Vitals",333,103,566,116,0,1);
  I(v,"Ground","Shadow",-42,0,815,250,.94f);
  I(v,"HPTrack","Well",40,-14,439,32);Fill(v,"HP","Blood",40,-14,410,20,.77f);
  I(v,"SPTrack","Well",-1,20,358,23);Fill(v,"Stamina","Breath",-1,20,330,13,.53f);
  I(v,"Sigil","Sun",-214,0,124,124);
  T(v,"HealthValue","92 / 120",170,-48,176,41,24,Paper,1,17);
  T(v,"StaminaValue","53 / 100",221,20,123,45,23,Pale,1,16);
  var g=Group(b,"Gear",206,-137,336,162,0,0);
  I(g,"Ground","Shadow",0,0,552,375);
  I(g,"Channel","Shade",0,-30,417,96,.78f);
  foreach(string n in new[]{"Sword","Knife","Staff"}) I(g,n,n,-98,-35,124,124).gameObject.SetActive(n=="Sword");
  T(g,"Weapon","大剑",59,-59,186,55,27,Pale,-1);
  T(g,"Art","压棺",59,-14,186,64,34,Paper,-1);
  I(g,"Dash","Trace",0,26,279,6);
  I(g,"Flask","Flask",-104,62,64,64);
  T(g,"Flasks","3 / 3",36,62,170,56,31,Gold,-1);
  I(g,"Empty","Empty",-104,62,57,57).gameObject.SetActive(false);
  var purse=Group(b,"Purse",-181,-96,302,72,1,0);
  I(purse,"Ground","Shade",0,0,366,69);
  I(purse,"Token","Ember",-101,0,62,62);
  T(purse,"Embers","175",27,0,184,58,31,Gold,1,22);
  foreach(bool isStar in new[]{false,true}){
   var a=Group(b,isStar?"Star":"Borrow",isStar?334:160,200,152,64,0,1);
   I(a,"Ground","Shade",0,0,222,64);
   I(a,"Token",a.name,-43,0,56,56);
   T(a,"Label",isStar?"留星":"借步",20,-2,84,54,26,isStar?Blue:Gold);
   if(isStar)Fill(a,"Life","Time",21,21,68,6,.64f);
   a.gameObject.SetActive(false);
  }
 }
 static void Combat(){
  R b=P("HUD");Stats(b);Extra.Hud(b);
  var step=Group(b,"Step",0,97,580,74,.5f,1);
  I(step,"Ground","Shade",0,0,638,68);I(step,"Clasp","Chain",-154,0,73,73);
  T(step,"Label","巨人即将落足",30,-7,310,50,29,Gold,0,22);I(step,"Track","Well",26,20,282,14);Fill(step,"Sway","Strain",26,20,251,7,.71f);
  var boss=Group(b,"Boss",0,-93,1090,140,.5f,0);
  I(boss,"Shadow","Shadow",0,-4,1637,272);
  I(boss,"Ground","Shade",0,-27,1254,129,.6f);
  T(boss,"Name","执绳人·奥铎",0,-43,799,68,36);
  I(boss,"HPTrack","Well",0,9,1070,29);Fill(boss,"HP","Blood",0,9,1040,19,.68f);
  I(boss,"StrainTrack","Well",0,38,762,16);Fill(boss,"Strain","Strain",0,38,736,9,.81f);
  T(boss,"Break","失衡",414,-39,194,64,27,Gold).gameObject.SetActive(false);
  R enemy=Group(b,"Enemy",202,-205,273,82);
  I(enemy,"Ground","Shadow",0,-4,450,147);
  T(enemy,"Name","持盾卫兵",0,-23,283,45,24);T(enemy,"Status","破势",0,-72,256,46,26,Gold).gameObject.SetActive(false);
  I(enemy,"HPTrack","Well",0,11,232,18);Fill(enemy,"HP","Blood",0,11,208,10,.53f);
  I(enemy,"StrainTrack","Well",0,28,186,12);Fill(enemy,"Strain","Strain",0,28,162,6,.86f);
  I(b,"Lock","Lock",0,-52,44,44);
  R hint=Group(b,"Hint",0,-312,1080,80,.5f,0);
  I(hint,"Ground","Shade",0,0,1200,82);
  T(hint,"Label","在巨人落足的瞬间精准格挡，可借步强化下次重击或战技。",0,0,924,80,27,Paper,0,22);
  var notice=Group(b,"Toast",0,211,1030,90,.5f,1);
  I(notice,"Ground","Shade",0,0,1050,76);
  T(notice,"Label","拾回遗烬    + 175",0,0,820,72,31,Gold,0,23);
  var prompt=Group(b,"Prompt",0,-215,620,76,.5f,0);
  I(prompt,"Ground","Shade",0,0,761,81);
  I(prompt,"Keycap","Cap",-153,0,108,60);
  T(prompt,"Key","E",-153,0,90,52,27,Paper,0,17);
  T(prompt,"Label","在灵烛前休整",86,0,323,71,30,Paper,-1,22);
  foreach(string n in new[]{"Step","Boss","Enemy","Lock","Hint","Toast","Prompt"}) b.Find(n).gameObject.SetActive(false);
 }

 static void F(AnimationClip clip,string path,Type type,string prop,params float[] kv){
  var a=new AnimationCurve();for(int i=0;i<kv.Length;i+=2)a.AddKey(new Keyframe(kv[i],kv[i+1],0,0));
  AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(path,type,prop),a);
 }
 static void Scale(AnimationClip c,string k,params float[] keys){foreach(var a in new[]{"x","y"})F(c,k,typeof(Transform),"m_LocalScale."+a,keys);}
 static void Alpha(AnimationClip c,string k,params float[] keys){F(c,k,typeof(Image),"m_Color.a",keys);}
 static void X(AnimationClip c,string k,params float[] keys){F(c,k,typeof(R),"m_AnchoredPosition.x",keys);}
 static AnimatorState Clip(AnimatorController ac,string n,Action<AnimationClip> bake,bool loop=false){
  string path=M+ac.name+n+".anim";var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
  if(!clip){clip=new AnimationClip{name=ac.name+n,frameRate=60};AssetDatabase.CreateAsset(clip,path);}
  clip.ClearCurves();bake(clip);var s=AnimationUtility.GetAnimationClipSettings(clip);s.loopTime=loop;
  AnimationUtility.SetAnimationClipSettings(clip,s);EditorUtility.SetDirty(clip);
  var st=ac.layers[0].stateMachine.AddState(n);st.motion=clip;st.writeDefaultValues=false;return st;
 }
 static void Motion(R b){
  if(b.name=="HUD"||b.name=="Cinema"||b.name=="Alert")return;
  string path=M+b.name+".controller";
  var ac=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
  if(!ac)ac=AnimatorController.CreateAnimatorControllerAtPath(path);
  var sm=ac.layers[0].stateMachine;foreach(var state in sm.states)sm.RemoveState(state.state);
  if(b.name=="Title"){
   sm.defaultState=Clip(ac,"Tide",c=>{
    X(c,"Mist",0,253,4,352,10,253);Alpha(c,"Mist",0,.18f,3,.52f,7,.3f,10,.18f);
    X(c,"Spindrift",0,620,2,664,6.5f,579,10,620);Alpha(c,"Spindrift",0,.25f,3,.09f,6.5f,.62f,10,.25f);
    X(c,"Ash",0,0,4.15f,264,4.2f,-100,10,0);
    F(c,"Ash",typeof(R),"m_AnchoredPosition.y",0,-212,4.15f,-37,4.2f,-322,10,-212);
    Alpha(c,"Ash",0,.78f,1.5f,.46f,3.9f,0,4.4f,0,6,.6f,8,.36f,10,.78f);
   },true);
  }else{
   bool commit=b.name=="Commit",seal=b.name=="Seal",offer=b.name=="Offering";
   bool large=commit||seal||b.name=="Chapter"||b.name=="Death";
   float dur=seal?.48f:large?.32f:.23f;
   Action<AnimationClip,bool> pose=(c,rev)=>{
    float t=rev?(commit?.225f:.15f):dur;
        if(commit){
     foreach(string n in new[]{"Heading","Body","Warning","Cancel","Confirm","Hint","Filigree","FootShadow","Tablet","Veil"}){
      bool field=n=="Veil"||n=="Tablet";var tar=b.Find(n);if(!tar.GetComponent<CanvasGroup>())tar.gameObject.AddComponent<CanvasGroup>();
      F(c,n,typeof(CanvasGroup),"m_Alpha",0,rev?1:0,t*(rev?.28f:.38f),field?.92f:0,t*(rev?.65f:.84f),rev?.16f:1,t,rev?0:1);
     }
    }else F(c,"",typeof(CanvasGroup),"m_Alpha",0,rev?1:.24f,t*.65f,rev?.46f:1,t,rev?0:1);
    if(b.Find("Filigree"))F(c,"Filigree",typeof(Transform),"m_LocalScale.x",0,rev?1:.18f,t,rev?.18f:1);
    if(b.Find("Emblem"))Scale(c,"Emblem",0,rev?1:.78f,t,rev?.78f:1);
    if(b.Find("Tablet"))F(c,"Tablet",typeof(Transform),"m_LocalScale.y",0,rev?1:.86f,t,rev?.86f:1);
    if(commit||seal||offer)foreach(string n in names){
     string k=offer?n+"/Icon":n;
          if(commit){
      float start=(Array.IndexOf(names,n)-1)*550;
      X(c,k,0,rev?0:start,t*.32f,rev?start*.25f:start*.75f,t,rev?start:0);
      F(c,k,typeof(R),"m_AnchoredPosition.y",0,rev?287:105,t*.5f,277,t,rev?105:287);
      Scale(c,k,0,rev?1:1.05f,t*.42f,1.17f,t,rev?1.05f:1);
     }else if(seal&&!rev)Scale(c,k,0,1.46f,.17f,.9f,.29f,1,.48f,1);
     else Scale(c,k,0,rev?1:commit?1.17f:.84f,t,rev?.84f:1);
    }
    if(seal){
     Scale(c,"Wax",0,rev?1:.01f,.12f,rev?.64f:.01f,.22f,rev?.4f:1.08f,.39f,rev?.4f:1);
     Alpha(c,"Glow",0,0,.21f,.7f,.48f,.25f);
    }
   };
   sm.defaultState=Clip(ac,"Enter",c=>pose(c,false));Clip(ac,"Return",c=>pose(c,true));
  }
  EditorUtility.SetDirty(sm);EditorUtility.SetDirty(ac);
  var a=b.gameObject.AddComponent<Animator>();a.runtimeAnimatorController=ac;a.updateMode=AnimatorUpdateMode.UnscaledTime;
 }
 public static void Make(){
  Import();root=Box(null,"ProcessionUI",0,0,1920,1080);
  root.gameObject.AddComponent<Canvas>().renderMode=RenderMode.ScreenSpaceOverlay;
  var scaler=root.gameObject.AddComponent<CanvasScaler>();scaler.uiScaleMode=CanvasScaler.ScaleMode.ScaleWithScreenSize;
  scaler.referenceResolution=new Vector2(1920,1080);scaler.screenMatchMode=CanvasScaler.ScreenMatchMode.Expand;
  root.gameObject.AddComponent<GraphicRaycaster>();
  Combat();Menu();Camp();Crisis();Extra.Pages();foreach(R b in root){Motion(b);b.gameObject.SetActive(b.name=="Title");}
  AssetDatabase.SaveAssets();
  var prefab=PrefabUtility.SaveAsPrefabAsset(root.gameObject,U+"ProcessionUI.prefab");
  if(!prefab)throw new Exception("Save prefab failed");Object.DestroyImmediate(root.gameObject);
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();Refine();Debug.Log("PROCESSION SAVED");
 }
}


public partial class Bind{
 static class Extra{
 public static void Pause(R b){
  I(b,"Ledger","Cloth",323,0,942,748);
  T(b,"Device","操作   ·   键盘与鼠标",323,-264,800,64,34,Gold);
  Rule(b,323,-200,790);
  T(b,"Actions","WASD  移动       Shift  奔跑       空格  翻滚\n鼠标  观察       Q  锁定       滚轮或 Tab  换目标\n左键  轻击或处决       右键  长按蓄力\nC 或左 Ctrl  格挡       迎击瞬间精准格挡\nF  战技       1 / 2 / 3 或 T  换武器       R  用药\nE  互动       Esc  暂停",329,-18,740,333,27,Paper,-1,22).lineSpacing=1.28f;
  Rule(b,323,163,790);
  T(b,"Art","大剑   ·   压棺",323,215,792,57,30,Gold);
  T(b,"Effect","蓄势下砸，击中盾面也能重削架势。",323,279,780,89,25,Pale,0,21);
 }
 public static void Hud(R b){
  var o=Group(b,"Objective",-313,101,554,83,1,1);
  I(o,"Ground","Shade",0,0,635,91);T(o,"Label","穿过裂钟，点燃王陵灵烛",0,-14,475,49,26,Gold,0,21);
  T(o,"Keys","Esc  操作与设置",0,22,426,43,22,Pale);o.gameObject.SetActive(false);
  var ch=Group(b,"Charge",0,142,222,26);
  I(ch,"Well","Well",0,0,200,19);Fill(ch,"Gauge","Strain",0,0,174,11,.62f);ch.gameObject.SetActive(false);
  var skill=Group(b,"Follow",0,192,336,62);
  I(skill,"Well","Shade",0,0,414,59);T(skill,"Label","F  引爆星火",0,0,290,58,26,Blue,0,21);skill.gameObject.SetActive(false);
 }
 public static void Pages(){
  R b=P("Coffin");Full(b,"Smoke","Margins",.96f);
  int x=-530;
  I(b,"Emblem","Pall",x,-297,178,178);T(b,"Heading","陪葬名册",x,-125,760,110,65);
  Rule(b,x,-44,668);T(b,"Body","第七百零一口。封棺后仍有叩响。\n监礼官批示，照常入列。",x,103,733,207,32,Paper,0,26).lineSpacing=1.32f;
  B(b,"Open","推开棺盖",x,285,506,81,34);Hint(b,"E  推开棺盖       Esc  设置与操作",398,x,760);
  b=P("Cinema");
  foreach(int j in new[]{0,1}){
   R band=I(b,j==1?"Top":"Bottom","Black",0,0,0,85).rectTransform;
   band.anchorMin=new Vector2(0,j);band.anchorMax=new Vector2(1,j);band.pivot=new Vector2(.5f,j);
  }
  var tag=T(b,"Label","巨 人 屈 膝",0,-43,1040,68,30,Gold);tag.rectTransform.anchorMin=tag.rectTransform.anchorMax=new Vector2(.5f,0);
  b=P("Alert");var warning=I(b,"Shadow","Shade",0,42,1480,74).rectTransform;
  warning.anchorMin=warning.anchorMax=new Vector2(.5f,1);
  var alert=T(b,"Label","进度写入失败，请检查磁盘权限与空间",0,42,1200,69,27,Red,0,23).rectTransform;
  alert.anchorMin=alert.anchorMax=new Vector2(.5f,1);
  b.SetAsLastSibling();
 }
 }
}



