using System;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using T=UnityEngine.RectTransform;
public partial class Booth{
 static string[] coast={"Sunpier","Market","Ridge","Sail","Surf","Depot","Bloom","Parade","Corona","TideHall","StormDeck"};
 static string[] addEdges={"Sail_TideHall","Surf_TideHall","Depot_StormDeck","Bloom_StormDeck","TideHall_Parade","StormDeck_Parade"};
 static string[] legacy={"Sail_Parade","Surf_Parade","Depot_Parade","Bloom_Parade"};
 static int[] band={0,1,1,2,2,2,2,4,5,3,3};
 static int[] north={3,141,-117,210,79,-52,-183,15,62,141,-117};
 static void Seaside(){
 const string g="CoastMap/";int[] east={-791,-476,-154,166,481,796};
 Copy(g+"Band4",g+"Band5");Copy(g+"Chapter12",g+"Chapter13");
 for(int j=0;j<6;j++){
 R(g+"Band"+j,east[j],316,175,54);var label=R(g+"Chapter"+(j+8),east[j],316,165,49).GetComponent<Text>();
 label.text="第 "+(8+j).ToString("00")+" 关";}
 var c=C("CoastArrival");Area(g+"Spotlight");Group(g+"Spotlight");Curve(c,"Spotlight","a",0,0,.24f,0,.42f,1,1.15f,1);
 var reveal=Make("MTVenue");
 Curve(reveal,"Location","sx",0,.55f,.1f,1.03f,.19f,1);
 Curve(reveal,"Location","x",0,-71,.094f,9,.19f,0);
 Curve(reveal,"Seal","rz",0,-25,.126f,6,.24f,0);
 Sc(reveal,"Seal",0,.4f,.12f,1.15f,.21f,1);
 for(int i=0;i<11;i++){
 string sub="Nodes/"+coast[i],p=g+sub;
 if(i>=9){
 Copy(g+"Nodes/Parade",p);F(p+"/Code").GetComponent<Text>().text=(15+i).ToString();
 string tone=i==9?cyan:amber;
 Txt(p+"/Label",29,18,172,57,31,paper,i==9?"潮鸣水剧场":"引雷云台",25);
 Pic(p+"/Icon","MTSign"+coast[i],-79,0,72,69,tone);
 string q=g+"Spotlight/"+coast[i];
 Pic(q,"TourBoard",584,-355,631,176);
 Pic(q+"/Location","MT"+coast[i],0,4,598,145);
 Pic(q+"/Flag","FMInk",-121,-46,354,74);Txt(q+"/Boss",-125,-45,292,59,31,tone,i==9?"鲸弦  LYRA":"霆翼  VOLT");
 Pic(q+"/Seal","MTWax",252,-44,93,93);
 Pic(q+"/Seal/Sign","MTSign"+coast[i],0,0,67,67,tone);
 Ctrl(q,reveal);Hide(q);}
 int x=east[band[i]],y=north[i];R(p,x,y,243,93);
 if(i==7||i==8||i>=9){
 float t=.14f+band[i]*.041f;
 Sc(c,sub,0,.68f,t,.68f,t+.13f,1.046f,t+.215f,1,1.15f,1);
 Curve(c,sub,"y",0,y-27,t,y-27,t+.138f,y+6,t+.22f,y,1.15f,y);}
 }
 EditorUtility.SetDirty(c);
 foreach(var e in addEdges)Copy(g+"Edges/Sail_Parade",g+"Edges/"+e);
 foreach(T link in F(g+"Edges")){
 var k=link.name.Split('_');var a=F(g+"Nodes/"+k[0]).anchoredPosition;var b=F(g+"Nodes/"+k[1]).anchoredPosition;
 var delta=b-a;var mid=(a+b)/2;
 Pos(link,mid.x,mid.y,delta.magnitude,35,Mathf.Atan2(delta.y,delta.x)*Mathf.Rad2Deg);
 link.gameObject.SetActive(!legacy.Contains(link.name));
 foreach(string state in new[]{"Dim","Open","Taken","Legal"}){
 string p=g+"Edges/"+link.name+"/"+state;bool hi=state=="Taken"||state=="Legal";
 R(p,0,0,delta.magnitude,hi?19:14);R(p+"/Rail",0,0,delta.magnitude,hi?9:5);
 if(hi)R(p+"/Arrow",0,0,31,32);}
 }
 }
}
