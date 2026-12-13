using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System;
using T=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public static partial class RailArt {
 static T Find(T p,string n){return (T)p.Find(n)??p.GetComponentsInChildren<T>(true).First(t=>t.name==n);}
 public static void Review(){Render(1920,1080,"_State");} static void State(T r,string n){
 var a=Find(r,n);
 if(n=="Cabin"){
 for(int i=0;i<6;i++){
 var x=Find(a,"Station"+(i+1));
 Show(Find(x,"Locked"),false);Show(Find(x,"Current"),i==5);Show(Find(x,"Cleared"),true);Show(Find(x,"Selected"),i==5);Show(Find(x,"Ticket"),true);
 Find(x,"Grade").GetComponent<Text>().text=new[]{"S","A","S","B","A","S"}[i];
 Find(x,"State").GetComponent<Text>().text="已通关";}
 foreach(var v in a.GetComponentsInChildren<T>(true))if(v.name=="Lock")Show(v,false);
 Find(a,"StationName").GetComponent<Text>().text="零点天门";Find(a,"Chapter").GetComponent<Text>().text="第 6 站  ·  日冕";
 Find(a,"Best").GetComponent<Text>().text="最佳评级  S";Find(a,"TicketState").GetComponent<Text>().text="已收集  交班证";
 Find(a,"Description").GetComponent<Text>().text="我若松手，谁来接住这趟车？";
 Find(a,"Tickets").GetComponent<Text>().text="6/6";Find(a,"Rivets").GetComponent<Text>().text="9";
 Find(Find(a,"Depart"),"Label").GetComponent<Text>().text="再次出发";
 }else if(n=="Album"){
 for(int i=1;i<=6;i++){
 var x=Find(a,"Ticket"+i);Show(Find(x,"Stamp"),true);Show(Find(x,"Missing"),false);Find(x,"State").GetComponent<Text>().text="已签收";}
 Find(a,"Tickets").GetComponent<Text>().text="6/6";Find(a,"Bonus").GetComponent<Text>().text="六票已签齐，重看结尾可收听额外广播";
 }else if(n=="HUD"){
 Show(Find(r,"Tutorial"),true);var tut=Find(r,"Tutorial");
 Find(tut,"Heading").GetComponent<Text>().text="洋红叉  ·  闪避";Find(tut,"Body").GetComponent<Text>().text="洋红叉无法弹反，闪出攻击范围。";
 Find(tut,"Keys").GetComponent<Text>().text="Shift 闪避";Show(Find(tut,"Parry"),false);Show(Find(tut,"Dodge"),true);
 var e=Find(a,"Energy"); Find(e,"Fill").GetComponent<Image>().fillAmount=1;Find(e,"Value").GetComponent<Text>().text="100 / 100";
 var u=Find(a,"Ultimate"); Find(u,"Fill").GetComponent<Image>().fillAmount=1;Show(Find(u,"Ready"),true);
 Show(Find(a,"Potion3"),true);Find(a,"PotionCount").GetComponent<Text>().text="3/3";
 Show(Find(a,"Parry"),false);Show(Find(a,"Dodge"),true);
 Show(Find(a,"Transition"),true);Find(a,"Phase").GetComponent<Text>().text="第二阶段";
 var threat=Find(a,"Threat");var copy=(T)Object.Instantiate(threat.gameObject,a,false).transform;
 Show(Find(copy,"Parry"),true);Show(Find(copy,"Dodge"),false);copy.anchoredPosition=new Vector2(-823,36);Turn(Find(copy,"Arrow"),90);
 int j=0;
 foreach(var name in new[]{"Weapon","SkillE","SkillR"}){var x=Find(a,name);Show(Find(x,"Arc"),false);Show(Find(x,"Sun"),true);Find(x,"Name").GetComponent<Text>().text=new[]{"坠日","破晓","落日"}[j++];}
 }else if(n=="Growth"){
 T w=Find(a,"Wind1");Show(Find(w,"Learned"),true);Show(Find(w,"Ready"),false);Find(w,"State").GetComponent<Text>().text="已学";
 var node=Find(a,"Wind2");Show(Find(node,"Ready"),true);Show(Find(node,"Locked"),false);Find(node,"State").GetComponent<Text>().text="可学";
 Find(a,"Detail").GetComponent<Text>().text="延长换轨时限 0.5 秒\n已学会";Find(a,"Learn").GetComponent<Button>().interactable=false;
 }}
 static void Check(T r){
 var misses=r.GetComponentsInChildren<Image>(true).Where(v=>v.sprite==null).Select(v=>v.name).ToArray();
 var invalid=r.GetComponentsInChildren<Text>(true).Where(v=>!v.font||!v.font.material||!v.font.HasCharacter('晓')).Count();
 var bad=r.GetComponentsInChildren<T>(true).Where(v=>GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(v.gameObject)>0).Count();
 var counts=new List<string>();
 foreach(T t in r){
 var all=t.GetComponentsInChildren<Selectable>(true);
 counts.Add(t.name+" "+all.Length+" controls, "+t.GetComponentsInChildren<Text>(true).Length+" text");
 foreach(var el in all){
 if(!el.targetGraphic||!el.GetComponentsInChildren<Graphic>(true).Any(g=>g.raycastTarget))throw new Exception(el.name);
 var b=el as Button;
 if(b && b.GetComponent<T>().rect.height<54)throw new Exception(b.name);
 }
 }
 if(misses.Length+invalid+bad!=0)throw new Exception("bad references");
 var deps=AssetDatabase.GetDependencies(entry,true);var outside=deps.Where(s=>!s.StartsWith(root)&&!s.StartsWith("Packages/com.unity.ugui/")).ToArray();
 File.WriteAllLines(Path.Combine(src,"Proof","Checks.txt"),new[]{"Unity "+Application.unityVersion+" / "+entry,"Missing sprites, font references or scripts: 0", "External dependencies besides UGUI: "+string.Join(" ",outside)}.Concat(counts));
 }
}

