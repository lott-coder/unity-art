using System;
using System.Linq;
using System.Reflection;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEditor;
using Tuochunji.Combat;
using Tuochunji.Config;
using Object=UnityEngine.Object;
public static partial class Hearth{
 public static void Probe(){SessionState.SetBool("ArtProbe",true);EditorApplication.EnterPlaymode();}
 [InitializeOnLoadMethod]static void LoadProbe(){EditorApplication.playModeStateChanged+=state=>{
  if(state==PlayModeStateChange.EnteredPlayMode&&SessionState.GetBool("ArtProbe",false)){
   SessionState.SetBool("ArtProbe",false);routine=Trial();EditorApplication.update+=Go;
  }
 };}
 static IEnumerator routine;
 static void Go(){
  try{if(!routine.MoveNext()){EditorApplication.update-=Go;Debug.Log("PROBE COMPLETE");EditorApplication.Exit(0);}}
  catch(Exception ex){Debug.LogException(ex);EditorApplication.Exit(1);}
 }
 static IEnumerator Trial(){
  Directory.CreateDirectory("trial");if(!SpringConfig.TryLoad(out string msg))throw new Exception(msg);
  Scene(1440,810);var game=new GameObject("CombatProof").AddComponent<CombatDirector>();game.enabled=false;game.Volume=0;game.CameraShake=false;
  var step=typeof(CombatDirector).GetMethod("Step",BindingFlags.NonPublic|BindingFlags.Instance);
  var follow=typeof(CombatDirector).GetMethod("Follow",BindingFlags.NonPublic|BindingFlags.Instance);
  var hit=typeof(CombatEnemy).GetMethod("Hit",BindingFlags.NonPublic|BindingFlags.Instance);
  var captured=new HashSet<string>();
  game.Initialize(cam,Vector3.zero);game.SetPlayer(9000,9000,3);
  for(int i=0;i<6;i++){
   game.Warp(Vector3.zero);game.BeginBattle(Vector3.zero,12,false,new EnemySpawn(i+1,new Vector3(.67f,0,5.25f)));
   var enemy=game.Enemies[0];bool broken=false,woke=false,graze=false,phase=false;
   var model=game.transform.Find(enemy.Name);
   for(int f=0;f<(i==5?2200:i>=2?1240:230);f++){
    if(i==5&&f==466){hit.Invoke(enemy,new object[]{540,0});phase=true;}
    if(enemy.State==AttackState.Locked&&enemy.Progress>.45f&&i>=2){
     if(!graze){hit.Invoke(enemy,new object[]{2,i>=3?1:0});graze=true;}
     if(!broken&&((i==4&&enemy.Beat==1)||(i==5&&phase&&enemy.Beat==1)||(i<4&&f>188))){hit.Invoke(enemy,new object[]{3,4});broken=true;}
    }
    step.Invoke(game,new object[]{new CombatInput{ToggleLock=f==0},1f/60});follow.Invoke(game,new object[]{1f/60});
    if(!model)throw new Exception("no model");
    var shellCount=model.GetComponentsInChildren<SkinnedMeshRenderer>().Count(m=>m.name.StartsWith("Shell_"));if(shellCount!=enemy.Shell)throw new Exception("shell mismatch");
    bool take=enemy.State==AttackState.Locked&&enemy.Progress>.5f||enemy.State==AttackState.Broken&&enemy.Progress>.31f||enemy.State==AttackState.Striking&&enemy.Progress>.36f;
    string code=i+"_"+enemy.Attack+"_"+enemy.Beat+"_"+enemy.State+(enemy.PhaseTwo?"_P2":"");
    if(enemy.State==AttackState.Waiting&&broken&&!woke){woke=true;take=true;code=i+"_Wake";}
    if(take&&captured.Add(code)){
     yield return null;yield return null;Snap("trial/"+code);Debug.Log("SAMPLE "+code+" shells="+shellCount+" pos="+enemy.Position+" age="+f);
    }
    if((f%60)==0)yield return null;
   }
   if(i>=2&&(!broken||!woke))throw new Exception("missing break "+i);
   hit.Invoke(enemy,new object[]{10000,10});step.Invoke(game,new object[]{new CombatInput(),1f/60});yield return null;
   if(model){
    var a=model.GetComponent<Animation>();var exit=i>=3?"Purify":"Dissolve";
    Debug.Log("EXIT "+ids[i]+" "+exit+" "+a.IsPlaying(exit));
    if(a.IsPlaying(exit)){a[exit].normalizedTime=.72f;a.Sample();yield return null;Snap("trial/"+i+"_"+exit);}
    model.gameObject.SetActive(false);
   }
  }
 }
}
