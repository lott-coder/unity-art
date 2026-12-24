// Integration proof only. Compile with unchanged project's four duel source files in the disposable Editor assembly.
using UnityEngine;
using UnityEditor;
using System;
using System.Collections.Generic;
using Starter.Duel;
using System.IO;
using Obj=UnityEngine.Object;
public static partial class Review{
 static SteelFighter hero,warden;
 static DuelMatch match;
 static Vector3 beam;
 static float up,ex;
 static bool fired,evaded,goingBack,opened;
 static int recoverHits,lastSwing,beats,sequenceNo;
 static List<string> events;
 static void Link(){
  var stats=new[]{0,100,240,100,160,12,12,6,10,24,24,18,34,24,26,48,34,180,320,900,2800,700,32,2400,8};
  match=new DuelMatch(new DuelRules(i=>stats[i]));
  hero=new SteelFighter(p.transform,false);warden=new SteelFighter(b.transform,true);
  hero.Pose(match.Player,0);warden.Pose(match.Boss,0);
  events=new List<string>{"frame,time,event,player,pMs,boss,bMs,gap,playerHP,bossHP,bossPosture,edgeGap"};
  match.Contact+=(cue,who,point,hot)=>{
   var user=match.Player;var boss=match.Boss;float gap=-1;
   if(cue==Cue.Parry||cue==Cue.Block||cue==Cue.Cut||cue==Cue.Finish||cue==Cue.Break){
    var target=who.Enemy?warden:hero;var incoming=who.Enemy?hero:warden;
    if(cue!=Cue.Break)incoming.Meet(who.Enemy?user:boss,who,point,cue==Cue.Parry||cue==Cue.Block,target);
    target.Impact(cue);
    if(cue==Cue.Parry||cue==Cue.Block)gap=Separation(p,b,out var delta);
   }
   events.Add(string.Format("{0},{1:F3},{2},{3},{4},{5},{6},{7:F3},{8},{9},{10:F2},{11:F6}",frame,frame/60f,cue,user.Move,user.Age,boss.Move,boss.Age,match.Distance,user.Hp,boss.Hp,boss.Posture,gap));
  };
 }
 static void Keyframe(float time){
  var user=match.Player;var boss=match.Boss;var cmd=new Commands();
  if(time>.65f){
   if(time<1.1f)cmd.Walk=new Vector2(.46f,.46f);
   if(!opened&&time>=1.1f){
    if(match.Distance<2.39f){cmd.Attack=true;opened=true;}else cmd.Walk=Vector2.up;
   }
   if(boss.Attacking){
    if(lastSwing!=(int)boss.Move){fired=false;lastSwing=(int)boss.Move;sequenceNo++;}
    if(boss.Move==Move.Crush&&!evaded){
     if(boss.Age>413&&boss.Age<971)cmd.Walk=new Vector2(.21f,-1);
     if(boss.Age>1390){
      if(match.Distance>2.16f)cmd.Walk=Vector2.up;
      else if(boss.Age<1900&&user.Move==Move.Ready)cmd.Attack=true;
      if(boss.Age>1990)evaded=true;
     }
    }else if(!boss.Connected&&boss.Age>boss.Strike.Wind-67){
     cmd.Press=!fired;cmd.Guard=true;fired=true;
    }
   }else lastSwing=0;
   if(boss.Move==Move.Recover){
    if(boss.Age<180)recoverHits=0;
    if(boss.Age>=204 && boss.Age<860 && recoverHits==0){
     if(match.Distance>2.13f)cmd.Walk=Vector2.up;
     else {cmd.Attack=true;recoverHits++;}
    }
    if(boss.Age>1160&&evaded&&sequenceNo<6)goingBack=true;
   }
   if(boss.Move==Move.Guard&&evaded&&sequenceNo<6)goingBack=true;
   if(goingBack){
    if(boss.Move==Move.Pursuit||boss.Move==Move.Broken||sequenceNo>=6)goingBack=false;
    else cmd.Walk=Vector2.down;
   }
   if(user.Move==Move.Slash&&user.Age>102&&user.Age<120&&time>2.6f)cmd.Attack=true;
   if(boss.Move==Move.Broken&&boss.Age>=603){
    if(match.Distance>2)cmd.Walk=Vector2.up;else cmd.Attack=true;
   }
  }
  if(alternate){
   cmd=new Commands();
   if(time>.31f&&time<.86f)cmd.Walk=new Vector2(-.8f,.34f);
   if(frame==51)cmd.Attack=true;
   if(frame>=57&&frame<155){cmd.Guard=true;cmd.Press=frame==57;}
   if(frame>75&&frame<99)cmd.Walk=Vector2.right;
   if(frame>=155&&frame<369)cmd.Guard=true;
   if(frame>243&&frame<268)cmd.Walk=Vector2.left;
   if(frame>296&&frame<307)cmd.Walk=Vector2.down;
   if(frame>=378&&frame<417)cmd.Walk=new Vector2(.67f,.4f);
   if(frame>418&&frame<476)cmd.Guard=true;
   if(frame>547&&frame<580)cmd.Walk=new Vector2(-.77f,.14f);
  }
  match.Advance(cmd,(frame+1)*1000/60-frame*1000/60);
  hero.Pose(user,1f/60);warden.Pose(boss,1f/60);
  float gap=match.Distance;
  var axis=(boss.Position-user.Position).normalized;
  float yaw=Mathf.Lerp(77,39.76f,Mathf.InverseLerp(1.38f,4.2f,gap));
  if(gap>4.2f)yaw=Mathf.Lerp(39.76f,24,Mathf.InverseLerp(4.2f,6,gap));
  var desired=Quaternion.AngleAxis(-yaw,Vector3.up)*axis;
  beam=frame==0?desired:Vector3.Slerp(beam,desired,1-Mathf.Exp(-26f/60));
  var centre=(boss.Position+user.Position)*.5f;
  float high=boss.Move==Move.Crush?1:boss.Move==Move.Recover?.62f*(1-Mathf.SmoothStep(0,1,boss.Age/810f)):0;
  up=Mathf.MoveTowards(up,high,3.5f/60);
  bool over=match.State==Round.Won||match.State==Round.Lost;
  ex=Mathf.MoveTowards(ex,over?1:0,1.65f/60);float ease=Mathf.SmoothStep(0,1,ex);
  float distance=4.35f+gap*.505f+up*.65f+ease*.64f;
  float close=Mathf.InverseLerp(4,1.3f,gap);
  lens.fieldOfView=38+close*6+up*5;
  var eye=centre-beam*distance+Vector3.up*(2.04f+.45f*close+.085f*gap);
  var target=centre+Vector3.up*(1.02f+.26f*close+.46f*up-.25f*ease);
  lens.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(target-eye));
  if(over)beats++;
 }
 static string film;static bool alternate;
 public static void Losing(){SessionState.SetBool(Key+"loss",true);Roll();}
 public static void Baseline(){SessionState.SetBool(Key+"base",true);Roll();}
 static void SetupCombat(){
  bool old=SessionState.GetBool(Key+"base",false);
  if(old){
   Obj.DestroyImmediate(p);Obj.DestroyImmediate(b);
   p=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/First/Shijian.prefab"));
   b=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/First/Xuanzhen.prefab"));
  }
  alternate=SessionState.GetBool(Key+"loss",false);film=old?"first":alternate?"loss":"return";
  Directory.CreateDirectory(folder+film);Link();
 }
 public static void RehearseLoss(){alternate=true;Simulate();}
 public static void Simulate(){
  Boot();Link();
  for(frame=0;frame<60*28&&beats<96;frame++)Keyframe(frame/60f);
  File.WriteAllLines(folder+"rehearsal.csv",events);
 }
}
