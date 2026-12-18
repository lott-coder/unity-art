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
            var imp=(TextureImporter)AssetImporter.GetAtPath(path);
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
            mat.SetFloat("_InvFade",n=="Seam"?28f:n=="Hollow"?14f:2.6f);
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
        if(tex=="Marl"||tex=="Wick"||tex=="Hollow"||tex=="Libation"){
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

    static void Step(){
        Begin("Chain");
        Flash(.72f,straw,.79f,0,-23);
        var s=Spray(9,3.6f,.043f,.51f,gold,.92f,0,.025f,.2f,180,.062f);
        Drift(s,.42f,.53f);Dust(4,.72f,.42f,.32f,.3f,.11f,0);
        Begin("Swing");
        s=Layer("BronzeLip","Wake",gold,1,.46f,1.68f,.54f,angle:-9,turn:.5f);
        Size(s,0,.64f,.33f,1,1,1.08f);
        s=Layer("Oxide","Spall",ash,13,.74f,.06f,.71f,.036f,.22f,.24f,0,.42f,jitter:180,turn:4);
        Drift(s,-.12f,.51f);
        Dust(6,.77f,.7f,.34f,.32f,.28f,0);
        Begin("Warning");
        s=Layer("LoadedJoints","Seam","fabb6f",1,2.20f,2.42f,.94f,lift:.035f,plane:true);
        Size(s,0,.98f,1,1);
        Fade(s,"fff2be",0,0,.15f,.46f,.37f,.29f,.57f,.68f,.73f,.48f,.93f,1,.98f,1,1,0);
        foreach(var delay in new[]{.32f,1.02f,1.62f}){
            float amp=delay>1.5f?1:.64f;
            s=Stones(14,.48f,.074f,1.46f*amp,.8f,.015f,.63f,delay);
            Drift(s,.32f);
            s=Dust(7,.55f,.39f,.43f,.35f,.73f,.05f,delay+.016f);
            Turb(s,.13f);
        }
        Begin("Quake");
        s=Stones(31,.47f,.115f,2.12f,.81f,.048f,1.12f);
        Drift(s,.33f);
        s=Dust(16,.63f,.71f,.56f,.65f,.88f,.082f,.008f);Drift(s,.023f);
        s=Layer("Pumice","Spall","fff6df",23,.43f,.042f,.85f,.042f,1.73f,.79f,.07f,1.02f,jitter:180,turn:6,cone:79);
        s=Layer("SeamExhale","Seam","e0c9aa",1,.27f,2.45f,.61f,lift:.041f,plane:true);
        Size(s,0,1,1,1.035f);Fade(s,"dbc197",0,1,.2f,.67f,1,0);
        Begin("Borrow");
        s=Layer("InvertedCrown","Ogive",straw,1,.57f,1.31f,.98f,lift:.53f,angle:180,order:3);
        Size(s,0,.27f,.27f,1,.58f,.95f,1,.58f);Drift(s,1.23f);
        Wave(2.28f,.48f,gold,.91f);
        s=Spray(26,3.7f,.057f,.57f,straw,.28f,.061f,.005f,.22f,13,.35f);
        Drift(s,1.05f);
        Flash(1.2f,straw,.95f,.044f,89,.69f);
        Begin("Held",true);
        Sustain("Votive","Ogive",gold,.46f,1.14f,.92f,0,0,false,2);
        Sustain("Halo","Glow","f7953d",.63f,1.33f,.65f);
        s=Layer("ChainMotes","Flint",straw,2,.59f,.034f,.94f,velocity:.52f,radius:.106f,local:true,cone:24,rate:9);
        Turb(s,.19f);
        Begin("Spend");
        s=Layer("Escapement","Ogive",gold,1,.28f,1.33f,1,angle:54,turn:1.86f,order:2);
        Size(s,0,1.09f,.39f,.91f,1,.15f);
        s=Spray(24,5.56f,.057f,.36f,straw,.41f,0,0,.33f);
        Brake(s,.93f,.27f);Drift(s,-1.1f,0,1.1f);
        Flash(1.41f,straw,.96f,.006f,-38);
        Begin("Expire");
        s=Layer("SpentLeaf","Spall","ca9957",13,.81f,.064f,.91f,velocity:.45f,radius:.12f,gravity:.27f,turn:2.6f,jitter:180);
        Turb(s,.11f);
        s=Layer("FaintArch","Ogive",gold,1,.51f,.48f,.83f,turn:.42f);
        Size(s,0,1,.61f,.57f,1,.1f);Drift(s,-.33f);
        s=Spray(6,.48f,.032f,.65f,gold,.39f,0,.05f,0,180,.1f,opacity:.68f);
    }
    static void Combat(){
        Begin("Miss");
        var s=Layer("ColdEdge","Wake",iron,1,.198f,1.57f,.44f,angle:-21,turn:1.4f);
        Size(s,0,.73f,.4f,.96f,1,1.13f);Drift(s,0,.88f,.43f);
        s=Dust(3,.26f,.37f,.13f,.6f,.15f,0);Drift(s,0,1.94f);
        Begin("Armor");
        Flash(.69f,straw,.96f,0,-26);
        s=Spray(9,5.05f,.045f,.27f,gold,.97f,0,.005f,.26f);
        Drift(s,.64f,1.23f);Brake(s,.55f,.17f);
        s=Spray(5,2.38f,.024f,.36f,straw,1.15f,0,.047f,0);
        Dust(2,.23f,.22f,.19f,.47f,.07f,.05f);
        Begin("Flesh");
        s=Layer("RussetCut","Sable","a02018",1,.234f,.91f,.98f,angle:-29,turn:-.42f);
        Size(s,0,.3f,.29f,.82f,.79f,1,1,1.05f);
        Drift(s,.71f,.97f);Fade(s,"601518",0,.87f,.22f,1,.56f,.85f,1,0);
        s=Layer("Drops","Spall","ac2823",14,.39f,.086f,.96f,.023f,3.32f,.033f,0,1,jitter:180,turn:5);
        Drift(s,.39f,1.1f);
        s=Layer("Edge","Wake","fe7352",1,.127f,.69f,.66f,angle:-31);
        Begin("Block");
        s=Layer("Scute","Deflect",ice,1,.262f,1.09f,.97f,angle:5,turn:.27f);
        Size(s,0,.48f,.2f,1,1,.93f);Drift(s,0,-.36f);
        Flash(.82f,ice,.86f,.002f,68);
        s=Spray(13,4.72f,.046f,.33f,ice,.91f,0,.02f,.26f);
        Drift(s,.4f,-2.23f,-1.1f);Brake(s,1,.2f);
        Begin("Parry");
        s=Layer("GoldenVault","Ogive",straw,1,.406f,1.48f,.98f,order:3);
        Size(s,0,.28f,.18f,.93f,.45f,1,1,1.125f);
        Fade(s,"ffb245",0,.94f,.16f,1,.52f,.97f,1,0);
        Flash(1.64f,straw,1,.004f,5);
        s=Spray(23,7.3f,.06f,.48f,straw,1.13f,0,.013f,.213f);Brake(s,1.2f,.24f);
        s=Spray(17,3.31f,.03f,.53f,gold,1.17f,0,.041f,0);
        Begin("Break");
        for(int i=-1;i<=1;i+=2){
            s=Layer(i<0?"FractureL":"FractureR","Deflect","ff8938",1,.43f,1.21f,1,angle:i<0?175:5,turn:1.21f*i);
            Drift(s,-.83f,1.32f*i);Size(s,0,.97f,.37f,1,1,.7f);
        }
        s=Layer("BentMetal","Spall","d3985d",26,.52f,.182f,1,.005f,4.39f,.1f,0,1.22f,jitter:180,turn:9);
        Brake(s,1,.15f);
        Flash(1.22f,"ffb475",1,0,-54);
        s=Spray(16,4.5f,.052f,.48f,"ff792f",1.4f,.08f,.03f,.16f);Drift(s,-.82f);
        Dust(4,.48f,.62f,.37f,.58f,.08f,.05f);
        Begin("Execute");
        s=Layer("Vermilion","Sable","a02018",1,.39f,1.85f,.99f,angle:-41,turn:.31f);
        Drift(s,.58f,.4f);Size(s,0,.23f,.34f,.91f,1,1.16f);
        s=Layer("BlackLeaves","Spall","5d1a17",27,.68f,.161f,1,.033f,4.17f,.08f,0,1.06f,jitter:180,turn:6.1f);
        Drift(s,.61f,1.14f);
        s=Layer("Severance","Wake","f6653a",1,.3f,2.42f,1,.046f,angle:-47,turn:.52f);
        Flash(1.74f,"ffc6a0",1,.027f,-44);
        s=Spray(14,4.71f,.061f,.42f,"fd6d3f",.95f,0,.061f,.24f);Brake(s,1.1f,.17f);
    }


    static void Rites(){
        Begin("Charge");
        var s=Layer("GripLight","Glow","e6ab65",1,.795f,1.02f,.68f,local:true);
        Size(s,0,.16f,.5f,.75f,.91f,1,1,.33f);
        Fade(s,"fff4c7",0,0,.63f,.69f,.91f,1,1,0);
        Inward(19,.71f,.43f,.039f,gold,.95f,0,.019f);
        Inward(31,.86f,.41f,.052f,straw,1,0,.34f);
        s=Layer("Edge","Glint",straw,1,.25f,.92f,.88f,.53f,angle:80,local:true,turn:.51f);
        Begin("Crush");
        s=Layer("Cloven","Seam","ffab56",1,.55f,3.26f,1,lift:.048f,plane:true);
        Size(s,0,.43f,.19f,.97f,1,1);
        Flash(1.66f,"ffdc9c",.96f,.005f,81,.37f);
        s=Wave(4.34f,.59f,"e8af6c",.84f);
        s=Stones(39,.67f,.198f,4.72f,.42f,.07f,1.72f,.014f);
        Drift(s,.28f,0,.77f);
        s=Spray(18,6.62f,.061f,.39f,gold,1,.071f,.021f,.19f,77,.22f);Brake(s,1.42f);
        for(int i=-1;i<=1;i+=2){
            s=Dust(9,.77f,1.25f,.65f,1.05f,.41f,.119f,.021f,new V(i*.28f,0,.06f));
            Drift(s,.04f,i*1.47f,.49f);Turb(s,.22f);
        }
        Begin("Dash");
        s=Layer("Needle","Glint",ice,1,.28f,.67f,.85f,.036f,angle:-15,local:true);
        s=Layer("Slipstream","Flint",frost,0,.203f,.054f,.76f,velocity:.83f,radius:.18f,rate:0);
        var m=s.main;m.duration=.35f;m.maxParticles=34;
        var em=s.emission;em.rateOverTime=62;em.SetBursts(new[]{new P.Burst(.04f,(short)6)});
        Drift(s,.15f,0,-3.3f);Streak(s,1.4f,.59f);
        s=Layer("Skirt","Marl",iron,0,.32f,.51f,.34f,velocity:.31f,radius:.1f,lift:-.59f,cone:53,jitter:77);
        m=s.main;m.duration=.35f;m.maxParticles=12;em=s.emission;em.rateOverTime=24;
        Fade(s,"e0faff",0,0,.25f,1,1,0);Size(s,0,.21f,.67f,.9f,1,1);
        s=Layer("CutThread","Wake",ice,1,.237f,1.48f,.72f,.241f,angle:14,turn:-.92f);
        Begin("Follow");
        s=Layer("Return","Wake",frost,1,.24f,1.73f,.98f,angle:-48,turn:-2.6f);
        Drift(s,.81f,.52f);
        s=Layer("Undercut","Wake","a5bdfc",1,.213f,1.12f,.78f,.051f,angle:35,turn:1.84f);
        Flash(.97f,ice,.89f,.076f,-42);
        s=Spray(11,4,.039f,.34f,ice,.6f,0,.083f,.26f);
        Drift(s,.81f,1.2f);
        Begin("Seed");
        Inward(23,.97f,.285f,.05f,ice);
        Flash(1.2f,star,.94f,.14f,87);
        Begin("Star",true);
        Sustain("Umbra","Umbra","ffffff",.82f,1.3f,1,0,0,false,1);
        Sustain("Crown","Orison",ice,.8f,1.54f,1,0,0,false,3);
        Sustain("Diffraction","Glow","7898fe",1.66f,1.1f,.76f,0,0,false,-1);
        Sustain("Penumbra","Glow","6386ef",2.52f,1.27f,.48f,-.8f,0,true,-2);
        s=Inward(17,.59f,.82f,.045f,star,.92f);
        Turb(s,.11f);
        Begin("Burst");
        Nova(false);
        Begin("Ignite");
        Nova(true);
        Begin("Light");
        s=Layer("LivingWick","Wick","ffeabf",1,1.41f,1.25f,1,lift:.26f);
        Size(s,0,.16f,.28f,1,.59f,.73f,1,.3f);Fade(s,"ffd484",0,.53f,.23f,1,.69f,.91f,1,0);
        s=Layer("Candlelight","Glow",gold,1,1.28f,2.12f,.56f,lift:.3f);
        s=Spray(28,1.51f,.058f,1.38f,gold,-.095f,.03f,.12f,.075f,38,.12f);Turb(s,.32f);
        s=Layer("Relief","Ogive",straw,1,.76f,.74f,.76f,.135f,lift:.28f);Drift(s,.81f);
        Begin("Drink");
        s=Layer("Infusion","Glow","ff8249",1,.78f,1.06f,.58f,local:true);
        s=Layer("Veins","Flint","ff9052",19,.71f,.05f,.89f,velocity:1.54f,radius:.28f,lift:-.42f,gravity:.14f,cone:13,local:true);
        Streak(s,.84f,.22f);Turb(s,.15f);
        s=Layer("Draught","Libation","ff9861",1,.77f,1.31f,.97f,lift:-.13f,local:true);
        Size(s,0,.32f,.34f,.91f,.69f,1,1,.82f);Drift(s,.44f);
        Fade(s,"ffcd9b",0,0,.18f,.97f,.6f,.97f,1,0);
        s=Layer("Pearl","Glint","ffab78",1,.27f,.41f,.83f,.33f,lift:.18f,local:true,angle:68);
        Begin("Reclaim");
        for(int k=-1;k<=1;k+=2){
            s=Layer(k<0?"MourningVeil":"VeilReturn","Wake","98edd6",1,.87f,1.45f,.7f,k>0?.13f:0,
                lift:.38f,angle:k*57,turn:k*1.8f,offset:V.right*(.43f*k));
            Size(s,0,.47f,.24f,1,.69f,.83f,1,.1f);
            Fade(s,"96d7ee",0,0,.17f,.61f,.61f,1,.89f,.33f,1,0);Drift(s,.78f,-.52f*k);
        }
        s=Layer("ReturningSoot","Marl","a1ccc6",6,.87f,.68f,.48f,.021f,.93f,.46f,.14f,-.08f,jitter:180,turn:1.04f,cone:19);
        Turb(s,.22f);Size(s,0,.34f,.49f,1,1,.2f);
        s=Layer("MourningAsh","Spall","a6cfc5",26,.91f,.113f,.92f,.014f,1.7f,.61f,.064f,-.09f,turn:4.7f,jitter:180,cone:18);
        Turb(s,.23f);
        s=Layer("Suture","Hollow","8ac6b6",1,.68f,2.64f,.94f,lift:.047f,plane:true,turn:1.2f);
        Size(s,0,1,.57f,.71f,1,.1f);
        Inward(29,.97f,.64f,.058f,"c9fce4",1,.98f,.19f);
        Flash(.98f,"cbffe8",.81f,.79f,90,1.02f);
    }
    static void Nova(bool early){
        var s=Layer("Occultation","Orison",early?"96c6ff":star,1,.36f,early?1.89f:2.27f,early?.66f:.94f,turn:early?-2.6f:1.72f,order:3);
        Size(s,0,.32f,.29f,.72f,.68f,1,1,1.19f);
        Fade(s,"a185ff",0,.98f,.3f,1,1,0);
        Flash(early?2.41f:1.85f,frost,early?.52f:.91f,.002f,early?0:89);
        if(early){
            for(int i=-1;i<=1;i+=2){
                s=Layer(i<0?"Shear1":"Shear2","Wake",star,1,.25f,2.01f,.3f,.023f,angle:i*31,turn:i*2.61f);
            }
        }
        Wave(5.52f,.66f,"aab8ff",.93f,-.78f,.01f);
        s=Spray(37,8.58f,.058f,.64f,ice,.47f,0,.011f,.179f);
        Brake(s,1.14f,.15f);
        s=Spray(21,4.83f,.042f,.81f,"ba92ff",.67f,0,.07f,0);
        Turb(s,.25f);
        s=Dust(11,.67f,.94f,.41f,.73f,.73f,-.68f,.07f,default,62,"8da2d0");
    }
    static void Finale(){
        Begin("Release");
        Flash(2.39f,"ffe1a0",1,0,-16);
        for(int i=-1;i<=1;i+=2){
            var s=Spray(37,7.9f,.072f,.95f,straw,1.24f,.02f,.006f,.152f,49,.15f);
            Drift(s,.78f,i*3.38f,-.51f);Brake(s,2.85f,.115f);
            s=Stones(16,.84f,.187f,3.7f,.29f,0,1.35f,.024f);
            Drift(s,.55f,i*2.2f);
            s=Dust(7,1.28f,1.47f,.61f,1.1f,.42f,0,.034f);
            Drift(s,.03f,i*1.57f);
        }
        Begin("Kneel");
        Wave(36,2.35f,"e4d0ab",.79f,.26f);
        for(int i=-1;i<=1;i+=2){
            var s=Dust(26,3.11f,11.5f,.82f,4.17f,3.5f,.45f,.036f,new V(2.1f*i,0,0));
            Drift(s,.48f,3.63f*i);Turb(s,.86f,.35f);
            s=Stones(33,1.93f,.57f,9.36f,3.41f,.29f,1.25f,.21f);
            Drift(s,.11f,4.51f*i);
            s=Dust(19,2.7f,6.8f,.56f,6.4f,4.8f,.67f,.39f,new V(i*4,0,0),35,"95979b");
            Turb(s,1.28f,.3f);
        }
        Begin("Fall");
        var d=Layer("Slate","Spall","d4c7b7",43,2.16f,.34f,1,0,3.16f,1.81f,0,1.07f,jitter:180,turn:4.8f);
        Drift(d,-.37f,0,-1.71f);
        d=Dust(19,2.36f,4.47f,.63f,1.81f,1.65f,.32f,.021f);
        Drift(d,-1.73f,0,-.88f);Turb(d,.49f,.61f);
        d=Spray(27,3.31f,.084f,1.87f,gold,.93f,.12f,.43f,.064f);
        Begin("Land");
        // One root at the hinge. Stagger only the outer dust at the bridge edge.
        float[] pos={1.35f,3.26f,8.96f,12.21f,16.87f,20.31f,26.18f,29.93f};
        float[] scale={1.1f,.84f,.79f,1.29f,1.42f,.91f,.81f,1.22f};
        for(int k=0;k<8;k++){
            float z=pos[k], mult=scale[k];
            int i=k%2==0?-1:1;
            var off=new V(i*(3.62f+mult*.32f),0,z);
            float lag=z*.0063f+.021f*(k%3);
            var s=Dust(13,1.48f+.06f*mult,5.93f*mult,.77f,2.45f*mult,1.71f,.18f,lag,off);
            Drift(s,.45f*mult,2.51f*i,.72f*(k%3-1));Turb(s,.69f,.66f);
            s=Stones(16,1.14f,.32f,5.63f*mult,1.06f,.21f,1.16f,lag+.01f,off);
            Drift(s,.42f,1.89f*i,1.35f);
        }
        for(int side=-1;side<=1;side+=2){
            var wash=Dust(36,1.22f,3.87f,.46f,1.47f,.03f,.21f,.083f,new V(side*3.9f,0,16));
            var e=wash.shape;e.shapeType=ParticleSystemShapeType.Box;e.scale=new V(.92f,.24f,31);
            e.rotation=V.zero;Drift(wash,.19f,side*1.68f,.4f);
        }
        for(int i=-1;i<=1;i+=2){
            var s=Dust(12,1.33f,2.2f,.6f,1.44f,.82f,.27f,.045f,new V(i*2.2f,0,1.4f));
            Drift(s,0,i*1.52f);
            s=Spray(25,4.5f,.075f,1.41f,gold,.77f,.2f,.064f,.09f,55,.73f,new V(3.4f*i,0,2.52f),.76f);
            Drift(s,0,i*1.51f);
        }
    }
    public static void Build(){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
        Import();Step();Combat();Rites();Finale();Flush();
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
        File.WriteAllLines("Evidence/order.txt",ids);
        Debug.Log("PassFX build "+ids.Count);
    }
}
