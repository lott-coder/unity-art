using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
public static partial class Studio {
 static readonly string[] AirTItems={"Continue","Start","Map","Moves","Quit"},AirPItems={"Resume","Map","Moves","Records","Restart","Title"},AirRItems={"Restart","Map","Records","Title"};
 static readonly string[] AirTKeys={"RadioAirTitleContinue","RadioTitle0","RadioAirTitleMap","RadioTitle1","RadioTitle2"},AirPKeys={"RadioPause0","RadioAirPauseMap","RadioPause1","RadioPause2","RadioPause3","RadioPause4"},AirRKeys={"RadioResult0","RadioAirResultMap","RadioAirResultCrate","RadioResult1"};
 static Sprite DeckArt => F("Relay/Body/Disc").GetComponent<Image>().sprite;
 static void AirDeck(string key,float t,string art=null){Enable("Relay");Enable("TourRelay",false);if(art!=null)F("Relay/Body/Disc").GetComponent<Image>().sprite=S(art);Play(key,"Relay",t);}
 static void AirMark(string p,float t){var go=F(p+"/Mark").gameObject;var a=go.GetComponent<Animator>();if(a&&a.runtimeAnimatorController){var track=a.runtimeAnimatorController.animationClips[0];track.SampleAnimation(go,Mathf.Min(t,track.length));}}
 static void AirRow(string p,int sel,string[] items,float t){var labels=items.Select(n=>p+"/"+n).ToArray();MarkTour(labels[sel],labels);AirMark(labels[sel],t);}
 static void AirTitleProof(int i,bool save,float t=2,float intro=2){
   TourTitleProof(save);Play("Intro","Title",intro);Play("TitleIdle","Title",t%6);Play("AirPublicNavIntro","Title/TourNav",intro);AirRow("Title/TourNav",i,AirTItems,t);AirDeck(intro<1.46f?"RadioIntro":AirTKeys[i],intro<1.46f?intro:t);
 }
 static void AirPauseProof(int i,float t=2){TourPauseProof();AirRow("Pause/TourNav",i,AirPItems,t);AirDeck(AirPKeys[i],t,"Disc04");}
 static void AirResultProof(bool win,int i,float t=2){
   TourSettle(win,t);string[] track={"街口热身","涂鸦后巷","天台混战","电台总控",win?"霓潮码头":"霓虹高架",win?"冷库球场":"镜幕影棚",win?"泄洪音闸":"云上棱塔","汇流广场","天穹总台"};
   for(int j=1;j<=9;j++){Enable("TourResult/History/Stop"+j,win||j<=7);Txt("TourResult/History/Stop"+j+"/Label",j.ToString("00")+"   "+track[j-1]);}
   Txt("TourResult/History/Verdict",win?"静默 ZERO 已败 · 全城复播":"断播于  云上棱塔 · 折光 PRISM");Txt("TourResult/History/Records",win?"本局唱片    双采样 / 跨轨 / 回场券 / 滑垒 / 返调 / 放大器 / 余响 / 返场秀 / 街垒":"本局唱片    过载 / 跨轨 / 升调 / 放大器 / 破音 / 余响 / 街垒");
   Txt("TourResult/History/Progress",win?"地点  9 / 9    ·    唱片  9 / 9":"地点  6 / 9    ·    唱片  7 / 9");
   AirRow("TourResult",i,AirRItems,t);AirDeck(AirRKeys[i],t);
 }
 static void AirCastProof(int n,float t=2,float arrival=2){
   CastProofReel(n==1,arrival,t);if(n==2){Enable("Cast/Back/Mark");Enable("Cast/Apai/Mark",false);Enable("Cast/Mio/Mark",false);}
   AirDeck("RadioAirCast"+n,t,n==1?"TourBat":"TourPhones");
 }
 static void AirDraftProof(int i,float t=2){
   TourRareProof();for(int j=1;j<=3;j++)Enable("Draft/Card"+j+"/Mark",i+1==j);
   Play("Focus","Draft/Card"+(i+1),t);AirMark("Draft/Card"+(i+1),t);AirDeck("RadioDraft"+i,t,F("Draft/Card"+(i+1)+"/Icon").GetComponent<Image>().sprite.name);
 }
 static void AirMapProof(bool sky,bool route=true,float layer=2,float local=2){
   string site=sky?"Viaduct":"Pier";AirMapData(route?site:"Street",route?"Route":"Preview",sky,local);
   Play(route?(sky?"AirCityFromForkB":"AirCityFromForkA"):"AirCityFromMenu","CityMap",layer);
   AirDeck(route?"RadioRoute"+(sky?1:0):"RadioAirCity0",local,route?"Disc20":null);
 }
 static void AirManualProof(bool pause,bool crate,bool m=false){
   string p=crate?"TourCrate":"TourMoves";Page(p);Enable(p+"/Back/Mark");AirMark(p+"/Back",2);
   if(!crate){Enable(p+"/ApaiPanel",!m);Enable(p+"/MioPanel",m);Enable(p+"/Apai/Mark",false);Enable(p+"/Mio/Mark",false);}
   AirDeck(crate?"RadioCollection0":"RadioMoves0",2,crate?"Disc04":null);
 }
 static void NativeCover(string wipe,string radio,float t,string art=null){Enable("Wipe");Play(wipe,"Wipe",t);AirDeck(radio,t,art);}
 static void AirCastDeal(bool m,float x){
   const float pre=.23f;float t=x-pre;
   if(t<.75f)AirCastProof(m?1:0,x);else AirDraftProof(0);
   if(t<0)AirDeck("RadioAirCastLaunch"+(m?1:0),x,m?"TourBat":"TourPhones");else NativeCover("Launch","RadioLaunch",t,F("Draft/Card1/Icon").GetComponent<Image>().sprite.name);
 }
 static void AirRouteDeal(int slot,bool sky,float x){
   if(x<.32f)AirDraftProof(slot);else AirMapProof(sky,true,x-.32f);
   var art=F("Draft/Card"+(slot+1)+"/Icon").GetComponent<Image>().sprite;
   if(x>=.32f)F("CityMap/Pending/Icon").GetComponent<Image>().sprite=art;
   NativeCover("Fork","RadioFork"+slot+(sky?"B":""),x,art.name);
 }
 static void AirCityDeal(float x){
   const float handoff=.32f;
   if(x<handoff)AirTitleProof(2,true);else AirMapProof(false,false,x-handoff);
   AirDeck("RadioAirTitleCity",x);
 }
 static void AirCastEntry(bool m,float x){
   const float handoff=.29f;
   if(x<handoff)AirTitleProof(1,false);else AirCastProof(m?1:0,x,x-handoff);
   AirDeck("RadioAirTitleCast"+(m?1:0),x,m?"TourBat":"TourPhones");
 }
 static void AirDetailDeal(bool pause,bool crate,float x){
   if(x<.3f){if(pause)AirPauseProof(crate?3:2);else AirTitleProof(3,false);}else AirManualProof(pause,crate);
   NativeCover("Turn",crate?"RadioCrate":pause?"RadioGuide":"RadioManual",x,crate?"Disc04":null);
 }
 static float AirAlpha(string p)=>F(p).GetComponent<CanvasGroup>().alpha;
 public static void VerifyPublicShow(){
   OpenProof();int bindings=0,rev=0,checks=0,focus=0,edges=0;
   foreach(var loc in Directory.GetFiles(U+"Motion","*Air*.anim")){
     var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(loc.Replace('\\','/'));string p=a.name.StartsWith("Radio")?"Relay":a.name.StartsWith("AirCity")?"CityMap":a.name.StartsWith("AirSignal")?"CityMap/Signals/"+a.name.Substring(9):"Title/TourNav";
     foreach(var b in AnimationUtility.GetCurveBindings(a)){var t=F(p+"/"+b.path);Check(t&&t.GetComponent(b.type),a.name+" invalid "+b.path+" "+b.propertyName);bindings++;}
   }
   foreach(var sz in new[]{(1920,1080),(1280,720),(1024,768),(1280,800),(1680,720)}){
     Size(sz.Item1,sz.Item2);bool frame=sz.Item1==1280&&sz.Item2==720;
     for(int i=0;i<5;i++){
       AirTitleProof(i,true);var snap=Snap();foreach(int j in new[]{(i+1)%5,(i+4)%5,(i+2)%5}){AirTitleProof(j,true,.032f);Check(AirTItems.Count(n=>F("Title/TourNav/"+n+"/Mark").gameObject.activeSelf)==1,"title focused more than one");focus++;}
       AirTitleProof(i,true);Equivalent("title "+i,snap);Frame(frame?"标题-"+i:null);
     }
     for(int i=0;i<6;i++){AirPauseProof((i+5)%6,.032f);AirPauseProof(i);Check(AirPItems.Count(n=>F("Pause/TourNav/"+n+"/Mark").gameObject.activeSelf)==1,"pause focus");focus++;Frame(frame?"暂停-"+i:null);}
     foreach(bool m in new[]{false,true}){
       AirCastProof(m?1:0);Frame(frame?(m?"弥音接麦":"阿拍接麦"):null);
       float handoff=.23f+.75f;
       foreach(float p in new[]{.22f,.23f,.26f,.52f,handoff-.015f,handoff,handoff+.015f,1.42f,1.73f}){
         AirCastDeal(m,p);var snap=Snap();AirCastDeal(m,p+.046f);AirCastDeal(m,p-.022f);AirCastDeal(m,p);Equivalent("Cast first disc "+p,snap);rev++;
         Check(F("Relay").gameObject.activeInHierarchy&&AirAlpha("Relay/Body/Base")>.99f,"Cast lost deck "+p);
         if(Mathf.Abs(p-handoff)<.02f)Check(AirAlpha("Wipe/Curtain")>.99f,"Cast cover "+p);checks++;
       }
       AirCastProof(m?1:0);var a=Snap();AirCastDeal(m,0);Equivalent("Cast pickup "+m,a);
       AirDeck("RadioTitle0",2);var b=Snap();AirDeck("RadioAirCastLaunch"+(m?1:0),.23f);Equivalent("exact launch entry",b);
       AirDraftProof(0);var dock=Snap();AirDeck("RadioLaunch",1.5f);Equivalent("exact launch arrival",dock);
       AirMapProof(m);Frame(frame?(m?"天际线-落稳":"潮汐线-落稳"):null);
       foreach(var site in SevenSites){Check(F("CityMap/Nodes/"+site).GetComponent<Button>(),"route node "+site);edges++;}
       foreach(var link in SevenLinks){Check(F("CityMap/Edges/"+SevenSites[link.a]+"_"+SevenSites[link.b]),"route edge "+link);edges++;}
       for(int i=0;i<3;i++){
         foreach(float p in new[]{0f,.12f,.31f,.32f,.33f,.45f,.53f,.64f,.73f,.90f}){
           AirRouteDeal(i,m,p);var snap=Snap();float old=AirAlpha("Wipe/Curtain");bool map=p>=.32f;
           Check((DeckArt&&DeckArt==F("Draft/Card"+(i+1)+"/Icon").GetComponent<Image>().sprite)&&AirAlpha("Relay/Body/Disc")>.99f,"Fork swapped disc "+p);
           Check(!F("Acquire").gameObject.activeSelf,"Fork falsely acquired");
           if(p>=.31f&&p<=.33f)Check(old>.99f,"Fork cover "+p);
           if(map){var node=F("CityMap/Nodes");Check(node.localPosition.sqrMagnitude<.001f&&Quaternion.Angle(node.localRotation,Quaternion.identity)<.02f,"nodes moved");}
           AirRouteDeal(i,m,1);AirRouteDeal(i,m,.20f);AirRouteDeal(i,m,p);Equivalent("city reverse "+i+"/"+p,snap);rev++;checks+=4;
         }
         AirMapProof(m);var finish=Snap();AirRouteDeal(i,m,.90f);Equivalent("original fork dock",finish);
       }
     }
     AirMapData("Sluice","Inspect",false,2);Frame(frame?"第05关-泄洪音闸":null); AirMapData("Spire","Inspect",true,2);Frame(frame?"第05关-云上棱塔":null);
     AirMapData("Zero","History",false,2);Frame(frame?"七关-九站复盘":null);
     Check(F("CityMap/Edges").Cast<Transform>().Count(x=>x.gameObject.activeSelf)==18,"wrong visible edges"); Check(SevenWalks(),"graph: need eight nine-site routes, all with a lane boss before Confluence");
     AirManualProof(true,false);Frame(frame?"三版翻页接招式":null);AirManualProof(true,true);Frame(frame?"三版翻页接唱片":null);
     Enable("TourCrate/Slot9");Txt("TourCrate/Detail/Name","街垒");Txt("TourCrate/Detail/Input","横飞撞击");Txt("TourCrate/Detail/Effect","撞飞后另起一记近距冲击。");AirRow("TourCrate",9,new[]{"Back"}.Concat(Enumerable.Range(1,9).Select(i=>"Slot"+i)).ToArray(),2);AirDeck("RadioAirCrate9",2,"Disc21");Frame(frame?"九张唱片":null);
     AirResultProof(true,0);Frame(frame?"复播-压印":null);AirResultProof(false,3);Frame(frame?"断播-压印":null);
     foreach(bool won in new[]{true,false}){
       AirResultProof(won,0,.61f);Check(F("TourResult/AirPrintVictory").gameObject.activeSelf==won&&F("TourResult/Defeat").gameObject.activeSelf!=won,"print branch "+won);
     }
   }
   if(Directory.Exists(output))File.WriteAllLines(Path.Combine(output,"回读.txt"),report.Concat(new[]{"Five formats. "+focus+" fast focus samples; "+rev+" reverse pose comparisons; "+checks+" cover and continuity checks; "+edges+" node/edge reads; "+bindings+" added animation bindings; "+rays+" button rays; "+fields+" fields.","Isolated art readback with fixture data. No retail input, performance or sound validation.","Failures "+report.Count(x=>x.StartsWith("FAIL"))}));
   CloseProof();var fails=report.Count(x=>x.StartsWith("FAIL"));if(fails>0)throw new Exception("AIR PROOF: "+fails);Debug.Log("AIR PROOF COMPLETE");
 }
 static void AirFilmLabel(string id,List<string> notes){notes.Add($"{tourFrame/30f:F2} s  {id}");}
 public static void FilmPublicShow(){
   OpenProof();Size(1280,720);tourFrame=0;var n=new List<string>();
   AirFilmLabel("原 Intro + RadioIntro / 新菜单行接同节奏",n);TourShot(2.0f,t=>AirTitleProof(1,false,t,t));
   AirFilmLabel("三版招式、收台、开播焦点 + 新地图项",n);
   TourShot(.29f,t=>AirTitleProof(3,false,t));TourShot(.22f,t=>AirTitleProof(4,false,t));TourShot(.25f,t=>AirTitleProof(2,false,t));TourShot(.45f,t=>AirTitleProof(1,false,t));
   AirFilmLabel("原 Turn + RadioManual，返回倒采",n);TourShot(.63f,t=>AirDetailDeal(false,false,t));TourShot(.43f,t=>AirManualProof(false,false));TourShot(.63f,t=>AirDetailDeal(false,false,.60f-t));
   AirFilmLabel("新增选人，从同一 Relay 接麦",n);TourShot(.56f,t=>AirCastEntry(false,t));TourShot(.81f,t=>AirCastProof(0,t+.32f,t+.26f));
   TourShot(.61f,t=>{AirCastProof(1,t);Play("ReelSwitchMio","Cast",t);});
   AirFilmLabel("选人收势 → 原 1.50 秒 Launch，未裁短",n);TourShot(1.77f,t=>AirCastDeal(true,t));
   AirFilmLabel("三版选片焦点 / 稀有盘 / 暂选",n);TourShot(.20f,t=>AirDraftProof(0,t));TourShot(.19f,t=>AirDraftProof(2,t));TourShot(.59f,t=>AirDraftProof(1,t));
   AirFilmLabel("原 Fork 翻出路标，接城市拓展",n);TourShot(.93f,t=>AirRouteDeal(1,false,t));TourShot(.51f,t=>AirMapProof(false,true,2,t+.51f));TourShot(.61f,t=>AirMapProof(true,true,2,t));
   AirFilmLabel("同盘回原卡。再展示过半才折回",n);TourShot(.93f,t=>AirRouteDeal(1,true,.90f-t));TourShot(.36f,t=>AirDraftProof(1));TourShot(.64f,t=>AirRouteDeal(1,false,t));TourShot(.64f,t=>AirRouteDeal(1,false,.62f-t));
   TourShot(.92f,t=>AirRouteDeal(1,false,t));TourShot(.30f,t=>AirMapProof(false));
   AirFilmLabel("第五关双线各一座拦路首领，汇流前必经其一",n);
   TourShot(.90f,t=>AirMapData("Sluice","Inspect",false,t));TourShot(.90f,t=>AirMapData("Spire","Inspect",true,t));
   AirFilmLabel("原 Install / 真确认后独立落针",n);TourShot(1.32f,t=>{TourInstalledProof();Play("Install","Acquire",t);});
   AirFilmLabel("原暂停五项响应 + 新地图选项。原 Turn / Guide、Crate",n);
   foreach(int i in new[]{0,1,2,4,5,2}){int j=i;TourShot(.27f,t=>AirPauseProof(j,t));}
   TourShot(.63f,t=>AirDetailDeal(true,false,t));TourShot(.51f,t=>AirManualProof(true,false));TourShot(.63f,t=>AirDetailDeal(true,false,.60f-t));
   TourShot(.32f,t=>AirPauseProof(3,t));TourShot(.63f,t=>AirDetailDeal(true,true,t));TourShot(.49f,t=>AirManualProof(true,true));TourShot(.63f,t=>AirDetailDeal(true,true,.60f-t));
   AirFilmLabel("三版 PressWin/Issue 原曲线压印，扩展九地点",n);
   TourShot(1.86f,t=>AirResultProof(true,0,t));TourShot(.31f,t=>AirResultProof(true,3));
   AirFilmLabel("三版 Travel + RadioReturn 回到封面",n);
   TourShot(.67f,t=>{if(t<.32f)AirResultProof(true,3);else AirTitleProof(1,true);NativeCover("Travel","RadioReturn",t);});
   AirFilmLabel("从常驻电台进地图全览",n);TourShot(.31f,t=>AirTitleProof(2,true,t));TourShot(.73f,t=>AirCityDeal(t));TourShot(.63f,t=>AirMapProof(false,false));
   AirFilmLabel("结束。全部为同版 Unity 独立排演，静音，程序接线待联调",n);File.WriteAllLines(Path.Combine(output,"排片.txt"),n);CloseProof();Debug.Log("AIR FILM "+tourFrame+" frames");
 }
}




