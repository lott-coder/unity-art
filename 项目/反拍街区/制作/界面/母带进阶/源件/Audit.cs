using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public partial class Booth{
 [Serializable] class Stops{public Stop[] rows;}
 [Serializable] class Stop{public string scene,name;public int id,chapter,step,nextA,nextB;}
 static void Verify(){
 var dep=AssetDatabase.GetDependencies(U+"BackbeatUI.prefab",true).ToList();
 var routes=JsonUtility.FromJson<Stops>("{\"rows\":"+File.ReadAllText(dir+"/tbtour.json")+"}").rows;
 var audit=new List<string>();var files=new List<string>();
 foreach(var t in root.GetComponentsInChildren<Transform>(true)){
 Check(t.GetComponents<Component>().All(k=>k),"script "+t.name);
 var set=new HashSet<string>();foreach(Transform child in t)Check(set.Add(child.name),"duplicate "+child.name+" @ "+t.name);}
 foreach(var image in root.GetComponentsInChildren<Image>(true))Check(image.sprite,"sprite "+image.name);
 foreach(var t in root.GetComponentsInChildren<Text>(true)){
 Check(t.font,"font "+t.name);if(t.transform.IsChildOf(F("MasterTree"))||t.transform.IsChildOf(F("MasterSound")))Check(t.font.name=="BackbeatSans","type "+t.name);}
 foreach(var ctrl in root.GetComponentsInChildren<Animator>(true)){
 var r=ctrl.runtimeAnimatorController;if(!r||!r.name.StartsWith("MT"))continue;
 foreach(var c in r.animationClips){
 foreach(var key in AnimationUtility.GetCurveBindings(c)){
 if(key.path!="")Check(ctrl.transform.Find(key.path),"anim "+c.name+" "+key.path);
 }}}
 foreach(var file in Directory.GetFiles(U+"Motion","MT*.anim")){
 var c=C(Path.GetFileNameWithoutExtension(file));dep.AddRange(AssetDatabase.GetDependencies(AssetDatabase.GetAssetPath(c),true));
 audit.Add(c.name+"\t"+c.length+"\t"+AnimationUtility.GetCurveBindings(c).Length+"\t"+AnimationUtility.GetObjectReferenceCurveBindings(c).Length);
 Check(c.frameRate==60&&c.length>0,c.name);}
 foreach(var k in Directory.GetFiles(U+"Art","MT*.png"))Check(dep.Contains(k.Replace('\\','/')),"unreferenced "+k);
 for(int i=1;i<=43;i++){
 string key=i.ToString("00");Check(Resources.Load<Sprite>("Backbeat/UI/Art/Disc"+key)==S("Disc"+key),"missing runtime Disc"+key);if(i>=32)Check(dep.Contains(U+"Art/Disc"+key+".png"),"unreferenced new Disc"+key);
 var c=C("MTProc"+key);var list=AnimationUtility.GetObjectReferenceCurveBindings(c);
 Check(list.Length==2,"curve "+key);
 foreach(var b in list)Check(AnimationUtility.GetObjectReferenceCurve(c,b)[0].value==S("MTStrike"+key),"wrong reference "+key);}
 for(int h=0;h<3;h++){
 var data=talent.Where(k=>k.hero==h).ToList();
 Check(data.Count==15&&data.Count(k=>k.slot=="None")==8&&data.Count(k=>k.kind=="Legacy"&&k.cost1==24)==1,"hero count "+h);
 Check(data.Sum(k=>k.cost1+k.cost2+k.cost3)==2062,"price "+h);
 for(int i=0;i<15;i++){
 string x="MasterTree/"+artists[h]+"/Node"+i;
 Check(F(x+"/Label").GetComponent<Text>().text==data[i].name,"talent "+i);
 Check((i%5!=0)==(bool)root.transform.Find(x+"/Link/On"),"link "+i);
 Check((data[i].slot=="None")== (bool)root.transform.Find(x+"/Pip3"),"pips "+i);}
 foreach(var key in AnimationUtility.GetCurveBindings(C("MTEnter"+artists[h])))Check(F("MasterTree").Find(key.path),"tree ref "+key.path);
 }
 var links=new HashSet<string>();
 foreach(var v in routes.Where(v=>v.id>=15)){
 var p=F("CoastMap/Nodes/"+v.scene);Check(p.Find("Label").GetComponent<Text>().text==v.name,"place "+v.name);
 Check(F("CoastMap/Chapter"+v.chapter).anchoredPosition.x==p.anchoredPosition.x,"column "+v.name);
 foreach(int dest in new[]{v.nextA,v.nextB}.Where(a=>a>=0)){
 var e=v.scene+"_"+routes[dest].scene;links.Add(e);string b="CoastMap/Edges/"+e;
 Check(F(b).gameObject.activeSelf,"missing "+e);
 foreach(string state in new[]{"Taken","Open","Dim","Legal"})Check(F(b+"/"+state+"/Rail").GetComponent<Image>().sprite,"rail "+e);}}
 Check(links.Count==13,"13 edges");foreach(T t in F("CoastMap/Edges"))Check(links.Contains(t.name)==t.gameObject.activeSelf,"wrong edge state "+t.name);
 foreach(string e in legacy)Check(!F("CoastMap/Edges/"+e).gameObject.activeSelf,"old edge "+e);
 void Visit(int id,string path,int count){
 var a=routes[id];path+=(count==0?"":" → ")+a.name;
 if(a.nextA<0){files.Add(path);Check(count==14,"15 stops "+path);return;}
 Visit(a.nextA,path,count+1);if(a.nextB>=0)Visit(a.nextB,path,count+1);}
 Visit(0,"",0);Check(files.Distinct().Count()==32,"32 routes");
 File.WriteAllLines(dir+"/routes.txt",files);File.WriteAllLines(dir+"/motions.tsv",audit.OrderBy(k=>k));
 }
 static void Jam(int n,bool open=true){
 Show("HUD");On("HUD/Boss",false);On("HUD/RivalNotice",false);On("HUD/Charge",false);On("HUD/Timing",false);On("HUD/Practice",false);
 for(int i=1;i<=4;i++)On("HUD/Proc"+i,false);
 On("HUD/Player/RinWeapon",false);On("HUD/Player/HalfCost",false);On("HUD/Player/Headset",false);On("HUD/Player/MioBadge");
 Set("HUD/Player/Name","弥音");Set("HUD/Player/BeatKey","I  返场");Set("HUD/Stage","10  /  日镜花田");
 On("HUD/Ninth");Set("HUD/Ninth/Label",new[]{"九局下半","三垒连杀","星港本垒"}[n]);Set("HUD/Ninth/State",new[]{"34–51","24–38","26–39"}[n]+" 帧     "+(open?"再按 O":"准备中"));
 On("HUD/Ninth/Accent",open);if(open)Play("HUD/Ninth/Accent","MTNinthWindow",.091f);
 }
 static void StudioCase(int h=0){
 Show("MasterStudio");Set("MasterStudio/Tickets","票根  328");
 Set("MasterStudio/Hint","方向键  浏览      J  升级 / 进入成长树      ESC  返回");
 for(int j=0;j<3;j++){string p="MasterStudio/"+new[]{"DriveAlt","BatAlt","RinAlt"}[j];On(p+"/Mark",j==h);if(h==j)Play(p+"/Mark","FMShopCue");}
 }
 static void PracticeCase(){Jam(2);On("HUD/Ninth",false);On("HUD/Practice");On("HUD/Practice/Mastery");On("HUD/Practice/MioTip");On("HUD/Practice/Tip",false);Set("HUD/Practice/Mastery/Label","花火   /   满级      O   星港本垒");Set("HUD/Practice/MioTip","第一拍 14–30 帧 K 挑月     /     第二拍 13–28 帧 J 反打、K 线驱");}
 static void Collection(){
 CrateCase(false);Set("TourCrate/Header","本局唱片   9 张");On("TourCrate/Page",false);On("TourCrate/Next",false);
 Set("TourCrate/Hint","方向键  浏览      ESC  返回");int[] ids={26,27,28,29,32,34,41,42,43};int[] levels={3,2,1,1,3,1,1,1,1};
 for(int j=0;j<9;j++){
 string k="TourCrate/Slot"+(j+1)+"/";var r=disc[ids[j]-1];Icon(k+"Icon",DD(ids[j]));Set(k+"Name",r.name);Set(k+"Tag",r.input);On(k+"Rare",r.rare==1);Set(k+"Mastery/Rank",grade(levels[j]));On(k+"Mastery/Crown",levels[j]==3);On(k+"Mark",j==0);}
 Set("TourCrate/Detail/Name","轮舞");Set("TourCrate/Detail/Input","长刀 LU");Set("TourCrate/Detail/Effect",disc[25].effect);
 Set("TourCrate/Detail/Mastery/Label","装片 14 次     /     满级     "+press[25].master+"    ·    双层轮刃");}
 static void All(){
 Verify();
 foreach(var pair in new[]{(1280,720),(1920,1080),(1024,768),(1280,800),(2560,1080)}){
 Size(pair.Item1,pair.Item2);bool save=pair.Item1==1920;string k=pair.Item1+"x"+pair.Item2+"-";
 void Shot(string n,bool always=false){Frame(k+n,true,save||always);}
 StudioCase(1);Shot("工坊");
 TreeCase(0,14,1);Shot("阿拍前置",true);
 TreeCase(1,12,2);Shot("弥音装配");
 TreeCase(2,1,0);Shot("凌预览");TreeCase(2,14,3);Shot("凌终场",true);
 TreeCase(0,5,3);Shot("数值满级");TreeCase(1,3,1);Shot("学习替招");TreeCase(1,14,4);Shot("已恢复原招");TreeCase(0,1,5);Shot("继承倒钩");
 SoundCase(26,3);Shot("试音轮舞",true);SoundCase(32,2);Shot("试音蓄锋");
 CastCase();Shot("选人六槽");MoveCase();Shot("查招六槽");
 DraftCase();Shot("三种升阶",true);AcquireCase();Shot("唱片落针");
 CrateCase(false);Shot("收藏第一页");CrateCase(true);Shot("收藏第十四盘");Collection();Shot("去重收藏",true);
 CoastCase(false);Shot("潮鸣水剧场",true);CoastCase(true);Shot("引雷云台",true);
 HistoryCase();Shot("履历十五站",true);HistoryCase(false);Shot("履历失利");
 for(int h=0;h<3;h++){Jam(h);Shot("弥音再按"+h);}
 PracticeCase();Shot("试音实战栏");On("HUD/Practice",false);On("HUD/Ninth",false);
 HudCase(26,.14f,false);Shot("四槽触发",true);HudCase(32,.13f,true);Shot("翼幕");
 On("HUD/Charge/Full");Play("HUD/Charge/Full","MTFull",.12f);F("HUD/Charge/Fill").GetComponent<Image>().fillAmount=1;
 Set("HUD/Charge/State","蓄锋   32 / 32   松开 U");Shot("蓄力已满");On("HUD/Charge/Full",false);
 for(int j=0;j<4;j++){HudCase(32,.13f,false,j);On("HUD/Charge",false);Shot("新敌"+j);}
 }
 Size(1280,720);
 for(int h=0;h<3;h++)for(int i=0;i<15;i++){TreeCase(h,i,h==2&&i==1?0:2);Frame("Node"+artists[h]+i,true,i==1||i==14||i==11);}
 for(int i=1;i<=43;i++){
 for(int lv=1;lv<=3;lv++){SoundCase(i,lv);Frame("sound"+i+"-"+lv,true,lv==3);}
 DraftCase(new[]{i,i%43+1,(i+1)%43+1});Frame("Offer"+i,true,false);
 for(int j=0;j<3;j++){HudCase(i,new[]{.06f,.14f,.33f}[j]);Frame("strike"+i+"-"+j,true,j==1);}
 }
 }
 public static void Validate(){Open();All();Close();}
 public static void Complete(){Build();Validate();}
}
