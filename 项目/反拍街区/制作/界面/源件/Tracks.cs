using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using System;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 static AnimationClip take;
 static void Track(string name,bool loop=false){
  string file=U+"Motion/"+name+".anim";take=AssetDatabase.LoadAssetAtPath<AnimationClip>(file);
  if(take==null){take=new AnimationClip{name=name,legacy=false,frameRate=60};AssetDatabase.CreateAsset(take,file);}
  else take.ClearCurves();
  take.wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever;
  var s=AnimationUtility.GetAnimationClipSettings(take);s.loopTime=loop;AnimationUtility.SetAnimationClipSettings(take,s);
 }
 static void Curve(string path,Type type,string attr,bool straight,params float[] f){
  var crv=new AnimationCurve();
  for(int i=0;i<f.Length;i+=2)crv.AddKey(new Keyframe(f[i],f[i+1]));
  for(int i=0;i<crv.length;i++){
   var m=straight?AnimationUtility.TangentMode.Linear:AnimationUtility.TangentMode.ClampedAuto;
   AnimationUtility.SetKeyLeftTangentMode(crv,i,m);AnimationUtility.SetKeyRightTangentMode(crv,i,m);
  }
  AnimationUtility.SetEditorCurve(take,EditorCurveBinding.FloatCurve(path,type,attr),crv);
 }
 static void X(string p,params float[] f)=>Curve(p,typeof(T),"m_AnchoredPosition.x",false,f);
 static void Y(string p,params float[] f)=>Curve(p,typeof(T),"m_AnchoredPosition.y",false,f);
 static void Angle(string p,bool linear,params float[] f)=>Curve(p,typeof(Transform),"localEulerAnglesRaw.z",linear,f);
 static void Alpha(string p,params float[] f)=>Curve(p,typeof(CanvasGroup),"m_Alpha",false,f);
 static void Scl(string p,params float[] f){
  Curve(p,typeof(Transform),"m_LocalScale.x",false,f);
  Curve(p,typeof(Transform),"m_LocalScale.y",false,f);
 }
 static void Clips(){
  Track("TitleIdle",true);Angle("Platter",true,0,0,6,-360);
  var bop=new float[50];var seal=new float[50];var meter=new float[98];
  for(int i=0;i<25;i++){
   bop[i*2]=seal[i*2]=.25f*i;
   bop[2*i+1]=i%4==0?24:(i%2!=0?39:28);
   seal[2*i+1]=i%4==0?-14:(i%2!=0?-10:-16);
  }
  for(int i=0;i<49;i++){meter[2*i]=.125f*i;meter[2*i+1]=new[]{1f,.64f,.89f,.51f,.78f,.5f,.84f,.72f}[i%8];}
  Y("Radio",bop);
  Curve("Meter",typeof(Transform),"m_LocalScale.y",false,meter);
  for(int i=0;i<49;i++)meter[2*i+1]=new[]{1f,1.22f,1.08f,.96f,1f,1.16f,1.07f,.96f}[i%8];
  Scl("Blast",meter);Angle("Seal",false,seal);
  Angle("Radio",false,0,0,1.5f,-1,3,0,4.5f,1,6,0);
  Track("Page");Alpha("",0,0,.065f,.84f,.12f,1,.2f,1);X("",0,86,.105f,-4,.2f,0);
  Track("Focus");Scl("Icon",0,1,.08f,1.083f,.12f,1.07f);Y("Icon",0,142,.083f,163,.12f,160);Angle("Icon",false,0,0,.12f,8);
  Track("Drop");
  Alpha("Pressure",0,0,.054f,1,.166f,.86f,.24f,.35f);
  Scl("Pressure",0,.64f,.073f,1.06f,.24f,.94f);
  Alpha("Stamp",0,0,.05f,0,.093f,1,.24f,1);Scl("Stamp",0,1.42f,.05f,1.42f,.108f,.89f,.164f,1.06f,.24f,1);
  Angle("Stamp",false,0,24,.10f,7,.19f,13,.24f,11);Scl("Icon",0,1.07f,.065f,.96f,.128f,1.025f,.24f,1);
  Y("Icon",0,160,.071f,132,.133f,147,.24f,142);
  Angle("Icon",false,0,8,.24f,-81);
  Alpha("Needle",0,0,.034f,1,.24f,1);
  Angle("Needle",false,0,-37,.093f,7,.16f,-3,.24f,0);
  X("Needle",0,177,.09f,126,.16f,135,.24f,134);Y("Needle",0,233,.09f,190,.167f,204,.24f,202);
  Track("Hit");Scl("Count",0,1.18f,.04f,1.06f,.1f,1);Y("Count",0,27,.1f,22);
  Track("Promote");Alpha("Promoted",0,0,.038f,1,.21f,1,.28f,0);Y("Promoted",0,-43,.07f,-95,.18f,-88,.28f,-100);Scl("Promoted",0,.64f,.081f,1.22f,.18f,1,.28f,.96f);Scl("Rank",0,.84f,.058f,1.21f,.152f,.97f,.28f,1);Angle("Rank",false,0,-5,.064f,11,.16f,4,.28f,9);
  Alpha("Flare",0,0,.053f,1,.127f,1,.28f,0);Scl("Flare",0,.63f,.11f,1.18f,.28f,1.27f);
  Track("Duet");Alpha("",0,0,.034f,1,.34f,1,.48f,0);X("",0,-815,.083f,-679,.157f,-695,.35f,-695,.48f,-738);
  Angle("Ink",false,0,-6,.1f,2,.21f,0,.48f,0);
  Track("Clear");Alpha("",0,0,.07f,1,.58f,1,.76f,0);X("",0,-309,.115f,24,.206f,0,.58f,0,.76f,241);Scl("Label",0,.7f,.12f,1.15f,.26f,1,.76f,1);
  Track("Wipe");
  Curve("Curtain",typeof(T),"m_AnchorMin.x",false,0,-1.25f,.18f,0,.22f,0,.40f,1.25f);
  Curve("Curtain",typeof(T),"m_AnchorMax.x",false,0,-.25f,.18f,1,.22f,1,.40f,2.25f);
  Angle("Curtain/Spinner",true,0,0,.4f,-168);
  // Independent result stamps. Controls remain fixed and interactive on entry.
  foreach(bool won in new[]{true,false}){
   string name=won?"PressWin":"PressLoss";
   Track(name);
   Angle("Platter",false,0,won?43:-39,.36f,0);
   Scl("Burst",0,.82f,.14f,1.014f,.27f,1);
   if(won){
    Scl("Label",0,.87f,.103f,1.074f,.21f,1);Angle("Label",false,0,8,.12f,1,.21f,2);
   }else{
    X("Label",0,250,.056f,329,.09f,299,.124f,315,.148f,308);
    Angle("Label",false,0,7,.17f,2);
   }
   Scl("Seal",0,.03f,.07f,.03f,.18f,1.2f,.25f,.98f,.34f,1);
   Angle("Seal",false,0,-58,.18f,24,.34f,14);
   var file=U+"Motion/"+name+".controller";
   var machine=AssetDatabase.LoadAssetAtPath<AnimatorController>(file);
   if(!machine)machine=AnimatorController.CreateAnimatorControllerAtPathWithClip(file,take);
   var animator=root.Find("Result/"+(won?"Victory":"Defeat")).gameObject.AddComponent<Animator>();
   animator.runtimeAnimatorController=machine;animator.updateMode=AnimatorUpdateMode.UnscaledTime;
   animator.cullingMode=AnimatorCullingMode.AlwaysAnimate;
  }
 }
}
