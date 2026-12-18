using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using T=UnityEngine.RectTransform;
public static partial class Studio{
 static string[] KeysOf(string page)=>selectable.First(row=>row[0]==page).Skip(1).ToArray();
 static void Radio(string page,int slot,float t,bool fresh=false){
   if(fresh){Page(page);Enable("Relay");Play("Page",page,.16f);}
   var keys=KeysOf(page);
   for(int i=0;i<keys.Length;i++){
    var h=page+"/"+keys[i];Enable(h+"/Mark",i==slot);
    if(page=="Draft")Play("Focus",h,i==slot?t:0);
   }
   string ico=page=="Draft"?"Draft/Card"+(slot+1):page=="Route"?"Route/Pending":page=="Collection"?"Collection/Slot"+Math.Max(slot,1):page=="Pause"&&slot==2?"Collection/Slot1":null;
   if(ico!=null)F("Relay/Body/Disc").GetComponent<Image>().sprite=F(ico+"/Icon").GetComponent<Image>().sprite;
   Play("Radio"+page+slot,"Relay",t);
 }
 static void RunStation(){
  OpenProof();Size(1280,720);
  data=File.ReadAllLines(Path.Combine(scratch,"records.txt")).Select(s=>s.Split('|')).ToArray();
  foreach(var row in selectable){
   for(int i=0;i<row.Length-1;i++){
    var page=row[0];Radio(page,i,2,true);Frame(page+i);
   }
  }
  Detail("Route/Pending",4);Radio("Draft",1,2,true);Enable("Wipe");
  for(int i=0;i<=20;i++){
   if(i==10){Radio("Route",0,2,true);Enable("Wipe");}
   float t=i*.032f;Play("Fork","Wipe",t);Play("RadioFork1","Relay",t);Frame("Fork-"+i,false);
  }
  report.Add("Station proof: "+rays+" / "+fields+" / "+report.Count(a=>a.StartsWith("FAIL")));File.WriteAllLines(Path.Combine(output,"Test.txt"),report);CloseProof();
 }
}
