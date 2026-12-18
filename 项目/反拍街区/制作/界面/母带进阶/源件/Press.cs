using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using O=UnityEngine.Object;
public partial class Booth{

 const string lime="DCFF14",cyan="25F6ED",paper="FFF6DF",dark="070918",amber="FFD15B",pink="FF75B4",ice="81E7FF",red="FF6539";
 static string[] artists={"Apai","Mio","Rin"},colors={lime,pink,ice};
 static string[] lanes={"Alley","Station","Harbor","Overpass","ColdCourt","DockRing","MirrorStudio","AerialTheater","Market","Ridge","Sail","Surf","Depot","Bloom"};
 static Color Col(string hex){if(!ColorUtility.TryParseHtmlString("#"+hex,out var v))throw new Exception(hex);return v;}
 static T Get<T>(string file)where T:O{var v=AssetDatabase.LoadAssetAtPath<T>(U+file);if(!v)throw new Exception(file);return v;}
 static Sprite S(string k)=>Get<Sprite>("Art/"+k+".png");
 static AnimationClip C(string k)=>Get<AnimationClip>("Motion/"+k+".anim");
 static T Comp<T>(RectTransform x)where T:Component{if(x.TryGetComponent<T>(out var q))return q;return x.gameObject.AddComponent<T>();}
 static void Pos(RectTransform r,float x,float y,float w,float h,float deg=0){
 r.anchoredPosition=new Vector2(x,y);r.sizeDelta=new Vector2(w,h);r.localScale=Vector3.one;r.localRotation=Quaternion.Euler(0,0,deg);}
 static RectTransform R(string p,float x,float y,float w,float h,float deg=0){
 var r=F(p);Pos(r,x,y,w,h,deg);return r;}
 static RectTransform Add(string p){
 if(!p.Contains('/'))p="/"+p;string path=p.Substring(0,p.LastIndexOf('/')),name=p.Substring(path.Length+1);
 var par=path==""?(RectTransform)root.transform:F(path);var old=par.Find(name);if(old)return (RectTransform)old;
 var go=new GameObject(name,typeof(RectTransform));go.layer=5;go.transform.SetParent(par,false);return (RectTransform)go.transform;}
 static Image Art(string p,string key,string tint="FFFFFF"){
 var r=Add(p);var i=Comp<Image>(r);i.sprite=S(key);i.color=Col(tint);i.preserveAspect=false;i.type=Image.Type.Simple;
 if(!r.GetComponent<Button>())i.raycastTarget=false;return i;}
 static RectTransform Pic(string p,string key,float x,float y,float w,float h,string tint="FFFFFF",float deg=0){
 var i=Art(p,key,tint);var r=i.rectTransform;Pos(r,x,y,w,h,deg);return r;}
 static void TextSize(Text t,int size,int low=0){
 t.fontSize=size;t.resizeTextForBestFit=low!=0;t.resizeTextMaxSize=size;t.resizeTextMinSize=low==0?size:low;t.horizontalOverflow=HorizontalWrapMode.Wrap;t.verticalOverflow=VerticalWrapMode.Truncate;}
 static Text Txt(string p,float x,float y,float w,float h,int size,string col,string s=null,int min=0,TextAnchor a=TextAnchor.MiddleCenter){
 var r=Add(p);var t=Comp<Text>(r);t.font=Get<Font>("Type/BackbeatSans.ttf");t.alignment=a;t.raycastTarget=false;
 if(s!=null)t.text=s;TextSize(t,size,min>0?min:Mathf.Max(17,size-4));t.color=Col(col);Pos(r,x,y,w,h);return t;}
 static void Hide(string p){F(p).gameObject.SetActive(false);}
 static CanvasGroup Group(string p,float alpha=1){var g=Comp<CanvasGroup>(F(p));g.alpha=alpha;g.interactable=false;g.blocksRaycasts=false;return g;}
 static void Slice(){
 var src = new Texture2D(2,2);
 src.LoadImage(File.ReadAllBytes(Environment.GetEnvironmentVariable("MASTERSOURCE")+"/原件/CoastalMasters.png"));
 for(int j=0;j<2;j++){
  var im=new Texture2D(src.width,437,TextureFormat.RGB24,false);
  im.SetPixels(src.GetPixels(0,j==0?450:2,src.width,437));im.Apply();
  File.WriteAllBytes(U+"Art/MT"+(j==0?"TideHall":"StormDeck")+".png",im.EncodeToPNG());O.DestroyImmediate(im);}
 O.DestroyImmediate(src);
 AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
 foreach(var file in Directory.GetFiles(U+"Art","MT*.png").Concat(Enumerable.Range(32,12).Select(num=>U+"Art/Disc"+num+".png"))){
 var importer=(TextureImporter)AssetImporter.GetAtPath(file.Replace('\\','/'));
 if(importer.textureType==TextureImporterType.Sprite)continue;
 importer.textureType=TextureImporterType.Sprite;importer.spriteImportMode=SpriteImportMode.Single;
 importer.alphaIsTransparency=true;importer.mipmapEnabled=false;importer.isReadable=false;importer.filterMode=FilterMode.Bilinear;importer.wrapMode=TextureWrapMode.Clamp;importer.textureCompression=TextureImporterCompression.Uncompressed;
 importer.npotScale=TextureImporterNPOTScale.None;importer.maxTextureSize=2048;var settings=new TextureImporterSettings();importer.ReadTextureSettings(settings);settings.spriteMeshType=SpriteMeshType.FullRect;settings.spriteGenerateFallbackPhysicsShape=false;importer.SetTextureSettings(settings);importer.SaveAndReimport();}
 }
 static void Curve(AnimationClip c,string p,string prop,params float[] v){
 Type t=typeof(Transform);
 if(prop=="x"||prop=="y"){t=typeof(RectTransform);prop="m_AnchoredPosition."+prop;}
 else if(prop=="a"){t=typeof(CanvasGroup);prop="m_Alpha";}
 else if(prop.StartsWith("s"))prop="m_LocalScale."+prop[1];else if(prop.StartsWith("r"))prop="localEulerAnglesRaw."+prop[1];
 var k=new AnimationCurve();for(int i=0;i<v.Length;i+=2)k.AddKey(new Keyframe(v[i],v[i+1]));
 for(int i=0;i<k.length;i++){AnimationUtility.SetKeyLeftTangentMode(k,i,AnimationUtility.TangentMode.ClampedAuto);AnimationUtility.SetKeyRightTangentMode(k,i,AnimationUtility.TangentMode.ClampedAuto);}
 AnimationUtility.SetEditorCurve(c,EditorCurveBinding.FloatCurve(p,t,prop),k);}
 static void Sc(AnimationClip c,string p,params float[] v){foreach(var t in new[]{"sx","sy"})Curve(c,p,t,v);}
 static AnimationClip Make(string n,string source=null){
 string path=U+"Motion/"+n+".anim";var c=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
 if(!c){c=new AnimationClip();AssetDatabase.CreateAsset(c,path);}
 if(source!=null)EditorUtility.CopySerialized(C(source),c);else c.ClearCurves();c.name=n;c.frameRate=60; EditorUtility.SetDirty(c);return c;}
 static void Ctrl(string p,AnimationClip clip,bool loop=false){
 var cfg=AnimationUtility.GetAnimationClipSettings(clip);cfg.loopTime=loop;AnimationUtility.SetAnimationClipSettings(clip,cfg);
 string file=U+"Motion/"+clip.name+".controller";var ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(file);
 if(!ctrl)ctrl=AnimatorController.CreateAnimatorControllerAtPathWithClip(file,clip);if(ctrl.layers.Length==0){ctrl.AddLayer("Base Layer");ctrl.AddMotion(clip);EditorUtility.SetDirty(ctrl);}if(!ctrl.layers[0].stateMachine.defaultState)throw new Exception(file);
 var a=Comp<Animator>(F(p));a.runtimeAnimatorController=ctrl;a.updateMode=AnimatorUpdateMode.UnscaledTime;a.cullingMode=AnimatorCullingMode.AlwaysAnimate;}
 public static void First(){Slice();Build();}
 public static void Build(){
 root=PrefabUtility.LoadPrefabContents(U+"BackbeatUI.prefab");
 try{Tree();Training();Additions();Seaside();PrefabUtility.SaveAsPrefabAsset(root,U+"BackbeatUI.prefab",out bool ok);if(!ok)throw new Exception("save");}
 finally{PrefabUtility.UnloadPrefabContents(root);}
 AssetDatabase.SaveAssets();AssetDatabase.Refresh();Debug.Log("DONE Press");
 }
}
