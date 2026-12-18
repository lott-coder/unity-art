// External production source. Use only in the private art build, outside the game.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using P=UnityEngine.ParticleSystem;
using C=UnityEngine.ParticleSystem.MinMaxCurve;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
public static partial class Chimes {
    const string root="Assets/Procession/Resources/VFX/";
    const string pref=root+"Prefabs/";
    const string gold="ffb453", straw="ffe6a9", iron="94b6cb", star="94bbff", frost="d2efff", ash="c7c2b9", umber="802f21";
    static bool Cut(string tex)=>new[]{"Marl","Sable","Spall","Umbra"}.Contains(tex);
    static readonly Dictionary<string,Material> mats=new Dictionary<string,Material>();
    static void Import() {
        foreach(var path in Directory.GetFiles(root+"Textures","*.png").OrderBy(p=>p)){
            var n=Path.GetFileNameWithoutExtension(path);
            if(!fresh.Contains(n)){mats[n]=AssetDatabase.LoadAssetAtPath<Material>(root+"Materials/"+n+".mat");continue;}var imp=(TextureImporter)AssetImporter.GetAtPath(path);
            imp.mipmapEnabled=true; imp.alphaIsTransparency=true; imp.isReadable=false;
            imp.wrapMode=TextureWrapMode.Clamp; imp.anisoLevel=2; imp.filterMode=FilterMode.Trilinear;
            imp.textureCompression=TextureImporterCompression.CompressedHQ;
            var platform=imp.GetPlatformTextureSettings("Standalone");
            platform.overridden=true;platform.format=TextureImporterFormat.BC7;platform.maxTextureSize=1024;
            imp.SetPlatformTextureSettings(platform);
            if(EditorUtility.IsDirty(imp)||AssetDatabase.WriteImportSettingsIfDirty(path)) imp.SaveAndReimport();
            var file=root+"Materials/"+n+".mat";
            var shader=Shader.Find("Legacy Shaders/Particles/"+(Cut(n)?"Alpha Blended":"Additive"));
            if(!shader||!shader.isSupported)throw new Exception("Missing shader "+n);
            var mat=AssetDatabase.LoadAssetAtPath<Material>(file);
            if(!mat){mat=new Material(shader);AssetDatabase.CreateAsset(mat,file);}
            mat.shader=shader;mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            mat.SetColor("_TintColor",new Color(.5f,.5f,.5f,.5f));
            mat.SetFloat("_InvFade",n=="Rill"||n=="Spray"||n=="Writ"||n=="Breach"||n=="Knot"||n=="Ferry"?24f:6f);
            EditorUtility.SetDirty(mat);mats[n]=mat;
        }
    }
    static GameObject current;
    static bool repeat;static int idx;
    static List<string> ids=new List<string>();
    static void Begin(string name,bool loop=false){
        Flush();repeat=loop;idx=0;current=new GameObject(name);ids.Add(name);
    }
    static void Flush(){
        if(!current)return;
        var g=PrefabUtility.SaveAsPrefabAsset(current,pref+current.name+".prefab");
        if(!g)throw new Exception("Could not save "+current.name);
        U.DestroyImmediate(current);
    }
    static Color Dye(string s,float alpha=1){
        Color c; if(!ColorUtility.TryParseHtmlString("#"+s,out c))throw new Exception(s);
        c.a=alpha;return c;
    }
    static AnimationCurve Curve(params float[] q){
        var c=new AnimationCurve();
        for(int i=0;i<q.Length;i+=2)c.AddKey(q[i],q[i+1]);
        for(int j=0;j<c.length;j++) c.SmoothTangents(j,0);
        return c;
    }
    static Gradient Wash(string from,string to, params float[] a){
        var g=new Gradient();
        var al=new GradientAlphaKey[a.Length/2];
        for(int i=0;i<al.Length;i++)al[i]=new GradientAlphaKey(a[i*2+1],a[i*2]);
        g.SetKeys(new[]{new GradientColorKey(Dye(from),0),new GradientColorKey(Dye(to),1)},al);return g;
    }
    static void Fade(P s,string to,params float[] a){
        var c=s.colorOverLifetime;c.enabled=true;c.color=Wash("ffffff",to,a);
    }
    static void Size(P s,params float[] a){
        var c=s.sizeOverLifetime;c.enabled=true;c.size=new C(1,Curve(a));
    }
    static void Spin(P s,float amount){
        var rot=s.rotationOverLifetime;rot.enabled=true;rot.z=amount;
    }
    static void Drift(P s,float y,float x=0,float z=0){
        var vel=s.velocityOverLifetime;vel.enabled=true;vel.space=ParticleSystemSimulationSpace.Local;
        vel.x=x;vel.y=y;vel.z=z;
    }
    static void Turb(P s,float strength,float freq=1.6f){
        var n=s.noise;n.enabled=true;n.quality=ParticleSystemNoiseQuality.Medium;
        n.strength=strength;n.frequency=freq;n.scrollSpeed=.63f;n.octaveCount=2;n.damping=false;
    }
    static void Brake(P s,float target,float damp=.22f){
        var n=s.limitVelocityOverLifetime;n.enabled=true;n.limit=target;n.dampen=damp;
    }
    static void Streak(P s,float w,float span){
        var t=s.trails;t.enabled=true;t.ratio=1;t.minVertexDistance=.015f;t.worldSpace=true;
        t.lifetime=span;t.sizeAffectsWidth=true;t.dieWithParticles=true;t.inheritParticleColor=true;
        t.widthOverTrail=new C(w,AnimationCurve.Linear(0,1,1,.06f));
        t.colorOverTrail=Wash("ffffff","ff9843",0,1,.62f,.48f,1,0);
        s.GetComponent<ParticleSystemRenderer>().trailMaterial=mats["Trace"];
    }
    static P Layer(string name,string tex,string color,int count,float life,float size,float opacity=1,
                float delay=0,float velocity=0,float radius=0,float lift=0,float gravity=0,float angle=0,
                float jitter=0,bool plane=false,bool local=false,int order=0,V offset=default,
                float cone=180,float rate=0,float turn=0,float period=0){
        var go=idx++==0?current:new GameObject(name);
        if(go!=current)go.transform.SetParent(current.transform,false);
        var s=go.AddComponent<P>();s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
        s.useAutoRandomSeed=true;
        var m=s.main;
        m.duration=repeat?(period>0?period:life):Mathf.Max(.10f,delay+.045f);
        m.loop=repeat;m.startDelay=0;m.playOnAwake=true;
        m.maxParticles=repeat?(int)Mathf.Ceil(rate*life+count*(1+life/m.duration))+2:count+1;
        m.cullingMode=ParticleSystemCullingMode.AlwaysSimulate;
        m.startLifetime=count>1||rate>0?new C(.66f*life,life):new C(life);
        m.startSize=count>1||rate>0?new C(.43f*size,size):new C(size);
        m.startSpeed=velocity==0?new C(0):velocity>0?new C(.39f*velocity,velocity):new C(velocity,.93f*velocity);
        m.startColor=Dye(color,opacity);m.gravityModifier=gravity;
        m.scalingMode=ParticleSystemScalingMode.Hierarchy;
        m.simulationSpace=local?ParticleSystemSimulationSpace.Local:ParticleSystemSimulationSpace.World;
        if(plane){m.startRotation3D=true;m.startRotationX=Mathf.PI*.5f;}
        m.startRotationZ=jitter>0?new C((angle-jitter)*Mathf.Deg2Rad,(angle+jitter)*Mathf.Deg2Rad):new C(angle*Mathf.Deg2Rad);
        var e=s.emission;e.enabled=true;e.rateOverTime=rate;e.rateOverDistance=0;
        if(count>0)e.SetBursts(new[]{new P.Burst(delay,(short)count)});
        var sh=s.shape;sh.enabled=velocity!=0||radius>0||offset!=V.zero||lift!=0;
        sh.position=offset+V.up*lift;sh.radius=Mathf.Max(.0001f,radius);
        if(cone<179){
            sh.shapeType=ParticleSystemShapeType.Cone;sh.angle=cone;
            sh.rotation=new V(-90,0,0);sh.radiusThickness=velocity<0?0:1;
        }else{sh.shapeType=ParticleSystemShapeType.Sphere;sh.radiusThickness=velocity<0?0:1;}
        var r=s.GetComponent<ParticleSystemRenderer>();
        r.renderMode=ParticleSystemRenderMode.Billboard;
        r.alignment=plane?ParticleSystemRenderSpace.Local:ParticleSystemRenderSpace.View;
        r.maxParticleSize=2;r.sharedMaterial=mats[tex];r.sortingOrder=order;
        r.receiveShadows=false;r.shadowCastingMode=ShadowCastingMode.Off;r.motionVectorGenerationMode=MotionVectorGenerationMode.ForceNoMotion;
        r.lightProbeUsage=LightProbeUsage.Off;r.reflectionProbeUsage=ReflectionProbeUsage.Off;
        r.sortMode=ParticleSystemSortMode.Distance;
        if(tex=="Marl"||tex=="Wick"||tex=="Hollow"||tex=="Libation"||tex=="Rill"||tex=="Spray"||tex=="Breach"||tex=="Ferry"){
            var f=s.textureSheetAnimation;f.enabled=true;f.numTilesX=4;f.numTilesY=4;f.cycleCount=1;
            f.frameOverTime=new C(1,AnimationCurve.Linear(0,0,1,.9999f));
        }
        if(turn!=0)Spin(s,turn);
        Fade(s,"ffffff",0,.76f,.12f,1,.55f,.75f,1,0);
        Size(s,0,.68f,.21f,1,.74f,.73f,1,.16f);
        return s;
    }
    static P Flash(float w,string col,float strength=1,float delay=0,float angle=0,float y=0){
        var s=Layer("HotFacet","Glint",col,1,.115f,w,strength,delay,lift:y,angle:angle,order:5);
        Size(s,0,.75f,.18f,1,1,.39f);Fade(s,"ff975e",0,.9f,.14f,1,.44f,.57f,1,0);
        s=Layer("ScatteredLight","Glow",col,1,.18f,w*.82f,strength*.65f,delay,lift:y,order:3);
        Size(s,0,.51f,.23f,1,1,1.11f);Fade(s,"ffa669",0,.75f,.2f,1,1,0);return s;
    }
    static P Spray(int n,float v,float size,float life,string col,float weight,float up=0,float delay=0,float trail=.21f,
        float cone=180,float radius=.018f,V offset=default,float opacity=1){
        var s=Layer("Filings"+idx,"Flint",col,n,life,size,opacity,delay,v,radius,up,weight,jitter:180,order:2,cone:cone,offset:offset);
        Fade(s,col==star||col==ice?"b095fb":"ed6825",0,.88f,.14f,1,.49f,.81f,1,0);
        Size(s,0,1,.21f,.95f,.7f,.61f,1,.015f);
        if(trail>0)Streak(s,1.24f,trail);
        return s;
    }
    const string ice="bbeaff";
    static P Dust(int n,float life,float w,float strength,float v,float rad,float up,float delay=0,V offset=default,float cone=66,string color=ash){
        var s=Layer("Silt"+idx,"Marl",color,n,life,w,strength,delay,v,rad,up,jitter:68,turn:.37f,cone:cone,offset:offset,order:-2);
        Fade(s,"aba39c",0,0,.14f,.82f,.26f,1,.53f,.64f,.79f,.28f,1,0);
        Size(s,0,.18f,.19f,.56f,.48f,.81f,1,1.2f);
        return s;
    }
    static P Stones(int n,float life,float w,float v,float rad,float up,float gravity,float delay=0,V offset=default){
        var s=Layer("Talus"+idx,"Spall","d7d1c4",n,life,w,.96f,delay,v,rad,up,gravity,jitter:180,turn:8.3f,cone:67,offset:offset,order:1);
        Fade(s,"d0c8c4",0,1,.68f,1,1,0);Size(s,0,1,.58f,.85f,1,.13f);
        return s;
    }
    static P Wave(float w,float life,string col,float a,float y=.037f,float delay=0,V offset=default){
        var s=Layer("PressureLip"+idx,"Hollow",col,1,life,w,a,delay,lift:y,plane:true,angle:11,turn:.32f,offset:offset);
        Size(s,0,.11f,.26f,.63f,.62f,.89f,1,1);
        Fade(s,"f1d6b6",0,.41f,.12f,1,.52f,.63f,1,0);return s;
    }
    static P Sustain(string name,string tex,string col,float w,float duration,float alpha,float y=0,float spin=0,bool plane=false,int order=0){
        var s=Layer(name,tex,col,1,duration,w,alpha,lift:y,local:true,order:order,plane:plane,turn:spin);
        Fade(s,"ffffff",0,.75f,.54f,1,1,.75f);Size(s,0,.95f,.51f,1,1,.95f);
        return s;
    }
    static P Inward(int count,float rad,float lifetime,float size,string c,float alpha=1,float y=0,float delay=0){
        var s=Layer("PulledIn"+idx,"Flint",c,repeat?2:count,lifetime,size,alpha,delay,-rad/lifetime,rad,y,local:true,rate:repeat?count:0,order:2);
        var m=s.main;m.startLifetime=lifetime;
        Size(s,0,.18f,.39f,.81f,.88f,1,1,.48f);Fade(s,"ffffff",0,0,.21f,.83f,.79f,1,1,0);
        Streak(s,1,.19f);return s;
    }


}
