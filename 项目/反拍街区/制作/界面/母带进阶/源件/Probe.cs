using System;using System.IO;using UnityEngine;using UnityEngine.UI;using UnityEditor;
public partial class Booth{
 public static void Probe(){
 Open();Show("HUD");string p="HUD/Proc1/Mastery/Crown";On("HUD/Proc1");On("HUD/Proc1/Mastery");On(p);
 var c=C("MTProc26");var image=F(p+"/Glyph").GetComponent<Image>();string report="";
 void Try(string mode){c.SampleAnimation(F(p).gameObject,.16f);report+=mode+" -> "+image.sprite.name+" y="+F(p).anchoredPosition.y+" a="+F(p).GetComponent<CanvasGroup>().alpha+"\n";}
 Try("direct");var animator=Comp<Animator>(F(p));Try("animator");animator.enabled=false;Try("disabled");animator.enabled=true;
 foreach(var b in AnimationUtility.GetObjectReferenceCurveBindings(c)){var d=AnimationUtility.GetObjectReferenceCurve(c,b)[0];var e=d;e.time=.32f;
 AnimationUtility.SetObjectReferenceCurve(c,b,new[]{d,e});}Try("double");
 foreach(string k in new[]{"Draft/Card1/Name","TourCrate/Slot1/Name","MasterTree/Rin/Detail/Kind","HUD/Proc1/State","Cast/Apai/Copy/Sample"}){var t=F(k).GetComponent<Text>();report+=k+" "+t.font.name+" "+t.fontStyle+"\n";}
 File.WriteAllText(dir+"/probe.txt",report);Close();}
}