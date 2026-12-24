// Play the two standalone prefab assets in the isolated authoring project, always in background.
using UnityEngine;
using UnityEditor;
using System;
using System.Collections.Generic;
using Object=UnityEngine.Object;
[InitializeOnLoad]
public static class RunCheck{
 const string Key="OnlySignalReadback";
 static readonly HashSet<string> frames=new HashSet<string>();
 static readonly HashSet<int> rotations=new HashSet<int>();
 static Transform gate,ui;
 static double start;
 static int calls;
 static bool uiOK;
 static RunCheck(){EditorApplication.update+=Tick;}
 public static void Go(){SessionState.SetBool(Key,true);EditorApplication.isPlaying=true;}
 static void Tick(){
 if(!SessionState.GetBool(Key,false)||!EditorApplication.isPlaying||!Application.isPlaying)return;
 try{
 if(!gate){Application.targetFrameRate=120;
 gate=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Signal.Dir+"StormGate.prefab")).transform;
 ui=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Signal.Dir+"StormHud.prefab")).transform;
 start=EditorApplication.timeSinceStartup;
 return;}
 double t=EditorApplication.timeSinceStartup-start;
 if(t<1.3){
 if(t>.3&&t<.8){
 bool pick=((int)(t*14))%2==0;
 ui.Find("Menu/Solo/Focus").gameObject.SetActive(pick);ui.Find("Menu/Duo/Focus").gameObject.SetActive(!pick);
 }else if(t>=.8){ui.Find("Menu/Solo/Focus").gameObject.SetActive(true);ui.Find("Menu/Duo/Focus").gameObject.SetActive(false);}
 }else if(!uiOK){
 uiOK=ui.Find("Menu/Solo/Focus").gameObject.activeInHierarchy&&!ui.Find("Menu/Duo/Focus").gameObject.activeInHierarchy&&Math.Abs(ui.Find("Menu/Solo/Focus").localScale.x-1)<.00001f;
 }
 frames.Add(gate.Find("Gate/Pennant0").GetComponent<SpriteRenderer>().sprite.name);rotations.Add(Mathf.RoundToInt(gate.Find("Far/Mill0/Vanes").localEulerAngles.z));calls++;
 if(t>12.3){
 var a=gate.GetComponent<Animator>();var running=a.GetCurrentAnimatorStateInfo(0).normalizedTime>0.7f;
 var ok=frames.Count==16&&rotations.Count>32&&uiOK&&running;
 Debug.Log($"SS_PLAY_OK={ok} seconds={t:F3} ticks={calls} cels={frames.Count} rotorAngles={rotations.Count} animPlaying={running} selectionReset={uiOK} canvas={ui.GetComponent<Canvas>().renderMode}");
 Finish(ok?0:2);}
 }catch(Exception ex){Debug.LogException(ex);Finish(3);}
 }
 static void Finish(int code){SessionState.SetBool(Key,false);EditorApplication.Exit(code);}
}

