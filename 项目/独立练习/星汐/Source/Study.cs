using System;
using System.IO;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;
using UnityEditor;
using UnityEditor.SceneManagement;
using UObject=UnityEngine.Object;
using PS=UnityEngine.ParticleSystem;
public static class Study
{
    const string folder="Assets/Star/";
    static Camera cam;
    static GameObject crest,dial;
    static Material ink;
    static Mesh circle;
    static Light point;
    static Bloom bloom;
    static Vector3 eye,origin=new Vector3(0,.74f,0);
    static int W=1152,H=648;
    static PS glints,motes,flare,smoke,comet;
    static Material dust;
    static List<PS> systems=new List<PS>();
    static Texture2D tex(string n) { return AssetDatabase.LoadAssetAtPath<Texture2D>(folder+n+".png"); }
    static void Import(string n) {
        var ti=(TextureImporter)AssetImporter.GetAtPath(folder+n+".png");
        ti.textureCompression=TextureImporterCompression.Uncompressed;
        ti.sRGBTexture=n!="Flow"; ti.mipmapEnabled=n=="Slate";
        ti.wrapMode=n=="Flow"?TextureWrapMode.Repeat:TextureWrapMode.Clamp;
        ti.alphaIsTransparency=n!="Flow" && n!="Slate"; ti.maxTextureSize=2048;
        ti.SaveAndReimport();
    }
    static Material Mat(string shader,string tile,float gain,bool additive=true) {
        var mat=new Material(AssetDatabase.LoadAssetAtPath<Shader>(folder+shader+".shader"));
        if (tile!="") {
            mat.SetTexture("_MainTex",tex(tile)); mat.SetFloat("_Gain",gain);
            mat.SetFloat("_Dst",(int)(additive?BlendMode.One:BlendMode.OneMinusSrcAlpha));
        }
        return mat;
    }
    static GameObject Quad(string title,Material m,Vector3 pos,float size,Quaternion rotation) {
        var g=GameObject.CreatePrimitive(PrimitiveType.Quad);
        g.name=title; g.transform.SetPositionAndRotation(pos,rotation); g.transform.localScale=Vector3.one*size;
        g.GetComponent<MeshRenderer>().sharedMaterial=m;
        return g;
    }
    static PS Emit(string name,int count,Material mat,float life,float start,float end,float size,float speed,Color color,int order) {
        var g=new GameObject(name); g.transform.position=origin;
        PS ps=g.AddComponent<PS>(); ps.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
        ps.useAutoRandomSeed=false; ps.randomSeed=(uint)(20107+count);
        var m=ps.main; m.loop=false; m.playOnAwake=false; m.duration=1.5f; m.maxParticles=count+1;
        m.simulationSpace=ParticleSystemSimulationSpace.World; m.startColor=color;
        m.startSize=new PS.MinMaxCurve(size*start,size*end); m.startLifetime=life;
        if (speed!=0){m.startLifetime=new PS.MinMaxCurve(life*.56f,life); m.startSpeed=new PS.MinMaxCurve(speed*.38f,speed);}
        else m.startSpeed=0f;
        var em=ps.emission; em.enabled=true; em.rateOverTime=0; em.SetBursts(new[]{new PS.Burst(0,(short)count)});
        var shape=ps.shape; shape.enabled=speed>0; shape.shapeType=ParticleSystemShapeType.Sphere; shape.radius=.075f;
        var sz=ps.sizeOverLifetime; sz.enabled=speed>0; sz.size=new PS.MinMaxCurve(1,AnimationCurve.EaseInOut(0,1,1,.04f));
        var c=ps.colorOverLifetime; c.enabled=true;
        var grad=new Gradient();
        grad.SetKeys(new[]{new GradientColorKey(Color.white,0),new GradientColorKey(Color.white,1)},
        new[]{new GradientAlphaKey(1,0),new GradientAlphaKey(1,speed==0?.66f:.32f),new GradientAlphaKey(0,1)});
        c.color=grad;
        var renderer=ps.GetComponent<ParticleSystemRenderer>(); renderer.renderMode=ParticleSystemRenderMode.Billboard;
        renderer.sharedMaterial=mat; renderer.sortingOrder=order;
        systems.Add(ps); return ps;
    }
    static void Trails(PS ps, float w,float duration){
        var trail=ps.trails; trail.enabled=true; trail.ratio=1; trail.lifetime=duration; trail.minVertexDistance=.025f;
        trail.worldSpace=true; trail.sizeAffectsWidth=true; trail.dieWithParticles=true; trail.inheritParticleColor=true;
        trail.widthOverTrail=new PS.MinMaxCurve(w,AnimationCurve.Linear(0,1,1,.12f));
        var fade=new Gradient();
        fade.SetKeys(new[]{new GradientColorKey(Color.white,0),new GradientColorKey(new Color(1,.22f,.06f),1)},
                     new[]{new GradientAlphaKey(.96f,0),new GradientAlphaKey(0,1)});
        trail.colorOverTrail=fade;
        var m=Mat("Dust","",1); m.SetFloat("_Gain",2.2f);
        ps.GetComponent<ParticleSystemRenderer>().trailMaterial=m;
    }
    static void Sheet(PS ps,int cols,int rows) {
        var sh=ps.textureSheetAnimation; sh.enabled=true; sh.numTilesX=cols; sh.numTilesY=rows;
        sh.animation=ParticleSystemAnimationType.WholeSheet; sh.cycleCount=1;
        sh.frameOverTime=new PS.MinMaxCurve(1,AnimationCurve.Linear(0,0,1,.9999f)); sh.startFrame=0;
    }
    static void Setup(){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
        systems.Clear();
        foreach(var a in new[]{"Flow","Seed","Plume","Flare","Slate"}) Import(a);
        cam=new GameObject("Camera").AddComponent<Camera>(); cam.orthographicSize=2.9f; cam.orthographic=true;
        cam.transform.rotation=Quaternion.Euler(32,0,0);
        eye=cam.transform.forward;
        cam.transform.position=origin+Vector3.up*.18f-eye*11;
        cam.clearFlags=CameraClearFlags.SolidColor;
        cam.backgroundColor=new Color(.018f,.03f,.08f); cam.allowHDR=true;
        cam.targetTexture=new RenderTexture(W,H,24,RenderTextureFormat.ARGB32);
        var cd=cam.GetUniversalAdditionalCameraData(); cd.renderPostProcessing=true;
        cd.antialiasing=AntialiasingMode.FastApproximateAntialiasing;
        var vol=new GameObject("Bloom").AddComponent<Volume>();
        vol.isGlobal=true; vol.priority=10; vol.sharedProfile=ScriptableObject.CreateInstance<VolumeProfile>();
        bloom=vol.sharedProfile.Add<Bloom>(true); bloom.intensity.Override(.74f); bloom.threshold.Override(.81f);
        bloom.scatter.Override(.64f); bloom.clamp.Override(8); bloom.highQualityFiltering.Override(true);
        RenderSettings.ambientMode=AmbientMode.Flat; RenderSettings.ambientLight=Color.black;
        var sun=new GameObject("Key").AddComponent<Light>(); sun.type=LightType.Directional;
        sun.transform.rotation=Quaternion.Euler(63,30,0); sun.intensity=.82f;
        var floor=new Material(Shader.Find("Universal Render Pipeline/Lit"));
        floor.SetTexture("_BaseMap",tex("Slate")); floor.SetFloat("_Smoothness",.11f);
        Quad("Slate",floor,Vector3.zero,16,Quaternion.Euler(90,0,0));
        point=new GameObject("Bounce").AddComponent<Light>(); point.type=LightType.Point; point.range=4.5f;
        point.transform.position=origin; point.color=new Color(1,.53f,.19f);
        dial=Quad("Dial",new Material(AssetDatabase.LoadAssetAtPath<Shader>(folder+"Dial.shadergraph")),Vector3.up*.025f,1,Quaternion.Euler(90,0,0));
        ink=Mat("Crest","",1); ink.SetTexture("_Flow",tex("Flow"));
        circle=UObject.Instantiate(dial.GetComponent<MeshFilter>().sharedMesh);
        dial.GetComponent<MeshFilter>().sharedMesh=circle;
        crest=Quad("Crest",ink,origin,8.35f,Quaternion.Euler(90,0,0));
        crest.transform.localScale=new Vector3(8.35f,8.35f/Mathf.Sin(32*Mathf.Deg2Rad),1);
        dust=Mat("Dust","Seed",4.8f);
        glints=Emit("Glints",42,dust,.68f,.67f,1,.096f,9.9f,new Color(1,.52f,.095f),3);
        var m=glints.main; m.gravityModifier=.61f;
        var v=glints.velocityOverLifetime; v.enabled=true; v.y=2.15f;
        var vlim=glints.limitVelocityOverLifetime; vlim.enabled=true; vlim.limit=3.6f; vlim.dampen=.095f;
        Trails(glints,.51f,.17f);
        motes=Emit("Pearls",82,Mat("Dust","Seed",2.5f),.95f,.27f,1,.094f,4.7f,new Color(.064f,.86f,1),1);
        var noise=motes.noise; noise.enabled=true; noise.strength=.34f; noise.frequency=.74f; noise.scrollSpeed=.6f;
        var up=motes.velocityOverLifetime; up.enabled=true; up.y=.92f;
        flare=Emit("Cel",1,Mat("Dust","Flare",2.2f),.224f,1,1,2.94f,0,Color.white,5); Sheet(flare,4,2);
        smoke=Emit("Plume",1,Mat("Dust","Plume",.74f,false),.9f,1,1,3.8f,0,new Color(1,1,1,.63f),-2);
        smoke.transform.position+=cam.transform.up*.85f+eye*.035f; Sheet(smoke,6,4);
        comet=Emit("Comet",1,Mat("Dust","Seed",6),.322f,1,1,.36f,0,new Color(1,.64f,.15f),3);
        var dir=Vector3.right*4.92f-cam.transform.up*2.99f;
        var birth=comet.sizeOverLifetime;birth.enabled=true;
        birth.size=new PS.MinMaxCurve(1,new AnimationCurve(new Keyframe(0,0),new Keyframe(.33f,1),new Keyframe(1,1)));
        comet.transform.position=origin-dir; comet.transform.rotation=Quaternion.LookRotation(dir);
        var mc=comet.main; mc.startSpeed=dir.magnitude/.315f;
        Trails(comet,.36f,.62f);
        Debug.Log("STAR "+Application.unityVersion+" "+SystemInfo.graphicsDeviceName+" "+GraphicsSettings.currentRenderPipeline+" "+QualitySettings.activeColorSpace);
    }
    static void Sample(PS ps,float a){
        bool on=a>=0; ps.GetComponent<ParticleSystemRenderer>().enabled=on;
        if (!on)return;
        ps.Simulate(0,true,true,false);
        int k=Mathf.CeilToInt(a*120);
        for(int i=0;i<k;i++) ps.Simulate(Mathf.Min(1f/120,a-i/120f),true,false,false);
    }
    static void Set(float t){
        crest.SetActive(t>=0f && t<.65f); ink.SetFloat("_T",t);
        point.intensity=9*Mathf.SmoothStep(0,1,Mathf.InverseLerp(-.01f,.046f,t))*Mathf.Pow(1-Mathf.Clamp01(t/.39f),2);
        float k=Mathf.InverseLerp(-.32f,.29f,t);
        float s=t<0?Mathf.Lerp(1.71f,.21f,k*1.85f):.21f+5.7f*(1-Mathf.Pow(1-Mathf.Clamp01(t/.45f),2));
        dial.SetActive(t>-.32f&&t<.415f); dial.transform.localScale=Vector3.one*s;
        dial.transform.rotation=Quaternion.Euler(90,0,45*t);
        var tint=new Color(1,1,1,.56f*Mathf.InverseLerp(-.32f,-.245f,t)*(1-Mathf.SmoothStep(0,1,Mathf.InverseLerp(.08f,.405f,t))));
        circle.colors=new[]{tint,tint,tint,tint};
        Sample(comet,t+.315f); Sample(flare,t+.012f); Sample(glints,t);
        Sample(motes,t-.032f); Sample(smoke,t-.038f);
    }
    static void Shot(string n){
        cam.Render();
        RenderTexture.active=cam.targetTexture;
        var im=new Texture2D(W,H,TextureFormat.RGB24,false);
        im.ReadPixels(new Rect(0,0,W,H),0,0); im.Apply();
        File.WriteAllBytes("Frames/"+n+".png",im.EncodeToPNG());
        RenderTexture.active=null;
        UObject.DestroyImmediate(im);
    }
    public static void All(){ Run(); Sequence(); }
    public static void Run(){
        Setup();
        Set(-.4f); cam.Render();
        Shot("Rest");
        foreach(int i in new[]{-10,-1,0,3,8,16,25,39,72}) {
            Set(i/60f); Shot("T"+i);
            Debug.Log("STAR frame "+i+" sparks="+glints.particleCount+" motes="+motes.particleCount+" smoke="+smoke.particleCount);
            if(i==8){
                foreach(string k in new[]{"Warp","Pan","Break"}) {ink.SetFloat("_"+k,0);Shot("No"+k);ink.SetFloat("_"+k,1);}
                point.enabled=false; Shot("NoLight"); point.enabled=true;
                bloom.intensity.value=0; Shot("NoBloom"); bloom.intensity.value=.74f;
                var tr=glints.trails; tr.enabled=false; Shot("NoTrails"); tr.enabled=true; Sample(glints,i/60f);
                glints.GetComponent<Renderer>().enabled=false; motes.GetComponent<Renderer>().enabled=false; Shot("NoSparks");
                glints.GetComponent<Renderer>().enabled=true; motes.GetComponent<Renderer>().enabled=true;
                dial.SetActive(false); Shot("NoDial"); dial.SetActive(true);
            }
            if(i==3) {flare.GetComponent<Renderer>().enabled=false;Shot("NoFlare");}
            if(i==8) {
                bloom.intensity.value=2.1f; bloom.threshold.value=.42f; Shot("StrongBloom");
                bloom.intensity.value=.74f; bloom.threshold.value=.81f;
                Set(i/60f); Shot("PostToggle");
            }
            if(i==25){ink.SetFloat("_Break",0);Shot("NoErosion");ink.SetFloat("_Break",1);}
            if(i==16) {
                crest.transform.rotation=cam.transform.rotation; crest.transform.localScale=Vector3.one*8.35f; Shot("Clipped");
                crest.transform.rotation=Quaternion.Euler(90,0,0);
                crest.transform.localScale=new Vector3(8.35f,8.35f/Mathf.Sin(32*Mathf.Deg2Rad),1);
            }
            if(i==39) {smoke.GetComponent<Renderer>().enabled=false;Shot("NoSmoke");}
        }
        Set(8f/60); Shot("Replay");
        Debug.Log("STAR shaders "+ink.shader+" "+dust.shader+" supported "+ink.shader.isSupported+" "+dust.shader.isSupported);
    }
    public static void Sequence(){
        Setup(); Set(-.4f); cam.Render();
        for(int i=0;i<96;i++){
            Set((i-24f)/60f); Shot("Seq"+i.ToString("000"));
        }
        Debug.Log("STAR sequence done");
    }
}