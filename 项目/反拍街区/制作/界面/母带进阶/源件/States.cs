using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public partial class Booth{
 static string DD(int id)=>"Disc"+id.ToString("00");
 static string bonus(Row t)=>t.energyPct>0?"主动回能 +"+t.energyPct+"%":t.hp>0?"生命上限 +"+t.hp:"重击 +"+t.heavyPct+"%";
 static string rank(int lv)=>new[]{"新盘 → 1 级","1 → 2 级","2 → 满级"}[lv-1];
 static string grade(int lv)=>new[]{"1 级","2 级","满级"}[lv-1];
 static void SoundCase(int id,int lv,float time=1,bool fwd=true){
 Show("MasterSound");const string p="MasterSound/";var d=disc[id-1];var g=press[id-1];int h=id==38||id==39||id==40||id==25?1:id>=26&&id<=34?2:id>=35&&id<=37?0:d.hero<0?0:d.hero;
 Set(p+"Hero",players[h]);Set(p+"Equipped","O   "+talent[h*15+14].name);Dye(p+"Hero",colors[h]);Dye(p+"Stain",colors[h]);
 Set(p+"Name",g.name);Set(p+"Input",d.input);Set(p+"Effect",d.effect);Icon(p+"Icon",DD(id));
 Set(p+"Level1/Info",d.proc+"   /   "+bonus(d));Set(p+"Level2/Info",g.upgrade);Set(p+"Level3/Info",g.master+"\n"+g.finisher);
 Icon(p+"Level3/Strike","MTStrike"+id.ToString("00"));
 for(int i=1;i<=3;i++){string q=p+"Level"+i;On(q+"/Mark",lv==i);Dye(q+"/Label",lv==i?dark:paper);if(lv==i)Play(q+"/Mark","MTListen",time);}
 Play("MasterSound",fwd?"MTSpinNext":"MTSpinBack",time);}
 static void DraftCase(int[] ids=null,int focus=3,float time=1){
 Show("Draft");Set("Draft/Status","第 9 次装片    /    重复选取可升级");Set("Draft/Header","选择下一张");Set("Draft/Boost","全伤害   +72%");Set("Draft/Level","LV 9");
 for(int i=1;i<=3;i++){
 string p="Draft/Card"+i;int id=(ids??new[]{32,27,26})[i-1];var d=disc[id-1];var g=press[id-1];
 On(p+"/Mark",i==focus);if(i==focus)Play(p,"Focus",time);
 else Play(p,"Focus",0);
 Icon(p+"/Icon",DD(id));Set(p+"/Index",id.ToString("00"));Set(p+"/Label",id.ToString("00"));Set(p+"/Name",d.name);Set(p+"/Tag",d.input);Set(p+"/Description",d.effect);
 Set(p+"/Bonus",i==1?bonus(d):i==2?"本次升至二级":"本次升至满级");On(p+"/Rare",d.rare==1);
 On(p+"/Mastery");Set(p+"/Mastery/Rank",rank(i));On(p+"/Mastery/Crown",i==3);
 Set(p+"/Mastery/Change",i==1?"下级  "+g.upgrade:i==2?g.upgrade:g.master);
 if(i==3)Set(p+"/Bonus","触发   "+g.finisher);}}
 static void AcquireCase(float time=2){
 Show("Acquire");Play("Acquire","Install",time);
 Set("Acquire/Cap","B B     /     唱 片 升 阶");Set("Acquire/Name","轮舞");Icon("Acquire/Icon",DD(26));Set("Acquire/Tag","刀  LU");Set("Acquire/Description",disc[25].effect);
 Set("Acquire/Before","LV 9");Set("Acquire/Level","LV 10");Set("Acquire/Damage","+72%");Set("Acquire/Bonus","双层轮刃");
 On("Acquire/Mastery");On("Acquire/Mastery/Crown");Set("Acquire/Mastery/Change",press[25].master);Play("Acquire/Mastery","MTUpgrade",Mathf.Max(0,time-.43f));}
 static void CrateCase(bool last=true){
 Show("TourCrate");string p="TourCrate/";Set(p+"Header","本局唱片   14 张");Set(p+"Hint","方向键  浏览        TAB  翻页        ESC  返回");
 R(p+"Hint",-100,-457,710,60);On(p+"Previous",last);On(p+"Next",!last);On(p+"Page");Set(p+"Page",last?"2 / 2":"1 / 2");
 int[] ids={4,5,6,7,9,18,19,20,21,27,28,32,41,43};
 for(int i=0;i<14;i++){
 string k=p+"Slot"+(i+1)+"/";On(k.TrimEnd('/'),last?i>=9:i<9);
 On(k+"Mark",last?i==13:i==8);int n=ids[i];var d=disc[n-1];Icon(k+"Icon",DD(n));Set(k+"Name",d.name);Set(k+"Tag",d.input);On(k+"Rare",d.rare==1);
 On(k+"Mastery");On(k+"Mastery/Crown",false);Set(k+"Mastery/Rank","1 级");}
 int at=last?42:20;var o=disc[at];Set(p+"Detail/Name",o.name);Set(p+"Detail/Input",o.input);Set(p+"Detail/Effect",o.effect);
 Set(p+"Detail/Stats","LV 15       生命 180 / 196       全伤害 +120%       回能 +46%       U 总增伤 +96%");
 On(p+"Detail/Mastery");Set(p+"Detail/Mastery/Label","装片 14 次       /       下级  "+press[at].upgrade+"       /       满级  "+press[at].finisher);}
 static void CoastCase(bool sky,float time=1.15f,bool route=true){
 Show("CoastMap");const string g="CoastMap/";Play("CoastMap","CoastArrival",time);
 if(!root.transform.Find(g+"Pending"))Copy("CityMap/Pending",g+"Pending");
 F(g+"Pending").anchoredPosition=new Vector2(657,425);F(g+"Serial").anchoredPosition=new Vector2(270,430);On(g+"Pending");On(g+"Pending/Fallback",!route);On(g+"Mode",false);
 foreach(string m in new[]{"Icon","Name","State","Mastery"})On(g+"Pending/"+m,route);
 Icon(g+"Pending/Icon",DD(sky?38:32));Set(g+"Pending/Name",sky?"花火":"蓄锋");Set(g+"Pending/Mastery/Rank","2 → 3");
 string target=sky?"StormDeck":"TideHall";string path=sky?"Sunpier Ridge Bloom StormDeck":"Sunpier Market Sail TideHall";
 var travel=path.Split(' ');
 for(int i=0;i<2;i++)On(g+"Spotlight/"+coast[9+i],i==(sky?1:0));On(g+"Legend",false);
 Play(g+"Spotlight/"+target,"MTVenue",time);
 foreach(string k in coast){
 string n=g+"Nodes/"+k;bool sel=target==k;
 On(n+"/Mark",sel);if(sel)Play(n+"/Mark","FMBeacon",time);
 Set(n+"/State/Label",sel?"▷ 可选出口":k==travel[2]?"◎ 现在":travel.Contains(k)?"✓ 已走":"· 未到");
 Dye(n+"/State/Label",sel?cyan:travel.Contains(k)?lime:paper);}
 foreach(T r in F(g+"Edges")){
 bool taken=path.Contains(r.name.Replace('_',' '));
 string key=taken?(r.name.EndsWith(target)?"Legal":"Taken"):"Dim";
 foreach(T side in r)side.gameObject.SetActive(side.name==key);}
 Set(g+"Detail/State","▷ 可选出口    ·    第 11 关");Set(g+"Detail/Name",sky?"引雷云台":"潮鸣水剧场");
 Set(g+"Detail/Tactic",sky?"霆翼 VOLT    ·    让开俯冲与雷柱，展开翼幕时靠近他。":"鲸弦 LYRA    ·    换排让开水弦，离开涡心，看鲸尾再跳。");
 Set(g+"Detail/Next",sky?"来路  日镜花田     /     出口  追日大道":"来路  彩帆船坞     /     出口  追日大道");}
 static void HistoryCase(bool win=true,float t=2){
 Show("TourResult");Play("TourResult",win?"TourResultWin":"TourResultLoss",t);
 On("TourResult/AirPrintVictory",win);On("TourResult/Defeat",!win);const string p="TourResult/History/";
 Set(p+"Artist","凌 RIN    /    逐日海岸");Set(p+"Verdict",win?"终章  /  日冕剧场击败日轮":"终章  /  止步日冕剧场");
 F(p+"Page").anchoredPosition=new Vector2(350,-241);On(p+"ReleaseSummary");Set(p+"ReleaseSummary",win?"难度 4   ·   获得 262 票根   ·   解锁难度 5":"难度 4   ·   获得 168 票根   ·   本次无新解锁");On(p+"Page");Set(p+"Page","2 / 2");
 string[] names={"朝阳栈桥","盐风市集","彩帆船坞","潮鸣水剧场","追日大道","日冕剧场"};
 for(int j=1;j<=15;j++){string k=p+"Stop"+j;On(k,j>9);if(j>9)Set(k+"/Label",j+"   "+names[j-10]);}
 Set(p+"Records","轮舞 3    /    扫街 2    /    蓄锋 3    /    续航 1");Set(p+"Progress",win?"已走 15 / 15 站    ·    装片 14 次    ·    持有 9 张":"已过 14 / 15 站    ·    装片 14 次    ·    持有 9 张");}
 static void CastCase(){
 Show("Cast");On("Cast/Rin");On("Cast/Rin/Locked",false);Play("Cast","TrioSwitch12");
 for(int h=0;h<3;h++){string p="Cast/"+artists[h];On(p+"/Mark",h==2);
 On(p+"/Copy/Loadout");Set(p+"/Copy/Overdrive","O   "+talent[15*h+14].name+"   /   全屏");
 Set(p+"/Copy/Loadout",string.Join("  ·  ",equip.Take(5).Select(i=>talent[15*h+i].name)));Dye(p+"/Copy/Loadout",colors[h]);}}
 static void MoveCase(){
 Show("TourMoves");On("TourMoves/Loadout");Set("TourMoves/ApaiPanel/Row7/Keys","O  万象分轨");Set("TourMoves/ApaiPanel/Row7/Name","分身横切全屏，倒立踩盘收尾");Set("TourMoves/ApaiPanel/Row2/Name","撑地挑空、倒钩、裂轨");Set("TourMoves/ApaiPanel/Row2/Usage","倒钩可跳追，裂轨破防后斜踢。");Set("TourMoves/Loadout/Label","已装    JKK 倒钩      LJ 钻拍      KJK 裂轨      地 U 拔山      空 U 流陨      O 万象分轨");}
 static void HudCase(int id=26,float time=.14f,bool sky=false,int foe=-1){
 Show("HUD");
 On("HUD/Boss",foe<0);On("HUD/RivalNotice",foe>=0);On("HUD/RivalNotice/Cue");On("HUD/RivalNotice/Dodge");
 if(foe>=0){string x="HUD/ReleaseEnemyBank/"+new[]{"Ink","Axle","Baffle","Kite"}[foe];foreach(string z in new[]{"Name","Kind","Dodge"})Set("HUD/RivalNotice/"+z,F(x+"/"+z).GetComponent<Text>().text);}
 On("HUD/Player/RinWeapon");On("HUD/Player/HalfCost");On("HUD/Player/Headset",false);On("HUD/Player/RinWeapon/Blade");On("HUD/Player/RinWeapon/Gun",false);
 Set("HUD/Player/Name","凌");Set("HUD/Player/BeatKey","I 换武 ×4");Set("HUD/Stage",foe>=0?(foe<2?"02    /   涂鸦后巷":"09    /   盐风市集"):sky?"11    /   引雷云台":"11    /   潮鸣水剧场");Set("HUD/Boss/Name",sky?"霆翼   VOLT":"鲸弦   LYRA");
 string b="HUD/Boss/Warning";On(b);On(b+"/TideHall",!sky);On(b+"/StormDeck",sky);Set(b+"/Label",sky?"翼幕   /   靠近霆翼，跳跃无效":"鲸跃   /   跳过地面低浪");Play(b,"MTAlert",time);
 On("HUD/Charge");Set("HUD/Charge/State","蓄锋     24 / 32");F("HUD/Charge/Fill").GetComponent<Image>().fillAmount=.75f;
 for(int j=0;j<4;j++){
 int x=(id+j-1)%43+1;var d=disc[x-1];string p="HUD/Proc"+(j+1);On(p);Icon(p+"/Icon",DD(x));Set(p+"/Name",d.name);
 Set(p+"/State",d.proc);On(p+"/Mastery");On(p+"/Mastery/Crown");Play(p+"/Mastery/Crown","MTProc"+x.ToString("00"),time);
 Check(F(p+"/Mastery/Crown/Glyph").GetComponent<Image>().sprite.name=="MTStrike"+x.ToString("00"),"wrong glyph "+x);}
 }
 public static void Inspect(){Open();
 TreeCase(1,12,2);Frame("tree");SoundCase(26,3);Frame("sound");DraftCase();Frame("draft");AcquireCase();Frame("acquire");CrateCase();Frame("crate");CoastCase(false);Frame("coast");CoastCase(true);Frame("cloud");HistoryCase();Frame("history");HudCase();Frame("hud");HudCase(32,.12f,true,2);Frame("enemy");CastCase();Frame("cast");MoveCase();Frame("moves");Close();}
}
