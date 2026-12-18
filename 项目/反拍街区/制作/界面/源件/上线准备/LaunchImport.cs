using UnityEngine;using UnityEditor;using System;
public static class LaunchImport{
 public static void Run(){
  foreach(var g in AssetDatabase.FindAssets("t:Texture2D",new[]{"Assets/Resources/Backbeat/UI/Art"})){
   var p=AssetDatabase.GUIDToAssetPath(g);if(!p.Contains("RouteScene")&&!p.EndsWith("TourRin00.png"))continue;
   var t=(TextureImporter)AssetImporter.GetAtPath(p);t.textureType=TextureImporterType.Sprite;t.spriteImportMode=SpriteImportMode.Single;t.alphaIsTransparency=true;t.mipmapEnabled=false;t.npotScale=TextureImporterNPOTScale.None;t.textureCompression=TextureImporterCompression.Uncompressed;t.maxTextureSize=2048;t.SaveAndReimport();
  }
  Debug.Log("LAUNCH_IMPORT_COMPLETE");
 }
}
