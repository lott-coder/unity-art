using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEngine.EventSystems;
using Object=UnityEngine.Object;
public static partial class Apricot {
 [Serializable] public class Speech {public string line,speaker;}
 [Serializable] public class Lines {public Speech[] rows;}
 static void Extra(){
  BG("line");var h=Add("HUD");Set(h,"Place","杏溪埠    ·    Tab 旅册");Set(h,"Objective","净化水车旁的霜灵");
  Find(h,"Direction").rotation=Quaternion.Euler(0,0,10);
  var a=Add("Enemy");var b=Add("Enemy");((RectTransform)a.transform).anchoredPosition=new Vector2(-130,-84);
  ((RectTransform)b.transform).anchoredPosition=new Vector2(130,-84);Find(b,"Locked").gameObject.SetActive(false);Shot("Combat_Line");
  Object.DestroyImmediate(a);Object.DestroyImmediate(b);Object.DestroyImmediate(h);
  BG("stag");h=Add("HUD");a=Add("Boss");((RectTransform)a.transform).anchoredPosition=new Vector2(0,-79);
  Set(h,"SeedState","落种  可用");Set(h,"Distance","再按沿线收种");Set(h,"Warmth","");Find(h,"Direction").gameObject.SetActive(false);
  Find(a,"InLine").gameObject.SetActive(false);Set(a,"ShellCount","4 / 4");Pic(a,"Shell3","Shell");Pic(a,"Shell4","Shell");Shot("Combat_Ring");
  Object.DestroyImmediate(a);Object.DestroyImmediate(h);
  BG("Home");a=Add("Stitches");
  string[] names={"厚土","抽枝","飞絮","暖盏","穿云","初星"};
  string[] keys={"Soil","Shoot","Floss","WarmCup","Cloud","FirstStar"};
  string[] changes={"生命上限提高 25 点","每段拂花额外造成 4 点伤害","短闪冷却缩短至 0.60 秒","每口茶多恢复 20 点生命","回春额外造成 18 点伤害","破壳后的露出时间延长 1 秒"};
  string[] condition={"交还梨婆的缺口碗","交还阿绫的燕尾筝","交还朔的铜星盘"};
  string[] from={"110","10 / 12 / 18","0.85 秒","55","32","3 秒"},to={"135","14 / 16 / 22","0.60 秒","35","50","4 秒"};
  var sel=(RectTransform)Find(a,"Selection");var origin=sel.anchoredPosition;
  for(int i=0;i<6;i++){
   sel.anchoredPosition=origin+new Vector2(218*(i%3),-201*(i/3))*unit;
   Set(a,"Heading",names[i]);Set(a,"Effect",changes[i]);Pic(a,"Preview",keys[i]);
   if(i>=3)Set(a,"Condition",condition[i-3]);
   Set(a,"Topic",i==3?"绣纹   /   已装备":"绣纹   /   未获得");
   Set(a,"Compare1",from[i]);Set(a,"Compare2",to[i]);Set(a,"Detail",i==3?"卸下第一格   ·   不会消耗露珠":"预览第二格   ·   不会消耗露珠");
   Set(a,"ActionLabel",i==3?"更换绣纹":i<3?"查看购买":"委托所得");
   Find(a,"Action").GetComponent<Button>().interactable=i<4;
   Shot("Rune_"+(i+1));Inspect(a);
  }
  Object.DestroyImmediate(a);
  a=Add("Dialogue");
  var lines=JsonUtility.FromJson<Lines>("{\"rows\":"+File.ReadAllText(desk+"/Source/Lines.json")+"}").rows;
  int max=0;foreach(var row in lines){
   Set(a,"Line",row.line);Set(a,"Speaker",row.speaker);Canvas.ForceUpdateCanvases();
   var t=Find(a,"Line").GetComponent<Text>();
   if(t.cachedTextGenerator.characterCountVisible<row.line.Length)report+="CUT Dialog "+row.line+"\n";
   if(max<row.line.Length){max=row.line.Length;Shot("Dialogue_Long");}
  }
  report+="Dialogue verification "+lines.Length+" max chars "+max+"\n";Object.DestroyImmediate(a);
  a=Add("Settings");var vol=Find(a,"Volume").GetComponent<Slider>();var sens=Find(a,"Sensitivity").GetComponent<Slider>();
  vol.value=0;sens.value=10;Set(a,"VolumeValue","0%");Set(a,"SensitivityValue","10.0");Find(a,"Shake").GetComponent<Toggle>().isOn=false;Set(a,"ShakeValue","关");Shot("Settings_Range");
  Object.DestroyImmediate(a);
 }
 public static void Film(){
  dest=desk+"/Proof/frames/";Directory.CreateDirectory(dest);Init(1280,720);
  int f=0;
  void Snap(){Shot((f++).ToString("D4"),true);}
  void Step(GameObject g,string clip,float t){Clip(clip).SampleAnimation(g,t);}
  BG("Town");var title=Add("Title");var focus=Find(title,"Continue").GetComponent<Button>();var second=Find(title,"NewJourney").GetComponent<Button>();
  var ev=new BaseEventData(es);var pointer=new PointerEventData(es){button=PointerEventData.InputButton.Left};
  for(int j=0;j<180;j++){
   if(j==0)focus.OnSelect(ev);if(j==48){focus.OnDeselect(ev);second.OnSelect(ev);}
   if(j==84)second.OnPointerDown(pointer);if(j==89)second.OnPointerUp(pointer);
   if(j==115){second.OnDeselect(ev);focus.OnSelect(ev);}
   Step(title,"Title",j/30f);Snap();
  }
  Object.DestroyImmediate(title);
  BG("Home");
  void RunPage(string n,int frames){
   var p=Add(n);for(int k=0;k<frames;k++){Step(p,"Page",Mathf.Min(.145f,k/30f));Snap();}Object.DestroyImmediate(p);
  }
  RunPage("Journey",36);RunPage("Errands",27);
  var st=Add("Stitches");var sel=(RectTransform)Find(st,"Selection");var origin=sel.anchoredPosition;
  for(int k=0;k<51;k++){
   Step(st,"Page",Mathf.Min(.145f,k/30f));
   if(k==10||k==22||k==32){
    int j=k==10?1:k==22?2:0;
    sel.anchoredPosition=origin+Vector2.right*(218*j*unit);Pic(st,"Preview",new[]{"Soil","Shoot","Floss"}[j]);Set(st,"Heading",new[]{"厚土","抽枝","飞絮"}[j]);
    Set(st,"Effect",new[]{"生命上限提高 25 点","每段拂花额外造成 4 点伤害","短闪冷却缩短至 0.60 秒"}[j]);
    Set(st,"Compare1",new[]{"110","10 / 12 / 18","0.85 秒"}[j]);Set(st,"Compare2",new[]{"135","14 / 16 / 22","0.60 秒"}[j]);
   }
   Snap();
  }
  var confirm=Add("Purchase");
  foreach(var k in new[]{0,1,2,1,0}){Step(confirm,"Dialog",k/30f);Snap();}
  Object.DestroyImmediate(confirm);for(int j=0;j<6;j++)Snap();
  confirm=Add("Purchase");Find(confirm,"Cancel").GetComponent<Button>().OnSelect(ev);for(int k=0;k<43;k++){if(k==14){Find(confirm,"Cancel").GetComponent<Button>().OnDeselect(ev);Find(confirm,"Accept").GetComponent<Button>().OnSelect(ev);}Step(confirm,"Dialog",Mathf.Min(.175f,k/30f));Snap();}
  for(int j=0;j<5;j++){Step(confirm,"Return",Mathf.Min(.13f,j/30f));Snap();}
  Object.DestroyImmediate(confirm);
  Set(st,"Dew","露珠  0");Set(st,"Status1","已拥有");Set(st,"PageNote","已获得   2 / 6");Set(st,"Topic","绣纹   /   已获得");Set(st,"ActionLabel","更换绣纹");Set(st,"Condition","已收入旅册，镇上可以免费换装。");
  var item=Add("AcquireStitch");
  for(int j=0;j<43;j++){if(j<38)Step(item,"Acquire",Mathf.Min(.26f,j/30f));else Step(item,"Return",Mathf.Min(.13f,(j-38)/30f));Snap();}
  Object.DestroyImmediate(item);for(int j=0;j<15;j++)Snap();Object.DestroyImmediate(st);RunPage("Trial",28);
  BG("stag");var hud=Add("HUD");var boss=Add("Boss");((RectTransform)boss.transform).anchoredPosition=new Vector2(0,-80);Set(hud,"SeedState","回春  × 1");
  for(int k=0;k<83;k++){
   if(k==19){Find(boss,"Exposure").gameObject.SetActive(true);Find(boss,"InLine").gameObject.SetActive(false);}
   if(k>=19){
    float remain=3-(k-19)/30f;Set(boss,"BreakTime","露出 "+remain.ToString("0.0")+" 秒");Find(boss,"BreakFill").GetComponent<Image>().fillAmount=remain/3;
    Set(hud,"SeedState",k<79?"恢复中  "+(2-(k-19)/30f).ToString("0.0")+" 秒":"落种  可用");Set(hud,"Distance","落种后可回春");Set(hud,"Warmth","");Find(hud,"Direction").gameObject.SetActive(false);Find(hud,"SeedFill").GetComponent<Image>().fillAmount=(k-19)/60f;
   }
   Snap();
  }
  Object.DestroyImmediate(hud);Object.DestroyImmediate(boss);BG("Home");var result=Add("Result");
  for(int j=0;j<49;j++){Step(result,"Prize",Mathf.Min(.34f,j/30f));Snap();}
  Object.DestroyImmediate(result);Clear();Debug.Log("APR film "+f);
 }
}
