using UnityEngine;
using UnityEditor;
using System.IO;
public static class Probe {
 public static void Run() {
  foreach(var file in new[]{"Body","Pier"}){
    var path="Assets/Tide/Art/UI/Type/"+file+".ttf";
    var imp=(TrueTypeFontImporter)AssetImporter.GetAtPath(path);
    imp.fontTextureCase=FontTextureCase.Dynamic;
    imp.includeFontData=file=="Pier";
    if(file=="Body")imp.fontNames=new[]{"Microsoft YaHei","Microsoft YaHei UI","SimHei","Noto Sans SC","Arial"};
    imp.SaveAndReimport();
    Font f=AssetDatabase.LoadAssetAtPath<Font>(path);
    f.RequestCharactersInTexture("程澄0Aa",32,FontStyle.Bold);
    foreach(char c in "程澄0Aa") { CharacterInfo ci; Debug.Log("PRINT "+f+" "+string.Join(",",f.fontNames)+" "+f.dynamic+" "+c+" "+f.GetCharacterInfo(c,out ci,32,FontStyle.Bold)+" "+ci.advance); }
  }
 }
}
