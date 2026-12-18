// Offline press + independent feedback samples only. Never install this file into the game.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Text;
using Object = UnityEngine.Object;

public static class Press
{
    [Serializable] public class Item {public string key; public int w,h,cols,ppu,order; public float px,py; public int[] steps; public bool controlled;}
    [Serializable] public class Run {public Item[] items;}
    const string Dest = "Assets/Backbeat/Resources/Backbeat/VFX/";
    static readonly string Home = Path.GetFullPath(Path.Combine(Application.dataPath, "../.."));
    static string Proof => Home+"/Review/";
    static Run plan => JsonUtility.FromJson<Run>(File.ReadAllText(Home+"/Cels.json"));
    static void Check(bool test,string why)
    {
        if(!test) throw new Exception(why);
    }
    static Vector2 Pivot(Item row) => new Vector2(row.px,row.py);
    static void Sheet(Item row)
    {
        var file = Dest+"Art/"+row.key+".png";
        var im = AssetImporter.GetAtPath(file) as TextureImporter;
        im.textureType=TextureImporterType.Sprite;
        im.spriteImportMode=SpriteImportMode.Multiple;
        im.spritePixelsPerUnit=row.ppu;
        im.sRGBTexture=true;
        im.mipmapEnabled=false;
        im.alphaIsTransparency=true;
        im.npotScale=TextureImporterNPOTScale.None;
        im.isReadable=false;
        im.wrapMode=TextureWrapMode.Clamp;
        im.filterMode=FilterMode.Bilinear;
        im.maxTextureSize=2048;
        im.textureCompression=TextureImporterCompression.Uncompressed;
        var opts=new TextureImporterSettings();
        im.ReadTextureSettings(opts);
        opts.spriteGenerateFallbackPhysicsShape=false;
        opts.spriteMeshType=SpriteMeshType.FullRect;
        im.SetTextureSettings(opts);
        int n=row.steps.Length;
        int rows=(n+row.cols-1)/row.cols;
        var cells=new SpriteMetaData[n];
        for(int i=0;i<n;i++)
        {
            cells[i].rect=new Rect(3+i%row.cols*(row.w+6),3+(rows-i/row.cols-1)*(row.h+6),row.w,row.h);
            cells[i].name=row.key+"_"+i.ToString("00");
            cells[i].alignment=9;
            cells[i].pivot=Pivot(row);
        }
        im.spritesheet=cells;
        im.SaveAndReimport();
    }
    static Sprite[] GetCels(Item row)
    {
        return AssetDatabase.LoadAllAssetsAtPath(Dest+"Art/"+row.key+".png").OfType<Sprite>().OrderBy(s=>s.name).ToArray();
    }
    static void Assemble(Item row)
    {
        var frames=GetCels(row);
        Check(frames.Length==row.steps.Length,row.key+" cell count");
        var go=new GameObject(row.key);
        var sr=go.AddComponent<SpriteRenderer>();sr.sprite=frames[0];
        sr.sortingOrder=row.order;
        if(frames.Length>1)
        {
            var clip=new AnimationClip {name=row.key,legacy=true,frameRate=60f,wrapMode=WrapMode.ClampForever};
            sr.sharedMaterial=AssetDatabase.LoadAssetAtPath<Material>(Dest+"Art/Cels.mat");
            // Sample the original padded atlas directly. Legacy PPtr changes are not supported by this playback path.
            foreach(string prop in new[]{"_CelX","_CelY","_Exposure"})
            {
                var curve=new AnimationCurve(); int time=0;
                for(int i=0;i<=frames.Length;i++)
                {
                    var index=Mathf.Min(i,frames.Length-1);
                    var d=frames[index].rect.position-frames[0].rect.position;
                    var value=prop=="_CelX"?d.x/frames[0].texture.width:prop=="_CelY"?d.y/frames[0].texture.height:
                        (i==frames.Length && !row.controlled?0f:1f);
                    // Effects.Show normalizes a controlled clip to length minus 100 microseconds.
                    // Bias only interior boundaries by 0.01 tick so integer player frames read the intended drawing.
                    float bias=row.controlled && i>0 && i<frames.Length ? .01f : 0f;
                    curve.AddKey(new Keyframe((time-bias)/60f,value,float.PositiveInfinity,float.PositiveInfinity));
                    if(i<frames.Length)time+=row.steps[i];
                }
                for(int k=0;k<curve.length;k++)
                {
                    AnimationUtility.SetKeyLeftTangentMode(curve,k,AnimationUtility.TangentMode.Constant);
                    AnimationUtility.SetKeyRightTangentMode(curve,k,AnimationUtility.TangentMode.Constant);
                }
                AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve("",typeof(SpriteRenderer),"material."+prop),curve);
            }
            string path=Dest+"Motion/"+row.key+".anim";
            var saved=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
            if(saved){EditorUtility.CopySerialized(clip,saved); Object.DestroyImmediate(clip); clip=saved;}
            else AssetDatabase.CreateAsset(clip,path);
            var anim=go.AddComponent<Animation>();
            anim.playAutomatically=false;
            anim.AddClip(clip,row.key);
            anim.clip=clip;
        }
        PrefabUtility.SaveAsPrefabAsset(go,Dest+row.key+".prefab");
        Object.DestroyImmediate(go);
    }
    static void Material()
    {
        var ink=AssetDatabase.LoadAssetAtPath<Shader>(Dest+"Art/Cels.shader");
        Check(ink && !ShaderUtil.ShaderHasError(ink),"Sheet shader errors");
        if(!AssetDatabase.LoadAssetAtPath<Material>(Dest+"Art/Cels.mat"))
            AssetDatabase.CreateAsset(new Material(ink),Dest+"Art/Cels.mat");
        var shader=AssetDatabase.LoadAssetAtPath<Shader>(Dest+"Art/Echo.shader");
        Check(shader && !ShaderUtil.ShaderHasError(shader),"Echo shader errors");
        if(!AssetDatabase.LoadAssetAtPath<Material>(Dest+"Echo.mat"))
            AssetDatabase.CreateAsset(new Material(shader),Dest+"Echo.mat");
    }
    public static void Build()
    {
        Check(File.Exists(Home+"/owner-BBFX-LIVE-01a27ce3"),"Requires an isolated preview workspace.");
        AssetDatabase.Refresh();
        foreach(var row in plan.items)Sheet(row);
        Material();
        foreach(var row in plan.items)Assemble(row);
        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Verify();
    }
    static Material echo;
    public static void Verify()
    {
        Check(File.Exists(Home+"/owner-BBFX-LIVE-01a27ce3"),"Wrong checkout");
        Directory.CreateDirectory(Proof);
        var log=new StringBuilder();
        log.AppendLine(Application.unityVersion+" / "+SystemInfo.graphicsDeviceName+" / "+QualitySettings.activeColorSpace);
        echo=Resources.Load<Material>("Backbeat/VFX/Echo");
        Check(echo && echo.shader.isSupported && !ShaderUtil.ShaderHasError(echo.shader),"material validation");
        int samples=0,progressCount=0,wrong=0;
        var audit=new StringBuilder("Key\tTick\tExpected\tActual\tPlayerSeconds\n");
        foreach(var row in plan.items)
        {
            var frames=GetCels(row);
            var src=Resources.Load<GameObject>("Backbeat/VFX/"+row.key);
            var go=Object.Instantiate(src);
            var sr=go.GetComponent<SpriteRenderer>();
            var anim=go.GetComponent<Animation>();
            Check(sr && sr.sprite==frames[0] && sr.sharedMaterial && sr.sharedMaterial.shader.isSupported, row.key+" renderer");
            Check(frames.All(s=>Mathf.Abs(s.bounds.size.x*row.ppu-row.w)<.01f && Mathf.Abs(s.bounds.size.y*row.ppu-row.h)<.01f &&
                s.vertices.Length==4 && Vector2.Distance(s.pivot,Vector2.Scale(new Vector2(row.w,row.h),Pivot(row)))<.01f),row.key+" bounds");
            var len=row.steps.Sum();
            if(row.key!="Shadow")
            {
                Check(anim && !anim.playAutomatically && anim.clip && anim.clip==Resources.Load<AnimationClip>("Backbeat/VFX/Motion/"+row.key),row.key+" clip");
                var clip=anim.clip;
                Check(Mathf.Abs(clip.length*60-len)<.01f,row.key+" length "+clip.length);
                for(int tick=0;tick<=len;tick++)
                {
                    clip.SampleAnimation(go,tick/60f);
                    int i=0, sum=0;while(i<row.steps.Length && sum+row.steps[i]<=tick)sum+=row.steps[i++];
                    var target=i==frames.Length?frames.Last():frames[i];
                    var d=target.rect.position-frames[0].rect.position;
                    var block=new MaterialPropertyBlock(); sr.GetPropertyBlock(block);
                    var tex2=frames[0].texture;
                    float x=block.GetFloat("_CelX")*tex2.width,y=block.GetFloat("_CelY")*tex2.height;
                    float alpha=block.GetFloat("_Exposure");
                    Check(Mathf.Abs(d.x-x)<.01f && Mathf.Abs(d.y-y)<.01f && alpha==(row.controlled||tick<len?1f:0f),row.key+" at "+tick+" expected "+d+" saw "+x+" "+y+" "+alpha);
                    samples++;
                    if(row.controlled)
                    {
                        float t=(float)tick/len*(clip.length-.0001f);
                        clip.SampleAnimation(go,t);
                        sr.GetPropertyBlock(block);
                        var actual=frames[0].rect.position+new Vector2(block.GetFloat("_CelX")*tex2.width,block.GetFloat("_CelY")*tex2.height);
                        int slot=Array.FindIndex(frames,s=>Vector2.Distance(s.rect.position,actual)<.01f);
                        int expected=Mathf.Min(frames.Length-1,i);
                        if(slot!=expected)wrong++;
                        if(slot!=expected || row.key.EndsWith("Super") || tick==0 || tick==len)
                            audit.AppendLine($"{row.key}\t{tick}\t{expected}\t{slot}\t{t:F6}");
                        progressCount++;
                    }
                }
                sr.flipX=true;clip.SampleAnimation(go,0);clip.SampleAnimation(go,0);
                var reset=new MaterialPropertyBlock();
                sr.GetPropertyBlock(reset);
                Check(reset.GetFloat("_CelX")==0 && reset.GetFloat("_CelY")==0 && reset.GetFloat("_Exposure")==1, row.key+" reset");
                Check(Mathf.Abs(sr.sprite.bounds.center.x-(.5f-row.px)*row.w/row.ppu)<.001f,row.key+" origin");
                Check(sr.sprite==frames[0] && sr.flipX,row.key+" replay or flip");
            }
            else Check(!anim,"shadow static");
            var tex=frames[0].texture;
            Check(!tex.isReadable && tex.mipmapCount==1,row.key+" texture");
            log.AppendLine(row.key+"\t"+frames.Length+" cels\t"+len+" ticks\t"+tex.width+"x"+tex.height+" "+tex.format);
            Object.DestroyImmediate(go);
        }
        log.AppendLine("PASS "+samples+" clock samples, prefab roots, Resources keys, clip links, end, reuse and flip.");
        log.AppendLine($"progress samples {progressCount}  mismatches {wrong}");
        File.WriteAllText(Proof+"Clock.tsv",audit.ToString());
        File.WriteAllText(Proof+"Unity.tsv",log.ToString());
        Check(wrong==0,"Controlled playback mismatch "+wrong);
        Debug.Log("LIVE-OK");
    }
}

