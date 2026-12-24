// Offline sprite ingest for the isolated authoring project only.
using UnityEditor;
using UnityEngine;
using System;
using System.IO;
using System.Linq;
class InkImport : AssetPostprocessor {
    void OnPreprocessTexture() {
        if(!assetPath.StartsWith("Assets/InkArc/Art/"))return;
        var imp=(TextureImporter)assetImporter;
        string id=Path.GetFileNameWithoutExtension(assetPath);
        imp.mipmapEnabled=false;
        imp.wrapMode=TextureWrapMode.Clamp;
        imp.filterMode=FilterMode.Bilinear;
        imp.npotScale=TextureImporterNPOTScale.None;
        imp.textureCompression=TextureImporterCompression.Uncompressed;
        imp.alphaIsTransparency=true;
        if(id=="Brush")return;
        var r=File.ReadLines("../Sprites.csv").First(l=>l.StartsWith(id+",")).Split(',');
        var pos=new Vector2(float.Parse(r[5])/float.Parse(r[3]),float.Parse(r[6])/float.Parse(r[4]));
        imp.textureType=TextureImporterType.Sprite;
        imp.spriteImportMode=SpriteImportMode.Single;
        imp.spritePixelsPerUnit=int.Parse(r[7]);
        TextureImporterSettings ts=new TextureImporterSettings();
        imp.ReadTextureSettings(ts);
        ts.spriteMeshType=SpriteMeshType.FullRect;
        ts.spriteAlignment=(int)SpriteAlignment.Custom;
        ts.spritePivot=pos;
        ts.spriteExtrude=0;
        imp.SetTextureSettings(ts);
    }
}
public static class InkCheck {
    public static void Probe(){
        var root=new GameObject("Probe");
        var t=root.AddComponent<TrailRenderer>();
        foreach(var binding in AnimationUtility.GetAnimatableBindings(root,root))
            if(binding.type==typeof(TrailRenderer))Debug.Log("INK_PROP "+binding.propertyName);
        Debug.Log("INK "+SystemInfo.graphicsDeviceName+" "+QualitySettings.activeColorSpace+" "+Application.unityVersion);
    }
}
