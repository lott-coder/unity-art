using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
public partial class Booth{
 static void Additions(){
 foreach(var a in artists){
 string p="Cast/"+a+"/Copy";
 R(p+"/Sample",0,59,515,43);R(p+"/Beat",0,19,515,43);R(p+"/Overdrive",0,-20,515,43);
 Txt(p+"/Loadout",0,-58,513,42,25,cyan,"当前装配   /   原招",19);Hide(p+"/Loadout");
 }
 const string book="TourMoves/Loadout";Pic(book,"FMInk",47,-359,1680,86);
 Txt(book+"/Label",0,2,1510,64,31,cyan,"当前装配    /    原招       O    街区合围",21);Hide(book);
 for(int card=1;card<=3;card++){
 string q="Draft/Card"+card+"/Mastery";Area(q,0,0,540,684);
 Pic(q+"/Ink","MTGrade",-128,277,225,64);Txt(q+"/Rank",-136,280,176,52,27,cyan,"新盘  →  1 级",21);
 Pic(q+"/Crown","MTCrown",-32,299,42,33,amber);Hide(q+"/Crown");
 Pic(q+"/Band","MTGrade",0,-292,458,64);
 Txt(q+"/Change",-8,-291,398,48,24,amber,"确认后  ·  一级",18);
 Hide(q);
 }
 string temp="CityMap/Pending/Mastery";
 Pic(temp,"MTGrade",-153,-27,99,47);Txt(temp+"/Rank",-4,0,92,41,21,amber,"2 → 3",16);Hide(temp);
 string aqr="Acquire/Mastery";Area(aqr,0,0);
 Pic(aqr+"/Ink","FMInk",439,-354,835,101);
 Txt(aqr+"/Rank",188,-351,244,66,32,cyan,"唱片  2 → 3",22);
 Txt(aqr+"/Change",566,-350,482,77,26,paper,"满蓄 U 增伤 50%，范围 +36%",19);
 Pic(aqr+"/Crown","MTCrown",290,-319,66,51,amber);Hide(aqr+"/Crown");Hide(aqr);
 var improve=Make("MTUpgrade");
 Group(aqr);
 Curve(improve,"","a",0,0,.065f,1,.34f,1);
 Curve(improve,"","y",0,-60,.098f,10,.22f,-3,.30f,0);
 Curve(improve,"Crown","rz",0,-32,.105f,17,.217f,0);
 Sc(improve,"Crown",0,.15f,.105f,1.52f,.168f,.84f,.256f,1);
 Curve(improve,"Rank","sx",0,.23f,.129f,1.17f,.25f,1);
 Ctrl(aqr,improve);
 string crate="TourCrate/";
 Copy(crate+"Slot5",crate+"Slot14").gameObject.SetActive(false);
 for(int i=1;i<=14;i++){
 string slot=crate+"Slot"+i+"/Mastery";
 Pic(slot,"MTGrade",-183,-48,152,51);Txt(slot+"/Rank",-9,1,118,42,24,cyan,"1 级",18);
 Pic(slot+"/Crown","MTCrown",44,8,41,34,amber);Hide(slot+"/Crown");Hide(slot);
 }
 Pic(crate+"Detail/Mastery","FMInk",0,123,1650,74);Txt(crate+"Detail/Mastery/Label",0,3,1515,60,28,amber,"唱片 1 级    /    下级强化",20);Hide(crate+"Detail/Mastery");
 R(crate+"Page",295,-457,148,52);
 R(crate+"Serial",-65,426,214,54);R("TourMoves/Serial",-60,426,225,54);
 string history="TourResult/History/";
 Copy(history+"Stop6",history+"Stop15").gameObject.SetActive(false);
 F(history+"Stop15/Label").GetComponent<Text>().text="15   日冕剧场";
 foreach(var k in new[]{"TourResultWin","TourResultLoss"}){
 var clip=C(k);foreach(var bind in AnimationUtility.GetCurveBindings(clip).Where(r=>r.path=="History/Stop6")){
 var dest=bind;dest.path="History/Stop15";
 AnimationUtility.SetEditorCurve(clip,dest,AnimationUtility.GetEditorCurve(clip,bind));}
 EditorUtility.SetDirty(clip);}
 Combat();
 }
 static void Combat(){
 var punch=Make("MTAlert");
 Curve(punch,"Sign","rz",0,-35,.077f,12,.19f,0);
 Sc(punch,"Sign",0,.68f,.054f,1.13f,.165f,1);
 Curve(punch,"Ink","sx",0,.39f,.084f,1.05f,.15f,1);
 string b="HUD/Boss/Warning";Area(b,0,-123,630,80);
 Pic(b+"/Ink","FMInk",0,0,654,89);Pic(b+"/Sign","FMFlash",-267,2,50,53,amber);
 Pic(b+"/TideHall","MTSignTideHall",260,3,61,61,cyan);Pic(b+"/StormDeck","MTSignStormDeck",260,3,61,61,amber);Hide(b+"/StormDeck");
 Txt(b+"/Label",0,3,463,58,30,amber,"鲸跃   /   跳过低浪",22);
 Ctrl(b,punch);Hide(b);
 string[] skills={"LyraString","LyraWell","LyraBreach","VoltDive","VoltRod","VoltWings"};
 string[] notes={"拨潮   /   换排避开水弦","涡心   /   离开脚下水圈","鲸跃   /   跳过地面低浪","掠空   /   换排避开俯冲","接地   /   左右移动躲雷柱","翼幕   /   靠近霆翼，跳跃无效"};
 for(int j=0;j<skills.Length;j++)Txt("HUD/ReleaseEnemyBank/"+skills[j],0,0,463,58,30,amber,notes[j],22);
 Txt("HUD/ReleaseEnemyBank/LyraChange",0,0,463,58,30,amber,"半血   /   涡心后留意鲸跃",22);
 Txt("HUD/ReleaseEnemyBank/VoltChange",0,0,463,58,30,amber,"半血   /   翼幕后留意掠空",22);
 string r="HUD/RivalNotice";Pic(r+"/Cue","MTGrade",0,-54,470,66);Txt(r+"/Dodge",-6,-53,406,52,25,amber,"横喷   /   绕到背后",20);Hide(r+"/Cue");Hide(r+"/Dodge");
 string[] foes={"Ink","Axle","Baffle","Kite","Lyra","Volt"};
 string[] labels={"喷漆手  INK","滚轴客  AXLE","贝斯盾  BAFFLE","风筝客  KITE","鲸弦  LYRA","霆翼  VOLT"};
 string[] escape={"横喷   /   绕到背后","飞铲   /   跳过低铲","箱震   /   跳开或离圈","坠剪   /   离开脚下标记","拨潮   /   换排避开水弦","掠空   /   换排避开俯冲"};
 for(int i=0;i<6;i++){
 var name="HUD/ReleaseEnemyBank/"+foes[i];Copy("HUD/ReleaseEnemyBank/Anchor",name);
 F(name+"/Name").GetComponent<Text>().text=labels[i];F(name+"/Kind").GetComponent<Text>().text=i<4?"敌人":"首领";
 Txt(name+"/Dodge",0,-55,417,52,26,amber,escape[i]);}
 string pr="HUD/Practice/Mastery";Pic(pr,"FMInk",502,109,739,74);Txt(pr+"/Label",0,1,633,55,27,cyan,"蓄锋   /   满级     O    天幕裁线",20);Hide(pr);
 string charge="HUD/Charge";Pic(charge,"FMFlag",-652,100,494,87);
 Txt(charge+"/Key",-178,1,92,68,44,ice,"U");Pic(charge+"/Bed","Ramp",37,-19,319,18,"4F526C");var fill=Pic(charge+"/Fill","Ramp",37,-19,316,14,ice).GetComponent<Image>();fill.type=Image.Type.Filled;fill.fillMethod=Image.FillMethod.Horizontal;fill.fillOrigin=0;fill.fillAmount=0;
 Txt(charge+"/State",39,12,336,51,27,paper,"蓄锋    0 / 32",21);Hide(charge);
 Pic(charge+"/Full","FMFlash",214,4,53,53,amber);Hide(charge+"/Full");
 var spark=Make("MTFull");Sc(spark,"",0,.23f,.061f,1.29f,.128f,.91f,.19f,1);
 Curve(spark,"","rz",0,-71,.069f,22,.172f,0);Ctrl(charge+"/Full",spark);
 foreach(var v in new[]{"Ninth"}){
 string key="HUD/"+v+"/Accent";Pic(key,"MTCue",-182,0,81,81,amber);Hide(key);
 var snap=Make("MT"+v+"Window");Sc(snap,"",0,1.33f,.065f,.9f,.144f,1);
 Curve(snap,"","rz",0,-71,.12f,16,.193f,0);Ctrl(key,snap);}
 
 for(int id=32;id<=43;id++){
 var row=disc[id-1];string n="HUD/ReleaseProcBank/"+row.name;
 Copy("HUD/ReleaseProcBank/轮舞",n);F(n+"/Icon").GetComponent<Image>().sprite=S("Disc"+id);
 F(n+"/Name").GetComponent<Text>().text=row.name;F(n+"/State").GetComponent<Text>().text=row.proc;}
 for(int i=1;i<=4;i++){
 string p="HUD/Proc"+i+"/Mastery";
 Area(p,0,0,410,96);
 Pic(p+"/Coin","MTGrade",-142,-30,86,47);Txt(p+"/Rank",-145,-29,78,41,21,amber,"满级",18);
 string c=p+"/Crown";Area(c,-144,24,118,118);Group(c,0);Comp<Animator>(F(c)).updateMode=AnimatorUpdateMode.UnscaledTime;
 Pic(c+"/Echo","MTStrike01",0,0,159,159,cyan);Group(c+"/Echo");
 Pic(c+"/Ink","MTWax",0,0,87,87);
 Pic(c+"/Glyph","MTStrike01",0,0,156,156,amber);
 Pic(c+"/Ring","MTCue",0,0,91,91,amber);
 Hide(c);Hide(p);
 }
 for(int n=1;n<=43;n++)MasterFX(n);
 }
 static void MasterFX(int id){
 var k=id.ToString("00");var c=Make("MTProc"+k);
 int[] motifs={0,3,2,4,1,4,5,2,3,5,1,2,4,0,3,4,5,0,4,4,5,3,1,3,5,2,3,2,3,5,3,5,2,5,2,1,5,5,0,1,2,0,1};
 int mode=motifs[id-1],s=(id%2==0?1:-1);
 foreach(var p in new[]{"Glyph","Echo"}){
 var b=EditorCurveBinding.PPtrCurve(p,typeof(Image),"m_Sprite");
 AnimationUtility.SetObjectReferenceCurve(c,b,new[]{new ObjectReferenceKeyframe{time=0,value=S("MTStrike"+k)}});}
 float e=new[]{.39f,.37f,.32f,.31f,.415f,.345f}[mode]+(id%4)*.009f;
 Curve(c,"","a",0,0,.033f,1,e*.69f,1,e,0);
 Curve(c,"","y",0,-7,.078f,32,.158f,20,e,18);
 Curve(c,"Ring","rz",0,-s*76,e,s*130);
 Sc(c,"Ring",0,.42f,.066f,1.21f,.148f,1,e,1.2f);
 Sc(c,"Ink",0,.3f,.09f,1.1f,.16f,1,e,.88f);
 Curve(c,"Echo","a",0,0,.059f,.67f,e*.64f,.27f,e,0);
 float tilt=new[]{0,15,185,38,22,10}[mode];float dx=new[]{0,0,0,35,15,0}[mode]*s;
 float dy=new[]{0,-19,0,18,36,0}[mode];
 Curve(c,"Glyph","rz",0,-s*tilt,.103f,mode==2?s*41:0,e*.63f,0,e,mode==2?s*62:0);
 Curve(c,"Echo","rz",0,tilt*s,.166f,-tilt*s*.32f,e,-tilt*s*.65f);
 Curve(c,"Echo","x",0,-dx,.11f,dx*.26f,e,dx);
 Curve(c,"Echo","y",0,-dy,.13f,dy*.4f,e,dy);
 Curve(c,"Glyph","x",0,dx,.083f,-dx*.17f,.15f,0);
 Curve(c,"Glyph","y",0,dy,.084f,0,.145f,mode==1?12:0,.22f,0);
 Sc(c,"Echo",0,.53f,.07f,1,e,mode==0?1.77f:1.28f);
 Sc(c,"Glyph",0,.57f,.068f,mode==5?1.63f:1.3f,.136f,1,e*.63f,mode==1||mode==5?1.18f:1,e,1.04f);
 }
}
