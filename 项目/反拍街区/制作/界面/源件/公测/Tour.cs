using System;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using System.Linq;
using Object=UnityEngine.Object;
using T=UnityEngine.RectTransform;
using A=UnityEngine.TextAnchor;
public static partial class Studio {
 const string TP="FF99DE", TA="FFBE64", TDim="90A1C4", TB="10505B";
 static T TourHead(string name,string title,string serial,string help){
   var q=Sheet(name); I(q,"CityBleed","TourCity",0,-38,1920,1030,0,"536179");
   I(q,"TopFlag","Sulfur",-572,-426,710,120,3);
   Write(q,"Header",title,-567,-429,605,95,63,INK,A.MiddleCenter,false,3);
   Write(q,"Serial",serial,-125,-427,249,54,29,C,A.MiddleLeft,true);
   I(q,"Logo","Logo",784,-431,146,73);
   Write(q,"Hint",help,132,457,1320,60,26,P);
   return q;
 }
 static T TourText(T p,string key,string value,float x,float y,float w,float h,int fs,string color=P,A align=A.MiddleLeft,bool wrap=false){return Write(p,key,value,x,y,w,h,fs,color,align,false,0,wrap);}
 static T TourPanel(T root,string n,float x,float y,float w,float h)=>I(root,n,"TourBoard",x,y,w,h);
 static void TourSet(T p,string text){p.GetComponent<Text>().text=text;}
 static void TourOff(T p)=>p.gameObject.SetActive(false);
 static void TourMark(T control,string color=L){I(control,"Mark","Picked",0,0,control.sizeDelta.x,control.sizeDelta.y,0,color).gameObject.SetActive(false);}
 static void TourAnimator(T p){if(!p.TryGetComponent<Animator>(out _))p.gameObject.AddComponent<Animator>();}
 static void PublicTitle(){
   var p=F("Title");var n=N(p,"TourNav",0,0,1920,1080);
   TourPanel(n,"Backing",-550,219,680,480);
   var info=TourText(n,"Checkpoint","最近存档  /  霓潮码头 · 地点开场",-536,411,588,39,25,C,A.MiddleCenter);
   var disabled=TourText(n,"NoSave","暂无可继续的巡演",-536,411,588,39,25,TDim,A.MiddleCenter);TourOff(disabled);
   Btn(n,"Continue","继续巡演",-552,48,true,570,70,33);
   Btn(n,"Start","新开巡演",-552,125,false,570,70,33);
   Btn(n,"Map","城市频图",-552,202,false,570,70,33);
   Btn(n,"Moves","招式表",-552,279,false,570,70,33);
   Btn(n,"Quit","退出游戏",-552,354,false,570,70,33);
   TourText(n,"Hint","W / S  选择     J  确认     T  试音",-538,471,646,51,26,P,A.MiddleCenter);
   TourText(n,"Series","公测候选  /  全城开麦",502,416,500,72,48,L,A.MiddleCenter);
   TourOff(n);
   p=TourHead("ConfirmNew","覆盖存档？","TAKE  TWO","A / D  移动     J  确认     ESC  取消");
   I(p,"Platter","Platter",462,-25,635,635);
   TourPanel(p,"Warning",-285,47,1080,530);
   TourText(p,"Save","存档  /  弥音 MIO  ·  霓潮码头",-331,-103,804,75,40,TA);
   TourText(p,"Copy","新开巡演会覆盖当前存档。取消可保留这次巡演。",-331,16,804,134,38,P,A.MiddleLeft,true);
   Btn(p,"Cancel","取消",-530,229,true,373,86,37);
   Btn(p,"Replace","确认覆盖",-104,229,false,373,86,36);
 }
 static void PublicCast(){
   var p=TourHead("Cast","轮到谁开麦","HEADLINERS","A / D  切台     J  选定     ESC  返回");
   Btn(p,"Back","返回",-773,455,false,273,73,31);
   var os=new[]{"Apai","Mio"};
   for(int j=0;j<2;j++){
     bool m=j==1;float x=m?452:-452;string co=m?TP:L;
     var b=I(p,os[j],"TourBoard",x,-5,830,671);ActionButton(b,false);TourMark(b,co);
     var plate=I(b,"Plaque",m?"TourPeach":"TourAcid",m?144:-144,-38,551,549,m?-3:3);
     var seal=I(plate,"Station",m?"TourBat":"TourPhones",m?40:-40,-81,302,302);
     var art=N(plate,"Portrait",m?54:-57,-20,452,455);var g=art.gameObject.AddComponent<CanvasGroup>();g.blocksRaycasts=false;g.interactable=false;
     var render=I(art,"Still",m?"TourMio00":"TourApai00",0,0,455,455);render.GetComponent<Image>().preserveAspect=true;
     render.localScale=new Vector3(m?-1:1,1,1);
     var gates=N(b,"Gates",m?195:-195,-71,530,470);
     I(gates,"Far",m?"TourWingSky":"TourWingTide",m?163:-163,-131,220,90,m?16:-11);
     I(gates,"Near",m?"TourWingTide":"TourWingSky",m?-121:121,143,225,91,m?-9:14);
     var t=TourPanel(b,"Copy",-8,210,790,211);
     TourText(b,"Label",m?"弥音  MIO":"阿拍  APAI",m?-244:237,-213,280,68,48,co,A.MiddleCenter);
     TourText(b,"Role",m?"节拍棒手":"街舞拳脚",m?-245:237,-148,231,53,32,P,A.MiddleCenter);
     TourText(b,"Index",m?"02":"01",m?-249:235,-63,220,98,84,co,A.MiddleCenter);
     TourText(t,"Sample",m?"先试  ·  J 起手，稍停再按 K 挑月":"先试  ·  JJK 挑空，跳起接空中 JJ",0,-65,724,56,33,co,A.MiddleCenter);
     TourText(t,"Beat",m?"I  返场  /  换侧，回身抽打":"I  反拍  /  换位，分身收招",0,-3,718,51,29,C,A.MiddleCenter);
     TourText(t,"Overdrive",m?"O  满贯终场  /  棒击长飞":"O  全频反拍  /  夹打接落槌",0,54,720,51,29,TA,A.MiddleCenter);
   }
   TourAnimator(p);
 }
 // UI indices. The runtime maps its stable location IDs onto these named locations.
 static readonly string[] Sites={"Street","Alley","Station","Roof","Drop","Pier","Viaduct","ColdCourt","DockRing","MirrorStudio","AerialTheater","Confluence","Zero"};
 static readonly string[] PlaceNames={"街口热身","涂鸦后巷","深夜站台","天台混战","电台总控","霓潮码头","霓虹高架","冷库球场","船坞擂台","镜幕影棚","天线剧场","汇流广场","天穹总台"};
 static readonly string[] Area={"起点","近身夹线","远程封线","多线混战","DROP 中途转播","潮汐线","天际线","潮汐线 · 支路","潮汐线 · 支路","天际线 · 支路","天际线 · 支路","四线汇合","ZERO 最终夺台"};
 static readonly (int a,int b)[] Links={(0,1),(0,2),(1,3),(2,3),(3,4),(4,5),(4,6),(5,7),(5,8),(6,9),(6,10),(7,11),(8,11),(9,11),(10,11),(11,12)};
 static readonly string[] SiteLabels={"已走","现在","可选","另一条","未到"};
 static readonly string[] SiteColors={"D9FF40","FFF4DC","46FFE3","C0A7E2","8CA1C5"};
 static readonly Vector2[] SitePos={new Vector2(-772,-67),new Vector2(-576,-192),new Vector2(-576,58),new Vector2(-372,-67),new Vector2(-169,-67),new Vector2(45,-215),new Vector2(45,81),new Vector2(272,-278),new Vector2(272,-126),new Vector2(272,20),new Vector2(272,166),new Vector2(537,-67),new Vector2(765,-67)};
 static void MapStroke(T p,string key,Vector2 a,Vector2 b,float width,string color){
   var c=(a+b)/2;var d=b-a;
   I(p,key,"Ramp",c.x,c.y,d.magnitude+1,width,-Mathf.Atan2(d.y,d.x)*Mathf.Rad2Deg,color);
 }
 static void PublicMap(){
   var p=TourHead("CityMap","全城频图","CITY SIGNAL","方向键  看地点     J  确认可选出口     ESC  返回");
   I(p,"Plate","TourCity",0,-52,1740,637);
   var domains=N(p,"Districts",0,0,1920,1080);
   foreach(var g in new[]{("01",-672),("02",-264),("03",49),("04",268),("05",533),("06",764)}){
     TourText(domains,"Act"+g.Item1,"第 "+g.Item1+" 关",g.Item2,-348,152,42,25,P,A.MiddleCenter);
   }
   var e=N(p,"Edges",0,0,1920,1080);
   string[] style={"514F75","71A9BA","DBFF32","49FEE5"};
   foreach(var l in Links){
     var ep=N(e,Sites[l.a]+"_"+Sites[l.b],0,0,1920,1080);
     var a=SitePos[l.a];var b=SitePos[l.b];
     var mid=new Vector2(Mathf.Lerp(a.x,b.x,.52f),a.y);
     var mid2=new Vector2(Mathf.Lerp(a.x,b.x,.72f),b.y);
     string natural=l.b==6||l.b==9||l.b==10||l.a==9||l.a==10?"786248":l.b>=5&&l.b<=8||l.a==7||l.a==8?"356F78":style[1];
     for(int j=0;j<4;j++){
       var q=N(ep,new[]{"Dim","Open","Taken","Legal"}[j],0,0,1920,1080);
       string color=j==0?natural:style[j];float w=j>=2?8:4;
       MapStroke(q,"Start",a,mid,w,color);MapStroke(q,"Bridge",mid,mid2,w,color);MapStroke(q,"End",mid2,b,w,color);
       if(j!=0)TourOff(q);
     }
   }
   var nodes=N(p,"Nodes",0,0,1920,1080);
   for(int j=0;j<Sites.Length;j++){
     var v=SitePos[j];var b=I(nodes,Sites[j],"TourBoard",v.x,v.y,179,102);ActionButton(b,false);
     var mark=I(b,"Mark","Picked",0,0,182,105,0,L);TourOff(mark);
     I(b,"Icon","TourPin"+j.ToString("00"),0,-27,53,53);
     TourText(b,"Label",PlaceNames[j],0,9,150,35,26,P,A.MiddleCenter);
     var s=N(b,"State",0,0,179,102);
     for(int k=0;k<5;k++){
       var z=N(s,new[]{"Visited","Current","Legal","Alternate","Ahead"}[k],0,0,179,102);
       TourText(z,"Label",new[]{"✓ ","◎ ","▷ ","Ⅱ ","· "}[k]+SiteLabels[k],0,35,133,28,20,SiteColors[k],A.MiddleCenter);
       if(k!=4)TourOff(z);
     }
   }
   var detail=TourPanel(p,"Detail",-330,335,1050,185);
   I(detail,"Icon","TourPin05",-433,-3,103,103);
   TourText(detail,"Name","霓潮码头",-137,-47,450,62,43,C);
   TourText(detail,"State","▷  可选出口",323,-45,300,54,29,L,A.MiddleRight);
   TourText(detail,"Tactic","潮汐线  /  下一关可去冷库球场或船坞擂台",58,15,842,54,30,P);
   TourText(detail,"Next","去向  /  冷库球场 · 船坞擂台",58,62,843,38,24,TDim);
   var r=TourPanel(p,"Legend",550,335,673,185);
   TourText(r,"Title","SIGNAL  /  地点状态",0,-51,554,42,29,P);
   TourText(r,"States1","✓ 已走      ◎ 现在      ▷ 可选",0,-2,554,45,27,C);
   TourText(r,"States2","Ⅱ 另一条      · 未到",0,48,554,45,27,TDim);
   Btn(p,"Back","返回",-774,459,false,278,67,30);
   var fog=TourText(p,"Mode","路线选择  /  暂选盘未装入",398,-428,646,56,27,TA,A.MiddleRight);
   TourAnimator(p);
 }
}
