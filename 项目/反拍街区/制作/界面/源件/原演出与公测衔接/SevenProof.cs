using System;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
public static partial class Studio {
 static bool SevenWalks(){
   var routes=new List<int[]>();
   void Visit(int n,int[] path){var next=path.Append(n).ToArray();if(n==12){routes.Add(next);return;}foreach(var b in SevenLinks.Where(e=>e.a==n))Visit(b.b,next);}
   Visit(0,Array.Empty<int>());
   return SevenSites.Length==15&&SevenLinks.Length==18&&routes.Count==8&&routes.All(p=>p.Length==9&&p[7]==11&&p[6]==(p[4]==5?13:14));
 }
 static void AirMapData(string site,string mode,bool sky,float t){
   Page("CityMap");bool route=mode=="Route",prev=mode=="Preview",hist=mode=="History";
   bool tide=!sky;int current=route?4:hist?12:site=="Sluice"?13:site=="Spire"?14:0;
   int spot=Array.IndexOf(SevenSites,site);
   int[] path=tide?new[]{0,1,3,4,5,7,13,11,12}:new[]{0,2,3,4,6,9,14,11,12};
   var taken=path.Take(Math.Max(0,Array.IndexOf(path,current))+(hist?1:0)).ToArray();
   var legal=route?new[]{5,6}:Array.Empty<int>();
   for(int i=0;i<SevenSites.Length;i++){
     string key="CityMap/Nodes/"+SevenSites[i];
     string st=prev?"Ahead":i==current&&!hist?"Current":taken.Contains(i)?"Visited":legal.Contains(i)?"Legal":(!route&&!prev&&!path.Contains(i))||i==2&&route?"Alternate":"Ahead";
     foreach(var q in new[]{"Visited","Current","Legal","Alternate","Ahead"})Enable(key+"/State/"+q,q==st);
     Enable(key+"/Mark",spot==i);if(spot==i)Play("TourMapFocus",key+"/Mark",t);
   }
   foreach(var edge in SevenLinks){
     int i=Array.IndexOf(path,edge.a),j=Array.IndexOf(path,edge.b);
     string st=prev?"Open":route&&edge.a==current&&legal.Contains(edge.b)?"Legal":i>=0&&j==i+1&&(j<taken.Length||edge.b==current)?"Taken":edge.a==current?"Open":"Dim";
     string key="CityMap/Edges/"+SevenSites[edge.a]+"_"+SevenSites[edge.b]+"/";
     foreach(var q in new[]{"Dim","Open","Taken","Legal"})Enable(key+q,q==st);
   }
   Enable("CityMap/Pending",route);Enable("CityMap/Mode",!route);
   Enable("CityMap/Signals/Tide",route&&tide);Enable("CityMap/Signals/Sky",route&&sky);
   if(route)Play(tide?"AirSignalTide":"AirSignalSky","CityMap/Signals/"+(tide?"Tide":"Sky"),t%1.34f);
   Txt("CityMap/Pending/Name","返场秀");Txt("CityMap/Pending/State","暂选 · 未装入");F("CityMap/Pending/Icon").GetComponent<Image>().sprite=S("Disc20");
   var onward=SevenLinks.Where(e=>e.a==spot).Select(e=>SevenNames[e.b]);
   string next=string.Join(" / ",onward.DefaultIfEmpty("巡演终点"));
   int ix=Array.IndexOf(path,spot);
   string from=ix>0&&ix<=taken.Length?"来路  "+SevenNames[path[ix-1]]+"\n":"";
   Txt("CityMap/Detail/Name",SevenNames[spot]);Txt("CityMap/Detail/Next",from+"出口  "+next);
   Txt("CityMap/Detail/Tactic",spot==13?"单场首领战  /  怒潮 SURGE\n冷库球场与船坞擂台均进泄洪音闸。\n击败怒潮后通往汇流广场。":spot==14?"单场首领战  /  折光 PRISM\n镜幕影棚与天线剧场均进云上棱塔。\n击败折光后通往汇流广场。":spot==5?"拖钩手 ×2 · 板仔 ×1\n错线骗出钩索，趁收钩打出反击。\n错线脱钩":spot==6?"切光手 ×2 · 高音头 ×1\n切光手会锁住脚下，离开光标再反扑。\n追踪落点":spot==12?"静默 ZERO  /  天穹总台\n留一次位移应对穿线回冲。\n终局夺台":"拿回第一段电波。试试挑飞，再跳起追击。");
   string ch=spot==13||spot==14?"05":spot==12?"07":spot==5||spot==6?"03":"01";
   Txt("CityMap/Detail/State",(route?"▷ 可选出口":prev?"地点情报":hist?"✓ 巡演复盘":"◎ 当前位置")+" · 第 "+ch+" 关");
   F("CityMap/Detail/Icon").GetComponent<Image>().sprite=S("TourPin"+spot.ToString("00"));
   Txt("CityMap/Mode",prev?"全城预览  /  CITY SIGNAL":hist?"本局走法  /  9 个地点":"巡演地图  /  LIVE FREQUENCY");
   Txt("CityMap/Hint",route?"方向键  查节点    J  确认合法出口    ESC  回到原唱片":"方向键  查打法与来路    J / ESC  返回    局中可用 M 关闭");
   Play(route?(sky?"AirCityFromForkB":"AirCityFromForkA"):"AirCityFromMenu","CityMap",2);
 }
}
