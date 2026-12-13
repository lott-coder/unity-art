using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public static partial class RailArt {
 static void SceneArt(T t){
 Dim(t,"0C1939");I(t,"FirstLight","Dawn",0,0,1920,1080);I(t,"Ink","Veil",0,0,919,1080,"FFFFFFCA");}
 static void Title(){
 var t=Page("Title");SceneArt(t);
 I(t,"Sunrise","Arch",79,97,651,238);
 I(t,"Logo","Masthead",90,193,636,172);
 Txt(t,"Overline","空  铁  行  车  册",239,367,327,50,27,gold,0,true,true);
 I(t,"WingL","Wing",117,382,142,24);Turn(I(t,"WingR","Wing",548,382,142,24),180);
 var a=Btn(t,"Continue","继续行程",138,496,389,88,null,true,36);
 Txt(t,"SaveInfo","从上次停靠的站钟继续",145,589,536,50,23,ivory,-1,false,true);
 Btn(t,"Start","新游戏",138,660,389,78,"Train");Btn(t,"Settings","设置",138,751,389,78,"Gear");Btn(t,"Quit","退出游戏",138,842,389,78,"Exit");
 Done(t);}
 static void Cabin(){
 var t=Page("Cabin");Header(t,"驾 驶 室","末班车    /    全线行车图", "Train",true,false);
 var sheet=I(t,"Timetable","Paper",96,201,1295,695);
 I(sheet,"Perforation","Pips",40,25,1215,14,"FFFFFF80");
 for(int k=0;k<3;k++){
 int x=45+410*k;
 Txt(sheet,"Section"+k,new[]{"第一章   夜港","第二章   云海","第三章   日冕"}[k],x,48,384,61,30,ink,0,true);
 I(sheet,"View"+k,lands[k],x+10,104,360,181);
 if(k<2)Solid(sheet,"Fold"+k,x+395,68,2,373,"B7966D88");
 }
 for(int i=0;i<5;i++)I(sheet,"Track"+i,"Rail",134+205*i,312,205,24,"A38861");
 for(int i=0;i<6;i++){
 var b=Click(I(sheet,"Station"+(i+1),"Tile",50+205*i,285,173,189));
 Show(I(b,"Selected","Selected",-4,-4,181,197),i==0);
 var current=Icon(b,"Train",14,9,41,"Current");current.GetComponent<Image>().color=col("DE4E3C");
 Show(current,i==0);
 Show(Icon(b,"Locked",42,10,42,"Locked",gray),i>0);Show(Icon(b,"Stamp",54,6,46,"Cleared"),false);
 Txt(b,"Index","0"+(i+1),101,4,58,53,28,red,0,true);
 Txt(b,"Name",names[i],6,56,161,45,28,ink,0,true);
 Txt(b,"State",i==0?"当前站":"未解锁",5,98,163,37,24,gray);
 Txt(b,"Grade","—",9,134,108,41,24,red,0,true);Show(Icon(b,"Ticket",114,137,34,"Ticket"),false);
 }
 var detail=I(sheet,"Details","Enamel",38,501,1219,157);
 Txt(detail,"Chapter","第一章  ·  夜港",30,14,355,45,23,gold,-1);
 Txt(detail,"StationName","灯港始发",30,57,352,81,46,ivory,-1,true);
 Txt(detail,"Description","早市已经开了三遍，天还是黑的。",377,14,810,75,28,ivory,-1);
 Txt(detail,"Best","最佳评级  —",377,88,326,49,24,gold,-1);Txt(detail,"TicketState","纪念票  未取得",720,88,465,49,24,pale,-1);
 string[] ids={"Loadout","Growth","Album","Practice","BossRush","Ending"},labels={"武器整备","成长路线","纪念票册","自由练习","首领连战","重看日出"},icons={"Arc","Growth","Book","Practice","BossRush","Sun"};
 for(int i=0;i<6;i++){
 var b=Btn(t,ids[i],labels[i],1428,201+i*118,396,104,icons[i],false,32);if(i>=4)Icon(b,"Locked",314,29,45,"Lock",pale);else Icon(b,"Arrow",321,34,35,"Forward",gold);}
 Btn(t,"Back","返回标题",96,934,275,80,"Back");Btn(t,"Settings","设置",393,934,217,80,"Gear");Btn(t,"Depart","发车",1428,930,396,88,null,true,36);
 Done(t);}
 static void Loadout(){
 var t=Page("Loadout");Header(t,"武器整备","选择起手武器    /    战斗中按 Q 切换","Arc");
 for(int i=0;i<2;i++){
 var b=Click(I(t,"Weapon"+(i+1),"Paper",96+i*886,205,842,683));
 Show(I(b,"Selected","Selected",-6,-6,854,695),i==0);
 I(b,"Mount","Enamel",27,26,788,263);
 Icon(b,"Badge",68,51,211);Icon(b,i==0?"Arc":"Wheel",91,74,165);
 Txt(b,"Type",i==0?"双环":"重轮",327,47,174,50,25,gold,-1);
 Txt(b,"Name",i==0?"流弧":"坠日",321,88,233,91,58,ivory,-1,true);
 Txt(b,"Description",i==0?"快速积能，重击挑空":"重击破势，压制近敌",327,183,456,59,28,pale,-1);
 var tag=I(b,"Tag","RedTicket",568,58,212,55);Txt(tag,"Status",i==0?"已装备":"设为起手",9,2,158,50,24,ivory,0,true);
 for(int j=0;j<2;j++){
 int f=2*i+j;int y=318+j*166;
 Icon(b,"Badge",49,y,127);Icon(b,new[]{"Return","Lift","Break","Fall"}[f],69,y+20,87);
 Key(b,j==0?"E":"R",202,y+6,49,43);
 Txt(b,"Skill"+j,new[]{"回燕","风梯","破晓","落日"}[f],267,y,192,55,33,ink,-1,true);
 Txt(b,"Cost"+j,"25 日能    /    "+(j==0?"5":"7")+" 秒",482,y,282,54,23,red,1);
 Txt(b,"Effect"+j,new[]{"双环交错飞出，回返时再次命中。","旋身上挑，带着对手腾空。","重轮撞开前方的敌人。","举轮震地，击退周围的敌人。"}[f],203,y+58,587,67,25,gray,-1);
 if(j==0)Solid(b,"Divider",60,y+144,718,2,"D2B68A");}
 }
 var foot=I(t,"Finisher","Enamel",573,932,1251,84);Icon(foot,"Ultimate",27,10,64);Txt(foot,"UltimateInfo","天明    /    日能蓄满 100 时按 X，双轮合击前方敌人。",120,8,1106,68,27,gold,-1);
 Done(t);}
 static void Growth(){
 var t=Page("Growth");var header=Header(t,"成长路线","每级消耗一枚铆钉    /    重置时全额返还","Growth",true);header.Find("Rivets").GetComponent<Text>().text="1";
 string[] perks={"长轨","贯风","接力","余响","震弦","报晓","厚衣","热茶","随行"};
 for(int i=0;i<3;i++){
 int y=208+i*236;var id=new[]{"Wind","Bell","Escort"}[i];
 var row=I(t,id+"Track","Enamel",96,y,1105,207);
 Icon(row,id,35,23,94);Txt(row,"Route",new[]{"追风","鸣钟","护航"}[i],18,117,134,54,31,gold,0,true);
 I(row,"Line","Rail",170,89,882,29,"C3A062");
 for(int j=0;j<3;j++){
 var b=Click(I(row,id+(j+1),"Tile",167+310*j,22,284,163));
 Show(I(b,"Selected","Selected",-4,-4,292,171),i+j==0);
 Txt(b,"Tier","0"+(j+1),12,15,79,57,28,red,0,true);
 Txt(b,"Name",perks[i*3+j],98,14,152,59,34,ink,-1,true);
 Icon(b,"Ring",38,85,52,"IconBase",ink);
 Show(Icon(b,"Ready",44,91,40,"Ready"),j==0);Show(Icon(b,"Locked",48,95,32,"Locked"),j!=0);Show(Icon(b,"Check",46,93,36,"Learned",cyan),false);
 Txt(b,"State",j==0?"可学习":"未满足",100,84,164,55,24,gray,-1);
 }}
 var d=I(t,"DetailSheet","Paper",1235,208,589,679);
 Turn(Icon(d,"Seal",386,26,159),-16);
 Txt(d,"Section","成长记录",46,62,341,63,28,red,-1,true);
 Txt(d,"NodeName","追风 · 长轨",44,175,504,95,43,ink,-1,true);
 Solid(d,"Rule",46,280,495,2,"BB9361");
 Txt(d,"Detail","换轨追击的可用时间延长 0.5 秒。",48,304,489,192,29,gray,-1);
 Btn(d,"Learn","学习",44,542,501,93,null,true,34);
 Btn(t,"Reset","免费重置",1434,936,390,80,"Rivet");Done(t);}
 static void Album(){
 var t=Page("Album");Header(t,"纪念票册","沿途收集    /    每站一张","Book");
 for(int i=0;i<6;i++){
 var s=I(t,"Ticket"+(i+1),"Stub",96+583*(i%3),226+311*(i/3),561,265);
 Txt(s,"Station",names[i],39,12,328,56,26,ivory,-1,true);
 Txt(s,"Number","0"+(i+1),410,12,120,56,27,ivory,0,true);
 Txt(s,"Name",tickets[i],38,84,336,80,41,ink,-1,true);
 Txt(s,"State","未收集",221,195,139,52,23,red,1,true);
 Show(Turn(Icon(s,"Postmark"+(i+1),407,92,128,"Stamp"),-14),false);
 Icon(s,"Ticket",425,108,94,"Missing","A58C76B0");}
 var foot=I(t,"Prize","Enamel",343,917,1480,106);
 Icon(foot,"Ticket",32,23,63);Txt(foot,"Tickets","0 / 6",107,10,211,87,32,gold,-1,true);
 Icon(foot,"Rivet",336,23,61);Txt(foot,"Bonus","收集 2、4、6 张票时，各获一枚铆钉。",428,7,1009,92,27,ivory,-1);Done(t);}
 static void Challenge(bool rush){
 var t=Page(rush?"BossRush":"Practice");Header(t,rush?"首领连战":"自由练习","特别班次    /    不计入主线进度",rush?"BossRush":"Practice");
 var a=I(t,"Board","Paper",96,209,1728,671);
 for(int i=0;i<3;i++){
 int x=61+552*i;
 if(rush)I(a,"Landscape"+i,lands[i],x+28,62,440,224);
 else {Icon(a,"Badge",x+136,52,222);Icon(a,new[]{"Parry","Dodge","Arc"}[i],x+171,87,152);}
 Txt(a,"Title"+i,(rush?new[]{"断桥鹿","风眼鳐","末班长"}:new[]{"金菱 · 弹反","交叉 · 闪避","换轨 · 追击"})[i],x,305,488,81,39,ink,0,true);
 Txt(a,"Hint"+i,(rush?new[]{"当心折返冲锋","留意风道间隙","避开封轨区域"}:new[]{"面向来招，按 F 弹开攻击","按 Shift 闪开，不能弹反","弹反或精准闪避后按 Q"})[i],x,392,488,77,26,gray);}
 Solid(a,"Fold",69,499,1588,2,"CEAA7C");
 Txt(a,"Rules",rush?"每场之间恢复补给，失败后从第一场重新挑战。":"与检票傀反复过招。按 Esc 可随时离开练习。",90,519,1548,113,30,red,0,true);
 Btn(t,"Start",rush?"开始连战":"开始练习",1428,930,396,88,null,true,32);Done(t);}
 static void Menus(){Title();Cabin();Loadout();Growth();Album();Challenge(false);Challenge(true);}
}



