using System;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using Object=UnityEngine.Object;
public static partial class RailArt {
 static string src=@"D:\Learning\Unity\Unity美术\项目\逆晓列车\行车册";
 static string[] faces={"Microsoft YaHei UI","Microsoft YaHei","PingFang SC","Noto Sans CJK SC","WenQuanYi Zen Hei","Arial"};
 static Font UI;
 public static void Probe(){
 Font f=Font.CreateDynamicFontFromOSFont(faces,32);
 f.name="RailSans";
 AssetDatabase.CreateAsset(f,"Assets/RailSans.fontsettings");
 var mat=f.material; var tex=mat.mainTexture; mat.name="RailSans Ink"; tex.name="RailSans Atlas"; mat.hideFlags=HideFlags.HideInHierarchy; tex.hideFlags=HideFlags.HideInHierarchy; AssetDatabase.AddObjectToAsset(tex,f); AssetDatabase.AddObjectToAsset(mat,f); EditorUtility.SetDirty(f); AssetDatabase.SaveAssets();
 Debug.Log("Saved "+f+" "+f.HasCharacter('晓')+" "+f.material);
 }
 public static void Reopen(){
 UI=AssetDatabase.LoadAssetAtPath<Font>("Assets/RailSans.fontsettings");
 Debug.Log("Loaded "+UI+" "+UI.HasCharacter('晓')+" "+UI.material+" "+string.Join(",",UI.fontNames));
 }
}

