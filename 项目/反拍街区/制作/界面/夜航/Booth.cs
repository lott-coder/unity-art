using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using O=UnityEngine.Object;
public partial class Booth{
 const string U="Assets/Resources/Backbeat/UI/",N="Assets/Resources/Backbeat/NightAir/";
 static string dir=>Environment.GetEnvironmentVariable("PBOUT");
 static GameObject root;
 static RectTransform F(string p)=> (RectTransform)(root.transform.Find(p)??throw new Exception(p));
 public static void Dump(){
 root=AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab");
 var rows=new List<string>();
 foreach(var x in root.GetComponentsInChildren<RectTransform>(true)){
 var i=x.GetComponent<Image>();var t=x.GetComponent<Text>();var g=x.GetComponent<CanvasGroup>();var m=x.GetComponent<Animator>();
 rows.Add(AnimationUtility.CalculateTransformPath(x,root.transform)+" "+(x.gameObject.activeSelf?"":"-")+x.anchoredPosition.ToString("0")+" "+x.sizeDelta.ToString("0")+(i?" "+i.sprite?.name+"#"+ColorUtility.ToHtmlStringRGBA(i.color):"")+(t?" "+t.fontSize+" "+t.text.Replace("\n","~"):"")+(g?" a"+g.alpha:"")+(m?" @"+m.runtimeAnimatorController?.name:""));
 }
 File.WriteAllLines(dir+"/tree.txt",rows);rows.Clear();
 foreach(var file in Directory.GetFiles(U+"Motion","*.anim")){
 var c=AssetDatabase.LoadAssetAtPath<AnimationClip>(file);
 rows.Add(c.name+" "+c.length);
 foreach(var b in AnimationUtility.GetCurveBindings(c)){
 var k=AnimationUtility.GetEditorCurve(c,b);
 rows.Add(" "+b.path+" "+b.propertyName+" "+k.Evaluate(0).ToString("0.##")+" "+k.Evaluate(c.length*.5f).ToString("0.##")+" "+k.Evaluate(c.length).ToString("0.##"));
 }}
 File.WriteAllLines(dir+"/clips.txt",rows);Debug.Log("DONE");}
}
