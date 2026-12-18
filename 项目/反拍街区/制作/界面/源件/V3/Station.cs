// Authoring only, in the private UGUI print room. All properties are serialized by Unity.
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.Linq;
using System.Collections.Generic;
using System.IO;
using T=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public static partial class Studio {
 static string[] signs={"Start","Keys","Off","Crate","Rewind","Home"};
 static readonly string[][] selectable={
   new[]{"Title","Start","Moves","Quit"},new[]{"Pause","Resume","Moves","Records","Restart","Title"},
   new[]{"Draft","Card1","Card2","Card3"},new[]{"Route","Alley","Station"},new[]{"Moves","Back","Set1","Set2","Set3","Echo"},
   new[]{"Collection","Back","Slot1","Slot2","Slot3","Slot4"},new[]{"Result","Restart","Title"}};
 static string[] decals={"开播","拆招","收台","接拍","拆招","翻片","倒带","归台"};
 static T Layer(T h,string n,string img,float x,float y,float w,float z,float angle=0,float a=1){return Group(I(h,n,img,x,y,w,z,angle),a);}
 static void NewDeck(){
   var live=Sheet("Relay",false);BindTrack(live);live.gameObject.SetActive(true);
   var b=Group(N(live,"Body",420,-15,832,832));
   Layer(b,"Burn","Frequency",0,0,1360,1110,-9,0);
   Layer(b,"Signal","AirBeam",0,0,899,899,0,1);
   Layer(b,"Pocket","AirSleeve",0,0,758,403,0,0);
   foreach(string side in new[]{"Left","Right"}){
    var wing=Layer(b,side,"AirWing",0,0,457,231,side=="Right"?180:0,0);
    Layer(wing,"Stripe","AirBeat",0,-138,194,94,0,1);
   }
   Layer(b,"Base","AirBase",0,0,832,832);
   Layer(b,"Dial","AirDial",0,0,832,832);
   Layer(b,"Disc","Disc01",0,0,666,666,0,0);
   foreach(var h in signs)Layer(b,h,"Air"+h,0,0,541,541,0,0);
   Layer(b,"Radio","Boom",0,-8,717,717);
   Layer(b,"North","AirShield",0,-303,533,204,0,0);
   Layer(b,"South","AirShield",0,303,533,204,180,0);
   Layer(b,"Brand","AirBrand",0,259,470,121,5,0);
   Layer(b,"Peak","Meter",0,-317,272,65,0,0);
   Layer(b,"Pointer","AirPoint",0,0,255,122,0,0);
   Layer(b,"Rail","AirRail",0,320,368,86,0,0);
   var tag=Layer(b,"Tape","AirStrip",0,292,438,123,6,0);
   for(int i=0;i<decals.Length;i++)Group(Write(tag,"Tag"+i,decals[i],0,0,218,77,54,INK),0);
   Layer(b,"Pips","AirBeat",172,-224,226,106,6,0);
   Layer(b,"Trail","Rush",0,0,561,146,0,0);
   // Title and pause keep their own background turntable and the edge of the radio sleeve.
   foreach(var p in new[]{"Title","Pause"}){
    F(p+"/Platter").GetComponent<Image>().color=Ink("C2C4D1C7");
    F(p+"/Radio").GetComponent<Image>().sprite=S("AirDial");
    F(p+"/Radio").GetComponent<Image>().color=Ink("FFFFFF99");
   }
   Pos("Title/Practice",-118,300);Pos("Pause/Platter",454,-268,461,461);Pos("Pause/Radio",454,-268,485,485);
   Pos("Pause/Side",198,-311,263,90);F("Pause/Side").localEulerAngles=new Vector3(0,0,18);
   I(F("Pause"),"Paint","Frequency",478,-232,854,655,4,"FFFFFFAE").SetSiblingIndex(1);
   Type(Pos("Route/Kicker",-797,-401,65,72),37,INK);Txt("Route/Kicker","02");
   Pos("Route/Pending",513,-413,463,110); Pos("Route/Sign",833,-415,101,52);
   foreach(var k in new[]{"Moves","Collection"})Pos(k+"/Sign",827,-412,114,59);
   // Long input strings remain aligned at a fixed baseline. Only the focus hardware animates.
   foreach(var set in selectable){
    for(int j=1;j<set.Length;j++){
     var btt=F(set[0]+"/"+set[j]);var path=set[0]+"/"+set[j];
     var mark=(T)btt.Find("Mark");
     if(!mark){
       var rect=btt.sizeDelta;
       var m=N(btt,"Mark",0,0,rect.x,rect.y);mark=m;
       I(m,"Guide","Signal",0,rect.y*.5f-8,rect.x*.91f,17,0);
       I(m,"Tab","AirPoint",-rect.x*.48f,0,86,43,180);
       if(path.StartsWith("Moves/Set")){
        I(m,"Overline","Sulfur",0,-rect.y*.5f+3,rect.x*.89f,14);
        I(m,"Index","AirPoint",rect.x*.391f,-rect.y*.5f+41,73,36);
       }
       m.gameObject.SetActive(false);
     }
     if(set[0]=="Title"||set[0]=="Pause"||set[0]=="Result"){
       var x=btt.sizeDelta.x*.38f;
       var icon=set[0]=="Title"?new[]{"Start","Keys","Off"}[j-1]:set[0]=="Pause"?new[]{"Start","Keys","Crate","Rewind","Home"}[j-1]:j==1?"Rewind":"Home";
       I(mark,"Seal","Air"+icon,x,0,80,80,6);
       I(mark,"Bars","AirBeat", -x*.77f,0,68,34,6);
     }
     if(set[0]=="Route")I(mark,"RouteTag","AirPoint",313,229,113,56,j==1?19:161);
     if(set[0]=="Draft")I(mark,"Sample","AirBeat",180,-104,94,48,-4);
     if(set[j]=="Back")I(mark,"Return","AirPoint",92,0,70,37);
    }
   }
   // Keep the old switch curves, replace the previous ornamental second turntable with the live one.
   foreach(string z in new[]{"Launch","Turn","Fork","Travel"}){
    take=AssetDatabase.LoadAssetAtPath<AnimationClip>(U+"Motion/"+z+".anim");float d=take.length;
    if(z=="Travel")continue;
    Alpha("Spinner",0,0,d,0);Alpha("Sticker",0,0,d,0);
    if(z=="Launch"){Alpha("Orbit",0,0,d,0);Alpha("Curtain",0,0,.09f,.02f,.34f,1,.95f,1,1.29f,0,d,0);}
    if(z=="Fork"){
      foreach(var q in new[]{"LaneA","LaneB"})Alpha(q,0,0,.105f,.94f,.276f,1,.478f,1,.592f,.64f,d,0);
    }
    EditorUtility.SetDirty(take);
   }
 }
 public static void Station(){
   Import();var file=U+"BackbeatUI.prefab";var p=PrefabUtility.LoadPrefabContents(file);root=(T)p.transform;
   try{
    if(root.Find("Relay"))throw new Exception("The source must be the second press");
    NewDeck();Score();PointerTracks();DeckMotor();
    if(!PrefabUtility.SaveAsPrefabAsset(p,file))throw new Exception("Save failed");
   }finally{PrefabUtility.UnloadPrefabContents(p);}
   AssetDatabase.SaveAssets();Debug.Log("THIRD PRESS COMPLETE");RunStation();
 }
}


