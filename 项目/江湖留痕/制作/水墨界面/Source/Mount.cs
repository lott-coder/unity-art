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
 const string R="Assets/Resources/RiverUI/", A=R+"Art/", M=R+"Motion/";
 const string milk="fff1d3",gold="f4c77e",teal="98d9cc",gray="c3d0c9",ink="193437",rust="923929";
 static string folder=File.ReadAllText("work.txt").Trim()+"/Preview/";
 static readonly string[] names={"Title","HUD","Dialogue","Choice","Journal","Martial","Pause","Settings","Defeat","Confirm","Load","Learn"};
 static RectTransform root;
 static Font regular,brush;
 static readonly Dictionary<string,Sprite> sprites=new Dictionary<string,Sprite>();
 static Color C(string c){Color v;if(!ColorUtility.TryParseHtmlString("#"+c,out v))throw new Exception(c);return v;}
 static Sprite S(string n){
    if(!sprites.ContainsKey(n))sprites[n]=AssetDatabase.LoadAssetAtPath<Sprite>(A+n+".png");
    if(!sprites[n])throw new Exception(n);return sprites[n];
 }
 static void Assets(){
   if(!AssetDatabase.IsValidFolder(M.TrimEnd('/')))AssetDatabase.CreateFolder(R.TrimEnd('/'),"Motion");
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
      if(n=="Frame"||n=="Paper"||n=="Lacquer")t.spriteBorder=Vector4.one*(n=="Frame"?88:62);
      if(n=="Key")t.spriteBorder=Vector4.one*17;
      if(new[]{"Focus","Down","Locked","Rest","Hover"}.Contains(n))t.spriteBorder=new Vector4(124,34,124,34);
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
    string path=R+root.name+".prefab";
    PrefabUtility.SaveAsPrefabAsset(root.gameObject,path,out bool ok);if(!ok)throw new Exception(path);
    Object.DestroyImmediate(root.gameObject);
 }
 static void Hint(string msg="↑ ↓  选择        E  确认        Esc  返回"){
    Art(root,"HintWash","Shade",960,1011,670,75,"ffffffde","CB");
    T(root,"Hint",msg,960,1011,622,53,25,gray,4,false,"CB");
 }
 static RectTransform Card(float w,float h,string heading,bool light=false,float y=522){
    var r=Art(root,"Panel",light?"Paper":"Lacquer",960,y,w,h).rectTransform;
    Art(r,"Frame","Frame",w/2,h/2,w-44,h-44,light?"764521b2":"edce93ae");
    Art(r,"HeadingLine","Rule",w/2,144,Mathf.Min(w-144,500),13,light?"a04422":"ffffff");
    T(r,"Heading",heading,w/2,87,w-136,87,66,light?ink:milk,4,true);
    return r;
 }
 static void Title(){
    Begin("Title");
    var bg=Art(root,"River","Crossing",960,540,1920,1080);
    bg.raycastTarget=true;bg.rectTransform.pivot=new Vector2(.5f,.91f);var fit=bg.gameObject.AddComponent<AspectRatioFitter>();fit.aspectMode=AspectRatioFitter.AspectMode.EnvelopeParent;fit.aspectRatio=16f/9;
    var g=Art(bg.transform,"Light","Glow",0,0,192,192,"ffffffbd");
    var d=Art(bg.transform,"Reflection","Ripples",0,0,158,318,"ffffff77");
    g.rectTransform.anchorMin=g.rectTransform.anchorMax=new Vector2(.613f,.406f);g.rectTransform.anchoredPosition=Vector2.zero;
    d.rectTransform.anchorMin=d.rectTransform.anchorMax=new Vector2(.612f,.212f);d.rectTransform.anchoredPosition=Vector2.zero;
    var t=Box(root,"Front",424,540,848,1080);
    Art(t,"Title","TitleInk",419,284,677,226);
    Art(t,"Seal","Seal",721,401,42,74).rectTransform.localRotation=Quaternion.Euler(0,0,-5);
    Art(t,"Water","Wave",403,412,443,45,"ffffffaf");
    string[] nm={"Continue","NewGame","Settings","Quit"},lb={"继续旅程","新旅程","设  置","离开江湖"};
    for(int i=0;i<nm.Length;i++)B(t,nm[i],lb[i],403,538+i*95,375,79,41);
    T(t,"LastJourney","首 案    ·    灯 照 归 人",403,899,661,43,24,gold);
    T(t,"Hint","↑ ↓  选择     ·     E  确认",403,958,648,55,25,gray);
    Motion(true);End();
 }
 static void HUD(){
    Begin("HUD");
    var p=Box(root,"Vitals",291,109,526,164,"LT");
    Art(p,"Backdrop","Shade",264,83,548,170,"ffffffed");
    Art(p,"Medallion","Disc",80,80,117,117);
    Art(p,"Edge","Ring",80,80,128,128);
    Art(p,"Weapon","Sword",81,71,67,67);
    T(p,"WeaponName","长剑",80,116,75,34,22,gold);
    for(int k=0;k<2;k++){
       bool hp=k==0;int y=hp?62:110;int h=hp?25:16;string z=hp?"Health":"Energy";
       T(p,z+"Label",hp?"气血":"蓄势",179,y,66,42,26,hp?milk:gold);
       Art(p,z+"Well","Well",307,y,185,h+5);
       var i=Art(p,z,hp?"Blood":"Qi",307,y,185,h);
       i.type=Image.Type.Filled;i.fillMethod=Image.FillMethod.Horizontal;i.fillOrigin=0;i.fillAmount=hp?.84f:.6f;
       T(p,z+"Value",hp?"84/100":"60/100",454,y,97,39,23,hp?milk:gold);
    }
    var time=Box(root,"Time",1673,100,446,144,"RT");
    Art(time,"Backdrop","Shade",223,69,459,148,"fffffff5");
    Art(time,"Clock","Moon",70,63,70,70);
    T(time,"Location","栖灯渡",245,51,267,56,38,milk,3,true);
    T(time,"TimeName","夜",157,96,95,39,25,gold,3);
    Art(time,"KeyCap","Key",266,93,58,34);
    T(time,"TimeKey","T",266,92,48,30,21);
    T(time,"TimeLabel","切换昼夜",353,94,108,41,23,gray);
    var quest=Box(root,"Route",1625,211,537,75,"RT");
    Art(quest,"Shade","Shade",269,36,550,77,"ffffffed");
    Art(quest,"Waypoint","Compass",58,37,38,38);
    T(quest,"Objective","向北踏檐逐灯，或向东切磋",281,37,394,59,25,milk);
    var cp=Box(root,"Companion",171,957,298,154,"LB");
    Art(cp,"Shade","Shade",151,77,321,148);
    Art(cp,"Badge","Disc",82,75,96,96);
    Art(cp,"Ally","Gather",82,72,67,67);
    var mask=Art(cp,"Cooldown","Disc",82,75,94,94,"ffffffdd");mask.type=Image.Type.Filled;
    mask.fillMethod=Image.FillMethod.Radial360;mask.fillOrigin=2;mask.fillAmount=.55f;mask.fillClockwise=true;
    Art(cp,"Ring","Ring",82,75,108,108);
    T(cp,"AssistTime","3.3 秒",196,100,132,45,25,gold);
    Art(cp,"KeyCap","Key",164,58,50,35);
    T(cp,"AssistKey","Q",164,57,41,30,21);
    T(cp,"AssistLabel","小满",230,56,70,44,28,milk);
    var row=Box(root,"Actions",1601,959,576,160,"RB");
    Art(row,"Shade","Shade",287,82,588,176);
    string[] icons={"Sword","Saber","Fly","Ultimate"},keys={"J","K","空格","R"},actions={"剑","刀","轻功","绝招"};
    for(int j=0;j<4;j++){
       float x=91+j*130;var n=icons[j];
       Art(row,n+"Icon",n,x,55,66,66);
       Art(row,n+"Cap","Key",x-25,116,62,37);
       T(row,n+"Key",keys[j],x-25,115,54,30,21,milk,4,false,"CC",15);
       T(row,n+"Label",actions[j],x+34,115,54,39,24,j==3?gold:milk);
    }
    var tips=Box(root,"Guidance",830,972,911,150,"CB");
    Art(tips,"Backdrop","Shade",456,100,892,84,"ffffffec");
    T(tips,"Hint","WASD  移动       E  交谈       Tab  游记       Esc  暂停",456,101,810,57,25,milk);
    var prompt=Box(root,"PromptBand",960,800,765,90,"CB");
    Art(prompt,"Brush","Wash",382,45,750,85,"ffffffe8");
    T(prompt,"Prompt","E    看招魂灯",382,45,668,69,29,gold);
    var action=Box(root,"ActionBand",960,114,716,86,"CT");
    Art(action,"Brush","Shade",358,43,703,86,"ffffffdf");
    T(action,"Action","转锋  ·  追月",358,43,616,68,34,milk);
    End();
 }
 static void Story(bool choice){
    Begin(choice?"Choice":"Dialogue");
    var r=Box(root,"Speech",960,893,1580,302,"CB");
    Art(r,"Ground","Wash",790,151,1580,302,"fffffff8");
    Art(r,"Accent","Rule",787,99,1364,10,"ffffff96");
    Art(r,"Lamp","Lantern",137,67,58,64);
    T(r,"Speaker","沈照",502,64,643,69,48,gold,3,true);
    T(r,"Body","娘在灯市等了十年。只取我这一页吧。其余人的名字，就让它们沉在江底。",727,177,1230,126,32,milk,0,false,"CC",22).lineSpacing=1.15f;
    T(r,"Hint",choice?"↑ ↓  选择     E  确认":"E  确认",1161,64,528,54,24,gray,5);
    if(!choice)B(r,"Advance","继续",1415,205,183,66,29);
    else{
      var q=Box(root,"Choices",1571,575,598,321,"RB");
      Art(q,"NoticeBase","Shade",299,27,550,57);T(q,"Notice","此言将改变沈照的去向",299,28,556,46,26,gold).gameObject.AddComponent<Shadow>().effectColor=C("000000ff");
      for(int i=0;i<2;i++){
        int y=118+i*136;
        Art(q,"Base"+i,"Wash",299,y,598,134);
        var b=B(q,i==0?"OptionA":"OptionB",i==0?"托船工保密":"请灯市传讯",299,y,587,124,34,true);
        T(b,"Consequence",i==0?"她留下开小舟捷径，母女暂不能相认。":"母女重聚，得回气心法。她不再撑渡。",293,84,472,46,25,milk);
      }
    }
    End();
 }

 static void Book(bool arts){
    Begin(arts?"Martial":"Journal",true);
    var p=Art(root,"Folio","Paper",960,506,1576,874).rectTransform;
    Art(p,"Frame","Frame",788,437,1524,823,"79542bbb");
    Art(p,"Stripe","Cinnabar",180,100,236,100);
    T(p,"Heading",arts?"武 学":"游 记",179,95,198,76,56,milk,4,true);
    T(p,"Chapter","栖灯渡   /   灯照归人",634,102,610,62,33,ink,3);
    T(p,"Page",arts?"卷 二":"卷 一",1386,100,190,59,31,rust,5,true);
    Art(p,"Line",null,788,171,1396,2,"7f613c98");
    Art(p,"Scroll","Scroll",788,693,1430,300,arts?"ffffff26":"ffffffb8");
    if(!arts){
      Art(p,"Spine",null,829,365,2,326,"7f613c57");
      for(int i=0;i<2;i++){
        int left=i==0?104:890;
        Art(p,"Tag"+i,"Mark",left+16,228,30,30,"8b381f");
        T(p,"Section"+i,i==0?"亲 历":"故 人",left+192,225,300,62,41,rust,3,true);
      }
      T(p,"Record","沿瓦檐向东，三盏引路灯次第亮起。\n\n从长桥南下，在半沉的客船上夺回渡册。\n十年前的名字，还留在这一页。",449,403,686,252,30,ink,0,false,"CC",22).lineSpacing=1.18f;
      T(p,"People","小满　　结伴同行，出手聚敌。\n阿芦　　浅滩得救，指明暗渡。\n沈照　　守着一盏不肯熄的灯。",1184,404,580,254,29,ink,0,false,"CC",21).lineSpacing=1.4f;
      Art(p,"Direction","Wash",784,597,1290,99);
      Art(p,"Needle","Compass",217,594,48,48);
      T(p,"NextLabel","下一处",324,593,143,63,35,gold,4,true);
      T(p,"Next","听沈照讲述火船旧事",873,596,913,72,30,milk,3);
    }else{
      string[] nm={"Sword","Saber","Dagger","Spear","Ultimate","Fly"};
      string[] label={"剑  ·  追月","刀  ·  横澜","匕首","长枪","绝招  ·  一苇渡江","轻功  ·  踏雪无痕"};
      string[] desc={"轻快连追，转锋接招。","横扫近身之敌，换刀接招。","兵器谱中有录，尚未习得。","兵器谱中有录，尚未习得。","蓄势已满时，可施展绝招。","跃上瓦檐，在空中变换方向。"};
      for(int i=0;i<6;i++){
        var t=Box(p,nm[i],440+690*(i%2),287+193*(i/2),654,168);
        Art(t,"Spot",i==4?"Cinnabar":"Wash",73,78,136,127);
        Art(t,"Icon",nm[i],72,78,94,94);
        T(t,"Name",label[i],393,46,458,62,38,i>3?rust:ink,3,true);
        T(t,"Description",desc[i],393,108,458,87,26,ink,3);
        Art(t,"Tide",null,320,166,606,1,"81562c70");
      }
    }
    Art(root,"Foot","Wash",960,1002,1515,105);
    T(root,"Hint","Tab  收卷      ·      已自动记下此行",597,1000,649,54,26,gray,3);
    B(root,arts?"Journal":"Martial",arts?"查看游记":"查看武学",1218,1001,315,74,33);
    B(root,"Back","返回",1514,1001,226,74,33);
    End();
 }
 static void Menu(bool set){
    Begin(set?"Settings":"Pause",true);
    var p=Card(768,772,set?"设 置":"小 憩");
    string[] n=set?new[]{"Volume","Shake","Guide","Back"}:new[]{"Resume","Save","Load","Settings","Title"};
    string[] l=set?new[]{"音量","镜头震动","操作提示","返回"}:new[]{"继续","手动存档","读取手动存档","设置","回到标题"};
    for(int i=0;i<l.Length;i++){
      bool value=set&&i<3;
      var r=B(p,n[i],l[i],384,(set?248:228)+i*(set?116:96),540,82,36,false,value);
      if(value)T(r,"Value",i==0?"7 / 10":"开",391,41,157,58,31,gold);
    }
    if(set)Art(p,"Wake","Wave",384,692,394,47);else T(p,"Body","手动存档尚空",384,694,637,57,24,gold);
    Hint();End();
 }
 static void Decision(int page){
    Begin(new[]{"Defeat","Confirm","Load"}[page],true);
    var p=Card(1028,543,new[]{"败 退","另启旅程","读取存档"}[page]);
    if(page==0)Art(p,"Stamp","Seal",623,101,31,54);
    T(p,"Body",new[]{"江潮未歇。再战一回，还是先回渡口？","新旅程将替换自动存档。是否继续？","要从上次手动存档处继续旅程吗？"}[page],514,252,835,157,34,milk);
    B(p,page==0?"Retry":"Cancel",page==0?"重新迎战":"返回",310,403,373,85,36);
    B(p,page==0?"Leave":"Accept",new[]{"先回渡口","另启旅程","读取并继续"}[page],718,403,373,85,36);
    Hint("← →  选择        E  确认");End();
 }
 static void Markers(){
    root=Box(null,"Waymark",960,540,284,60);
    Art(root,"Plate","Wash",142,30,284,60,"ffffffec");
    Art(root,"Point","Pin",42,29,28,31);
    T(root,"Label","引路灯   2 / 3",156,30,187,44,24,milk);
    End();
    root=Box(null,"EnemyPlate",960,540,246,78);
    var title=Box(root,"Tag",123,23,246,45);
    Art(title,"Ground","Shade",123,22,246,45,"fffffff7");
    T(title,"Label","封七 · 覆舟掌",123,21,207,39,24,gold);
    for(int i=0;i<2;i++){
        string name=i==0?"Health":"Guard";
        float h=i==0?14:9;
        var well=Art(root,name+"Well","Well",123,52+14*i,193,h+3);well.color=C("707070");
        var fill=Art(root,name,i==0?"Blood":"Qi",123,52+14*i,193,h);
        fill.type=Image.Type.Filled;fill.fillMethod=Image.FillMethod.Horizontal;fill.fillOrigin=0;fill.fillAmount=i==0?.74f:.36f;
    }
    End();
 }
 static void Learn(){
    Begin("Learn");
    var t=Box(root,"Ink",960,298,1000,342,"CT");
    Art(t,"Drop","Drop",500,8,37,64);
    Art(t,"Bleed","Bleed",500,177,950,329);
    Art(t,"Bloom","Bloom",500,177,887,296);
    var title=Box(t,"NameGroup",500,177,790,220);
    title.gameObject.AddComponent<CanvasGroup>().blocksRaycasts=false;
    T(title,"Caption","习 得 武 学",395,53,640,55,31,gold);
    T(title,"SkillName","回风卷江",395,123,710,105,76,milk,4,true,"CC",26);
    Art(title,"Glimmer","Rule",395,191,368,17);
    Motion(false);End();
 }

 static AnimationClip clip;
 static void Curve(string path,Type type,string prop,params float[] seq){
    var keys=new List<Keyframe>();for(int i=0;i<seq.Length;i+=2)keys.Add(new Keyframe(seq[i],seq[i+1]*(prop.StartsWith("m_Anchored")?5f/6:1)));
    var curve=new AnimationCurve(keys.ToArray());for(int i=0;i<keys.Count;i++){
       AnimationUtility.SetKeyLeftTangentMode(curve,i,AnimationUtility.TangentMode.ClampedAuto);
       AnimationUtility.SetKeyRightTangentMode(curve,i,AnimationUtility.TangentMode.ClampedAuto);
    }
    AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(path,type,prop),curve);
 }
 static void Grow(string path,params float[] seq){
    foreach(var axis in new[]{"x","y"})Curve(path,typeof(RectTransform),"m_LocalScale."+axis,seq);
 }
 static void Fade(string path,params float[] seq){Curve(path,typeof(Image),"m_Color.a",seq);}
 static void Motion(bool idle){
    string n=idle?"LanternTide":"FirstInk";
    clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(M+n+".anim");
    if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,M+n+".anim");}
    clip.ClearCurves();clip.frameRate=60;
    if(idle){
      Fade("River/Light",0,.43f,.55f,.79f,.92f,.61f,1.55f,.88f,2.4f,.51f,3.18f,.76f,4.1f,.43f,4.8f,.43f);
      Fade("River/Reflection",0,.15f,.62f,.57f,1.2f,.35f,1.8f,.71f,2.8f,.19f,3.3f,.57f,4.38f,.15f,4.8f,.15f);
      Curve("River/Reflection",typeof(RectTransform),"m_AnchoredPosition.x",0,0,.87f,4,2.15f,-6,3.4f,5,4.8f,0);
    }else{
      Curve("Ink/Drop",typeof(RectTransform),"m_AnchoredPosition.y",0,310,.10f,236,.2f,68,.23333f,-6);
      Fade("Ink/Drop",0,0,.04f,1,.21667f,1,.25f,0);
      Grow("Ink/Bleed",0,0,.217f,0,.267f,.25f,.417f,.84f,.683f,1,1.6f,1.038f);
      Grow("Ink/Bloom",0,0,.2333f,0,.3167f,.44f,.50f,.9f,.72f,1,1.42f,1);
      Fade("Ink/Bleed",0,0,.2f,0,.26f,.93f,.58f,.85f,1.42f,.85f,1.69f,0,1.7f,0);
      Fade("Ink/Bloom",0,0,.23f,0,.3f,1,.6f,1,1.48f,1,1.7f,0);
      Curve("Ink/NameGroup",typeof(CanvasGroup),"m_Alpha",0,0,.38f,0,.56f,1,1.4f,1,1.61f,0,1.7f,0);
    }
    var cs=AnimationUtility.GetAnimationClipSettings(clip);cs.loopTime=idle;cs.stopTime=idle?4.8f:1.7f;AnimationUtility.SetAnimationClipSettings(clip,cs);
    string cp=M+n+".controller";var ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(cp);
    if(!ctrl)ctrl=AnimatorController.CreateAnimatorControllerAtPathWithClip(cp,clip);
    var a=root.gameObject.AddComponent<Animator>();a.runtimeAnimatorController=ctrl;a.updateMode=AnimatorUpdateMode.UnscaledTime;
    EditorUtility.SetDirty(clip);
 }
 public static void Build(){
    Assets();Title();HUD();Story(false);Story(true);Book(false);Book(true);Menu(false);Menu(true);Decision(0);Decision(1);Decision(2);Learn();Markers();
    AssetDatabase.SaveAssets();AssetDatabase.Refresh();Debug.Log("RIVER ASSETS READY");
 }
}

