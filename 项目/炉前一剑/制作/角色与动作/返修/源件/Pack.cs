// Only for the disposable authoring stage. No project scenes are exported.
using UnityEngine;
using UnityEditor;
using System;
using System.Linq;
using System.IO;
using Starter.Duel;
using Obj=UnityEngine.Object;
public static class Pack{
 const string folder="Assets/Game/Art/ForgeFightersR2";
 public static void Publish(){
  Export.Safe();
  if(!AssetDatabase.IsValidFolder(folder)){
   string fail=AssetDatabase.MoveAsset(Export.Home.TrimEnd('/'),folder);if(fail!="")throw new Exception(fail);
  }
  AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  foreach(string name in new[]{"Shijian","Xuanzhen"}){
   string key=folder+"/"+name+".prefab";
   foreach(string path in AssetDatabase.GetDependencies(key,true)){
    if((path.StartsWith("Assets/")&&!path.StartsWith(folder+"/"))||path.EndsWith(".cs")||path.EndsWith(".unity"))throw new Exception(path);
   }
   var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(key);
   var g=Obj.Instantiate(prefab);var rig=new FighterRig(g.transform,name=="Xuanzhen");
   foreach(var rend in g.GetComponentsInChildren<Renderer>())if(!rend.sharedMaterial||!rend.sharedMaterial.shader.isSupported||ShaderUtil.ShaderHasError(rend.sharedMaterial.shader))throw new Exception("shader");
   var a=g.GetComponent<Animation>();
   foreach(AnimationState state in a){
    rig.Sample(state.name,state.length*.57f);
    foreach(var c in AnimationUtility.GetCurveBindings(state.clip))if(!g.transform.Find(c.path))throw new Exception(c.path);
   }
   Debug.Log("CHECK isolated "+key+" slots "+a.GetClipCount()+" dependencies "+AssetDatabase.GetDependencies(key,true).Length);
   Obj.DestroyImmediate(g);
  }
  AssetDatabase.ExportPackage(folder,Path.GetFullPath("../ForgeFightersR2.unitypackage"),ExportPackageOptions.Recurse);
  Debug.Log("CHECK package ready");
 }
}
