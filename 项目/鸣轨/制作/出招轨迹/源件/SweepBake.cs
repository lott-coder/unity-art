// Offline Unity 2021.3.53f1 only. Empty project. Never install in the game.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
public static class SweepBake {
    const string Root="Assets/RailSweep/";
    static readonly string[] layers={"Wake","Edge"};
    [Serializable] public class Entry {public string key; public int[] bounds,ticks;}
    [Serializable] public class Sheet {public Entry[] data;}
    static Entry[] Parts(){
        if(File.ReadAllText("../owner.txt").Trim()!="RailSweep_01a29d34")throw new Exception("Independent project only");
        return JsonUtility.FromJson<Sheet>("{\"data\":"+File.ReadAllText("../timing.json")+"}").data;
    }
    public static void Bake(){
        var parts=Parts();
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        foreach(string path in Directory.GetFiles(Root+"Frames","*.png")){
            var tex=(TextureImporter)AssetImporter.GetAtPath(path);
            tex.textureType=TextureImporterType.Sprite;
            tex.spriteImportMode=SpriteImportMode.Single;
            tex.spritePixelsPerUnit=150;
            tex.textureCompression=TextureImporterCompression.Uncompressed;
            tex.mipmapEnabled=false;
            tex.alphaIsTransparency=true;
            tex.filterMode=FilterMode.Bilinear;
            tex.npotScale=TextureImporterNPOTScale.None;
            tex.wrapMode=TextureWrapMode.Clamp;
            var s=new TextureImporterSettings();tex.ReadTextureSettings(s);
            s.spriteMeshType=SpriteMeshType.FullRect;
            tex.SetTextureSettings(s);
            tex.SaveAndReimport();
        }
        if(!Directory.Exists(Root+"Motion"))AssetDatabase.CreateFolder("Assets/RailSweep","Motion");
        foreach(var p in parts){
            var obj=new GameObject("RailSweep"+p.key,typeof(RectTransform));
            var root=(RectTransform)obj.transform;
            root.sizeDelta=Vector2.zero;
            var clip=new AnimationClip{name="RailStroke"+p.key,frameRate=60,wrapMode=WrapMode.Once};
            var end=p.ticks[8]/60f;
            foreach(var layer in layers){
                var child=new GameObject(layer,typeof(RectTransform),typeof(CanvasRenderer),typeof(Image));
                var im=child.GetComponent<Image>();im.raycastTarget=false;
                var rect=im.rectTransform;
                rect.SetParent(root,false);
                rect.sizeDelta=new Vector2(p.bounds[2],p.bounds[3]);
                rect.anchoredPosition=new Vector2(p.bounds[0]+p.bounds[2]*.5f,-p.bounds[1]-p.bounds[3]*.5f);
                var frames=new ObjectReferenceKeyframe[9];
                for(int i=0;i<9;i++){
                    string path=Root+"Frames/Ink"+p.key+layer+"_"+i+".png";
                    var spr=i==8?null:AssetDatabase.LoadAssetAtPath<Sprite>(path);
                    if(i<8&&(!spr||spr.rect.size!=rect.sizeDelta*1.5f))throw new Exception(path);
                    frames[i]=new ObjectReferenceKeyframe{time=p.ticks[i]/60f,value=spr};
                    if(i==0)im.sprite=spr;
                }
                AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve(layer,typeof(Image),"m_Sprite"),frames);
                AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(layer,typeof(Image),"m_Enabled"),new AnimationCurve(new Keyframe(0,1,0,float.PositiveInfinity),new Keyframe(end,0,float.PositiveInfinity,0)));
            }
            var cs=AnimationUtility.GetAnimationClipSettings(clip);cs.loopTime=false;cs.stopTime=end;
            AnimationUtility.SetAnimationClipSettings(clip,cs);
            AssetDatabase.CreateAsset(clip,Root+"Motion/"+clip.name+".anim");
            var ctrl=AnimatorController.CreateAnimatorControllerAtPathWithClip(Root+"Motion/RailDraw"+p.key+".controller",clip);
            var anim=obj.AddComponent<Animator>();anim.runtimeAnimatorController=ctrl;
            anim.cullingMode=AnimatorCullingMode.AlwaysAnimate;
            anim.updateMode=AnimatorUpdateMode.UnscaledTime;
            PrefabUtility.SaveAsPrefabAsset(obj,Root+obj.name+".prefab");
            UnityEngine.Object.DestroyImmediate(obj);
        }
        AssetDatabase.SaveAssets();Verify();
    }
    public static void Verify(){
        var parts=Parts();
        var report=new List<string>{Application.unityVersion+" 60Hz 2x mirror/restart, 2 planes"};
        foreach(var p in parts){
            var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(Root+"RailSweep"+p.key+".prefab");
            var test=UnityEngine.Object.Instantiate(prefab);
            var animator=test.GetComponent<Animator>();
            var clip=animator.runtimeAnimatorController.animationClips.Single();
            if(clip.isLooping||animator.updateMode!=AnimatorUpdateMode.UnscaledTime||test.GetComponentsInChildren<AudioSource>().Length!=0)throw new Exception(p.key);
            var ticks=new List<string>();
            for(int rep=0;rep<2;rep++){
                test.transform.localScale=new Vector3(rep==0?1:-1,1,1);
                for(int t=0;t<=p.ticks[8]+2;t++){
                    clip.SampleAnimation(test,(t+.01f)/60f);
                    int f=Array.FindLastIndex(p.ticks,n=>n<=t);
                    foreach(string layer in layers){
                        var im=test.transform.Find(layer).GetComponent<Image>();
                        if(im.raycastTarget||im.enabled!=(f<8)||(f==8&&im.sprite)||(f<8&&(!im.sprite||im.sprite.name!="Ink"+p.key+layer+"_"+f)))throw new Exception(p.key+" "+layer+" "+t);
                        if((im.rectTransform.anchoredPosition-new Vector2(im.rectTransform.sizeDelta.x*.5f,-im.rectTransform.sizeDelta.y*.5f))!=new Vector2(p.bounds[0],-p.bounds[1]))throw new Exception("pivot");
                    }
                    if(rep==0)ticks.Add(f>=8?"off":f.ToString());
                }
            }
            report.Add(p.key+" "+string.Join(",",ticks));
            UnityEngine.Object.DestroyImmediate(test);
        }
        File.WriteAllLines("../sweep-check.txt",report);
    }
}
