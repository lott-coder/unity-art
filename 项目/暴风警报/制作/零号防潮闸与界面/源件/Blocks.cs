// Only in the disposable art project. Transcode world plates to power-of-two canvases for mip filtering + BC7, pad masthead to a block boundary.
// Source files are in Plates/ (copied from the art folder). Native Unity SpriteRenderers restore the original world dimensions.
using UnityEngine;
using UnityEditor;
using System.IO;
using Object=UnityEngine.Object;
public static class Blocks{
 public static void Align(){
 foreach(string f in Directory.GetFiles("Plates","SS_*.png")){
 var tex=new Texture2D(8,8,TextureFormat.RGBA32,false);
 tex.LoadImage(File.ReadAllBytes(f));int x=tex.width,y=tex.height;
 int w=(x+3)/4*4,h=(y+3)/4*4;var src=tex.GetPixels32();
 bool plate=!f.Contains("Mast");
 if(plate){w=f.Contains("Winch")?1024:2048;h=f.Contains("Winch")?2048:1024;tex.wrapMode=TextureWrapMode.Clamp;}
 var dst=new Color32[w*h];
 for(int j=0;j<h;j++)for(int i=0;i<w;i++)dst[j*w+i]=plate?(Color32)tex.GetPixelBilinear((i+.5f)/w,(j+.5f)/h):src[Mathf.Min(y-1,j)*x+Mathf.Min(x-1,i)];
 var t=new Texture2D(w,h,TextureFormat.RGBA32,false);t.SetPixels32(dst);t.Apply();
 File.WriteAllBytes(Signal.Dir+Path.GetFileName(f),t.EncodeToPNG());Object.DestroyImmediate(t);Object.DestroyImmediate(tex);}
 AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);Proof.Bake();}
}

