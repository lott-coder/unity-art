using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public static partial class Studio{
 static string[] roads={"Launch Title 0 Draft 0 Launch","Manual Title 1 Moves 0 Turn","Guide Pause 1 Moves 0 Turn","Crate Pause 2 Collection 0 Turn","Fork0 Draft 0 Route 0 Fork","Fork1 Draft 1 Route 0 Fork","Fork2 Draft 2 Route 0 Fork","Fork0B Draft 0 Route 1 Fork","Fork1B Draft 1 Route 1 Fork","Fork2B Draft 2 Route 1 Fork","Encore Result 0 Draft 0 Travel","Return Result 1 Title 0 Travel","Reset Pause 3 Draft 0 Travel","Retune Pause 4 Title 0 Travel"};
 static void Pin(string page,int i,float t){
  var obj=F(page+"/"+KeysOf(page)[i]+"/Mark");var ani=obj.GetComponent<Animator>();
  if(!ani){Check(false,"No animator at "+page+i);return;}
  var cl=ani.runtimeAnimatorController.animationClips[0];cl.SampleAnimation(obj.gameObject,Mathf.Min(t,cl.length));
 }
 static void SetRadioPage(string page,int i){Radio(page,i,2,true);Pin(page,i,2);}
 static void RelayData(){
  data=File.ReadAllLines(Path.Combine(scratch,"records.txt")).Select(s=>s.Split('|')).ToArray();
  for(int i=1;i<=3;i++)Detail("Draft/Card"+i,new[]{1,4,8}[i-1]);
  for(int i=1;i<=4;i++){Detail("Collection/Slot"+i,new[]{1,4,8,2}[i-1]);Detail("Result/Slot"+i,new[]{1,4,8,2}[i-1]);}
  foreach(string p in new[]{"Collection","Pause"})foreach(var kv in new[]{("Level","LV 4"),("HP","132 / 156"),("Damage","+32%"),("Energy","+40%"),("Heavy","+52%")})Txt(p+"/Stats/"+kv.Item1,kv.Item2);
  Txt("Result/Route","街口热身  →  深夜站台  →  天台混战  →  电台总控");
 }
 static float[] Snap(){
  var data=new List<float>();foreach(var tr in F("Relay").GetComponentsInChildren<T>(true)){
   var p=tr.anchoredPosition;var s=tr.localScale;var a=tr.localRotation;var cg=tr.GetComponent<CanvasGroup>();
   data.AddRange(new[]{p.x,p.y,s.x,s.y,a.x,a.y,a.z,a.w,cg?cg.alpha:1});
  }return data.ToArray();
 }
 static void Equivalent(string name,float[] expected){
  float max=Snap().Zip(expected,(a,b)=>Mathf.Abs(a-b)).Max();Check(max<.003f,name+" Δ="+max);
 }
 static float LengthOf(string name)=>AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+name+".anim").length;
 static void RelayTests(){
   var relay=F("Relay");var bg=F("Relay/Body/Base");var icon=F("Relay/Body/Disc").GetComponent<Image>();
   int cnt=0,echoes=0,spins=0,stops=0,poses=0;
   foreach(var tr in inst.GetComponentsInChildren<Transform>(true))Check(tr.GetComponents<Component>().All(q=>q),"missing component "+tr.name);
   foreach(var im in inst.GetComponentsInChildren<Image>(true))Check(im.sprite,"missing sprite "+im.name);
   foreach(var t in inst.GetComponentsInChildren<Text>(true))Check(t.font,"missing font "+t.name);
   foreach(var im in relay.GetComponentsInChildren<Graphic>(true))Check(!im.raycastTarget,"ray "+im.name);
   foreach(var f in Directory.GetFiles(U+"Motion","Radio*.anim").OrderBy(q=>q)){
    var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(f.Replace('\\','/'));
    var binds=AnimationUtility.GetCurveBindings(clip);
    foreach(var b in binds){var tr=relay.Find(b.path);Check(tr&&tr.GetComponent(b.type),"binding "+clip.name+" / "+b.path);cnt++;}
    report.Add(clip.name+"  "+clip.length+" s  /  "+binds.Length);
   }
   foreach(var sz in new[]{(1920,1080),(1280,720),(1024,768),(1280,800),(1680,720)}){
    Size(sz.Item1,sz.Item2);
    foreach(var row in selectable){
     string page=row[0];int n=row.Length-1;
     for(int i=0;i<n;i++){
      SetRadioPage(page,i);var snap=Snap();
      for(int j=0;j<n;j++){
       Radio(page,j,.035f);Pin(page,j,.035f);Radio(page,(j+n-1)%n,.052f);Pin(page,(j+n-1)%n,.052f);Radio(page,i,.008f);Pin(page,i,.008f);
       Check(KeysOf(page).Count(q=>F(page+"/"+q+"/Mark").gameObject.activeSelf)==1,"focus "+page+i);
       Radio(page,i,2);Pin(page,i,2);Equivalent("fast "+page+i,snap);spins++;
      }
      string shot=sz.Item1==1280&&sz.Item2==720?page+i:sz.Item1+"x"+sz.Item2+"-"+page+i;
      Frame(shot);poses++;
     }
    }
    foreach(var r in roads){
      var parts=r.Split(' ');string key="Radio"+parts[0],s=parts[1],d=parts[3],wipe=parts[5];int i=int.Parse(parts[2]),j=int.Parse(parts[4]);float len=LengthOf(key);
      Check(Mathf.Abs(len-LengthOf(wipe))<.001f,"length "+key);
      if(s=="Draft")Detail("Route/Pending",new[]{1,4,8}[i]);
      SetRadioPage(s,i);var src=Snap();Play(key,"Relay",0);Equivalent(key+" src",src);
      SetRadioPage(d,j);var dst=Snap();Play(key,"Relay",len);Equivalent(key+" dst",dst);
      SetRadioPage(s,i);Enable("Wipe");
      var start=icon.sprite;
      for(int k=0;k<=60;k++){
       float t=k/60f*len;
       if(k==30){SetRadioPage(d,j);Enable("Wipe");}
       Play(wipe,"Wipe",t);Play(key,"Relay",t);
       var parent=bg.parent.GetComponent<CanvasGroup>();var p=RectTransformUtility.WorldToScreenPoint(cam,bg.position);
       Check(relay.gameObject.activeInHierarchy&&relay.GetSiblingIndex()>F("Wipe").GetSiblingIndex()&&parent.alpha>.999f&&bg.GetComponent<CanvasGroup>().alpha>.999f,"lost base "+key+" "+k);
       Check(p.x>=0&&p.x<=sz.Item1&&p.y>=0&&p.y<=sz.Item2,"off screen "+key+" "+k);
       if(s=="Draft"){Check(icon.sprite==start&&icon.GetComponent<CanvasGroup>().alpha>.999f,"disc "+key+" "+k);}
       if(k>=28&&k<=32)Check(F("Wipe/Curtain").GetComponent<CanvasGroup>().alpha>.998f,"cover "+key+k);
       if(k%4==0||k==29||k==30||k==31){var current=Snap();Play(key,"Relay",t+.017f);Play(key,"Relay",t-.026f);Play(key,"Relay",t);Equivalent("reverse "+key+k,current);echoes++;}
       stops++;
      }
    }
    for(int i=1;i<=9;i++){
      int k=(i-1)%3;Detail("Draft/Card"+(k+1),i);SetRadioPage("Draft",k);Frame(null);
      Check(icon.sprite==S("Disc0"+i),"wrong disc "+i);Detail("Route/Pending",i);SetRadioPage("Route",i%2);Frame(null);
      Check(icon.sprite==S("Disc0"+i),"wrong route disc "+i);SetRadioPage("Draft",k);
      Check(!F("Acquire").gameObject.activeSelf&&F("Draft/Card"+(k+1)+"/Stamp").GetComponent<CanvasGroup>().alpha==0,"stamp "+i);
    }
    RelayData();
   }
   report.Add("CHECKS bindings="+cnt+" poses="+poses+" fast focus chains="+spins+" reverse="+echoes+" path samples="+stops+" rays="+rays+" texts="+fields);
 }
 static List<string> timings=new List<string>();
 static void LogSec(string k){timings.Add(number+" / "+(number/30f).ToString("F2")+"  "+k);}
 static void Pick(string page,int idx,int count){
  LogSec(page+" "+idx);Frames(count,t=>{Radio(page,idx,t,t==0);Pin(page,idx,t);if(page=="Title")Play("TitleIdle","Title",number/30f%6);});
 }
 static void SweepOver(string road,bool rev=false,float t0=0,float t1=1){
  var parts=roads.First(v=>v.StartsWith(road+" ")).Split(' ');string key="Radio"+parts[0],s=parts[1],d=parts[3],wipe=parts[5];int i=int.Parse(parts[2]),j=int.Parse(parts[4]);float len=LengthOf(key);
  if(s=="Draft")Detail("Route/Pending",new[]{1,4,8}[i]);
  if(d=="Draft")F("Relay/Body/Disc").GetComponent<Image>().sprite=F("Draft/Card1/Icon").GetComponent<Image>().sprite;
  LogSec(road+(rev?" reverse":" enter")+" "+t0+" to "+t1);
  int frames=Mathf.RoundToInt(len*30*(t1-t0));bool? shown=null;
  for(int k=0;k<=frames;k++){
    float progress=Mathf.Lerp(t0,t1,(float)k/frames);float t=len*(rev?1-progress:progress);bool isNew=t>=len*.5f;
    if(shown!=isNew){SetRadioPage(isNew?d:s,isNew?j:i);Enable("Wipe");shown=isNew;}
    Play(wipe,"Wipe",t);Play(key,"Relay",t);Frame((number++).ToString("D4"),false,dir);
  }Enable("Wipe",false);
 }
 static void Still(int num)=>Frames(num,t=>{});
 static void Movie(){
  Size(1280,720);RelayData();LogSec("Opening");SetRadioPage("Title",0);
  Frames(62,t=>{Play("TitleIdle","Title",t);Play("Intro","Title",t);Play("RadioIntro","Relay",t);});
  Pick("Title",1,24);Pick("Title",2,25);Pick("Title",1,20);SweepOver("Manual");Still(24);SweepOver("Manual",true);Still(13);
  Pick("Title",2,3);Pick("Title",1,3);Pick("Title",0,3);Pick("Title",1,3);Pick("Title",0,22);
  SweepOver("Launch");Still(21);Pick("Draft",1,13);Pick("Draft",2,16);Pick("Draft",0,6);Pick("Draft",1,14);
  Txt("Draft/Header","加入新唱片");Txt("Draft/Level","LV 1 → 2");Txt("Draft/Status","回复 +28     /    生命 116 / 140");
  SweepOver("Fork1");Still(18);Pick("Route",1,16);Pick("Route",0,5);Pick("Route",1,8);SweepOver("Fork1B",true);Still(10);
  Pick("Draft",2,12);SweepOver("Fork2",false,0,.65f);SweepOver("Fork2",true,.35f,1);Still(8);
  Pick("Draft",1,11);SweepOver("Fork1");Still(10);Pick("Route",1,17);
  LogSec("Install");Enable("Relay",false);Enable("Acquire");Detail("Acquire",4);
  Frames(36,t=>{Play("Install","Acquire",t);});Frame("Install3");
  LogSec("Pause");Pick("Pause",0,29);Pick("Pause",1,16);Pick("Pause",2,19);Pick("Pause",3,19);Pick("Pause",4,22);
  Pick("Pause",3,3);Pick("Pause",2,3);Pick("Pause",1,16);SweepOver("Guide");Still(17);
  foreach(int pos in new[]{1,2,3,4,0})Pick("Moves",pos,12);SweepOver("Guide",true);Still(12);
  Pick("Pause",2,19);SweepOver("Crate");Still(8);foreach(int pos in new[]{1,2,3,4,0})Pick("Collection",pos,12);SweepOver("Crate",true);Still(11);
  Pick("Pause",1,9);SweepOver("Guide",false,0,.39f);SweepOver("Guide",true,.61f,1);Still(12);
  LogSec("Result");SetRadioPage("Result",0);Frames(55,t=>{Play("PressWin","Result/Victory",t);Play("Issue","Result",t);Radio("Result",0,t);});
  Pick("Result",1,19);Pick("Result",0,16);Pick("Result",1,15);SweepOver("Return");Still(23);
  LogSec("END");File.WriteAllLines(Path.Combine(output,"Timeline.txt"),timings);
 }
 public static void VerifyStation(){
  OpenProof();Size(1280,720);RelayData();RelayTests();CloseProof();OpenProof();Movie();CloseProof();
  report.Add("STATION TEST frames="+number+" errors="+report.Count(v=>v.StartsWith("FAIL")));File.WriteAllLines(Path.Combine(output,"Verify.txt"),report);Debug.Log(report.Last());
 }
}

