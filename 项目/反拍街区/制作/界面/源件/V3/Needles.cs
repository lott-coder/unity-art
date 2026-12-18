using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine.UI;
using System;
using System.Linq;
using T=UnityEngine.RectTransform;
public static partial class Studio {
 static void DeckMotor(){
   // Slow rotation on the phosphor halo keeps long reading holds alive. No shared transform channels.
   var hub=F("Relay/Body/Signal");var halo=(T)hub.Find("Rotor");
   if(!halo)halo=I(hub,"Rotor","AirBeam",0,0,899,899);
   var old=hub.GetComponent<Image>();UnityEngine.Object.DestroyImmediate(old);
   Track("PilotLoop",true);Angle("Rotor",true,0,0,10,360);
   var path=U+"Motion/PilotLoop.controller";
   var bank=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
   if(!bank)bank=AnimatorController.CreateAnimatorControllerAtPathWithClip(path,take);
   var ani=hub.gameObject.AddComponent<Animator>();ani.runtimeAnimatorController=bank;
   ani.updateMode=AnimatorUpdateMode.UnscaledTime;ani.cullingMode=AnimatorCullingMode.AlwaysAnimate;
 }
 // State-specific button marks are driven solely by their own active flag.
 static void PointerTracks(){
  foreach(string id in new[]{"Seal","Return","Sample","RouteTag","Line","Band"}){
   Track("Tap"+id);
   switch(id){
    case "Seal":
     Angle("Seal",false,0,-45,.089f,12,.18f,6);Scl("Seal",0,.52f,.075f,1.18f,.173f,1);
     Scl("Bars",0,.67f,.048f,1.17f,.13f,1);Angle("Bars",false,0,17,.087f,-2,.17f,6);break;
    case "Sample":X("Sample",0,113,.065f,195,.15f,180);Angle("Sample",false,0,-43,.082f,6,.15f,-4);break;
    case "RouteTag":X("RouteTag",0,251,.09f,326,.185f,313);Scl("RouteTag",0,.63f,.091f,1.13f,.18f,1);break;
    case "Return":X("Return",0,125,.082f,77,.19f,92);Scl("Return",0,.58f,.06f,1.12f,.2f,1);break;
    case "Line":case "Band":
     Curve("Guide",typeof(Transform),"m_LocalScale.x",false,0,.12f,.094f,1.03f,.18f,1);
     Scl("Tab",0,.6f,.069f,1.12f,.185f,1);
     if(id=="Band")X("Index",0,170,.078f,243,.20f,224);break;
   }
   var path=U+"Motion/Tap"+id+".controller";
   var bank=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
   if(!bank)bank=AnimatorController.CreateAnimatorControllerAtPathWithClip(path,take);
   foreach(var row in selectable){foreach(var el in row.Skip(1)){
     var m=F(row[0]+"/"+el+"/Mark");
     bool use=id=="Line"?m.Find("Guide")&&!m.Find("Index"):id=="Band"?m.Find("Index")!=null:m.Find(id)!=null;
     if(!use)continue;
     var an=m.gameObject.AddComponent<Animator>();an.runtimeAnimatorController=bank;
     an.updateMode=AnimatorUpdateMode.UnscaledTime;an.cullingMode=AnimatorCullingMode.AlwaysAnimate;
   }}
  }
 }
}
