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
 static string results;
 static void Require(string n,bool condition){
    if(!condition)throw new Exception("FAIL "+n);
    results+="PASS "+n+"\n";
 }
 static void ResetSample(GameObject obj,string n){
    var c=GetClip(n);
    Sample(obj,n,c.length);
    var bindings=AnimationUtility.GetCurveBindings(c);
    var values=bindings.Select(x=>AnimationUtility.GetEditorCurve(c,x).Evaluate(c.length)).ToArray();
    foreach(float k in new[]{.04f,.09f,.2f,.83f,.56f,.078f,.2f,0,1})Sample(obj,n,k*c.length);
    bool ok=true;
    for(int i=0;i<bindings.Length;i++){
       float value;
       if(!AnimationUtility.GetFloatValue(obj,bindings[i],out value)||Math.Abs(value-values[i])>.001) {ok=false;Debug.LogWarning("MISMATCH "+n+" "+bindings[i].propertyName+" actual="+value+" end="+values[i]);}
    }
    Require(n+" end after interruption "+obj.name,ok);
 }
 public static void Interrupt(){
    Init(1280,720);
    var p=Page("Pause");var header=Find(p,"Resume").gameObject;
    ResetSample(p,"OpenPanel");ResetSample(header,"Press");var brush=Add("FocusBrush",header.transform);ResetSample(brush,"Focus");
    Require("no trailing focus",brush.GetComponent<CanvasGroup>().alpha==0);ResetPage(p);
    p=Page("Choice");foreach(var n in new[]{"EnterSpeech","ChangeVoice","ContinueLine","OpenChoice"})ResetSample(p,n);
    var dec=Add("DecisionSeal",Find(p,"OptionA"));ResetSample(dec,"Verdict");Require("stamp persists",dec.GetComponent<CanvasGroup>().alpha>.99f);
    ResetPage(p);p=Page("HUD");var sky=Add("DayNight",Find(p,"Clock"));ResetSample(sky,"Dusk");
    var day=Find(sky,"Sun").GetComponent<Image>();var night=Find(sky,"Moon").GetComponent<Image>();
    Sample(sky,"Dusk",0);Require("day stable",day.color.a>.99f&&night.color.a<.001f);
    Sample(sky,"Dusk",.62f);Require("night stable",day.color.a<.001f&&night.color.a>.99f);
    foreach(string n in new[]{"Charged","Ready","Drain"}){
       var fx=Add(n=="Drain"?"DamageTrail":"Readiness",Find(p,n=="Drain"?"Health":"Edge"));
       ResetSample(fx,n);Require("cleared "+n,fx.GetComponent<CanvasGroup>().alpha==0);
    }
    ResetPage(p);p=Page("Journal");var mark=Add("Bookmark",Find(p,"Folio"));ResetSample(mark,"Unread");ResetSample(mark,"Read");
    ResetSample(Add("TurningPage",Find(p,"Folio")),"Turn");
    ResetPage(p);p=Page("TravelMap");ResetSample(p,"OpenFolio");
    var trip=Add("Voyage",Find(p,"Atlas"));
    foreach(var id in new[]{"SailQY","SailQT","SailYT"}){
       ResetSample(trip,id);Sample(trip,id,GetClip(id).length,true);Require(id+" reverse cleared",trip.GetComponent<CanvasGroup>().alpha<.001f);
    }
    ResetSample(Add("RouteProbe",Find(p,"YanHui")),"Scout");ResetPage(p);
    p=Page("Loadout");var src=Find(p,"Spear").gameObject;ResetSample(src,"Lift");Sample(src,"Lift",0);
    Require("cancel preserves slot B, no Worn, icon returned",Find(p,"ActualB").GetComponent<Text>().text=="刀"&&!Find(src,"Worn").gameObject.activeSelf&&Math.Abs(Find(src,"Icon").localScale.x-1)<.001);
    var token=Add("EquipToken",Find(p,"Selection"));
    foreach(string n in new[]{"SetA","SetB","SetUltimate","SetMind"})ResetSample(token,n);
    ResetPage(p);p=Page("Epilogue");ResetSample(p,"Echoes");
    Require("skip all echo texts",new[]{"FerryEcho","RidgeEcho","PortEcho"}.All(n=>Find(p,n).Find("Body").GetComponent<Text>().color.a>.99f));
    ResetPage(p);p=Page("EnemyPlate");ResetSample(p,"Marker");ResetPage(p);p=Page("Title");ResetSample(p,"TitleWave");
    Require("all clips",clips.Count==28);Clear();
    File.WriteAllText(folder+"Interruptions.txt",results);
    Debug.Log("MOTION SCRUB VERIFIED "+clips.Count);
 }
}

