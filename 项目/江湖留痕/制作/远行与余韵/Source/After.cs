using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System.Linq;
using System.IO;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 static RectTransform Paper(){
    var p=Art(root,"Folio","Paper",960,493,1726,869).rectTransform;
    Art(p,"Frame","Frame",863,434,1684,830,"815330be");
    return p;
 }
 static void Footer(string msg){
    Art(root,"Tide","Wash",960,991,1690,98);
    T(root,"Hint",msg,797,991,1140,57,27,gray,3);
    B(root,"Back","返回",1570,991,266,73,33);
 }
 static void Track(RectTransform p,float x,float y,float u,float v){
    var q=Art(p,"Leader",null,(x+u)/2,(y+v)/2,Vector2.Distance(new Vector2(x,y),new Vector2(u,v)),3,"72351e");
    q.rectTransform.localRotation=Quaternion.Euler(0,0,Mathf.Atan2(y-v,u-x)*Mathf.Rad2Deg);
    Art(p,"Point","Mark",u,v,26,26,"993922");
 }
 static RectTransform Destination(RectTransform p,string name,string label,float x,float y,bool here=false){
    var r=Box(p,name+"Region",x,y,296,130);
    Art(r,"Ground","Wash",148,38,291,79);
    var b=B(r,name,label,148,38,283,76,39);
    var a=Box(b,"Current",142,99,190,52);
    Art(a,"Seal","Cinnabar",95,26,192,50);Art(a,"Pin","Pin",35,25,31,32);
    T(a,"State","身在此地",110,26,120,41,26);
    var o=Box(b,"Open",142,99,190,52);
    Art(o,"Brush","Jade",95,26,190,48);
    T(o,"State","可往返",96,25,146,40,25);
    a.gameObject.SetActive(here);o.gameObject.SetActive(!here);return b;
 }
 static void Map(){
    Begin("TravelMap",true);var f=Paper();
    var p=Art(f,"Atlas","RiverAtlas",614,432,1128,752).rectTransform;
    Art(p,"Border","Frame",564,376,1126,749,"7e4721ba");
    Track(p,446,147,316,132);
    Track(p,543,456,420,535);
    Track(p,887,165,909,244);
    Destination(p,"Qideng","栖灯渡",546,444,true);
    Destination(p,"YanHui","雁回岭",506,128);
    Destination(p,"TingChao","听潮埠",879,100);
    var r=Art(f,"Notes","Lacquer",1430,432,491,774).rectTransform;
    Art(r,"Seal","Seal",378,76,34,58);
    T(r,"Heading","远 行 图",229,73,281,82,60,milk,4,true);
    Art(r,"Rule","Rule",246,139,369,13);
    Art(r,"Compass","Compass",92,189,42,42);
    T(r,"Here","现居  ·  栖灯渡",274,188,291,53,28,teal,3);
    T(r,"Destination","雁回岭",245,271,368,86,56,gold,4,true);
    T(r,"Detail","循山道往废驿去。风口尽头，回山铃还在等一封信。",245,377,371,132,27,milk,3,false,"CC",24).lineSpacing=1.04f;
    Art(r,"Line",null,245,450,364,1.5f,"eabf7a80");
    for(int i=0;i<2;i++){
       bool bell=i==0;int y=502+72*i;
       Art(r,bell?"Tower":"Theatre",bell?"Bell":"Opera",91,y,48,48);
       T(r,bell?"RidgeName":"PortName",bell?"雁回岭":"听潮埠",202,y,152,54,31,milk,3,true);
       T(r,bell?"VisitRidge":"VisitPort","未历",350,y,143,49,27,gray,5);
    }
    T(r,"BeforeBoth","两地皆可先行，随时可返。",245,674,376,100,26,gray);
    var unlocked=Box(r,"AfterBoth",245,680,422,147);
    T(unlocked,"Invitation","两地皆历，回栖灯渡赴会",211,32,393,51,26,teal);
    Art(unlocked,"FestivalBrush","Cinnabar",211,92,397,75);
    B(unlocked,"Festival","万家灯会",211,93,398,74,37);unlocked.gameObject.SetActive(false);
    Footer("方向键  选去处        E  前往        Esc  收图");End();
 }
 static void Option(RectTransform p,string name,string title,string icon,int x,int y,int width,string slot=""){
    Art(p,name+"Ground","Wash",x,y,width+9,90);
    var b=B(p,name,title,x,y,width,85,33);
    var l=b.Find("Label").GetComponent<Text>();
    l.rectTransform.sizeDelta=new Vector2(width-201,60);
    l.rectTransform.anchoredPosition=new Vector2(7,0);
    Art(b,"Icon",icon,83,41,52,52);
    var chosen=Box(b,"Worn",width-69,42,74,54);
    Art(chosen,"Tag","Jade",37,27,78,53);
    Art(chosen,"Tick","WornMark",15,26,23,25);
    T(chosen,"Slot",slot==""?"已用":slot,45,27,48,40,22,milk);
    chosen.gameObject.SetActive(slot!="");
 }
 static void Section(RectTransform f,string label,int y,string amount){
    Art(f,"Diamond"+y,"Mark",86,y,29,29,"8e381f");
    T(f,"Section"+y,label,255,y,282,51,36,rust,3,true);
    Art(f,"Line"+y,null,634,y,559,1.4f,"81572bac");
    T(f,"Count"+y,amount,1009,y,170,45,24,ink,5);
 }
 static void Kit(){
    Begin("Loadout",true);var f=Paper();
    Art(f,"HeadingBase","Cinnabar",211,85,305,76);
    T(f,"Heading","武学搭配",211,83,269,67,46,milk,4,true);
    T(f,"Legend","朱灯为浏览     青签为已换上",768,88,635,58,26,ink,5);
    Section(f,"随身兵器",166,"携带两种");
    Option(f,"Sword","剑  ·  追月","Sword",321,242,507,"甲");
    Option(f,"Saber","刀  ·  横澜","Saber",851,242,507,"乙");
    Option(f,"Dagger","匕首","Dagger",321,339,507);
    Option(f,"Spear","长枪","Spear",851,339,507);
    Section(f,"绝招",425,"择一招");
    Option(f,"Basic","一苇渡江","BaseArt",321,496,507,"已用");
    Option(f,"ReturnWind","回风卷江","Ultimate",851,496,507);
    Section(f,"心法",578,"择一门");
    Option(f,"Breath","回气","Circulate",233,650,331,"已用");
    Option(f,"ListenWind","听风","Breeze",586,650,331);
    Option(f,"SameBoat","同舟","SameBoat",939,650,331);
    Section(f,"轻功",735,"习得即用");
    for(int i=0;i<3;i++){
       var name=new[]{"WindStep","WaterStep","TurnStep"}[i];
       var g=Box(f,i==2?"AirTurn":name,235+i*350,792,327,65);
       Art(g,"Badge","Wash",39,31,72,63);Art(g,"Icon",name,40,31,50,50);
       T(g,"Name",new[]{"借风步","掠水步","空中转向"}[i],155,29,148,52,29,ink,3,true);
       T(g,"State",i==1?"未得":"已得",265,31,96,48,24,i==1?"645849":rust);
    }
    var r=Art(f,"Selection","Lacquer",1410,434,507,789).rectTransform;
    T(r,"Heading","随身所用",252,74,357,73,52,milk,4,true);
    Art(r,"Rule","Rule",254,134,407,14);
    for(int i=0;i<4;i++){
       int y=190+63*i;
       Art(r,"Used"+i,"WornMark",72,y,32,32);
       T(r,"Kind"+i,new[]{"兵器甲","兵器乙","绝招","心法"}[i],156,y,120,49,25,teal,3);
       T(r,"Actual"+new[]{"A","B","Ultimate","Mind"}[i],new[]{"剑","刀","一苇渡江","回气"}[i],324,y,230,60,33,milk,5,true);
    }
    Art(r,"Divider","Wave",253,444,380,43);
    T(r,"Browse","正在浏览",127,515,154,55,27,gray);
    T(r,"PreviewName","长枪",319,510,238,68,40,gold,5,true);
    T(r,"PreviewBody","借势冲入敌阵，沿途将追兵推到一处。",253,598,397,109,28,milk,0).lineSpacing=1.15f;
    var actions=Box(r,"WeaponActions",253,697,468,90);
    B(actions,"EquipA","换至甲",122,45,221,73,31);
    B(actions,"EquipB","换至乙",350,45,221,73,31);
    var one=Box(r,"SingleAction",253,697,468,90);
    B(one,"Equip","换上",234,45,368,73,34);one.gameObject.SetActive(false);
    Footer("方向键  浏览        E  选择        Esc  返回");End();
 }
 static void Last(){
    Begin("Epilogue");
    var bg=Art(root,"Dawn","LotusDawn",960,540,1920,1080);
    bg.raycastTarget=true;
    var ratio=bg.gameObject.AddComponent<AspectRatioFitter>();ratio.aspectMode=AspectRatioFitter.AspectMode.EnvelopeParent;ratio.aspectRatio=16f/9;
    bg.rectTransform.pivot=new Vector2(.5f,.42f);
    var f=Box(root,"Letters",480,540,834,1080);
    Art(f,"Backing","Shade",414,537,841,1000,"ffffff76");
    T(f,"Chapter","万 家 灯 会   /   余 韵",414,107,678,55,28,gold);
    T(f,"Heading","江上答灯",413,208,676,132,87,milk,4,true);
    Art(f,"Ripple","Wave",414,286,484,48);
    T(f,"Afterword","一盏灯过了桥，隔岸又亮起一盏。",414,353,681,75,31,gray);
    for(int i=0;i<3;i++){
        var v=Box(f,new[]{"FerryEcho","RidgeEcho","PortEcho"}[i],414,467+i*130,700,128);
        Art(v,"EchoIcon",new[]{"Reed","Bell","Opera"}[i],43,56,62,62);
        T(v,"Place",new[]{"栖灯渡","雁回岭","听潮埠"}[i],146,55,128,51,34,gold,4,true);
        Art(v,"Line",null,224,57,1.5f,51,"e2bf857f");
        T(v,"Body",new[]{"沈照牵着母亲的手，在灯市慢慢走。","山风又起，守驿人等到了回信。","戏台上唱起渡歌，台下有人接了后一句。"}[i],467,56,437,105,28,milk,3).lineSpacing=1.21f;
    }
    B(f,"Continue","继续游历",415,884,390,88,40);
    T(f,"Hint","E  确认",415,971,628,61,26,gray);End();
 }
 public static void MakeAfter(){Assets();Map();Kit();Last();AssetDatabase.SaveAssets();AssetDatabase.Refresh();Debug.Log("AFTER READY");}
}

