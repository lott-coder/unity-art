using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static partial class RiverMount {
 static GameObject Page(string n){
    var o=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>((n=="TravelMap"||n=="Loadout"||n=="Epilogue"?NewUI:R)+n+".prefab"),canvas.transform,false);
    o.name=n;return o;
 }
 static Transform Find(GameObject o,string n){return o.GetComponentsInChildren<Transform>(true).First(t=>t.name==n);}
 static void Set(GameObject o,string n,bool show=true){Find(o,n).gameObject.SetActive(show);}
 static void Fill(GameObject o,string n,string s){Find(o,n).GetComponent<Text>().text=s;}
 static void Focus(GameObject o,string n){es.SetSelectedGameObject(Find(o,n).gameObject);}
 static void TestScreen(GameObject o,string n){
    Draw();Shot(n+(w==1920?"":"_"+w+"x"+h));
    foreach(var t in o.GetComponentsInChildren<Text>()){
        if(t.cachedTextGenerator.characterCountVisible<t.text.Length)evidence+="CLIP "+n+"/"+t.name+" "+t.text+"\n";
        foreach(char ch in t.text.Distinct())if(!char.IsWhiteSpace(ch)&&!t.font.HasCharacter(ch))evidence+="GLYPH "+ch+" "+n+"/"+t.name+"\n";
    }
    int count=0;
    foreach(var b in o.GetComponentsInChildren<Button>()){
       var pe=new PointerEventData(es){position=RectTransformUtility.WorldToScreenPoint(cam,b.transform.position)};
       var hits=new List<RaycastResult>();ray.Raycast(pe,hits);
       if(hits.Count==0||hits[0].gameObject!=b.gameObject)throw new Exception("HIT "+n+" "+b.name);
       count++;
    }
    evidence+=w+"x"+h+"  "+n+" hits="+count+" focus="+es.currentSelectedGameObject.name+"\n";
 }
 static void AllowFestival(GameObject m){
    Set(m,"Festival");Set(m,"FestivalBrush");Set(m,"BeforeBoth",false);Set(m,"AfterBoth");
    Fill(m,"VisitRidge","已历");Fill(m,"VisitPort","已历");Fill(m,"Destination","栖灯渡");Fill(m,"Detail","循水路回到旧渡口，赴一场万家灯会。");
    foreach(string p in new[]{"Qideng","TingChao"}){
       GameObject q=Find(m,p).gameObject;Set(q,"Current",p=="TingChao");Set(q,"Open",p!="TingChao");
    }
    Fill(m,"Here","现居  ·  听潮埠");Focus(m,"Festival");
 }
 static void Exchange(GameObject kit){
    Set(Find(kit,"Saber").gameObject,"Worn",false);
    var pole=Find(kit,"Spear").gameObject;Set(pole,"Worn");Fill(pole,"Slot","乙");
    Fill(kit,"ActualB","长枪");
 }
 static void Screens(){
    foreach(var sz in new[]{new Vector2Int(1920,1080),new Vector2Int(1280,720),new Vector2Int(2560,1080),new Vector2Int(1280,960)}){
      Init(sz.x,sz.y);
      var m=Page("TravelMap");Focus(m,"YanHui");TestScreen(m,"TravelMap");
      AllowFestival(m);TestScreen(m,"Festival");Object.DestroyImmediate(m);
      var k=Page("Loadout");Focus(k,"Spear");TestScreen(k,"Loadout");Exchange(k);TestScreen(k,"Worn");
      Set(k,"WeaponActions",false);Set(k,"SingleAction");Focus(k,"ListenWind");Fill(k,"PreviewName","听风");Fill(k,"PreviewBody","山风穿过废驿，铃声传来。");Find(k,"Dagger").GetComponent<Button>().interactable=false;
      Fill(k,"Hint","左摇杆  浏览        A  选择        B  返回");TestScreen(k,"Single");Object.DestroyImmediate(k);
      var e=Page("Epilogue");Focus(e,"Continue");TestScreen(e,"Epilogue");
      Fill(e,"Heading","驿站家书");Fill(e,"Afterword","山中有风吹过，那封信终于送到等它的人手上。");
      Fill(Find(e,"RidgeEcho").gameObject,"Body","罗雁把回信叠好，压在旧驿桌上。下一个翻过山口的人，也能在这里歇歇脚。");
      TestScreen(e,"Letter");Object.DestroyImmediate(e);Clear();
    }
    File.WriteAllText(folder+"Screens.txt",evidence);Debug.Log("SCREENS DONE");
 }
 public static void TryAfter(){MakeAfter();Screens();}
}
