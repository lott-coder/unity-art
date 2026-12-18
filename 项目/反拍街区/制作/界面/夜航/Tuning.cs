using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using O=UnityEngine.Object;
public partial class Booth{

 static void Ranks(){
 const string d="Difficulty/",m="MasterStudio/";
 // Source button is cloned for G by the existing InitLaunch. Only its clone ever receives Mark.
 string gate="Title/TourNav/RehearsalStamp/Mark";
 Pic(gate,"FMNeedle",0,2,303,113);Pic(gate+"/Strobe","Meter",108,-40,55,14);Hide(gate);
 var enter=Make("FMRankCue");
 Curve(enter,"Rotor","rz",0,-68,.128f,9,.23f,0);Sc(enter,"Rotor",0,.88f,.125f,1.035f,.23f,1);
 Curve(enter,"Needle","rz",0,-37,.075f,8,.136f,-4,.22f,0);
 Curve(enter,"Needle","x",0,155,.092f,102,.17f,111,.23f,108);
 Curve(enter,"Stripe","sx",0,.31f,.10f,1.09f,.19f,1);
 var cue=Make("FMShopCue");Curve(cue,"Print","rz",0,2,.11f,-.25f,.18f,0);Sc(cue,"Print",0,.83f,.11f,1.025f,.18f,1);
 Curve(cue,"Arm","x",0,-273,.09f,-244,.18f,-253);Curve(cue,"Arm","rz",0,-26,.10f,8,.18f,0);
 var stamp=Make("FMShopGate","TourChoice");
 Curve(stamp,"","sx",0,.55f,.095f,1.03f,.18f,1);Ctrl(gate,stamp);
 // Dedicated workshop focus, ready for the program owner's key mapping. Never change shared Pause2.
 var shop=Make("RadioAirStudio","RadioTitle0");
 Curve(shop,"Body/Radio","a",0,0,.29f,0);Curve(shop,"Body/Tape/Tag0","a",0,0,.29f,0);Curve(shop,"Body/Tape","a",0,0,.29f,0);
 Curve(shop,"Body/Crate","a",0,1,.29f,1);Curve(shop,"Body/Crate","rz",0,-28,.13f,8,.29f,0);
 Curve(shop,"Body/Peak","a",0,1,.29f,1);Curve(shop,"Body/Peak","sy",0,.28f,.092f,1,.18f,.54f,.29f,1);
 Curve(shop,"Body/Pocket","a",0,0,.11f,1,.29f,1);
 Curve(shop,"Body/Pocket","y",0,-21,.14f,-171,.29f,-129);
 foreach(var page in new[]{d,m}){
 Pic(page+"Backdrop","Stock",0,0,5500,2600).SetAsFirstSibling();
 Pic(page+"Night","FMNight",0,62,1930,814,page==m?"595573":"797894");
 Pic(page+"Wash","Stock",0,62,1920,814,page==m?"FFFFFF92":"FFFFFF5D").SetSiblingIndex(2);
 R(page+"Hint",64,-467,1250,64);TextSize(F(page+"Hint").GetComponent<Text>(),31,25);
 R(page+"Back",-778,-465,260,72);
 var id=Txt(page+"Frequency",646,430,510,59,29,cyan,page==d?"FM  97.9     /     TOUR  LEVEL":"",0);
 if(page==m){id.text="MASTER   /   97.9";R(page+"Frequency",250,423,421,64);}
 Pic(page+"Head","AirBeat",page==d?382:12,429,87,40,cyan);
 }
 Txt(d+"Explanation",0,318,1610,74,36,paper,"1 档  ·  夜城夺台          2–5 档  ·  过海追日");
 Txt(d+"UnlockRule",0,-298,1640,72,30,paper);
 Pic(d+"StatInk","FMInk",0,-185,1760,110);
 for(int j=0;j<5;j++){
 string p=d+"Rank"+(j+1);float y=85+(j-2)*7;
 R(p,(j-2)*343,y,326,355);
 Art(p,"FMLevel"+(j+1),"FFFFFF00");
 Pic(p+"/Vinyl","FMLevel"+(j+1),0,57,234,234).SetAsFirstSibling();
 Pic(p+"/Foot","FMFlag",0,-114,304,113).SetSiblingIndex(1);
 Pic(p+"/Mark","FMFlash",0,0,325,355,"FFFFFF00");
 Pic(p+"/Mark/Rotor","FMFocus",0,57,265,265);
 Pic(p+"/Mark/Needle","Needle",108,81,111,125);
 Pic(p+"/Mark/Stripe","FMNeedle",0,-105,307,117);
 Txt(p+"/Label",0,-89,262,60,38,paper,null,30);
 Txt(p+"/Access",0,-130,257,46,26,amber,null,21);
 Ctrl(p+"/Mark",enter);
 }
 Txt(m+"Tickets",680,425,396,70,44,lime);
 Pic(m+"Ticket","Marker",680,420,476,101).SetSiblingIndex(F(m+"Tickets").GetSiblingIndex());
 Txt(m+"Rule",0,301,1620,66,31,paper);
 Pic(m+"NoticeBed","FMInk",0,-316,1660,120);
 string[] goods={"Power","Life","Signal","DriveAlt","BatAlt","RinAlt"};
 for(int j=0;j<6;j++){
 string p=m+goods[j];int x=(j%3-1)*578,y=j<3?141:-104;
 R(p,x,y,556,220);Art(p,"FMTrack");
 Pic(p+"/Mark","FMNeedle",0,0,557,219,"FFFFFF00");
 Pic(p+"/Mark/Print","FMNeedle",0,-4,556,232);
 Pic(p+"/Mark/Arm","AirPoint",-253,5,67,38).localScale=new Vector3(-1,1,1);
 Pic(p+"/Mix",j<3?new[]{"AirKeys","Disc05","TourPhones"}[j]:"FM"+artists[j-3],-173,6,146,146).SetSiblingIndex(0);
 Txt(p+"/Label",78,57,326,58,38,j<3?cyan:colors[j-3],null,29);
 Txt(p+"/Info",85,1,333,55,28,paper,null,20);
 Txt(p+"/Status",84,-47,340,48,27,amber,null,21);
 Ctrl(p+"/Mark",cue);
 }
 }
 static void Artists(){
 string a="Cast/";
 // Physical actors keep their original sprite sequences, pivots and controllers.
 Pic(a+"Arena","Night",0,0,1920,1080);
 Pic(a+"LeftAmp","ReelRoof",-530,-83,1110,580,"8297BF66");
 Pic(a+"RightAmp","ReelRoof",549,-84,1100,580,"B9979766");
 Txt(a+"Broadcast",425,426,480,62,35,paper,"三人切台   /   LIVE");
 Hide(a+"Serial");
 Txt(a+"Hint",104,-457,1440,65,34,paper,null,27);
 for(int i=0;i<3;i++){
 var p=a+artists[i];var b=p+"/Plaque";var tag=colors[i];
 R(p,(i-1)*595,i==2?0:18,562,752);int nudge=i==2?18:0;
 R(b,0,55,532,558);
 Pic(b+"/Backdrop","FMBlock",0,70,536,518,tag+"90").SetAsFirstSibling();
 Pic(b+"/Print","FM"+artists[i],91,113,340,339,"FFFFFF9D").SetSiblingIndex(1);
 Group(b+"/Print",i==0?1:.48f);
 Pic(b+"/Station",i==2?"Disc26":i==1?"TourBat":"TourPhones",191,256,81,81,tag+"C6");
 Pic(b+"/Deck",i==0?"ReelDeckA":"ReelDeckM",0,-134,554,184,i==2?"7BD7FF":"FFFFFF");
 Pic(b+"/Contact","Orbit",-43,-106,286,66,tag+"AC");
 R(b+"/Portrait",-77,46,531,531);R(b+"/Portrait/Still",-17,21,i==2?477:457,i==2?387:457);
 Pic(p+"/NameStrip","FMInk",0,-148+nudge,581,113);
 Txt(p+"/Label",-112,-143+nudge,229,72,45,tag,null,35);
 Txt(p+"/Role",110,-143+nudge,220,57,27,paper,null,23);
 Txt(p+"/Index",-231,277+nudge,87,98,48,paper,null,38);
 Pic(p+"/Copy","TourBoard",0,-282+nudge,578,191);
 Txt(p+"/Copy/Sample",0,47,515,54,28,paper,null,20);
 Txt(p+"/Copy/Beat",0,-2,517,51,27,cyan,null,20);
 Txt(p+"/Copy/Overdrive",0,-53,512,53,27,amber,null,20);
 var k=p+"/Mark";
 R(k,0,i==2?18:0,578,713);
 Pic(k+"/Accent","Sulfur",0,-375,536,13);
 Pic(k+"/LiveTag","Sulfur",-112,i==1?384:305,145,56);
 Txt(k+"/LiveTag/Label",0,0,122,53,28,dark,"选中",22);
 Pic(k+"/Strobe","Meter",211,-91,78,22);
 Pic(k+"/Cue","AirPoint",-242,90,78,40);
 F(k).SetAsLastSibling();
 if(i==2){
 Pic(p+"/Locked","FMInk",0,-30,577,135);Pic(p+"/Locked/Keyhole","FMLock",-188,1,121,121);
 Txt(p+"/Locked/Label",47,1,342,91,34,paper,"凌 RIN  /  首次通关解锁",26);F(p+"/Locked").SetAsLastSibling();
 }
 }
 for(int before=0;before<3;before++)for(int after=0;after<3;after++)if(before!=after){
 var c=Make("TrioSwitch"+before+after);float d=.265f;
 for(int i=0;i<3;i++){
 bool was=i==before,now=i==after;var key=artists[i];var b=key+"/Plaque";
 float dir=after>before?1:-1,sign=i==1?-1:1;
 float start=was?1:.85f,end=now?1:.85f;
 
 void Tween(string path,string ch,float on,float off,float pull,float snap){
 float x=was?on:off,z=now?on:off;
 Curve(c,path,ch,0,x,.044f,x+((was||now)?pull:0),.155f,z+(now?snap:0),d,z);}
 Curve(c,key,"x",0,(i-1)*595,d,(i-1)*595);Sc(c,key,0,1,d,1);
 Tween(b,"x",0,0,-dir*14,dir*9);Tween(b,"y",i==2?67:49,i==2?49:31,now?-22:6,9);
 Tween(b,"ry",0,(1-i)*15,dir*18,-dir*6);Tween(b,"rz",0,(1-i)*3,-sign*4,2*sign);
 Tween(b,"a",1,.72f,0,0);Sc(c,b,0,start,.046f,start-(now?.065f:0),.16f,end+(now?.037f:0),d,end);
 Tween(b+"/Print","a",1,.51f,0,0);Tween(b+"/Print","x",100,85,dir*26,-dir*11);
 Tween(b+"/Print","y",127,133,i==1?-19:8,i==0?8:2);
 Tween(b+"/Print","ry",0,0,14*sign,-4*sign);
 Tween(b+"/Deck","y",-137,-137,3,6);Tween(b+"/Deck","rx",0,12,20,-4);
 Tween(b+"/Contact","a",1,.45f,0,0);
 Tween(b+"/Station","rz",0,13,sign*27,-sign*8);
 Tween(b+"/Portrait","x",-99,-87,-dir*(i==2?52:31),i==0?19:i==1?10:34);
 Tween(b+"/Portrait","y",i==2?58:86,i==2?58:87,i==0?-28:i==1?8:-11,i==0?19:i==1?6:2);
 Tween(b+"/Portrait","rz",0,0,i==0?-7:i==1?13:-9,i==0?3:i==1?-6:4);
 Tween(b+"/Portrait","ry",0,0,dir*12,-4*dir);
 Tween(key+"/Copy","a",1,.69f,0,0);Tween(key+"/Label","a",1,.91f,0,0);
 Tween(key+"/Role","a",1,.91f,0,0);Tween(key+"/Index","a",1,.47f,0,0);
 }
 }
 // Rin needs a real performer dial. Do not use the former Back slot or the practice camera fallback.
 var rin=Make("RadioAirCast2","RadioAirCast0");
 Curve(rin,"Body","x",0,-55,.092f,-24,.20f,-55);
 Curve(rin,"Body/Dial","rz",0,66,.13f,-12,.20f,0);
 Make("RadioAirCastLaunch2","RadioAirCastLaunch0");
 foreach(var key in new[]{"AirCastPractice","AirCastEncore","AirCastReset","AirTitleCast","AirPauseCast","AirResultCast","AirConfirmCast"})
 Make("Radio"+key+"2","Radio"+key+"0");
 }
}
