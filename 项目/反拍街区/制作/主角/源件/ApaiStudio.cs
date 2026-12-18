// Offline import and native readback only. Never install in the live project.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
public static class ApaiStudio
{
    const string hero="Assets/Resources/Backbeat/Hero/";
    const string atlas="Assets/Backbeat/Art/Apai/Apai_";
    static string file(string name) => Path.GetFullPath("../Bake/"+name);
    static IEnumerable<string[]> rows(string name) => File.ReadAllLines(file(name+".tsv")).Select(s=>s.Split('\t'));
    static Dictionary<string,Sprite> frames = new Dictionary<string,Sprite>();
    static void Check(bool pass, string reason) { if(!pass) throw new Exception("APAI_FAIL "+reason); }
    static void Textures(bool apply){
        foreach(var page in rows("sprites").GroupBy(r=>r[0])){
            string path=atlas+page.Key+".png";
            var importer=(TextureImporter)AssetImporter.GetAtPath(path);
            if(apply){
                importer.textureType=TextureImporterType.Sprite;
                importer.spriteImportMode=SpriteImportMode.Multiple;
                importer.maxTextureSize=2048;
                importer.mipmapEnabled=false;
                importer.alphaIsTransparency=true;
                importer.isReadable=false;
                importer.sRGBTexture=true;
                importer.filterMode=FilterMode.Bilinear;
                importer.wrapMode=TextureWrapMode.Clamp;
                importer.spritePixelsPerUnit=120;
                importer.npotScale=TextureImporterNPOTScale.None;
                importer.textureCompression=TextureImporterCompression.Uncompressed;
                var settings=new TextureImporterSettings();
                importer.ReadTextureSettings(settings);
                settings.spriteMeshType=SpriteMeshType.FullRect;
                settings.spriteGenerateFallbackPhysicsShape=false;
                importer.SetTextureSettings(settings);
                importer.spritesheet=page.Select(r=>new SpriteMetaData{
                    name=r[1],alignment=9,
                    rect=new Rect(int.Parse(r[2]),int.Parse(r[3]),int.Parse(r[4]),int.Parse(r[5])),
                    pivot=new Vector2(int.Parse(r[6])/(float)int.Parse(r[4]),int.Parse(r[7])/(float)int.Parse(r[5]))}).ToArray();
                importer.SaveAndReimport();
            }
            var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            Debug.Log("APAI_SHEET "+path+" "+tex.width+"x"+tex.height+" "+tex.format);
            foreach(var sp in AssetDatabase.LoadAllAssetsAtPath(path).OfType<Sprite>()) frames.Add(sp.name,sp);
            foreach(var row in page){
                Sprite s=frames[row[1]];
                Check(s.pixelsPerUnit==120 && Mathf.Abs(s.pivot.x-int.Parse(row[6]))<0.002f && Mathf.Abs(s.pivot.y-int.Parse(row[7]))<0.002f,"pivot "+row[1]+" "+s.pivot);
                Check(s.texture==tex && s.vertices.Length==4,"texture "+row[1]);
            }
        }
    }
    public static void Import(){
        Textures(true);
        foreach(var row in rows("timings")){
            var binding=EditorCurveBinding.PPtrCurve("",typeof(SpriteRenderer),"m_Sprite");
            var clip=new AnimationClip{name=row[0],frameRate=60};
            var curve=row.Skip(3).Select(str=>str.Split('=')).Select(v=>new ObjectReferenceKeyframe{time=int.Parse(v[0])/60f,value=frames[v[1]]}).ToList();
            float last=(int.Parse(row[1])-1)/60f;
            if(last>curve.Last().time)curve.Add(new ObjectReferenceKeyframe{time=last,value=curve.Last().value});
            AnimationUtility.SetObjectReferenceCurve(clip,binding,curve.ToArray());
            var cfg=AnimationUtility.GetAnimationClipSettings(clip);
            cfg.loopTime=row[2]=="1";
            AnimationUtility.SetAnimationClipSettings(clip,cfg);
            string path=hero+"Motion/"+row[0]+".anim";
            var prior=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
            if(prior)EditorUtility.CopySerialized(clip,prior);
            else AssetDatabase.CreateAsset(clip,path);
        }
        var body=new GameObject("Apai");
        body.AddComponent<Animator>().cullingMode=AnimatorCullingMode.AlwaysAnimate;
        var sr=body.AddComponent<SpriteRenderer>();
        sr.sprite=frames["Apai_Idle_00"];
        sr.spriteSortPoint=SpriteSortPoint.Pivot;
        PrefabUtility.SaveAsPrefabAsset(body,hero+"Apai.prefab");
        UnityEngine.Object.DestroyImmediate(body);
        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Debug.Log("APAI_BAKED "+frames.Count);
        Verify();
    }
    public static void Verify(){
        if(frames.Count==0) Textures(false);
        var prefab=Resources.Load<GameObject>("Backbeat/Hero/Apai");
        Check(prefab,"prefab");
        var go=UnityEngine.Object.Instantiate(prefab);
        var sr=go.GetComponent<SpriteRenderer>();
        Check(sr && sr.sprite==frames["Apai_Idle_00"] && sr.sharedMaterial,"body");
        var log=new List<string>{"name\tticks\tloop\tkeys\tsamples\tfailed"};
        int samples=0,errors=0;
        foreach(var row in rows("timings")){
            var clip=Resources.Load<AnimationClip>("Backbeat/Hero/Motion/"+row[0]);
            int end=int.Parse(row[1]);
            Check(clip && clip.frameRate==60,"clip "+row[0]);
            var bindings=AnimationUtility.GetObjectReferenceCurveBindings(clip);
            Check(bindings.Length==1 && bindings[0].propertyName=="m_Sprite" && bindings[0].path=="" && AnimationUtility.GetCurveBindings(clip).Length==0,"binding "+row[0]);
            var keys=AnimationUtility.GetObjectReferenceCurve(clip,bindings[0]);
            int fails=0;
            if(Mathf.Abs(clip.length*60-end)>.002f||clip.isLooping!=(row[2]=="1")){fails++; Debug.LogError("APAI_LENGTH "+row[0]+" "+clip.length*60+" expected "+end+" loop "+clip.isLooping);}
            foreach(bool flip in new bool[]{true,false}){
                sr.flipX=flip;
                for(int n=0;n<end;n++){
                    var expected=row.Skip(3).Select(q=>q.Split('=')).Last(v=>int.Parse(v[0])<=n)[1];
                    clip.SampleAnimation(go,Mathf.Min(n*(1f/60f),clip.length-.0001f));
                    if(!sr.sprite || sr.sprite!=frames[expected] || sr.flipX!=flip || go.transform.localPosition!=Vector3.zero){
                        if(fails<4)Debug.LogError("APAI_SAMPLE "+row[0]+" "+n+" expected "+expected+" got "+sr.sprite);
                        fails++;
                    }
                    samples++;
                }
            }
            log.Add(string.Join("\t",row[0],end,clip.isLooping,keys.Length,end*2,fails));errors+=fails;
        }
        UnityEngine.Object.DestroyImmediate(go);
        File.WriteAllLines(file("Readback.tsv"),log);
        Debug.Log("APAI_CHECKED sprites="+frames.Count+" samples="+samples+" errors="+errors);
        Check(errors==0,"readback errors "+errors);
    }

    public static void Photograph(){
        Verify();
        var prefab=Resources.Load<GameObject>("Backbeat/Hero/Apai");
        var cam=new GameObject("Lens").AddComponent<Camera>();
        cam.orthographic=true; cam.orthographicSize=5;
        cam.transform.position=new Vector3(0,0,-10);
        cam.backgroundColor=new Color32(31,28,50,255);
        cam.clearFlags=CameraClearFlags.SolidColor;
        var texture=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32);
        cam.targetTexture=texture;
        var shots=new string[]{"Idle:4","Jab:5","Elbow:6","Sweep:9","Duck:7","Shoulder:8","Break:12","Lift:9","Windmill:11","Chase:6","AirLeft:5","AirRight:6","Slam:6","Slide:7","Bounce:7","AirSlide:7","Swap:0","Swap:4","Win:21","Lose:48"};
        for(int i=0;i<shots.Length;i++){
            var q=shots[i].Split(':');
            var actor=UnityEngine.Object.Instantiate(prefab);
            actor.transform.position=new Vector3((i%5-2)*3.48f-.16f,2.62f-2.46f*(i/5)+(i==12||i==14?.39f:0f),0);
            var sr=actor.GetComponent<SpriteRenderer>();
            sr.flipX=(i==16||i==17);
            var clip=Resources.Load<AnimationClip>("Backbeat/Hero/Motion/"+q[0]);
            clip.SampleAnimation(actor,int.Parse(q[1])/60f);
            Debug.Log("APAI_POSE "+q[0]+" "+sr.sprite.name);
        }
        cam.Render();
        RenderTexture.active=texture;
        var im=new Texture2D(1920,1080,TextureFormat.RGB24,false);
        im.ReadPixels(new Rect(0,0,1920,1080),0,0);im.Apply();
        File.WriteAllBytes(file("Unity.png"),im.EncodeToPNG());
        RenderTexture.active=null;cam.targetTexture=null;texture.Release();
    }
}
