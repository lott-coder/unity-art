using System;
using System.Linq;
using UnityEngine;
using UnityEditor;
using System.IO;
public partial class Press {
 const string path="Assets/ChengCheng/";
 static string dest=Path.GetFullPath("..")+"/";
 static GameObject load(){
  var mi=(ModelImporter)AssetImporter.GetAtPath(path+"CC_Model.fbx");
  mi.animationType=ModelImporterAnimationType.Legacy;
  mi.importAnimation=true;mi.isReadable=false;mi.importCameras=false;mi.importLights=false;
  mi.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
  mi.importNormals=ModelImporterNormals.Import;mi.weldVertices=false;
  mi.SaveAndReimport();
  return UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(path+"CC_Model.fbx"));
 }
 public static void Check(){
  var go=load();File.WriteAllLines(dest+"bones.log",go.GetComponentsInChildren<Transform>().Select(t=>t.name+" "+t.position.ToString("F4")+" "+t.localScale+" "+t.rotation.ToString("F3")));
 }
}
