// Offline only. Run in the isolated art project, never included with the assets.
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using System.IO;
using System;
using System.Collections.Generic;
using System.Linq;

public static partial class DawnForge
{
    [Serializable] class Library { public Effect[] effects; }
    [Serializable] class Effect { public string name,folder,label,usage; public float[] view; public float peak; public Layer[] layers; public Clip[] clips; }
    [Serializable] class Layer { public string name; public int order; public float[] points; public int[] indices; public Channel[] curves; }
    [Serializable] class Clip { public string name; public float duration; public bool loop; }
    [Serializable] class Channel { public string clip,key; public float[] data; }
    const string art="Assets/DawnRail/Art/VFX/", pf="Assets/Resources/DawnRail/VFX/";
    static string build=Environment.GetEnvironmentVariable("DAWN_VFX_BUILD");
    static Material mat;
    static T Save<T>(T value,string path) where T:UnityEngine.Object
    {
        var old=AssetDatabase.LoadAssetAtPath<T>(path);
        if(!old){AssetDatabase.CreateAsset(value,path); return value;}
        EditorUtility.CopySerialized(value,old);
        EditorUtility.SetDirty(old);
        UnityEngine.Object.DestroyImmediate(value);
        return old;
    }
    static void Prepare()
    {
        Directory.CreateDirectory(pf);
        foreach(var folder in new[]{"Combat","Enemies","Stage"}) {
            Directory.CreateDirectory(art+folder+"/Meshes");
            Directory.CreateDirectory(art+folder+"/Clips");
        }
        AssetDatabase.Refresh();
        var path=art+"DawnBrush.png";
        var tex=(TextureImporter)AssetImporter.GetAtPath(path);
        tex.textureType=TextureImporterType.Default;
        tex.alphaIsTransparency=true;tex.isReadable=false;
        tex.mipmapEnabled=true;tex.filterMode=FilterMode.Trilinear;
        tex.wrapMode=TextureWrapMode.Clamp;tex.anisoLevel=4;
        tex.textureCompression=TextureImporterCompression.Uncompressed;
        tex.SaveAndReimport();
        mat=Save(new Material(Shader.Find("Sprites/Default")){name="DawnInk",mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(path)},art+"DawnInk.mat");
    }
    static void MeshPart(GameObject root,Effect f,Layer l)
    {
        var obj=new GameObject(l.name);
        obj.transform.SetParent(root.transform,false);
        string id=f.name+"_"+l.name;
        Mesh mesh=new Mesh{name=id};
        int count=l.points.Length/9;
        var pos=new Vector3[count]; var uv=new Vector2[count];var colors=new Color32[count];var buf=l.points;
        for(int i=0;i<count;i++){
            int j=i*9;
            pos[i]=new Vector3(buf[j],buf[j+1],buf[j+2]);
            uv[i]=new Vector2(buf[j+3],buf[j+4]);
            colors[i]=new Color32((byte)buf[j+5],(byte)buf[j+6],(byte)buf[j+7],(byte)buf[j+8]);
        }
        mesh.vertices=pos;mesh.uv=uv;mesh.colors32=colors;mesh.triangles=l.indices;mesh.RecalculateBounds();
        obj.AddComponent<MeshFilter>().sharedMesh=Save(mesh,art+f.folder+"/Meshes/"+id+".asset");
        var r=obj.AddComponent<MeshRenderer>();
        r.sharedMaterial=mat;r.sortingOrder=l.order;r.shadowCastingMode=ShadowCastingMode.Off;
        r.receiveShadows=false;r.lightProbeUsage=LightProbeUsage.Off;r.reflectionProbeUsage=ReflectionProbeUsage.Off;
        r.motionVectorGenerationMode=MotionVectorGenerationMode.ForceNoMotion;
        r.allowOcclusionWhenDynamic=false;
    }
    static AnimationCurve Keys(float[] p,float time)
    {
        var keys=new List<Keyframe>();
        for(int i=0;i<p.Length;i+=2)keys.Add(new Keyframe(p[i]*time,p[i+1]));
        var c=new AnimationCurve(keys.ToArray());
        for(int i=0;i<c.length;i++){
            AnimationUtility.SetKeyLeftTangentMode(c,i,AnimationUtility.TangentMode.Linear);
            AnimationUtility.SetKeyRightTangentMode(c,i,AnimationUtility.TangentMode.Linear);
        }
        return c;
    }
    static AnimationClip Bake(Effect fx,Clip cl)
    {
        var clip=new AnimationClip{legacy=true,name=cl.name,frameRate=60,wrapMode=cl.loop?WrapMode.Loop:WrapMode.ClampForever};
        foreach(var l in fx.layers){
            Type target=typeof(MeshRenderer);
            var curves=l.curves.Where(i=>i.clip==cl.name).ToArray();
            foreach(var c in curves.Where(i=>!i.key.StartsWith("r"))){
                
                var p=c.key=="a"?"material._Color.a":c.key.Length==2?"localScale."+c.key[1]:"localPosition."+c.key;
                clip.SetCurve(l.name,c.key=="a"?target:typeof(Transform),p,Keys(c.data,cl.duration));
            }
            if(curves.Any(i=>i.key=="a")) foreach(char ch in "rgb") clip.SetCurve(l.name,target,"material._Color."+ch,AnimationCurve.Constant(0,cl.duration,1f));
            if(curves.Any(i=>i.key.StartsWith("r"))){
                var arr=new List<AnimationCurve>();
                foreach(var key in new[]{"rx","ry","rz"}){
                    var channel=curves.FirstOrDefault(c=>c.key==key);
                    arr.Add(Keys(channel==null?new float[]{0,0,1,0}:channel.data,cl.duration));
                }
                int frames=Mathf.Max(10,Mathf.CeilToInt(42*cl.duration));
                var rotation=new []{new AnimationCurve(),new AnimationCurve(),new AnimationCurve(),new AnimationCurve()};
                for(int i=0;i<=frames;i++){
                    float t=cl.duration*i/frames;
                    var q=Quaternion.Euler(arr[0].Evaluate(t),arr[1].Evaluate(t),arr[2].Evaluate(t));
                    for(int j=0;j<4;j++) rotation[j].AddKey(t,q[j]);
                }
                for(int j=0;j<4;j++)clip.SetCurve(l.name,typeof(Transform),"localRotation."+"xyzw"[j],rotation[j]);
            }
        }
        clip.EnsureQuaternionContinuity();
        return Save(clip,art+fx.folder+"/Clips/"+fx.name+"/"+cl.name+".anim");
    }
    static void Prefab(Effect fx)
    {
        var go=new GameObject(fx.name);
        foreach(var l in fx.layers)MeshPart(go,fx,l);
        var a=go.AddComponent<Animation>();
        a.playAutomatically=true;a.cullingType=AnimationCullingType.AlwaysAnimate;
        foreach(var c in fx.clips){
            var clip=Bake(fx,c);
            a.AddClip(clip,c.name);
            if(!a.clip)a.clip=clip;
        }
        // Keep the authored first-frame pose visible when selected outside Play.
        a.clip.SampleAnimation(go,0);
        PrefabUtility.SaveAsPrefabAsset(go,pf+fx.name+".prefab");
        UnityEngine.Object.DestroyImmediate(go);
    }
    public static void Make()
    {
        if(!Application.dataPath.Contains("DawnVfxStudio-01a26f6e"))throw new InvalidOperationException("Run only in the art workspace");
        var lib=JsonUtility.FromJson<Library>(File.ReadAllText(Path.Combine(build,"Dawn.json")));
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        foreach(var f in lib.effects)Directory.CreateDirectory(art+f.folder+"/Clips/"+f.name); Prepare();
        foreach(var f in lib.effects)Prefab(f);
        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Debug.Log("DAWN BUILT "+lib.effects.Length);
        Review();
    }
    static Camera cam;
    static RenderTexture rt;
    static Texture2D tex;
    static void Shot(string key)
    {
        cam.Render();RenderTexture.active=rt;
        tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);
        tex.Apply(); RenderTexture.active=null;
        File.WriteAllBytes(Path.Combine(build,"Renders",key+".png"),tex.EncodeToPNG());
    }
    public static void Review()
    {
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        var lib=JsonUtility.FromJson<Library>(File.ReadAllText(Path.Combine(build,"Dawn.json")));
        Directory.CreateDirectory(Path.Combine(build,"Renders"));
        cam=new GameObject("Lens").AddComponent<Camera>();
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color32(21,23,51,255);
        cam.orthographic=true;cam.nearClipPlane=.03f;cam.farClipPlane=98;
        rt=new RenderTexture(840,560,24,RenderTextureFormat.ARGB32){antiAliasing=4};
        cam.targetTexture=rt;tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        foreach(var f in lib.effects){
            var obj=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(pf+f.name+".prefab"));
            var a=obj.GetComponent<Animation>();var p=f.view;
            cam.orthographicSize=p[3];
            var q=Quaternion.Euler(p[4],p[5],0);
            cam.transform.SetPositionAndRotation(new Vector3(p[0],p[1],p[2])-q*Vector3.forward*35,q);
            if(f.name=="RailSeal"||f.name=="WindLanes")obj.transform.localScale=new Vector3(1,1,30);
            if(f.name=="Dash")obj.transform.localScale=new Vector3(2,1,8);
            if(f.name=="Raven")obj.transform.localScale=new Vector3(1.44f,1,13);
            if(f.name=="Pursuit"||f.name=="Switch"){
                obj.transform.localScale=new Vector3(1,1,5);
                cam.transform.position+=Vector3.forward*2;
                cam.orthographicSize=1.81f;
            }
            foreach(var c in f.clips){
                var clip=a.GetClip(c.name);
                if(clip==null)throw new Exception(f.name+": Missing state "+c.name);
                if(Mathf.Abs(clip.length-c.duration)>.002f)throw new Exception(f.name+" "+clip.length+" vs "+c.duration);
                clip.SampleAnimation(obj,clip.length*f.peak);
                Shot(f.name+"_"+c.name);
                if(c.name=="Play") {
                    clip.SampleAnimation(obj,clip.length);
                    Shot(f.name+"_End");
                }
            }
            UnityEngine.Object.DestroyImmediate(obj);
        }
        Debug.Log("DAWN REVIEWED "+lib.effects.Length);
        cam.targetTexture=null;rt.Release();
    }
}



