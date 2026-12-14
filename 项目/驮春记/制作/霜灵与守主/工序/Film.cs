using System;
using System.IO;
using System.Linq;
using System.Text;
using UnityEngine;
using UnityEditor;
using Object=UnityEngine.Object;
public static partial class Hearth{
 static string[] routes={
 "Idle Move Move Move Pounce_Track Pounce_Lock Pounce_Strike Pounce_Recover Hit Pounce_Track Pounce_Lock Pounce_Strike Pounce_Recover Dissolve",
 "Idle Move Move Move Ice_Track Ice_Lock Ice_Strike Ice_Recover Hit Ice_Track Ice_Lock Ice_Strike Ice_Recover Dissolve",
 "Idle Move Move Charge_Track Charge_Lock Charge_Strike Charge_Recover Charge_Track Charge_Lock:12 Break Exposed Exposed Wake Charge_Track Charge_Lock Charge_Strike Charge_Recover Dissolve",
 "Idle Move Move Charge_Track Charge_Lock Charge_Strike Charge_Recover Shock_Track Shock_Lock Shock_Strike Shock_Recover Charge_Track Charge_Lock:12 Break Exposed Exposed Wake Shock_Track Shock_Lock Shock_Strike Shock_Recover Purify Free",
 "Idle Move Ice1_Track Ice1_Lock Ice1_Strike Ice2_Track Ice2_Lock Ice2_Strike Ice3_Track Ice3_Lock Ice3_Strike Ice3_Recover Dive_Track Dive_Lock Dive_Strike Dive_Recover Ice1_Track Ice1_Lock Ice1_Strike Ice2_Track Ice2_Lock:11 Break Exposed Exposed Wake Dive_Track Dive_Lock Dive_Strike Dive_Recover Purify Free",
 "Idle Move Move Charge_Track Charge_Lock Charge_Strike Charge_Recover Shock_Track Shock_Lock Shock_Strike Shock_Recover Crack Pounce1_Track Pounce1_Lock Pounce1_Strike Pounce2_Track Pounce2_Lock Pounce2_Strike Pounce2_Recover FrostRing_Track FrostRing_Lock FrostRing_Strike FrostRing_Recover Pounce1_Track Pounce1_Lock Pounce1_Strike Pounce2_Track Pounce2_Lock:9 Break Exposed Exposed Wake Shock_Track Shock_Lock Shock_Strike Shock_Recover Purify Free"
 };
 public static void Film(){
  Check();Scene(576,420);
  Directory.CreateDirectory("film");Directory.CreateDirectory("gallery");
  for(int i=0;i<ids.Length;i++){
   string name=ids[i];var li=new Live(name);var log=new StringBuilder();int index=0;
   Aim(i,i==4?24:42,i==4?38:21);
   foreach(var spec in routes[i].Split(' ')){
    var pieces=spec.Split(':');var clip=pieces[0];var ac=li.act.GetClip(clip);int count=Mathf.RoundToInt(ac.length*30);int length=pieces.Length>1?int.Parse(pieces[1]):count;
    for(int k=0;k<length;k++){
     li.Pose(clip,k/(float)count);
     if(clip.EndsWith("_Lock") && k>=3 && k<=10) {
      li.Pose("Flinch",(k-3)/7f);
     }
     if(clip=="Break" || clip=="Exposed" || clip=="Wake" || clip=="Free"){
      bool ok=li.skins.All(s=>!s.name.StartsWith("Shell_")||s.gameObject.activeSelf==(clip=="Wake"));
      if(!ok)throw new Exception("Shell mismatch "+name);
     }
     Snap($"film/{i}_{index:D4}");log.AppendLine(clip);index++;
    }
   }
   File.WriteAllText($"film/{i}.txt",log.ToString());li.End();Debug.Log("REEL "+name+" "+index);
  }
  Scene(1600,1000);
  for(int i=0;i<ids.Length;i++){
   var li=new Live(ids[i]);float[] h={.51f,.785f,.52f,.946f,1.08f,1.74f};
   for(int v=0;v<5;v++){
    Aim(i, v==1?86:v==2?-31:v==3?12:35,v==1?8:i==4?38:16,v==3);
    string atk=new[]{"Pounce","Ice","Charge","Shock","Dive","FrostRing"}[i];
    li.Pose(v==3?atk+"_Track":v==4&&i>=3?"Free":"Idle",v==3?1:0);
    if(v==2){
     var p=new[]{new Vector3(0,.55f,.25f),new Vector3(0,.782f,.329f),new Vector3(0,.65f,.48f),new Vector3(0,1.18f,.71f),new Vector3(0,1.27f,.21f),new Vector3(0,2.17f,.72f)}[i];
     cam.transform.position=p-cam.transform.forward*new[]{1.42f,1.23f,1.74f,2.83f,3.08f,2.37f}[i];
    }
    Snap("gallery/"+ids[i]+"_"+v);
   }li.End();
  }
  Debug.Log("GALLERY DONE");
 }
}
