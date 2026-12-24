// Offline transfer of authored geometry, weights, material and baked animation.
// Used in the isolated conversion project only. No generator or code is shipped.
using System;
using UnityEditor;
using UnityEngine;
using Object=UnityEngine.Object;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine.Rendering;

public static class YueImport
{
    const string folder="Assets/Game/Content/StormYue/";
    static readonly string[] fields={"localPosition.x","localPosition.y","localPosition.z","localRotation.x","localRotation.y","localRotation.z","localRotation.w","localScale.x","localScale.y","localScale.z"};
    static readonly string[] loops={"Idle","WalkF","WalkB","Crouch","Guard","GuardLow"};
    static string output=Path.GetFullPath("../");
    static BinaryReader r;
    static int Int()=>r.ReadInt32();
    static float Read()=>r.ReadSingle();
    static Vector3 Vec()=>new Vector3(Read(),Read(),Read());
    static Quaternion Quat()=>new Quaternion(Read(),Read(),Read(),Read());
    static GameObject root;
    static Transform[] bones;
    static string[] paths;
    static T Store<T>(T source,string path) where T: Object
    {
        path=folder+path;
        var old=AssetDatabase.LoadAssetAtPath<T>(path);
        if (!old || source is Mesh){ AssetDatabase.CreateAsset(source,path);return AssetDatabase.LoadAssetAtPath<T>(path); }
        EditorUtility.CopySerialized(source,old);
        EditorUtility.SetDirty(old);Object.DestroyImmediate(source); return old;
    }
    static void ReadModel()
    {
        root=new GameObject("Yue");
        bones=new Transform[Int()];
        paths=new string[bones.Length];
        for(int i=0;i<bones.Length;++i)
        {
            var t=bones[i]=new GameObject(r.ReadString()).transform;
            var p=Int();t.SetParent(p<0?root.transform:bones[p],false);
            t.localPosition=Vec();t.localRotation=Quat();t.localScale=Vec();
            paths[i]=AnimationUtility.CalculateTransformPath(t,root.transform);
        }
        int count=Int(), n=Int();
        var pos=new Vector3[count];var normal=new Vector3[count];
        var colors=new Color32[count];var weights=new BoneWeight[count];var tris=new int[n];
        for(int i=0;i<count;++i)pos[i]=Vec();
        for(int i=0;i<count;++i)normal[i]=Vec();
        for(int i=0;i<count;++i)colors[i]=new Color32(r.ReadByte(),r.ReadByte(),r.ReadByte(),r.ReadByte());
        for(int i=0;i<count;++i)
        {
            var w=Vec();weights[i]=new BoneWeight{boneIndex0=(int)(w.z>.5?w.y:w.x),boneIndex1=(int)(w.z>.5?w.x:w.y),weight0=Mathf.Max(1-w.z,w.z),weight1=Mathf.Min(1-w.z,w.z)};
        }
        for(int i=0;i<n;++i)tris[i]=Int();
        var mesh=new Mesh{name="YueRig",vertices=pos,normals=normal,colors32=colors,triangles=tris,boneWeights=weights,bindposes=bones.Select(t=>t.worldToLocalMatrix).ToArray()};
        mesh.RecalculateBounds();
        mesh=Store(mesh,"YueRig.asset");
        if(mesh.vertexCount!=count||mesh.triangles.Length!=n||mesh.triangles.Max()>=count) throw new Exception("Mesh transfer mismatch");
        var shader=AssetDatabase.LoadAssetAtPath<Shader>(folder+"YueInk.shader");
        if(!shader || ShaderUtil.ShaderHasError(shader))throw new Exception("YueInk missing or invalid");
        var mat=Store(new Material(shader){name="YueEnamel"},"YueEnamel.mat");
        var skin=root.AddComponent<SkinnedMeshRenderer>();
        skin.sharedMesh=mesh;skin.sharedMaterial=mat;skin.bones=bones;skin.rootBone=root.transform;
        skin.localBounds=new Bounds(new Vector3(.13f,.6f,0),new Vector3(2,1.85f,1.3f));
        skin.shadowCastingMode=ShadowCastingMode.Off;skin.receiveShadows=false;skin.motionVectorGenerationMode=MotionVectorGenerationMode.ForceNoMotion;
        skin.skinnedMotionVectors=false;skin.updateWhenOffscreen=true;skin.quality=SkinQuality.Bone2;
    }
    static void ReadActions()
    {
        var lib=root.AddComponent<Animation>();lib.playAutomatically=false;lib.cullingType=AnimationCullingType.AlwaysAnimate;
        int actions=Int();
        for(int k=0;k<actions;k++)
        {
            var id=r.ReadString();int n=Int();
            var a=new AnimationClip{name=id,legacy=true,frameRate=60f,wrapMode=loops.Contains(id)?WrapMode.Loop:WrapMode.ClampForever};
            var values=new float[n,bones.Length,10];
            for(int f=0;f<n;++f)for(int i=0;i<bones.Length;++i)for(int j=0;j<10;++j)values[f,i,j]=Read();
            var all=new List<AnimationCurve>();var bindings=new List<EditorCurveBinding>();
            for(int i=0;i<bones.Length;++i)
            {
                for(int j=0;j<10;++j)
                {
                    var keys=new List<Keyframe>();
                    float v=values[0,i,j];
                    for(int f=0;f<n;f++)
                    {
                        var value=values[f,i,j];
                        float before=f==0?0:(value-values[f-1,i,j])*60f;
                        float after=f==n-1?0:(values[f+1,i,j]-value)*60f;
                        if(f!=0&&f!=n-1&&Mathf.Abs(before-after)<.00005f)continue;
                        keys.Add(new Keyframe(f/60f,value,before,after));
                    }
                    bindings.Add(EditorCurveBinding.FloatCurve(paths[i],typeof(Transform),"m_Local"+char.ToUpperInvariant(fields[j][5])+fields[j].Substring(6)));
                    all.Add(new AnimationCurve(keys.ToArray()));
                }
            }
            AnimationUtility.SetEditorCurves(a,bindings.ToArray(),all.ToArray());
            a=Store(a,"Clips/Yue_"+id+".anim");
            a.name=id; EditorUtility.SetDirty(a);
            lib.AddClip(a,a.name);
            if(id=="Idle"){lib.clip=a;a.SampleAnimation(root,0);}
        }
        AssetDatabase.SaveAssets();
        var saved=PrefabUtility.SaveAsPrefabAsset(root,folder+"Yue.prefab");
        if(!saved)throw new Exception("Save failed");
        Object.DestroyImmediate(root);
    }
    public static void Pack()
    {
        using(r=new BinaryReader(File.OpenRead(Path.Combine(output,"Yue.bin"))))
        {
            ReadModel();ReadActions();
            if(r.BaseStream.Position!=r.BaseStream.Length)throw new Exception("Size");
        }
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
        Verify();
    }
    public static void Verify()
    {
        var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(folder+"Yue.prefab");
        root=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
        var lib=root.GetComponent<Animation>();var skin=root.GetComponent<SkinnedMeshRenderer>();
        if(lib.GetClipCount()!=50||!skin.sharedMaterial||!skin.sharedMesh||skin.bones.Any(b=>!b)) throw new Exception($"Missing dependencies count={lib.GetClipCount()} material={skin.sharedMaterial} mesh={skin.sharedMesh} boneCount={skin.bones.Length}");
        var cam=new GameObject("Inspect").AddComponent<Camera>();
        cam.orthographic=true;cam.orthographicSize=.715f;cam.transform.position=new Vector3(.14f,.628f,-4);
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color32(213,217,216,255);
        var rt=new RenderTexture(1024,800,24,RenderTextureFormat.ARGB32){antiAliasing=4};cam.targetTexture=rt;
        var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        void Grab(string name,int frame,bool mirror=false)
        {
            Object.DestroyImmediate(root);
            root=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
            lib=root.GetComponent<Animation>();skin=root.GetComponent<SkinnedMeshRenderer>();
            root.transform.localScale=new Vector3(mirror?-1:1,1,1);
            lib.GetClip(name).SampleAnimation(root,frame/60f);
            cam.transform.position=new Vector3((mirror?-1:1)*.14f,.628f,-4);
            cam.Render();RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
            RenderTexture.active=null;File.WriteAllBytes(Path.Combine(output,"Unity_"+name+"_"+frame+(mirror?"_L":"")+".png"),tex.EncodeToPNG());
        }
        if(SystemInfo.graphicsDeviceType!=GraphicsDeviceType.Null)
        {
            Grab("Idle",0);Grab("Idle",0,true);Grab("Guard",4);Grab("GuardLow",4);Grab("QH",21);Grab("QH",21,true);Grab("Follow",5);
            Grab("Win",53);Grab("Fallen",27);Grab("HK",19);Grab("DH",15);Grab("BH",20);Grab("BL",13);Grab("HitLight",3);
            var two=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Content/StormRan/Ran.prefab");
            if(two){
                void Pair(string first,int t1,string second,int t2,float distance,bool reverse,string suffix) {
                    Object.DestroyImmediate(root);
                    root=(GameObject)PrefabUtility.InstantiatePrefab(prefab);
                    lib=root.GetComponent<Animation>();skin=root.GetComponent<SkinnedMeshRenderer>();
                    lib.GetClip(first).SampleAnimation(root,t1/60f);
                    var ran=(GameObject)PrefabUtility.InstantiatePrefab(two);
                    ran.GetComponent<Animation>().GetClip(second).SampleAnimation(ran,t2/60f);
                    int dir=reverse?-1:1;
                    root.transform.localScale=new Vector3(dir,1,1);root.transform.position=Vector3.left*dir*distance*.5f;
                    ran.transform.localScale=new Vector3(-dir,1,1);ran.transform.position=Vector3.right*dir*distance*.5f;
                    cam.orthographicSize=.94f;cam.transform.position=new Vector3(0,.692f,-4);
                    var duo=new RenderTexture(1600,900,24,RenderTextureFormat.ARGB32){antiAliasing=4};cam.targetTexture=duo;
                    cam.Render();RenderTexture.active=duo;
                    var img=new Texture2D(1600,900,TextureFormat.RGB24,false);img.ReadPixels(new Rect(0,0,1600,900),0,0);img.Apply();
                    RenderTexture.active=null;File.WriteAllBytes(Path.Combine(output,"Unity_Pair"+suffix+".png"),img.EncodeToPNG());
                    Object.DestroyImmediate(ran);Object.DestroyImmediate(img);cam.targetTexture=rt;duo.Release();Object.DestroyImmediate(duo);
                }
                Pair("Idle",0,"Idle",0,1.6f,true,"Idle");
                Pair("QH",12,"MP",9,1.18f,false,"Armour");
                Pair("QH",21,"Guard",2,.86f,true,"Rush");
                Pair("Follow",5,"Fallen",0,.80f,false,"Piston");
                Pair("Follow",5,"HitHeavy",4,.98f,false,"After");
            }
            cam.orthographicSize=.19f;cam.transform.position=new Vector3(.06f,.88f,-4);
            cam.Render();
            Object.DestroyImmediate(root);root=(GameObject)PrefabUtility.InstantiatePrefab(prefab);lib=root.GetComponent<Animation>();skin=root.GetComponent<SkinnedMeshRenderer>();lib.GetClip("Idle").SampleAnimation(root,0);cam.Render();RenderTexture.active=rt;
            tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();RenderTexture.active=null;
            File.WriteAllBytes(Path.Combine(output,"Unity_Head.png"),tex.EncodeToPNG());
        }
        root.transform.localScale=Vector3.one;
        if(skin.sharedMesh.triangles.Max()>=skin.sharedMesh.vertexCount)throw new Exception("Invalid index");
        var baked=new Mesh();int frames=0;float min=10;float bodyMin=10;float allMin=10;string bad="";var palette=skin.sharedMesh.colors32;var points=new List<Vector3>();string lowest="";var list=new List<string>();
        var ram=skin.bones.First(t=>t.name=="RamR");var tip=skin.bones.First(t=>t.name=="FistTipR");
        foreach(AnimationState s in lib)
        {
            var a=s.clip;int n=Mathf.RoundToInt(a.length*60);float maxStroke=0;
            int winds=0;var wave=skin.bones.First(t=>t.name=="Wake0");
            float mx=0;
            for(int f=0;f<=n;f++)
            {
                a.SampleAnimation(root,f/60f);
                if(wave.localScale.x>.01)winds++;
                float stroke=-ram.localPosition.y-.11f;maxStroke=Mathf.Max(stroke,maxStroke);
                if(a.name!="Follow"&&stroke>.0002f)throw new Exception(a.name+" Early piston");
                mx=Mathf.Max(mx,tip.position.x);
                skin.BakeMesh(baked);float bottom=baked.bounds.min.y;
                if(float.IsNaN(bottom))throw new Exception(a.name+" Invalid bounds");
                if(bottom<min)lowest=a.name+" "+f;
                if(bottom<-.0001f){
                  baked.GetVertices(points);
                  for(int ix=0;ix<points.Count;ix++){
                      if(palette[ix].a>0)bodyMin=Mathf.Min(bodyMin,points[ix].y);
                      if(points[ix].y<allMin){allMin=points[ix].y;bad=$"{a.name}:{f} i{ix} {points[ix]}"; }
                  }
                }
                min=Mathf.Min(min,bottom);frames++;
            }
            if(wave.localScale.x>.001f)throw new Exception(a.name+" Wind did not stop");
            list.Add($"{s.name} {n}f stroke={maxStroke:F4} fistX={mx:F4} wind={winds}");
        }
        lib.GetClip("Follow").SampleAnimation(root,5/60f);
        if(-ram.localPosition.y<.21f)throw new Exception("Follow");
        lib.GetClip("HitLight").SampleAnimation(root,1/60f);
        if(Mathf.Abs(ram.localPosition.y+.11f)>.0001f||skin.bones.Any(x=>x.name.StartsWith("Wake")&&x.localScale.x>.001f)) throw new Exception("Reset");
        list.Add($"OK {frames} sampled | {lib.GetClipCount()} clips | {skin.bones.Length} bones | minY={min:F5} {lowest} body={bodyMin:F5} vertices={allMin:F6} {bad} | {SystemInfo.graphicsDeviceType}");
        File.WriteAllLines(Path.Combine(output,"UnityAudit.txt"),list);
        Debug.Log(list.Last());
        Object.DestroyImmediate(baked);Object.DestroyImmediate(root);cam.targetTexture=null;rt.Release();
        Object.DestroyImmediate(rt);Object.DestroyImmediate(tex);Object.DestroyImmediate(cam.gameObject);
    }
}
