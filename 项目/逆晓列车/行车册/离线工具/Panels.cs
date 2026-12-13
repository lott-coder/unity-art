using UnityEngine;
using UnityEngine.UI;
using T=UnityEngine.RectTransform;
public static partial class RailArt {
 static void Pause(){
 var t=Page("Pause");Dim(t);var b=I(t,"PauseSheet","Enamel",606,80,708,920);
 I(b,"Crest","Horizon",85,52,538,44);
 Txt(b,"Heading","暂 停 行 车",52,103,604,90,54,ivory,0,true);
 Txt(b,"Location","灯港始发  ·  站钟",52,196,604,60,30,gold);
 Btn(b,"Resume","继续行车",101,293,506,95,null,true,33);
 Btn(b,"Settings","设置",101,417,506,85,"Gear");Btn(b,"Retry","重新挑战",101,522,506,85,"Practice");
 Btn(b,"Title","保留断点退标题",101,627,506,85,"Book");Btn(b,"Abandon","放弃本站",101,732,506,85,"Exit");
 Txt(b,"Escape","Esc   返回战斗",105,832,498,63,24,pale);Done(t);}
 static void Settings(){
 var t=Page("Settings");Header(t,"设 置","声音与操作    /    返回时保存设置","Gear");
 var sheet=I(t,"SoundPanel","Paper",96,205,1011,684);
 Txt(sheet,"TitleText","声音与镜头",53,37,851,73,37,ink,-1,true);
 for(int i=0;i<4;i++){
 int y=i*128+135;string n=new[]{"Volume","MusicVolume","SfxVolume","Sensitivity"}[i];
 Txt(sheet,"Caption"+i,new[]{"主音量","音乐音量","音效音量","镜头灵敏度"}[i],54,y,245,85,29,ink,-1,true);
 var area=I(sheet,n,"Tile",288,y,514,85);
 area.GetComponent<Image>().raycastTarget=true;
 Solid(area,"Track",26,38,462,10,"CDB482");
 var rail=N(area,"Range",26,38,462,10);
 T fill=Fit(Solid(rail,"Fill",0,0,462,10,red));
 T handle=Icon(rail,"Rivet",0,-20,50,"Handle");handle.anchoredPosition=Vector2.zero;handle.sizeDelta=new Vector2(47,37);handle.GetComponent<Image>().raycastTarget=true;
 var a=area.gameObject.AddComponent<Slider>();a.fillRect=fill;a.handleRect=handle;a.targetGraphic=handle.GetComponent<Image>();a.minValue=i==3?.2f:0;a.maxValue=i==3?3:1;a.value=1;
 Txt(sheet,n+"Value",i==3?"1.00 倍":"100%",814,y,154,85,27,red,1,true);
 }
 var b=I(t,"Accessibility","Enamel",1144,205,680,684);
 Txt(b,"TitleText","战斗辅助",50,37,521,73,37,gold,-1,true);
 for(int i=0;i<3;i++){
 var o=I(b,new[]{"Shake","ReducedFlash","AssistParry"}[i],"Slot",43,143+164*i,594,141);
 o.GetComponent<Image>().raycastTarget=true;var ring=Icon(o,"Badge",29,41,61);var tick=Icon(o,"Check",41,53,37,"Mark",cyan);
 var a=o.gameObject.AddComponent<Toggle>();a.targetGraphic=ring.GetComponent<Image>();a.graphic=tick.GetComponent<Image>();a.isOn=i==0;
 Txt(o,"Label",new[]{"镜头震动","减少闪光","辅助弹反"}[i],119,16,448,54,31,ivory,-1,true);
 Txt(o,"Description",new[]{"命中时镜头跟随震动","降低战斗闪光强度","延长弹反的有效时间"}[i],119,73,448,46,23,pale,-1);
 }
 Done(t);}
 static void Confirm(){
 var t=Page("Confirm");Dim(t,"040B1AE3");
 var b=I(t,"Dialog","Paper",452,295,1016,490);
 I(b,"Perforation","Pips",43,37,930,13);
 Txt(b,"Heading","放弃本站？",64,73,882,93,46,ink,-1,true);
 Txt(b,"Body","本站断点将被清除。已收集的纪念票会保留。",67,171,877,121,30,gray,-1);
 Btn(b,"Cancel","取消",67,345,405,86);Btn(b,"Accept","确认",542,345,405,86,null,true);
 Done(t);}
 static void Story(){
 var t=Page("Story");Dim(t,"03081934");
 var b=I(t,"Radio","Enamel",126,750,1668,260,"FFFFFFF5");
 Icon(b,"Bell",43,23,60);Txt(b,"Speaker","末班车  ·  车内广播",124,20,1102,65,30,gold,-1,true);
 Txt(b,"Body","今天的早市，已经开第三遍了。鸣夏，去把天亮带回来。",57,90,1253,133,33,ivory,-1).GetComponent<Text>().resizeTextForBestFit=false;
 Btn(b,"Next","继续",1339,125,275,79,null,true,28);
 Btn(t,"Skip","跳过",1570,61,224,70,"Arrow",false,26);Done(t);}
 static void Defeat(){
 var t=Page("Defeat");Dim(t);
 var b=I(t,"Board","Enamel",350,174,1220,732);
 I(b,"Crest","Horizon",233,47,754,62);
 Txt(b,"Heading","行 车 中 断",69,124,1082,122,67,ivory,0,true);
 Txt(b,"Location","断桥折返  ·  站钟",69,251,1082,75,31,gold);
 var a=I(b,"Memo","Paper",82,364,1056,127);
 Icon(a,"Parry",25,32,63);Icon(a,"Dodge",96,32,63);
 Txt(a,"Hint","金菱亮起，按 F 弹反。洋红叉出现，按 Shift 闪避。",182,12,847,101,27,ink,-1);
 Btn(b,"Abandon","返回驾驶室",111,555,444,95,"Back");Btn(b,"Retry","重新挑战",661,555,444,95,null,true,34);
 Done(t);}
 static void Result(){
 var t=Page("Result");Header(t,"到站结算","行车记录    /    每达成一项，评级提升一档","Book",false,false);
 var b=I(t,"Report","Paper",96,208,1728,677);
 Txt(b,"StationName","零点天门",68,39,573,106,51,ink,0,true);
 var seal=Turn(N(b,"Rating",177,159,347,347),11);
 Icon(seal,"Seal",0,0,347,"Rays","FFFFFFB5");Icon(seal,"Ring",75,75,197,"Field","FFEFD0");
 Txt(seal,"Grade","S",39,31,269,249,156,red,0,true);
 Txt(b,"Best","最佳评级  S",71,532,564,79,32,ink,0,true);
 Solid(b,"Fold",683,52,2,564,"CFAC7E");
 for(int i=0;i<3;i++){
 var row=I(b,"Condition"+i,"Tile",750,52+i*129,906,111);
 Icon(row,"Badge",25,22,67);Icon(row,"Check",39,36,39,"Check"+(i+1),cyan);
 Txt(row,new[]{"Retries","Damage","Pursuits"}[i],new[]{"无重试  ·  重试 0 次","受伤不超过 3 次  ·  2 次","换轨命中至少 2 次  ·  3 次"}[i],127,10,749,91,30,ink,-1,true);}
 var gain=I(b,"Rewards","Enamel",750,465,906,143);
 Icon(gain,"Rivet",34,41,61,"Rivet");Txt(gain,"Reward","首通铆钉 +1",107,18,314,104,26,gold,-1,true);
 Icon(gain,"Ticket",437,37,69,"Ticket");Txt(gain,"TicketState","已收集  交班证",519,18,357,104,26,ivory,-1,true);
 Btn(t,"Cabin","返回驾驶室",96,931,383,88,"Back");Btn(t,"Retry","重新挑战",990,931,397,88,"Practice");Btn(t,"Next","下一站",1428,931,396,88,null,true,33);
 Done(t);}
 static void Ending(){
 var t=Page("Ending");Solid(t,"Bleed",-1336,-540,1336,2160,"0C1731EB");I(t,"Sunshade","Veil",0,-540,1038,2160);
 I(t,"Sunrise","Arch",116,147,543,196);
 Txt(t,"Heading","日出  ·  明天",112,258,551,110,65,ivory,0,true,true);
 Txt(t,"Body","各位乘客，前方到站，明天。请靠窗的师父，替我看一眼太阳。",119,414,660,144,32,ivory,-1,false,true).GetComponent<Text>().resizeTextForBestFit=false;
 Txt(t,"Broadcast","鸣夏，六张交班票都签齐了。这一次，换我当乘客。",119,580,389,144,29,gold,-1,false,true).GetComponent<Text>().resizeTextForBestFit=false;
 Btn(t,"Back","继续",119,843,354,86,null,true,32);Done(t);}
 static void Toast(){
 var t=Page("Toast");var box=I(t,"Announcement","Enamel",479,165,962,84);
 Icon(box,"Bell",21,14,55);Txt(box,"Body","抵达站钟，补给已恢复。",88,3,841,77,26,ivory);
 Done(t);}
 static void Panels(){Pause();Settings();Confirm();Story();Defeat();Result();Ending();Toast();}
}



