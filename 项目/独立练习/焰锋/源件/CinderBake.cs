// Offline packaging tool. Run only in a blank Unity 2021.3.53f1 URP study.
// Generated assets, never the authoring tools, go in the distributable package.
using System;
using System.IO;
using System.Linq;
using System.Globalization;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;
using PS=UnityEngine.ParticleSystem;
using U=UnityEngine.Object;

public static class CinderBake {
    public const string Dir="Assets/Cinder/";
    public const int N=36,Across=12;
    public const float Base=.167f, Tip=1.16f;
    static Texture2D flux;
    static float Num(string s)=>float.Parse(s,CultureInfo.InvariantCulture);
    static T Asset<T>(T data,string file) where T:U {
        var old=AssetDatabase.LoadAssetAtPath<T>(Dir+file);
        data.name=Path.GetFileNameWithoutExtension(file);
        if(old){EditorUtility.CopySerialized(data,old);EditorUtility.SetDirty(old);U.DestroyImmediate(data);return old;}
        AssetDatabase.CreateAsset(data,Dir+file); return data;
    }
    static GameObject Child(GameObject p,string name){
        var g=new GameObject(name);if(p)g.transform.SetParent(p.transform,false);return g;
    }
    static Material Mat(string n){
        Shader s=AssetDatabase.LoadAssetAtPath<Shader>(Dir+n+".shader");
        if(!s || ShaderUtil.ShaderHasError(s))throw new Exception("Shader "+n+" "+string.Join("|",ShaderUtil.GetShaderMessages(s).Select(x=>x.line+" "+x.message)));
        Material m=new Material(s);
        if(m.HasProperty("_Flux"))m.SetTexture("_Flux",flux);
        return Asset(m,n+".mat");
    }
    static Mesh Pack(string name,Vector3[] p,int[] tri,Vector2[] uv=null){
        Mesh m=new Mesh();m.vertices=p;m.triangles=tri;if(uv!=null)m.uv=uv;
        m.RecalculateNormals();m.RecalculateBounds();
        Debug.Log("BAKE "+name+" verts "+p.Length+" triangles "+tri.Length/3);
        return Asset(m,name+".asset");
    }
    static Mesh ReadSword(){
        var p=new List<Vector3>();var uv=new List<Vector2>();var faces=new List<int>();
        foreach(var l in File.ReadLines("../Ember.obj")){
            var d=l.Split(' ');
            if(d[0]=="v")p.Add(new Vector3(Num(d[1]),Num(d[2]),Num(d[3])));
            if(d[0]=="vt")uv.Add(new Vector2(Num(d[1]),Num(d[2])));
            if(d[0]=="f"){
                var f=d.Skip(1).Select(x=>int.Parse(x.Split('/')[0])-1).ToArray();
                for(int k=2;k<f.Length;k++){faces.Add(f[0]);faces.Add(f[k-1]);faces.Add(f[k]);}
            }
        }
        return Pack("Ember",p.ToArray(),faces.ToArray(),uv.ToArray());
    }
    static Mesh VolumeMesh(){
        var p=new Vector3[8];
        for(int i=0;i<8;i++)p[i]=new Vector3((i&1)==0?-.38f:.38f,(i&2)==0?.06f:1.46f,(i&4)==0?-.38f:.38f);
        return Pack("FlameBounds",p,new[]{0,2,1,1,2,3,4,5,6,5,7,6,0,1,4,4,1,5,2,6,3,3,6,7,0,4,2,2,4,6,1,3,5,5,3,7});
    }
    static MeshRenderer Show(GameObject g,Mesh mesh,Material mat){
        g.AddComponent<MeshFilter>().sharedMesh=mesh;
        var r=g.AddComponent<MeshRenderer>();r.sharedMaterial=mat;
        r.shadowCastingMode=ShadowCastingMode.Off;r.receiveShadows=false;
        return r;
    }
    static void Cinders(GameObject p,Material m,bool fine){
        var g=Child(p,fine?"Ash":"Sparks"); g.transform.localPosition=Vector3.up*.685f;
        var ps=g.AddComponent<PS>();ps.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
        ps.useAutoRandomSeed=false;ps.randomSeed=fine?157u:41u;
        var main=ps.main;main.simulationSpace=ParticleSystemSimulationSpace.World;
        main.duration=1.6f;main.loop=true;main.prewarm=true;main.playOnAwake=true;
        main.cullingMode=ParticleSystemCullingMode.AlwaysSimulate;
        main.startLifetime=new PS.MinMaxCurve(fine?.28f:.15f,fine?.85f:.51f);
        main.startSize=new PS.MinMaxCurve(fine?.0042f:.0078f,fine?.012f:.0185f);
        main.maxParticles=fine?128:72;main.startSpeed=0;
        var shape=ps.shape;shape.enabled=true;shape.shapeType=ParticleSystemShapeType.Box;
        shape.scale=new Vector3(.067f,.901f,.048f);
        var em=ps.emission;em.rateOverTime=fine?128:76;
        var v=ps.velocityOverLifetime;v.enabled=true;v.space=ParticleSystemSimulationSpace.World;
        v.x=new PS.MinMaxCurve(-.24f,.21f);v.y=new PS.MinMaxCurve(.26f,fine?.88f:1.38f);v.z=new PS.MinMaxCurve(-.3f,.45f);
        var sz=ps.sizeOverLifetime;sz.enabled=true;sz.size=new PS.MinMaxCurve(1,AnimationCurve.EaseInOut(0,1,1,.1f));
        var co=ps.colorOverLifetime;co.enabled=true;var grad=new Gradient();
        grad.SetKeys(new[]{new GradientColorKey(new Color(1,.87f,.32f),0),new GradientColorKey(new Color(1,.46f,.073f),.47f),new GradientColorKey(new Color(.87f,.14f,.02f),1)},
            new[]{new GradientAlphaKey(.58f,0),new GradientAlphaKey(1,.13f),new GradientAlphaKey(.87f,.55f),new GradientAlphaKey(0,1)});
        co.color=grad;
        var r=g.GetComponent<ParticleSystemRenderer>();r.sharedMaterial=m;r.renderMode=fine?ParticleSystemRenderMode.Billboard:ParticleSystemRenderMode.Stretch;
        r.lengthScale=1.87f;r.velocityScale=.0085f;r.minParticleSize=.0013f;r.maxParticleSize=.033f;
    }
    static GameObject Save(GameObject root,string n){
        var handle=PrefabUtility.SaveAsPrefabAsset(root,Dir+n+".prefab");U.DestroyImmediate(root);return handle;
    }
    static GameObject Instance(GameObject prefab,GameObject parent){
        return (GameObject)PrefabUtility.InstantiatePrefab(prefab,parent?parent.transform:null);
    }
    static GameObject Arm(){
        var hot=Child(null,"Kindle");
        Show(Child(hot,"Fire"),VolumeMesh(),Mat("Kindle"));
        var m=Mat("Coal");Cinders(hot,m,true);Cinders(hot,m,false);
        var vfx=Save(hot,"Kindle");
        var sword=Child(null,"EmberEdge"); Show(Child(sword,"Steel"),ReadSword(),Mat("Alloy"));
        Instance(vfx,sword);
        Child(sword,"Heel").transform.localPosition=Vector3.up*Base;
        Child(sword,"Tip").transform.localPosition=Vector3.up*Tip;
        return Save(sword,"EmberEdge");
    }
    static Mesh Strip(){
        int n=(N+1)*(Across+1);
        var points=new Vector3[n];var uv=new Vector2[n];var weights=new BoneWeight[n];
        var faces=new List<int>();
        for(int i=0;i<=N;i++)for(int j=0;j<=Across;j++){
            int k=i*(Across+1)+j;float v=j/(float)Across;
            points[k]=new Vector3(0,Mathf.Lerp(Base,Tip,v),0);
            weights[k]=new BoneWeight{boneIndex0=i,weight0=1};
            uv[k]=new Vector2(i*.25f,v);
            if(i*j>0){int a=k-Across-1;faces.AddRange(new[]{a-1,a,k,k,k-1,a-1});}
        }
        var mesh=new Mesh();mesh.name="Ribbon";mesh.vertices=points;mesh.uv=uv;
        mesh.boneWeights=weights;mesh.bindposes=Enumerable.Repeat(Matrix4x4.identity,N+1).ToArray();
        mesh.normals=Enumerable.Repeat(Vector3.forward,n).ToArray();
        mesh.triangles=faces.ToArray();mesh.bounds=new Bounds(new Vector3(0,1.3f,.55f),new Vector3(3,3.7f,4.3f));
        return Asset(mesh,"Ribbon.asset");
    }
    static Vector3[] pos;
    static Quaternion[] rot;
    public static void Load(){
        var rows=File.ReadAllLines("../AxisUnity.csv").Skip(1).Take(193).Select(l=>l.Split(',').Select(Num).ToArray()).ToArray();
        pos=rows.Select(r=>new Vector3(r[1],r[2],r[3])).ToArray();
        rot=rows.Select(r=>{var y=new Vector3(r[4],r[5],r[6]);var x=new Vector3(r[7],r[8],r[9]);return Quaternion.LookRotation(Vector3.Cross(x,y),y);}).ToArray();
        for(int i=1;i<rot.Length;i++)if(Quaternion.Dot(rot[i-1],rot[i])<0)rot[i]=new Quaternion(-rot[i].x,-rot[i].y,-rot[i].z,-rot[i].w);
    }
    public static void Pose(float f,out Vector3 p,out Quaternion q){
        float u=Mathf.Clamp(f*2,0,192);int i=Math.Min(191,(int)u);
        p=Vector3.Lerp(pos[i],pos[i+1],u-i);q=Quaternion.Slerp(rot[i],rot[i+1],u-i);
    }
    static void Curves(AnimationClip clip,string path,int id){
        var keys=new List<Keyframe>[7];for(int j=0;j<7;j++)keys[j]=new List<Keyframe>();
        for(int k=0;k<=384;k++){
            if(id>0 && (k<139||k>249) && k!=0 && k!=384)continue;
            if(id==0 && (k&1)!=0)continue;
            float f=(k-id)*.25f;
            Pose(id==0?f:Mathf.Clamp(f,34,54),out var p,out var q);
            for(int j=0;j<7;j++)keys[j].Add(new Keyframe(k/240f,j<3?p[j]:q[j-3]));
        }
        for(int j=0;j<7;j++){
            var kk=keys[j].ToArray();
            for(int z=1;z<kk.Length;z++){
                float slope=(kk[z].value-kk[z-1].value)/(kk[z].time-kk[z-1].time);
                kk[z-1].outTangent=slope;kk[z].inTangent=slope;
            }
            string channel=j<3?"localPosition."+"xyz"[j]:"localRotation."+"xyzw"[j-3];
            clip.SetCurve(path,typeof(Transform),channel,new AnimationCurve(kk));
        }
    }
    static GameObject Rig(GameObject blade){
        var g=Child(null,"Slash"); var h=Child(g,"History");var a=Child(g,"Wake").AddComponent<SkinnedMeshRenderer>();
        var clip=new AnimationClip{name="Downcut",frameRate=120};Load();
        var bones=new Transform[N+1];
        for(int i=0;i<=N;i++){
            bones[i]=i==0?Instance(blade,g).transform:Child(h,"Sample"+i.ToString("00")).transform;
            Curves(clip,AnimationUtility.CalculateTransformPath(bones[i],g.transform),i);
        }
        a.sharedMesh=Strip();a.sharedMaterial=Mat("Wake");a.bones=bones;a.rootBone=g.transform;
        a.localBounds=a.sharedMesh.bounds;a.updateWhenOffscreen=true;a.quality=SkinQuality.Bone1;
        a.shadowCastingMode=ShadowCastingMode.Off;a.receiveShadows=false;
        clip.SetCurve("Wake",typeof(SkinnedMeshRenderer),"material._Frame",AnimationCurve.Linear(0,0,1.6f,96));
        clip.EnsureQuaternionContinuity();
        var st=AnimationUtility.GetAnimationClipSettings(clip);st.loopTime=true;st.stopTime=1.6f; AnimationUtility.SetAnimationClipSettings(clip,st);
        var saved=Asset(clip,"Downcut.anim");
        var ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(Dir+"Cut.controller");
        if(!ctrl){ctrl=AnimatorController.CreateAnimatorControllerAtPath(Dir+"Cut.controller");ctrl.AddMotion(saved);}
        else ctrl.layers[0].stateMachine.defaultState.motion=saved;
        var an=g.AddComponent<Animator>();an.runtimeAnimatorController=ctrl;an.cullingMode=AnimatorCullingMode.AlwaysAnimate;
        saved.SampleAnimation(g,0);
        return Save(g,"Slash");
    }
    static void Set(){
        var cam=Child(null,"Lens").AddComponent<Camera>();cam.tag="MainCamera";
        cam.transform.position=new Vector3(4.75f,1.5f,.84f);cam.transform.LookAt(new Vector3(0,1.36f,.56f));
        cam.fieldOfView=35;cam.nearClipPlane=.05f;cam.farClipPlane=45;cam.allowHDR=true;
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.01f,.015f,.035f);
        var lens=cam.GetUniversalAdditionalCameraData();lens.renderPostProcessing=true;
        lens.antialiasing=AntialiasingMode.SubpixelMorphologicalAntiAliasing;lens.antialiasingQuality=AntialiasingQuality.High;
        var bg=Child(cam.gameObject,"Backdrop");bg.transform.localPosition=Vector3.forward*13;
        Show(bg,Pack("Cyclorama",new[]{new Vector3(-25,-16),new Vector3(-25,16),new Vector3(25,16),new Vector3(25,-16)},new[]{0,1,2,2,3,0}),Mat("Dusk"));
        var vol=Child(null,"Ember glow").AddComponent<Volume>();vol.isGlobal=true;vol.priority=4;
        var pr=AssetDatabase.LoadAssetAtPath<VolumeProfile>(Dir+"Glow.asset");
        if(!pr){
            pr=ScriptableObject.CreateInstance<VolumeProfile>();AssetDatabase.CreateAsset(pr,Dir+"Glow.asset");
            var bloom=pr.Add<Bloom>(true);bloom.intensity.Override(.68f);bloom.threshold.Override(.74f);
            bloom.scatter.Override(.64f);bloom.clamp.Override(7);bloom.highQualityFiltering.Override(true);
            AssetDatabase.AddObjectToAsset(bloom,pr);
            var tone=pr.Add<Tonemapping>(true);tone.mode.Override(TonemappingMode.ACES);AssetDatabase.AddObjectToAsset(tone,pr);
            EditorUtility.SetDirty(pr);
        }
        vol.sharedProfile=pr;
    }
    public static void Test(){Build(); Review.Preview();}
    public static void Build(){
        var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        var ti=(TextureImporter)AssetImporter.GetAtPath(Dir+"Flux.png");ti.sRGBTexture=false;ti.alphaSource=TextureImporterAlphaSource.FromInput;
        ti.textureCompression=TextureImporterCompression.Uncompressed;ti.wrapMode=TextureWrapMode.Repeat;ti.mipmapEnabled=true;ti.SaveAndReimport();
        flux=AssetDatabase.LoadAssetAtPath<Texture2D>(Dir+"Flux.png");
        var rig=Rig(Arm());Instance(rig,null);Set();AssetDatabase.SaveAssets();
        EditorSceneManager.SaveScene(scene,Dir+"Study.unity");AssetDatabase.SaveAssets();
        Debug.Log("BAKE OK "+Application.unityVersion+" "+QualitySettings.activeColorSpace+" "+SystemInfo.graphicsDeviceName);
    }
}

