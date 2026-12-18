using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
public partial class Booth{
 static void Reel(){
 Size(1280,720);result=dir+"/reel";Directory.CreateDirectory(result);int count=0;
 var index=new List<string>{"frame\tsec\tpart"};
 void Take(string name,int length,Action<float> act){
 index.Add(count+"\t"+(count/60f).ToString("0.000")+"\t"+name);
 for(int i=0;i<length;i++){act(i/60f);Frame((count++).ToString("0000"),false);}}
 void Hold(string name,int length){index.Add(count+"\t"+(count/60f).ToString("0.000")+"\t"+name);Frame(count.ToString("0000"),false);var key=result+"/"+count.ToString("0000")+".jpg";count++;
 for(int i=1;i<length;i++)File.Copy(key,result+"/"+(count++).ToString("0000")+".jpg",true);}
 StudioCase(1);Hold("工坊  ·  弥音",44);
 Take("进树",23,t=>{TreeCase(1,0,2,t);On("MasterStudio");});
 foreach(int j in new[]{0,5,10,11,12,7,12,13,14}){
 Take("弥音  ·  "+talent[15+j].name,j==0?26:j==12?14:j==14?30:6,t=>TreeCase(1,j,2,1,t));}
 Hold("全屏 O 费用与前置",37);
 Take("学习星港本垒",25,t=>TreeCase(1,14,6,1,1,t));
 Hold("已学会，保留三垒连杀",32);
 Take("换入星港本垒",24,t=>TreeCase(1,14,3,1,1,t));
 Hold("六槽已装",38);
 Take("恢复九局下半",24,t=>{TreeCase(1,14,4,1,1,t);Set("MasterTree/Mio/Detail/Receipt","已恢复九局下半  ·  其他槽不变");});
 Hold("保留五处替招",32);
 Take("退回工坊",22,t=>{TreeCase(1,14,4,Mathf.Max(0,.351f-t));On("MasterStudio");Set("MasterStudio/Tickets","票根   88");});
 StudioCase(2);Set("MasterStudio/Tickets","票根   88");Take("换人",17,t=>Play("MasterStudio/RinAlt/Mark","FMShopCue",t));
 Take("凌  ·  中途折回",10,t=>{TreeCase(2,1,0,t);Set("MasterTree/Tickets","票根   88");On("MasterStudio");});
 Take("再次进树",6,t=>{TreeCase(2,1,0,.15f-t);Set("MasterTree/Tickets","票根   88");On("MasterStudio");});
 Take("预览穿云",20,t=>{TreeCase(2,1,0,.06666667f+t);Set("MasterTree/Tickets","票根   88");On("MasterStudio");});
 Hold("凌未开放",55);TreeCase(0,1,5);Hold("旧替招继承",54);TreeCase(0,14,1);Hold("缺压场第三点",61);
 CastCase();Hold("选人当前装备",51);MoveCase();Hold("查招六槽",49);
 SoundCase(26,1);Hold("轮舞一级",44);
 foreach(int j in new[]{2,3}){Take("轮舞  ·  "+grade(j),11,t=>{SoundCase(26,j);Play("MasterSound/Level"+j+"/Mark","MTListen",t);});Hold("等级对比",28);}
 int last=26;foreach(int n in new[]{27,28,27,26,32}){bool forward=n>last;last=n;
 Take("试音  ·  "+disc[n-1].name,16,t=>SoundCase(n,3,t,forward));Hold("唱片就位",n==32?45:11);}
 Take("选片与升级",11,t=>DraftCase(null,3,t));Hold("三种等级",67);
 Take("落针",70,t=>AcquireCase(t));Hold("已满级",45);
 foreach(int j in new[]{26,32}){Take("HUD  ·  "+j,27,t=>HudCase(j,t,j==32));Hold("升阶后的槽位",21);}
 foreach(bool sky in new[]{false,true}){
 Take(sky?"引雷云台":"潮鸣水剧场",36,t=>CoastCase(sky,t/.6f*1.15f));Hold("单路与首领",67);}
 Collection();Hold("独立盘数与等级",62);CrateCase(true);Hold("收藏第 14 盘",42);
 Take("十五站压印",91,t=>HistoryCase(true,t));Hold("复盘第二页",63);
 File.WriteAllLines(dir+"/reel.tsv",index);Debug.Log("DONE Reel "+count);}
 public static void Render(){Validate();File.Copy(dir+"/audit.txt",dir+"/readback.txt",true);Open();Reel();result=dir;Close();}
}
