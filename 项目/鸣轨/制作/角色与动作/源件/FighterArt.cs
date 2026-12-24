// Editor-only import recipe for the independent temporary art workspace. No code is shipped.
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine.UI;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
public static class FighterArt {
    const string dir="Assets/RailFighters/";
    static string workspace;
    static string FileOf(string f) => Path.Combine(workspace,f);
    static void Check(){
        workspace=Path.GetFullPath(Application.dataPath+"/../..");
        if (File.ReadAllText(FileOf("owner.txt")).Trim()!="RailFighters-01a29d33-fdf6")throw new InvalidOperationException();
    }
    static string Name(string id)=>id=="J"?"RailJin":"RailXi";
    static Sprite Sprite(string id) => AssetDatabase.LoadAssetAtPath<Sprite>(dir+"Cels/RailCel"+id+".png");
    public static void Bake(){
        Check();
        Directory.CreateDirectory(dir+"Motion");Directory.CreateDirectory(dir+"Cels");
        foreach(string p in Directory.GetFiles(FileOf("Input"),"*.png"))File.Copy(p,dir+"Cels/"+Path.GetFileName(p),true);
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        foreach(string p in Directory.GetFiles(dir+"Cels","*.png")){
            var ti=(TextureImporter)AssetImporter.GetAtPath(p);
            bool j=Path.GetFileName(p).StartsWith("RailCelJ");
            ti.textureType=TextureImporterType.Sprite;
            ti.spriteImportMode=SpriteImportMode.Single;
            ti.textureCompression=TextureImporterCompression.Uncompressed;
            ti.alphaIsTransparency=true;ti.sRGBTexture=true;ti.npotScale=TextureImporterNPOTScale.None;
            ti.mipmapEnabled=false;ti.filterMode=FilterMode.Bilinear;ti.wrapMode=TextureWrapMode.Clamp;
            ti.spritePixelsPerUnit=240;
            var s=new TextureImporterSettings();ti.ReadTextureSettings(s);
            s.spriteMeshType=SpriteMeshType.FullRect;s.spriteAlignment=(int)SpriteAlignment.Custom;
            s.spritePivot=j?new Vector2(436f/992,38f/704):new Vector2(496f/1248,80f/864);
            ti.SetTextureSettings(s);ti.SaveAndReimport();
        }
        foreach(string role in new[]{"J","X"}){
            string key=Name(role);
            var go=new GameObject(key,typeof(RectTransform),typeof(CanvasRenderer));
            var image=go.AddComponent<Image>();image.raycastTarget=false;
            image.sprite=Sprite(role+"A0");
            var size=image.sprite.rect.size;
            image.rectTransform.sizeDelta=size/2.4f;image.rectTransform.pivot=image.sprite.pivot/size;
            image.rectTransform.anchoredPosition=Vector2.zero;
            var anim=go.AddComponent<Animator>();anim.enabled=false; string cp=dir+"Motion/"+key+".controller";var controller=AssetDatabase.LoadAssetAtPath<AnimatorController>(cp);if(!controller)controller=AnimatorController.CreateAnimatorControllerAtPath(cp);var machine=controller.layers[0].stateMachine;foreach(var old in machine.states)machine.RemoveState(old.state);anim.runtimeAnimatorController=controller;
            foreach(var line in File.ReadAllLines(FileOf("Timeline.txt")).Where(a=>a.StartsWith(role+" "))){
                var cols=line.Split(' ');string id=cols[1], dst=dir+"Motion/"+key+id+".anim";
                int n=int.Parse(cols[2]);
                bool loop=new[]{"Idle","Forward","Back"}.Contains(id);
                AnimationClip clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(dst);
                if(!clip){
                    clip=new AnimationClip();AssetDatabase.CreateAsset(clip,dst);
                }
                clip.name=id;clip.legacy=false;clip.frameRate=60f;
                clip.wrapMode=loop?WrapMode.Loop:WrapMode.ClampForever;
                var keys=new List<ObjectReferenceKeyframe>();
                foreach(string pair in cols.Skip(3)){
                    var part=pair.Split(':');
                    var cel=Sprite(role+part[1]);
                    if(!cel)throw new Exception("No cel "+pair);
                    keys.Add(new ObjectReferenceKeyframe{time=int.Parse(part[0])/60f,value=cel});
                }
                keys.Add(new ObjectReferenceKeyframe{time=(n-1)/60f,value=keys.Last().value});
                AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve("",typeof(Image),"m_Sprite"),keys.ToArray());
                var settings=AnimationUtility.GetAnimationClipSettings(clip);settings.loopTime=loop;settings.stopTime=n/60f;
                AnimationUtility.SetAnimationClipSettings(clip,settings);EditorUtility.SetDirty(clip);
                var state=machine.AddState(id);state.motion=clip;if(id=="Idle")machine.defaultState=state;
            }
            PrefabUtility.SaveAsPrefabAsset(go,dir+key+".prefab");
            UnityEngine.Object.DestroyImmediate(go);
        }
        AssetDatabase.SaveAssets();Verify();
    }
    public static void Verify(){
        Check();
        var summary=new List<string>{Application.unityVersion+" UGUI Image + Animator | bilateral sample test"};
        var used=new HashSet<string>();
        foreach(string role in new[]{"J","X"}){
            var root=AssetDatabase.LoadAssetAtPath<GameObject>(dir+Name(role)+".prefab");
            var go=UnityEngine.Object.Instantiate(root);
            var anim=go.GetComponent<Animator>();var clips=anim.runtimeAnimatorController.animationClips;
            var im=go.GetComponent<Image>();
            summary.Add(Name(role)+" rect "+im.rectTransform.sizeDelta+" pivot "+im.rectTransform.pivot+" clips "+clips.Length);
            if(clips.Length!=12||anim.enabled)throw new Exception("Animation setup "+role);
            foreach(var line in File.ReadAllLines(FileOf("Timeline.txt")).Where(a=>a.StartsWith(role+" "))){
                var cols=line.Split(' ');var id=cols[1];int n=int.Parse(cols[2]);
                var clip=clips.FirstOrDefault(c=>c.name==id);
                if(!clip)throw new Exception("Missing clip "+role+id+" "+string.Join(",",clips.Select(c=>c.name)));
                if(clip.legacy || Mathf.Abs(clip.length*60-n)>.01)throw new Exception("Duration "+role+id+" "+clip.length);
                foreach(int facing in new[]{1,-1}){
                    go.transform.localScale=new Vector3(facing,1,1);
                    for(int t=0;t<n;t++){
                        var part=cols.Skip(3).Select(a=>a.Split(':')).Last(c=>int.Parse(c[0])<=t);
                        var expected="RailCel"+role+part[1];
                        clip.SampleAnimation(go,t/60f);
                        if(!im.sprite||im.sprite.name!=expected||go.transform.localScale.x!=facing||im.rectTransform.anchoredPosition.sqrMagnitude>.01)
                            throw new Exception("Sample mismatch "+role+id+" at "+t+" expected "+expected+" actual "+im.sprite);
                        used.Add(im.sprite.name);
                    }
                }
                summary.Add(role+" "+id+" "+n+" ticks x 2 directions OK");
            }
            UnityEngine.Object.DestroyImmediate(go);
        }
        summary.Add("Unique sprites: "+used.Count);
        File.WriteAllLines(FileOf("Unity-test.txt"),summary);
        Debug.Log("RAIL VERIFICATION PASSED");
    }
}



