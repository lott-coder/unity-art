// Offline only. Run in an isolated, empty Unity 2021.3 project.
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.Animations;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System;
public static class RailBake {
    const string root="Assets/RailImpact/";
    static void Gate(){
        var owner=Path.GetFullPath(Application.dataPath+"/../../owner.txt");
        if(!File.Exists(owner)||File.ReadAllText(owner).Trim()!="RailStrike_01a29d34")throw new Exception("Independent project only");
    }
    public static void Bake(){
        Gate();
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        foreach(string file in Directory.GetFiles(root+"Frames","*.png")){
            var tex=(TextureImporter)AssetImporter.GetAtPath(file);
            tex.textureType=TextureImporterType.Sprite;
            tex.spriteImportMode=SpriteImportMode.Single;
            tex.spritePixelsPerUnit=100;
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
        foreach(string file in Directory.GetFiles(root+"Audio","*.wav")){
            var importer=(AudioImporter)AssetImporter.GetAtPath(file);
            var set=importer.defaultSampleSettings;
            set.compressionFormat=AudioCompressionFormat.PCM;
            set.loadType=AudioClipLoadType.DecompressOnLoad;
            set.sampleRateSetting=AudioSampleRateSetting.PreserveSampleRate;
            importer.defaultSampleSettings=set;
            importer.forceToMono=false;
            importer.preloadAudioData=true;
            importer.SaveAndReimport();
        }
        if(!Directory.Exists(root+"Motion"))AssetDatabase.CreateFolder("Assets/RailImpact","Motion");
        foreach(var id in new[]{"JinLight","JinHeavy","JinAir","XiLight","XiHeavy","XiAir","Guard"}){
            var clip=new AnimationClip{name="RailBurst"+id,frameRate=60,wrapMode=WrapMode.Once};
            var obj=new GameObject("RailFx"+id,typeof(RectTransform),typeof(CanvasRenderer));
            var sr=obj.AddComponent<Image>();sr.raycastTarget=false;
            var curve=EditorCurveBinding.PPtrCurve("",typeof(Image),"m_Sprite");
            var ticks=id.EndsWith("Heavy")?new[]{0,1,3,5,7,9,11}:id.EndsWith("Air")?new[]{0,1,2,4,5,7,8}:new[]{0,1,2,3,4,5,6};
            var keys=new ObjectReferenceKeyframe[7];
            for(int i=0;i<=6;i++){
                var im=i<6?AssetDatabase.LoadAssetAtPath<Sprite>(root+"Frames/Rail"+id+"_"+i+".png"):null;
                if(i<6&&!im)throw new Exception("missing sprite "+id+i);
                keys[i]=new ObjectReferenceKeyframe{time=ticks[i]/60f,value=im};
                if(i==0){sr.sprite=im;sr.rectTransform.sizeDelta=im.rect.size;}
            }
            AnimationUtility.SetObjectReferenceCurve(clip,curve,keys);
                        var enable=EditorCurveBinding.FloatCurve("",typeof(Image),"m_Enabled");
            AnimationUtility.SetEditorCurve(clip,enable,new AnimationCurve(new Keyframe(0,1,0,float.PositiveInfinity),new Keyframe(ticks[6]/60f,0,float.PositiveInfinity,0)));
            var cs=AnimationUtility.GetAnimationClipSettings(clip);cs.loopTime=false;cs.stopTime=ticks[6]/60f;
            AnimationUtility.SetAnimationClipSettings(clip,cs);
            AssetDatabase.CreateAsset(clip,root+"Motion/"+clip.name+".anim");
            var ctrl=AnimatorController.CreateAnimatorControllerAtPathWithClip(root+"Motion/RailOnce"+id+".controller",clip);
            var anim=obj.AddComponent<Animator>();anim.runtimeAnimatorController=ctrl;
            anim.cullingMode=AnimatorCullingMode.AlwaysAnimate;
            anim.updateMode=AnimatorUpdateMode.UnscaledTime;
            var src=obj.AddComponent<AudioSource>();src.clip=AssetDatabase.LoadAssetAtPath<AudioClip>(root+"Audio/RailHit"+id+".wav");
            src.spatialBlend=0;src.dopplerLevel=0;src.playOnAwake=true;src.loop=false;
            PrefabUtility.SaveAsPrefabAsset(obj,root+obj.name+".prefab");
            UnityEngine.Object.DestroyImmediate(obj);
        }
        AssetDatabase.SaveAssets();
        Verify();
    }
    static int ticksFor(string key)=>key.Contains("Heavy")?11:key.Contains("Air")?8:6;
    public static void Verify(){
        Gate();
        var lines=new List<string>{Application.unityVersion};
        foreach(string file in Directory.GetFiles(root+"Audio","*.wav")){
            var wav=AssetDatabase.LoadAssetAtPath<AudioClip>(file);
            if(!wav||wav.frequency!=48000||wav.channels!=(file.Contains("Platform")?2:1))throw new Exception(file);
            lines.Add(wav.name+" "+wav.channels+"ch "+wav.samples);
        }
        foreach(string file in Directory.GetFiles(root,"*.prefab")){
            var p=AssetDatabase.LoadAssetAtPath<GameObject>(file);
            var anim=p.GetComponent<Animator>();var src=p.GetComponent<AudioSource>();
            var clip=anim.runtimeAnimatorController.animationClips.Single();
            if(!src.clip||!src.playOnAwake||src.loop||clip.isLooping)throw new Exception("playback "+file);
            var test=UnityEngine.Object.Instantiate(p);
            var sr=test.GetComponent<Image>();
            var series=new List<string>();
            for(int rep=0;rep<2;rep++)
            for(int i=0;i<=Mathf.RoundToInt(clip.length*60)+1;i++){
                clip.SampleAnimation(test,(i+.01f)/60f);
                if(rep==0)series.Add(sr.sprite?sr.sprite.name.Split('_').Last():"off");
                if((i<ticksFor(file)&&(!sr.sprite||!sr.enabled))||(i>=ticksFor(file)&&(sr.sprite||sr.enabled)))throw new Exception(file+" at "+i);
            }
            lines.Add(p.name+" "+src.clip.name+" "+string.Join(",",series));
            UnityEngine.Object.DestroyImmediate(test);
        }
        File.WriteAllLines("../unity-check.txt",lines);
        Debug.Log("Rail verified.");
    }
}

