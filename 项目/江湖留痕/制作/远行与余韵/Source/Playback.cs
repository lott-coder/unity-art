// Isolated preview only, exercises resource loading and event ordering without mounting gameplay.
using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 static int serial;static string movie="";static string report="";
 static Dictionary<string,AnimationClip> clips=new Dictionary<string,AnimationClip>();
 static HashSet<string> checkedOn=new HashSet<string>();
 static GameObject Add(string n,Transform host){
    var fx=Object.Instantiate(Resources.Load<GameObject>("RiverMotion/"+n),host,false);
    fx.name=n;
    if(fx.GetComponentsInChildren<Graphic>().Any(x=>x.raycastTarget))throw new Exception(n+" interrupted pointer");
    return fx;
 }
 static void ResetPage(GameObject page){es.SetSelectedGameObject(null);Object.DestroyImmediate(page);}
 static AnimationClip GetClip(string n){
    if(!clips.ContainsKey(n)){clips[n]=Resources.Load<AnimationClip>("RiverMotion/Clips/"+n);if(!clips[n])throw new Exception(n);}
    return clips[n];
 }
 static void Sample(GameObject o,string n,float time,bool reverse=false){
    var c=GetClip(n);
    if(checkedOn.Add(n+"/"+o.name)){
       foreach(var b in AnimationUtility.GetCurveBindings(c)){
          var p=b.path==""?o.transform:o.transform.Find(b.path);
          if(!p||!p.GetComponent(b.type))throw new Exception("path "+o.name+"/"+b.path+" "+n+" "+b.type);
       }
       report+=n+" --> "+o.name+" "+AnimationUtility.GetCurveBindings(c).Length+" curves\n";
    }
    c.SampleAnimation(o,Mathf.Clamp(reverse?c.length-time:time,0,c.length));
 }
 static void Seq(string name,int frames,Action<float> draw,int snap=-1){
    report+="frame "+serial+" "+name+" +"+frames+"\n";
    for(int j=0;j<frames;j++){
       draw(j/30f);Draw();
       File.WriteAllBytes(Path.Combine(movie,serial++.ToString("0000")+".jpg"),frame.EncodeToJPG(92));
       if(j==snap)File.WriteAllBytes(folder+name+".jpg",frame.EncodeToJPG(95));
    }
 }
 static void Hide(GameObject o){o.SetActive(false);}
 static void Part1(){
    var p=Page("Title");var c=p.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
    Focus(p,"NewGame");
    var q=Find(p,"NewGame").gameObject;
    var f=Add("FocusBrush",q.transform);
    Seq("TitleNew",17,t=>{c.SampleAnimation(p,t);Sample(p,"TitleWave",t);Sample(f,"Focus",t);},3);
    Focus(p,"Settings");q=Find(p,"Settings").gameObject;f.transform.SetParent(q.transform,false);
    Seq("Follow",18,t=>{c.SampleAnimation(p,t+.57f);Sample(p,"TitleWave",t+.57f);Sample(f,"Focus",t);if(t>.21f)Sample(q,"Press",t-.21f);},3);
    ResetPage(p);p=Page("Settings");Focus(p,"Volume");
    Seq("SettingsOpen",17,t=>Sample(p,"OpenPanel",t),4);
    Seq("SettingsClose",7,t=>Sample(p,"OpenPanel",t,true));
    ResetPage(p);
    p=Page("HUD");Set(p,"PromptBand",false);Set(p,"ActionBand",false);
    var hp=Find(p,"Health").GetComponent<Image>();hp.fillAmount=.46f;
    Fill(p,"HealthValue","46/100");
    var trail=Add("DamageTrail",hp.transform);
    var rtLoss=(RectTransform)trail.transform;
    rtLoss.anchorMin=new Vector2(.46f,0);rtLoss.anchorMax=new Vector2(.84f,1);
    var sky=Add("DayNight",Find(p,"Clock"));
    var full=Add("Readiness",Find(p,"Edge"));
    var buddy=Add("Readiness",Find(p,"Companion").Find("Ring"));
    Hide(full);Hide(buddy);Hide(sky);
    Seq("Drained",16,t=>Sample(trail,"Drain",t),3);
    if(trail.GetComponent<CanvasGroup>().alpha>.001f)throw new Exception("Trail remained");
    full.SetActive(true);Find(p,"Energy").GetComponent<Image>().fillAmount=1;Fill(p,"EnergyValue","100/100");
    Seq("Charged",18,t=>Sample(full,"Charged",t),7);
    buddy.SetActive(true);Find(p,"Cooldown").GetComponent<Image>().fillAmount=0;Fill(p,"AssistTime","聚敌");
    Seq("Ready",18,t=>Sample(buddy,"Ready",t),3);
    sky.SetActive(true);var clock=Find(p,"Clock").GetComponent<Image>();
    Seq("Dawn",25,t=>{Sample(sky,"Dusk",t,true);if(t>=.3f){Fill(p,"TimeName","昼");clock.sprite=S("Sun");}},9);
    Seq("Dusk",26,t=>{Sample(sky,"Dusk",t);if(t>=.3f){Fill(p,"TimeName","夜");clock.sprite=S("Moon");}},13);
    var book=Add("Bookmark",Find(p,"Guidance"));
    Seq("Notice",18,t=>Sample(book,"Unread",t),12);ResetPage(p);
    p=Page("Pause");Focus(p,"Resume");
    Seq("PauseOpen",20,t=>Sample(p,"OpenPanel",t),3);
    Seq("Reverse",10,t=>Sample(p,"OpenPanel",Mathf.Abs(.23f-t)),4);
    ResetPage(p);
    p=Page("Journal");Focus(p,"Martial");
    var leaf=Add("TurningPage",Find(p,"Folio"));
    book=Add("Bookmark",Find(p,"Folio"));
    Seq("Turn",24,t=>{Sample(p,"OpenFolio",t);Sample(leaf,"Turn",t);Sample(book,"Unread",t);},3);
    Seq("Read",10,t=>Sample(book,"Read",t),2);ResetPage(p);
    p=Page("Dialogue");Focus(p,"Advance");
    Seq("Speech",20,t=>Sample(p,"EnterSpeech",t),3);
    Fill(p,"Speaker","陆青崖");Fill(p,"Body","只取你这一页。其余的名字，仍留在江底。");
    Seq("Voice",15,t=>Sample(p,"ChangeVoice",t),3);
    Fill(p,"Body","这封家书，我替你送到。");Seq("Line",13,t=>Sample(p,"ContinueLine",t));
    ResetPage(p);p=Page("Choice");Focus(p,"OptionA");
    Seq("Option",17,t=>Sample(p,"OpenChoice",t),3);
    Focus(p,"OptionB");f=Add("FocusBrush",Find(p,"OptionB"));Seq("Pick",13,t=>Sample(f,"Focus",t),2);
    var seal=Add("DecisionSeal",Find(p,"OptionB"));Seq("Verdict",23,t=>Sample(seal,"Verdict",t),9);
    ResetPage(p);
 }
 static void Part2(){
    var p=Page("TravelMap");Focus(p,"YanHui");
    var probe=Add("RouteProbe",Find(p,"YanHui"));
    Seq("Ridge",17,t=>Sample(probe,"Scout",t),4);
    Focus(p,"TingChao");probe.transform.SetParent(Find(p,"TingChao"),false);
    Fill(p,"Destination","听潮埠");Fill(p,"Detail","循江而下，戏台上有人在唱渡歌。");
    Seq("Probe",17,t=>Sample(probe,"Scout",t),4);
    var boat=Add("Voyage",Find(p,"Atlas"));
    Seq("RiverTrip",25,t=>Sample(boat,"SailQT",t),8);
    AllowFestival(p);Seq("Return",26,t=>Sample(boat,"SailQT",t,true),9);
    Sample(boat,"SailQY",.27f);Shot("UpperRiver");Sample(boat,"SailYT",.48f);Shot("LowerRiver");
    ResetPage(p);
    p=Page("Loadout");Focus(p,"Spear");var b=Find(p,"Spear").gameObject;
    Seq("Lift",15,t=>Sample(b,"Lift",t),4);
    Seq("Cancel",10,t=>Sample(b,"Lift",t,true));
    if(Find(b,"Worn").gameObject.activeSelf||Find(p,"ActualB").GetComponent<Text>().text!="刀")throw new Exception("browse persisted");
    Focus(p,"EquipB");var token=Add("EquipToken",Find(p,"Selection"));
    Seq("Equip",28,t=>{Sample(token,"SetB",t);if(t>=.24f)Exchange(p);},4);
    foreach(string n in new[]{"SetA","SetUltimate","SetMind"})Sample(token,n,.14f);
    ResetPage(p);
    p=Page("Epilogue");Focus(p,"Continue");
    Seq("Echo",50,t=>Sample(p,"Echoes",t),10);
    Sample(p,"Echoes",.18f);Sample(p,"Echoes",99);
    if(Find(p,"PortEcho").Find("Body").GetComponent<Text>().color.a<.998f)throw new Exception("skip");
    ResetPage(p);
    foreach(string n in new[]{"Waymark","EnemyPlate","Defeat","Load","Confirm","Martial","TravelMap","Loadout"}){
      p=Page(n);string k=n=="Waymark"||n=="EnemyPlate"?"Marker":p.transform.Find("Folio")?"OpenFolio":"OpenPanel";
      Sample(p,k,.05f);Sample(p,k,.27f);Draw();ResetPage(p);
    }
    if(clips.Count!=28)throw new Exception("Expected 28 found "+clips.Count);
 }
 public static void PlaySamples(){
    movie=Path.GetFullPath("sequence");Directory.CreateDirectory(movie);Init(1600,900);
    Part1();Part2();Clear();File.WriteAllText(folder+"MotionCheck.txt",report);Debug.Log("MOTION VERIFIED "+serial);
 }
}

