using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
public static partial class RailArt {
 static void Hud(){
 var t=Page("HUD",true);
 var vitals=Pin(N(t,"Vitals",29,26,514,178),0,1);
 I(vitals,"Shade","SoftCorner",-30,-27,730,298);
 for(int i=0;i<2;i++){
 var m=N(vitals,i==0?"Health":"Energy",20,7+52*i,461,51);
 string c=i==0?cyan:gold;
 Txt(m,"Caption",i==0?"生命":"日能",0,-1,76,47,24,c,-1,true,true);
 I(m,"Rail","Slant",67,8,245,30,ink);
 Gauge(m,"Fill",78,15,222,16,c,i==0?.82f:.65f);
 I(m,"Ticks","Ticks",78,14,222,18);
 Txt(m,"Value",i==0?"98 / 120":"65 / 100",327,-2,133,46,23,ivory,0,true,true);}
 var aid=I(vitals,"Supplies","Enamel",15,113,326,61,"FFFFFFEE");
 Key(aid,"C",12,10);
 for(int i=0;i<3;i++){var potion=Icon(aid,"Heal",63+i*44,10,41,"Potion"+(i+1),"45526B");Icon(potion,"Heal",0,0,41,"Full");if(i==2)Show(potion,false);}
 Txt(aid,"PotionCount","2/2",203,6,103,46,23,ivory,0,true);
 var mission=Pin(N(t,"Journey",1403,27,480,142),1,1);
 I(mission,"Shade","SoftCorner",-243,-28,762,243).localScale=new Vector3(-1,1,1);
 Icon(mission,"Map",421,9,48);
 Txt(mission,"StationName","断桥折返  ·  站钟",0,3,403,53,26,gold,1,true,true);
 Txt(mission,"Objective","击败断桥鹿，前往终点车铃",0,61,467,68,24,ivory,1,false,true);
 var boss=Pin(N(t,"Boss",587,9,746,96),.5f,1);
 I(boss,"Enamel","Enamel",0,3,746,94,"FFFFFFCA");
 Txt(boss,"Name","断桥鹿",21,6,247,44,26,ivory,-1,true,true);Txt(boss,"Phase","第一阶段",496,6,229,44,23,gold,1,true,true);
 Gauge(boss,"Health",26,56,694,13,"FD644E",.76f);Gauge(boss,"Posture",26,76,694,6,gold,.49f);
 var tr=I(boss,"Transition","RedTicket",286,10,174,40);Txt(tr,"Signal","转 阶",9,0,119,39,22,ivory,0,true);Show(tr,false);
 var enemy=Pin(N(t,"Enemy",1050,318,234,83));
 Txt(enemy,"Name","检票傀",0,-3,234,46,23,ivory,0,true,true);
 Solid(enemy,"Track",6,43,222,29,"0D172EEB");Gauge(enemy,"Health",10,47,214,11,"FF765A",.71f);Gauge(enemy,"Posture",10,61,214,6,gold,.39f);
 Pin(Icon(t,"LockOn",1133,446,68,"LockOn"));
 var th=Pin(N(t,"Threat",1761,514,86,86));
 var tip=N(th,"Arrow",0,0,86,86);I(tip,"Bearing","Pointer",16,-36,54,43);
 Turn(tip,-90);Icon(th,"Parry",10,10,66,"Parry");Show(Icon(th,"Dodge",10,10,66,"Dodge"),false);
 var combo=Pin(N(t,"Combo",37,340,265,116),0,.5f);
 I(combo,"Ink","SoftSide",-37,-55,365,220);Txt(combo,"Count","18",0,-10,159,106,66,ivory,1,true,true);
 Txt(combo,"Suffix","连击",175,29,86,54,27,gold,-1,true,true);
 I(combo,"Speed","Wing",11,89,223,30);
 var chase=Pin(I(t,"Pursuit","Enamel",757,945,406,94),.5f,0);
 Icon(chase,"Wind",19,11,53);Key(chase,"Q",81,17);
 Txt(chase,"TitleText","换轨追击",136,5,146,59,26,cyan,-1,true);
 Txt(chase,"Seconds","1.2",282,5,94,59,29,ivory,1,true);
 Solid(chase,"Track",28,68,350,9,"2C5571");Gauge(chase,"Fill",28,68,350,9,cyan,.8f);
 var kit=Pin(N(t,"Arsenal",1323,831,562,222),1,0);
 I(kit,"Underlay","Enamel",3,98,555,114,"FFFFFFE9");
 for(int i=0;i<4;i++){
 int x=new[]{6,149,282,421}[i];
 var a=N(kit,new[]{"Weapon","SkillE","SkillR","Ultimate"}[i],x,0,134,210);
 if(i==3){
 Gauge(a,"Fill",0,6,134,134,gold,.65f,true);
 Icon(a,"Badge",9,15,116);Icon(a,"Ultimate",28,33,79);
 var ready=I(a,"Ready","RedTicket",5,-31,124,48);
 Txt(ready,"Prompt","就绪",3,1,90,46,22,ivory,0,true);Show(ready,false);
 }else{
 Icon(a,"Badge",9,15,116);Icon(a,new[]{"Arc","Return","Lift"}[i],26,32,82,"Arc");Show(Icon(a,new[]{"Wheel","Break","Fall"}[i],26,32,82,"Sun"),false);
 if(i!=0){
 Gauge(a,"Cooldown",13,19,108,108,"010819D9",i==1?.64f:0,true);
 Txt(a,"Seconds",i==1?"3.2":"",4,37,126,69,34,white,0,true,true).gameObject.AddComponent<Outline>().effectColor=col("04132C");}
 }
 Key(a,new[]{"Q","E","R","X"}[i],8,145,41,39);
 Txt(a,"Name",new[]{"流弧","回燕","风梯","天明"}[i],57,137,74,52,25,i==3?gold:ivory,-1,true);
 }
 var controls=Pin(I(t,"Controls","Enamel",41,973,616,68,"FFFFFFE9"),0,0);
 string[] key={"F","Shift","中键","Esc"};float[] xx={15,145,307,464};
 for(int i=0;i<4;i++){float w=i==0?39:71;Key(controls,key[i],xx[i],14,w,39);Txt(controls,"Action"+i,new[]{"弹反","闪避","锁定","暂停"}[i],xx[i]+w+9,8,68,50,24,ivory,-1);}
 Pin(Txt(t,"Interaction","G   拉动扳道器",671,849,578,78,31,ivory,0,true,true),.5f,0);
 Pin(Txt(t,"Hint","",604,167,712,73,28,cyan,0,true,true),.5f,1);
 Done(t);}
 static void Tutorial(){
 var t=Page("Tutorial");var a=I(t,"Guide","Enamel",42,683,534,238,"FFFFFFEF");
 Txt(a,"Heading","金菱  ·  弹反",25,12,305,58,29,gold,-1,true);
 Icon(a,"Parry",321,18,46,"Parry");Show(Icon(a,"Dodge",321,18,46,"Dodge"),false);
 Txt(a,"Body","金菱出招，在命中前一刻弹反。",26,76,484,80,24,ivory,-1).GetComponent<Text>().resizeTextForBestFit=false;
 Txt(a,"Keys","F 弹反",26,160,478,58,24,cyan,-1,true);
 Btn(a,"Next","Tab 略过",377,13,139,56,null,false,23);Done(t);}
 public static void All(){
 Prep();Menus();Panels();Hud();Tutorial();Root();Render();Render(1280,720,"_720");Render(1920,1080,"_State");}
}




