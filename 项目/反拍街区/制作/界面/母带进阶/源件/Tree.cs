using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
using O=UnityEngine.Object;
public partial class Booth{
 [Serializable] public class Row{
 public string id,name,kind,slot,effect,input,upgrade,master,finisher,proc;public int hero,lane,tier,amount,cost1,cost2,cost3,energyPct,heavyPct,hp,rare;}
 [Serializable] public class Items{public Row[] rows;}
 static Row[] Read(string n){
 var js=File.ReadAllText(dir+"/tb"+n+".json");js=System.Text.RegularExpressions.Regex.Replace(js,"\\\"id\\\"\\s*:\\s*([0-9]+)","\"id\":\"$1\"");
 return JsonUtility.FromJson<Items>("{\"rows\":"+js+"}").rows;}
 static Row[] talent,press,disc;
 static void Tables(){
 talent=Read("talent").OrderBy(t=>t.hero*100+t.lane*10+t.tier).ToArray();var old=Read("studio");
 foreach(var t in talent.Where(t=>t.kind=="Legacy"))t.cost1=old.Single(r=>r.id==t.id).cost1;
 press=Read("press");var all=Read("vinyl").Concat(Read("disc")).Concat(Read("extra"));
 disc=press.Select(r=>all.Single(i=>i.name==r.name)).ToArray();}
 const TextAnchor L=TextAnchor.MiddleLeft,Right=TextAnchor.MiddleRight;
 static string[] players={"阿拍  APAI","弥音  MIO","凌  RIN"},supers={"街区合围","九局下半","刀枪协奏"};
 static string[][] inputs={new[]{"JKK","LJ","KJK","地面 U","空中 U","O"},new[]{"二拍 K","LJ","二拍 J","地面 U","空中 U","O"},new[]{"刀 JJK","LJ","枪 JJK","地面 U","空中 U","O"}};
 static int[] equip={1,3,4,7,9,12};
 static T Area(string p,float x=0,float y=0,float w=1920,float h=1080){
 var r=Add(p);Pos(r,x,y,w,h);return r;}
 static T Copy(string from,string p){
 var x=O.Instantiate(F(from),F(p.Substring(0,p.LastIndexOf('/'))),false);
 x.name=p.Substring(p.LastIndexOf('/')+1);return x;}
 static void ButtonAt(string p){
 var i=F(p).GetComponent<Image>();i.raycastTarget=true;var b=Comp<Button>(F(p));b.targetGraphic=i;b.transition=Selectable.Transition.None;b.navigation=new Navigation{mode=Navigation.Mode.None};}
 static void Nav(string p,float x,float y,float w,string word,bool emph=false){
 Pic(p,emph?"Sulfur":"SwitchOff",x,y,w,78);ButtonAt(p);
 Txt(p+"/Label",0,2,w-44,60,31,emph?dark:paper,word,23);}
 static void Ground(string p){
 Area(p);Pic(p+"/Backdrop","Stock",0,0,5500,2600);
 Pic(p+"/Night","FMNight",0,34,1920,883,"5F5685");
 Pic(p+"/Wash","Stock",0,34,1920,886,"FFFFFF9A");Hide(p);}
 static void Accent(string path,string label,string tint){
 Pic(path,"MTStripe",0,0,260,80,tint);Txt(path+"/Label",-9,1,210,57,32,dark,label);}
 static void Tree(){
 Tables();const string page="MasterTree";Ground(page);Comp<Animator>(F(page));Group(page+"/Backdrop");Group(page+"/Night");Group(page+"/Wash");
 var focus=Make("MTCut");
 Curve(focus,"Needle","rz",0,-102,.094f,18,.19f,-4,.264f,0);
 Sc(focus,"Needle",0,.72f,.089f,1.12f,.18f,.96f,.264f,1);
 Curve(focus,"Hand","x",0,-92,.076f,-122,.154f,-113,.235f,-116);
 Curve(focus,"Swipe","sx",0,.85f,.101f,1.06f,.19f,1);
 Curve(focus,"Swipe","rz",0,8,.103f,-3,.19f,0);
 var stamp=Make("MTPunch");
 Curve(stamp,"","a",0,0,.045f,1,.22f,1,.35f,0);
 Sc(stamp,"Seal",0,1.8f,.086f,.86f,.142f,1.09f,.21f,1,.35f,1.16f);
 Curve(stamp,"Seal","rz",0,-28,.086f,8,.21f,0);
 Sc(stamp,"Ring",0,.36f,.085f,.58f,.31f,1.5f);
 Curve(stamp,"Ring","rz",0,0,.29f,96);
 var shift=Make("MTSwitch");
 Curve(shift,"","x",0,-163,.076f,-142,.145f,-150);Curve(shift,"","sx",0,.84f,.078f,1.07f,.145f,1);
 string[] alt={"DriveAlt","BatAlt","RinAlt"};
 for(int h=0;h<3;h++){
 string path="MasterStudio/"+alt[h];string tone=colors[h];
 F(path+"/Label").GetComponent<Text>().text=players[h]+"   /   进阶";
 F(path+"/Info").GetComponent<Text>().text="连段   ·   压场   ·   终场";
 F(path+"/Status").GetComponent<Text>().text=h==2?"首通后开放   /   可预览":"成长树   →   15 个节点";
 string p=page+"/"+artists[h];Area(p);if(h!=0)Hide(p);
 string art=p+"/Portrait";Area(art,-673,230,516,516);
 Pic(art+"/Ink","MTStain",-20,3,510,542,tone);Pic(art+"/Print","FM"+artists[h],0,0,490,490);
 Pic(art+"/Flag","FMInk",-10,-176,486,110);Txt(art+"/Name",-8,-173,406,86,53,tone,players[h]);
 Pic(art+"/Locked","FMFlag",0,-234,415,62);Txt(art+"/Locked/Rule",8,1,368,55,27,amber,"首通后开放  /  仅预览");Hide(art+"/Locked");Group(art+"/Ink");Group(art+"/Flag");Group(art+"/Name");
 string rack=p+"/Rack";Pic(rack,"MTRack",-679,-221,457,350);Group(rack);
 for(int z=0;z<6;z++){
 string sl=rack+"/Slot"+z;Area(sl,0,121-50*z,398,51);
 string m=sl+"/Mark";Pic(m,"MTStripe",-150,0,143,62,tone);Ctrl(m,shift);Hide(m);
 Txt(sl+"/Key",-148,1,121,49,24,paper,inputs[h][z]);
 Txt(sl+"/Name",53,1,266,49,27,z==5?tone:paper,z==5?"原招  "+supers[h]:"原招",20,Right);
 }
 var enter=Make("MTEnter"+artists[h]);
 foreach(string panel in new[]{"Backdrop","Night","Wash","Hint","Back","Tickets","Ticket"})
 if(panel=="Backdrop"||panel=="Night"||panel=="Wash")Curve(enter,panel,"a",0,0,.019f,.12f,.115f,1);else Curve(enter,panel,"a",0,0,.091f,0,.169f,1);
 string local=artists[h]+"/";
 Curve(enter,local+"Portrait","x",0,-751+578*h,.18f,-659,.30f,-673);
 Curve(enter,local+"Portrait","y",0,-98,.116f,252,.22f,215,.306f,230);
 Curve(enter,local+"Portrait","rz",0,0,.086f,-11+4*h,.19f,4,.31f,0);
 Sc(enter,local+"Portrait",0,146f/490f,.07f,.47f,.185f,1.07f,.31f,1);
 foreach(string item in new[]{"Portrait/Ink","Portrait/Flag","Portrait/Name","Rack","Detail","Lanes","Gate1","Gate2","Gate3","GateCaption"})
 Curve(enter,local+item,"a",0,0,.08f,0,.212f,1);
 Curve(enter,local+"Rack","y",0,-115,.152f,-237,.28f,-221);
 Curve(enter,local+"Detail","rz",0,-14,.178f,3,.304f,0);
 Curve(enter,local+"Detail","x",0,558,.192f,703,.313f,678);
 Area(p+"/Lanes");Group(p+"/Lanes");
 for(int j=0;j<3;j++){
 int x=-284+281*j;string lane=p+"/Lanes/Lane"+j;
 Accent(lane,new[]{"连  段","压  场","终  场"}[j],tone);F(lane).anchoredPosition=new Vector2(x,431);
 for(int k=0;k<5;k++){
 int i=5*j+k;var row=talent[h*15+i];bool move=row.slot!="None";
 int y=312-k*153;string n=p+"/Node"+i;
 Pic(n,"MTStem",x,y,274,112);ButtonAt(n);var group=Comp<CanvasGroup>(F(n));group.alpha=1;
 float at=Mathf.Max(.056f+.018f*j+.023f*k,h==2?.145f-.01f*j+.009f*k:h==1?.091f:0);string b=local+"Node"+i;
 Curve(enter,b,"a",0,0,at,0,at+.067f,1);Curve(enter,b,"y",0,y+44,at,y+44,at+.092f,y-8,at+.167f,y);
 Curve(enter,b,"sx",0,.66f,at,.66f,at+.093f,1.036f,at+.166f,1);
 if(k>0){
 Pic(n+"/Link","MTDown",-77,78,38,49,"94A1C7");Pic(n+"/Link/On","MTDown",0,0,38,49,cyan);Hide(n+"/Link/On");}
 Pic(n+"/Wax","MTWax",-77,0,92,92);
 Pic(n+"/Face","MTFace",-77,0,69,69,move?tone:"C2CCE7");
 Pic(n+"/Glyph","MTKey"+i.ToString("00"),-77,0,51,51,dark);
 string mark=n+"/Mark";Area(mark,0,0,273,117);
 Pic(mark+"/Swipe","MTStripe",45,18,160,64,tone);
 Pic(mark+"/Needle","MTCue",-77,0,111,111,tone);
 Pic(mark+"/Hand","AirPoint",-116,1,47,29);
 Ctrl(mark,focus);if(i!=0)Hide(mark);
 Txt(n+"/Label",41,19,146,53,31,i==0?dark:paper,row.name,26);
 Txt(n+"/State",38,-17,151,42,22,k==0?cyan:"B9C5DC",k==0?row.cost1+" 票":"未解锁",18);
 Pic(n+"/Lock","FMLock",-46,-27,32,33);if(k==0)Hide(n+"/Lock");
 Pic(n+"/Have","MTCheck",-46,-27,29,29);Hide(n+"/Have");
 Pic(n+"/Equipped","AirBeat",-77,37,53,19,cyan);Hide(n+"/Equipped");
 if(!move)for(int l=1;l<=3;l++){
 Pic(n+"/Pip"+l,"MTChip",2+20*l,-37,19,9,"526782");}
 string buy=n+"/Punch";Area(buy,-77,0,100,100);Group(buy,0);
 Pic(buy+"/Ring","MTCue",0,0,114,114,tone);Pic(buy+"/Seal","MTCheck",0,0,88,88);Ctrl(buy,stamp);Hide(buy);
 }
 string gate=p+"/Gate"+(j+1);Area(gate,x-77,-393,100,45);Group(gate);
 Pic(gate+"/Lamp","MTChip",0,0,55,23,"606B87");Pic(gate+"/On","MTChip",0,0,55,23,cyan);Hide(gate+"/On");
 Txt(gate+"/Title",88,0,126,45,23,paper,new[]{"连段 3","压场 3","终场 3"}[j]);
 }
 Txt(p+"/GateCaption",0,-436,795,44,24,tone,"全屏 O 另需三线第 3 点全部点亮");Group(p+"/GateCaption");
 string d=p+"/Detail";Pic(d,"MTLiner",678,-52,489,754);Group(d);
 Pic(d+"/Stripe","MTStripe",1,197,467,126,tone,-3);
 Txt(d+"/Kind",0,279,380,56,29,tone,"连段   /   全伤害");
 Txt(d+"/Name",0,198,372,98,59,dark,talent[h*15].name);
 Txt(d+"/Effect",0,82,408,125,25,paper,talent[h*15].effect,24,L);
 Txt(d+"/Current",0,-25,388,62,28,"C6D3EF","当前   0 / 3",21,L);
 Txt(d+"/Next",0,-86,388,67,31,cyan,"下级   全伤害 +8%",22,L);
 Txt(d+"/Require",0,-162,390,85,26,amber,"本线起点  ·  可直接学习",20,L);
 Pic(d+"/ActionInk","FMInk",0,-253,427,95);
 Txt(d+"/Action",-70,-253,243,72,34,tone,"J   学习",22);
 Txt(d+"/Cost",121,-253,140,62,30,paper,"12 票",21);
 Txt(d+"/Receipt",0,-311,382,52,23,paper,"新局生效    /    续玩保持原配置",19);
 }
 Nav(page+"/Back",-748,-466,316,"ESC   工坊");
 Pic(page+"/Ticket","Marker",683,432,450,100);Txt(page+"/Tickets",683,433,380,78,43,amber,"票根   0");
 Txt(page+"/Hint",219,-492,1315,54,26,paper,"方向键  选节点         J  学习 / 装配         已装配时可切回原招");
 foreach(string k in new[]{"Back","Ticket","Tickets","Hint"})Comp<CanvasGroup>(F(page+"/"+k));
 }
}
