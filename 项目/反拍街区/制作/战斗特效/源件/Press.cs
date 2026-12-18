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
    [Serializable] public class Item {public string key; public int w,h,cols; public int[] steps; public bool controlled;}
    [Serializable] public class Run {public Item[] items;}
    const string Dest = "Assets/Backbeat/Resources/Backbeat/VFX/";
    static readonly string Home = Path.GetFullPath(Path.Combine(Application.dataPath, "../.."));
    static string Proof => Home+"/Review/";
    static Run plan => JsonUtility.FromJson<Run>(File.ReadAllText(Home+"/Cels.json"));
    static void Check(bool test,string why)
    {
        if(!test) throw new Exception(why);
    }
    static Vector2 Pivot(Item row) => new Vector2(.5f,row.key=="Win"?.042f:.5f);
    static void Sheet(Item row)
    {
        var file = Dest+"Art/"+row.key+".png";
        var im = AssetImporter.GetAtPath(file) as TextureImporter;
        im.textureType=TextureImporterType.Sprite;
        im.spriteImportMode=SpriteImportMode.Multiple;
        im.spritePixelsPerUnit=100;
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
            cells[i].rect=new Rect(2+i%row.cols*(row.w+4),2+(rows-i/row.cols-1)*(row.h+4),row.w,row.h);
            cells[i].name=row.key+"_"+i.ToString("00");
            cells[i].alignment=row.key=="Win"?9:0;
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
        sr.sortingOrder=row.key=="Shadow"?-31:row.controlled && row.key!="Double"?-60:790;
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
                    curve.AddKey(new Keyframe(time/60f,value,float.PositiveInfinity,float.PositiveInfinity));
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
        Check(File.Exists(Home+"/owner-BBFX-01a27ce3"),"Requires an isolated preview workspace.");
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
        Check(File.Exists(Home+"/owner-BBFX-01a27ce3"),"Wrong checkout");
        Directory.CreateDirectory(Proof);
        var log=new StringBuilder();
        log.AppendLine(Application.unityVersion+" / "+SystemInfo.graphicsDeviceName+" / "+QualitySettings.activeColorSpace);
        echo=Resources.Load<Material>("Backbeat/VFX/Echo");
        Check(echo && echo.shader.isSupported && !ShaderUtil.ShaderHasError(echo.shader),"material validation");
        int samples=0;
        foreach(var row in plan.items)
        {
            var frames=GetCels(row);
            var src=Resources.Load<GameObject>("Backbeat/VFX/"+row.key);
            var go=Object.Instantiate(src);
            var sr=go.GetComponent<SpriteRenderer>();
            var anim=go.GetComponent<Animation>();
            Check(sr && sr.sprite==frames[0] && sr.sharedMaterial && sr.sharedMaterial.shader.isSupported, row.key+" renderer");
            Check(frames.All(s=>Mathf.Abs(s.bounds.size.x*100-row.w)<.01f && Mathf.Abs(s.bounds.size.y*100-row.h)<.01f &&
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
                }
                sr.flipX=true;clip.SampleAnimation(go,0);clip.SampleAnimation(go,0);
                Check(sr.sprite==frames[0] && sr.flipX,row.key+" replay or flip");
            }
            else Check(!anim,"shadow static");
            var tex=frames[0].texture;
            Check(!tex.isReadable && tex.mipmapCount==1,row.key+" texture");
            log.AppendLine(row.key+"\t"+frames.Length+" cels\t"+len+" ticks\t"+tex.width+"x"+tex.height+" "+tex.format);
            Object.DestroyImmediate(go);
        }
        log.AppendLine("PASS "+samples+" clock samples, prefab roots, Resources keys, clip links, end, reuse and flip.");
        File.WriteAllText(Proof+"Unity.tsv",log.ToString());
        Shots();
        Debug.Log("BBFX-OK");
    }
    static List<GameObject> parts=new List<GameObject>();
    static SpriteRenderer Art(string name,float x,float y,int order,bool mirror=false,bool cyan=false)
    {
        string file=Home+"/ProofArt/"+name+".png";
        var t=new Texture2D(4,4,TextureFormat.RGBA32,false);
        t.LoadImage(File.ReadAllBytes(file));
        var pivot=name=="Street"?new Vector2(.5f,.5f):new Vector2(.5f,t.width==512?64/384f:42/320f);
        float ppu=name=="Street"?81:t.width==512?120:name=="Drop"?92:name=="Hurt"?88:100;
        var go=new GameObject(name);
        parts.Add(go);
        var sr=go.AddComponent<SpriteRenderer>();
        sr.sprite=Sprite.Create(t,new Rect(0,0,t.width,t.height),pivot,ppu,0,SpriteMeshType.FullRect);
        if(cyan)sr.sharedMaterial=echo;
        sr.transform.position=new Vector3(x,y,0);sr.sortingOrder=order;sr.flipX=mirror;return sr;
    }
    static void Show(string key,float x,float y,float tick,int order,float width=0,float height=0,bool left=false)
    {
        var go=Object.Instantiate(Resources.Load<GameObject>("Backbeat/VFX/"+key));
        parts.Add(go);
        var a=go.GetComponent<Animation>();
        if(a)a.clip.SampleAnimation(go,tick/60f);
        var sr=go.GetComponent<SpriteRenderer>();
        var size=sr.sprite.bounds.size;
        sr.sortingOrder=order;
        go.transform.position=new Vector3(x,y,0);
        go.transform.localScale=new Vector3(width>0?width/size.x:1,height>0?height/size.y:1,1);
        sr.flipX=left;
    }
    static void Shots()
    {
        var camera=new GameObject("PressCamera").AddComponent<Camera>();
        camera.orthographic=true;camera.orthographicSize=5;
        camera.transform.position=new Vector3(0,0,-10);
        camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=Color.black;
        int width=1920,height=1080;
        var rt=RenderTexture.GetTemporary(width,height,24);
        camera.targetTexture=rt;
        foreach(string name in new[]{"Duet","Track","Double","Second","SecondNear","Active","Moving","Lineup"})
        {
            Art("Street",0,0,-200);
            bool duet=name=="Duet";
            bool lineup=name=="Lineup";
            float ground=-1.8f;
            if(duet)
            {
                foreach(float x in new[]{-1.68f,0f,1.48f})Show("Shadow",x,ground,0,-31,1.38f,.33f);
                Art("Break",-1.68f,ground,401,false,true);
                Art("Hurt",0,ground,400,true);
                Art("Jab",1.48f,ground,402,true);
                Show("Pincer",0,-.81f,2,790);
                Show("EchoHit",0,-.81f,2,791);
                Show("WarnWave",1,-3.08f,36,-60,15.6f,.7168f,true);
                Show("Shadow",6.25f,-3.08f,0,-31,1.38f,.33f);
                Art("Treble",6.25f,-3.08f,600,true);
            }
            else if(lineup)
            {
                int index=0;
                foreach(var act in new[]{"Break","Lift","Windmill","Slam","Bounce"})
                {
                    float x=-6.7f+index*3.34f;
                    Show("Shadow",x,ground-1,0,-31,1.38f,.33f);
                    Art(act,x,ground-1,450,index>2,true);
                    Art(act,x,ground+2.25f,280,index>2);
                    index++;
                }
            }
            else
            {
                float x=name=="SecondNear"?1.65f:4.1f;
                Art("Idle",-.44f,ground,402);
                Art(name=="Moving"?"Treble":"Drop",x,ground,400,true);
                Show("Shadow",-.44f,ground,0,-31,1.38f,.33f);
                Show("Shadow",x,ground,0,-31,1.8f,.33f);
                if(name=="Track")Show("WarnTrack",0,ground,41,-60,17.6f,1.0192f,true);
                if(name=="Double")Show("Double",x,ground+2.8f,25,770);
                if(name=="Second")Show("WarnSecond",0,ground,41,-60,17.6f,1.0192f,true);
                if(name=="SecondNear")Show("WarnSecond",x,ground,41,-60,5.96f,1.6352f,true);
                if(name=="Active")Show("FireSecond",0,ground,14,-60,17.6f,1.0192f,true);
                if(name=="Moving")Show("FireWave",1.04f,ground,10,-60,.96f,.7168f,true);
            }
            camera.Render();RenderTexture.active=rt;
            var capture=new Texture2D(width,height,TextureFormat.RGB24,false);
            capture.ReadPixels(new Rect(0,0,width,height),0,0);capture.Apply();
            File.WriteAllBytes(Proof+name+".png",capture.EncodeToPNG());
            RenderTexture.active=null;
            Object.DestroyImmediate(capture);
            foreach(var part in parts)Object.DestroyImmediate(part);
            parts.Clear();
        }
        camera.targetTexture=null; RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(camera.gameObject);
    }
}





