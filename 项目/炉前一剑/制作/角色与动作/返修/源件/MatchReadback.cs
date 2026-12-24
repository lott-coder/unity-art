using System;
using System.IO;
using UnityEngine;
using UnityEditor;
using Starter.Duel;
using System.Collections.Generic;
using System.Linq;
public static partial class Review{
 static float Separation(GameObject u,GameObject v,out Vector3 delta){
  Vector3 a=u.transform.Find("Grip/BladeBase").position,c=v.transform.Find("Grip/BladeBase").position;
  Vector3 p=u.transform.Find("Grip/BladeTip").position-a,q=v.transform.Find("Grip/BladeTip").position-c,w=a-c;
  float l=p.sqrMagnitude,m=q.sqrMagnitude,d=Vector3.Dot(p,q),z=Vector3.Dot(p,w),h=Vector3.Dot(q,w);
  float s=Mathf.Clamp01((d*h-m*z)/Mathf.Max(.00001f,l*m-d*d));
  float t=Mathf.Clamp01((d*s+h)/m);
  s=Mathf.Clamp01((d*t-z)/l);
  delta=(a+p*s)-(c+q*t);return delta.magnitude;
 }
 static void MotionCheck(bool dense=false){ 
  var lines=new List<string>{"move,ageMs,gripErrorMm,tipErrorMm,tipY"};
  var touch=new List<string>{"move,startGap,contactGap,cue,ageMs,axisSeparationMm,catchAxisMm"};
  int[] parameters={0,100,240,100,160,12,12,6,10,24,24,18,34,24,26,48,34,180,320,900,2800,700,32,2400,8};
  var rules=new DuelRules(i=>parameters[i]);
  foreach(var move in new[]{Move.Slash,Move.Return,Move.PairOne,Move.PairTwo,Move.Crush,Move.Pursuit}){
   bool enemy=move>=Move.PairOne;
   var f=new Fighter(enemy,100);f.Set(move);var actor=enemy?b:p;
   actor.transform.SetPositionAndRotation(f.Position,Quaternion.LookRotation(f.Facing));
   for(f.Age=f.Strike.Wind;f.Age<=f.Strike.End;f.Age+=5){
    f.Blade(out var basePt,out var tip);
    Sample(actor,move.ToString(),f.Age);
    var tipPos=actor.transform.Find("Grip/BladeTip").position;var hand=actor.transform.Find("Grip").position;
    lines.Add(string.Format("{0},{1},{2:F3},{3:F3},{4:F4}",move,f.Age,1000*Vector3.Distance(hand,basePt),1000*Vector3.Distance(tipPos,tip),tipPos.y));
   }
   foreach(float dist in dense ? Enumerable.Range(0,501).Select(i=>1.32f+.01f*i) : new[]{1.4f,1.78f,2.07f,2.3f,2.5f,2.66f,2.9f,3.10f,4.2f,5.8f}){
    var m=new DuelMatch(rules);m.Advance(new Commands{Restart=true},1);
    m.Player.Position=Vector3.back*dist*.5f;m.Boss.Position=Vector3.forward*dist*.5f;
    Fighter a=enemy?m.Boss:m.Player,g=enemy?m.Player:m.Boss;
    a.Set(move);g.Set(Move.Guard);
    bool met=false;
    m.Contact+=(cue,who,point,hot)=>{
     if(cue!=Cue.Block&&cue!=Cue.Parry)return;
     met=true;Meter(m.Distance);Sample(actor,move.ToString(),a.Age);Sample(enemy?p:b,"Guard",0);
     var sep=Separation(actor,enemy?p:b,out var shift);
     float fitted=-1;
     if((enemy?p:b).GetComponent<Animation>().GetClip("Catch"+move)){
      Sample(enemy?p:b,"Catch"+move,Mathf.Clamp((m.Distance-1.32f)*1000,0,1500));
      fitted=Separation(actor,enemy?p:b,out var shift2);
     }
     touch.Add(string.Format("{0},{1},{2:F3},{3},{4},{5:F2},{6:F2}",move,dist,m.Distance,cue,a.Age,sep*1000,fitted*1000));
    };
    for(int i=0;i<f.Strike.End&&!met;i+=5)m.Advance(new Commands{Guard=enemy,Press=enemy&&i==f.Strike.Wind},5);
   }
  }
  File.WriteAllLines(folder+"Active.csv",lines);File.WriteAllLines(folder+(dense?"Axis.csv":"Meet.csv"),touch);
 }
 public static void Measure(){Boot();MotionCheck();MotionCheck(true);}
}
