using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public partial class Booth{
 static void Training(){
 const string p="MasterSound";Ground(p);Comp<Animator>(F(p));
 Pic(p+"/TopFlag","Sulfur",-585,426,690,113);
 Txt(p+"/Header",-580,427,576,93,59,dark,"唱片试音");
 Txt(p+"/Hero",167,430,357,74,42,ice,players[2],26,Right);
 Txt(p+"/Equipped",635,430,518,67,32,paper,"O  刀枪协奏",23,Right);
 Pic(p+"/Stain","MTStain",-494,37,877,742,ice,-8);
 Pic(p+"/Wax","MTWax",-493,32,648,648);
 Pic(p+"/Icon","Disc32",-493,32,623,623);
 Pic(p+"/Arm","Needle",-248,151,278,311);
 Pic(p+"/Ink","FMInk",-490,-291,774,198);
 Txt(p+"/Name",-492,-260,623,111,72,paper,disc[31].name);
 Txt(p+"/Input",-495,-328,649,61,33,cyan,disc[31].input);
 Txt(p+"/Effect",425,308,846,100,36,paper,disc[31].effect,25,L);
 var choice=Make("MTListen");
 Curve(choice,"Tick","x",0,-399,.073f,-367,.16f,-384);
 Curve(choice,"Sweep","sx",0,.87f,.08f,1.067f,.16f,1);
 Curve(choice,"Sweep","rz",0,5,.083f,-2,.16f,0);
 for(int n=1;n<=3;n++){
 string b=p+"/Level"+n;
 Pic(b,"MTStem",431,163-(n-1)*181,916,178);ButtonAt(b);
 Pic(b+"/Disk","MTWax",-316,0,132,132);
 string m=b+"/Mark";Area(m,0,0,898,166);
 Pic(m+"/Sweep","MTStripe",-315,0,171,108,n==3?amber:cyan);
 Pic(m+"/Tick","AirPoint",-384,0,62,40);Ctrl(m,choice);if(n!=1)Hide(m);
 Txt(b+"/Label",-316,2,120,70,39,n==1?dark:paper,new[]{"一级","二级","满级"}[n-1]);
 Txt(b+"/Info",74,3,577,123,32,n==3?amber:paper,new[]{"双武蓄力  ·  重击 +12%",press[31].upgrade,press[31].master+"\n"+press[31].finisher}[n-1],23,L);
 if(n==3){Pic(b+"/Crown","MTCrown",-315,55,46,34,amber);Pic(b+"/Strike","MTStrike32",371,0,90,90,amber);}
 }
 Nav(p+"/Previous",-844,20,146,"←");Nav(p+"/Next",-124,20,146,"→");Nav(p+"/Start",687,-442,430,"J    开始试音",true);
 Nav(p+"/Back",-765,-462,284,"ESC   返回");Txt(p+"/Hint",-78,-455,979,59,27,paper,"左右  换唱片      上下  选等级      试音不消耗票根");
 foreach(bool forward in new[]{true,false}){
 var c=Make(forward?"MTSpinNext":"MTSpinBack");int sgn=forward?1:-1;
 Curve(c,"Arm","rz",0,0,.055f,sgn*18,.147f,-4,.23f,0);
 Curve(c,"Arm","y",0,151,.07f,182,.145f,149,.235f,151);
 Curve(c,"Icon","rz",0,sgn*-118,.126f,sgn*9,.226f,0);
 Curve(c,"Wax","rz",0,sgn*-86,.15f,sgn*12,.22f,0);
 Curve(c,"Icon","x",0,-493+sgn*69,.094f,-493-sgn*14,.19f,-493);
 Curve(c,"Icon","sx",0,.75f,.091f,1.04f,.19f,1);
 Curve(c,"Ink","rz",0,sgn*6,.12f,-sgn*2,.196f,0);
 }
 }
}
