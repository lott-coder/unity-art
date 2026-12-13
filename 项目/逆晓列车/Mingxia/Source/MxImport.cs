using System;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEditor;
using Object = UnityEngine.Object;

public static class MxModelImport
{
    const string Art = "Assets/DawnRail/Art/Player/";
    const string Model = Art + "Mingxia.fbx";
    const string Root = "Assets/Resources/DawnRail/Player";
    static string Out => Environment.GetEnvironmentVariable("MX_EXPORTS");
    [Serializable] public class Info {public string name; public int frames; public bool loop;}
    [Serializable] public class Sheet {public Info[] clips;}
    static void Check(bool x,string s) { if(!x) throw new Exception("MX CHECK " + s); }
    static Transform Find(GameObject obj, string name) => obj.GetComponentsInChildren<Transform>(true).Single(t=>t.name==name);
    static Material Make(string n,Texture2D tex)
    {
        string path=Art+n+".mat";
        var m=AssetDatabase.LoadAssetAtPath<Material>(path);
        bool add=!m;
        if(add)m=new Material(Shader.Find("Standard")) {name=n};
        m.mainTexture=tex;
        bool glow=n=="MX_Luminous", hard=n=="MX_Hardware";
        m.SetFloat("_Metallic",hard?.35f:.02f);
        m.SetFloat("_Glossiness",hard?.54f:.23f);
        m.EnableKeyword("_EMISSION");
        m.SetTexture("_EmissionMap",tex);
        m.SetColor("_EmissionColor", Color.white * (glow?1.43f:hard?.33f:.32f));
        m.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;
        if(add)AssetDatabase.CreateAsset(m,path);
        else EditorUtility.SetDirty(m);
        return m;
    }
    public static void Run()
    {
        Debug.Log("MX begin "+Application.dataPath+" color="+QualitySettings.activeColorSpace);
        Check(File.Exists(".clone"),"clone");
        var sheet=JsonUtility.FromJson<Sheet>(File.ReadAllText(Path.Combine(Out,"MxClips.json")));
        string pal=Art+"MxPalette.png";
        var tex=AssetImporter.GetAtPath(pal) as TextureImporter;
        tex.mipmapEnabled=false;tex.textureCompression=TextureImporterCompression.Uncompressed;tex.filterMode=FilterMode.Point;tex.SaveAndReimport();
        var mats=new[]{"MX_Fabric","MX_Hardware","MX_Luminous"}.ToDictionary(n=>n,n=>Make(n,AssetDatabase.LoadAssetAtPath<Texture2D>(pal)));
        AssetDatabase.SaveAssets();
        var imp=AssetImporter.GetAtPath(Model) as ModelImporter;
        Check(imp!=null,"model importer");
        imp.animationType=ModelImporterAnimationType.Legacy;
        imp.importAnimation=true;
        imp.animationCompression=ModelImporterAnimationCompression.Off;
        imp.importCameras=false;imp.importLights=false;
        imp.importNormals=ModelImporterNormals.Import;
        imp.importTangents=ModelImporterTangents.None;
        imp.isReadable=false;
        imp.meshCompression=ModelImporterMeshCompression.Off;
        imp.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
        imp.materialLocation=ModelImporterMaterialLocation.InPrefab;
        foreach(var p in mats)
            imp.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material),p.Key),p.Value);
        var clips=imp.defaultClipAnimations;
        Debug.Log("MX takes "+clips.Length+" "+string.Join(",",clips.Select(c=>c.takeName+"|"+c.name)));
        Check(clips.Length==sheet.clips.Length,"clip count");
        foreach(var clip in clips)
        {
            var info=sheet.clips.Single(c=>clip.takeName.EndsWith(c.name,StringComparison.Ordinal));
            clip.name=info.name;
            clip.wrapMode=info.loop?WrapMode.Loop:WrapMode.ClampForever;
            clip.loopTime=info.loop;
        }
        imp.clipAnimations=clips;
        imp.SaveAndReimport();
        var library=AssetDatabase.LoadAllAssetsAtPath(Model).OfType<AnimationClip>().Where(c=>!c.name.StartsWith("__preview__")).ToDictionary(c=>c.name);
        var asset=AssetDatabase.LoadAssetAtPath<GameObject>(Model);
        var obj=Object.Instantiate(asset);
        obj.name="Mingxia";
        var anim=obj.GetComponent<Animation>()??obj.AddComponent<Animation>();
        foreach(var info in sheet.clips)
        {
            Check(library.ContainsKey(info.name),info.name);
            var c=library[info.name];
            Check(c.legacy && Mathf.Abs(c.length-info.frames/30f)<.01f,info.name+" "+c.length+" frames "+info.frames);
            if(!anim.GetClip(info.name))anim.AddClip(c,info.name);
        }
        anim.clip=library["ArcIdle"];anim.playAutomatically=true;anim.cullingType=AnimationCullingType.AlwaysAnimate;
        var skins=obj.GetComponentsInChildren<SkinnedMeshRenderer>();
        Debug.Log("MX skins "+string.Join(",",skins.Select(s=>s.name+" "+s.bones.Length+" "+string.Join("/",s.sharedMaterials.Select(m=>m?m.name:"null")))));
        Check(skins.Length>=10,"missing skins");
        foreach(var r in skins)
        {
            Check(r.sharedMaterials.All(m=>m&&mats.ContainsKey(m.name)),r.name+" material");
            Check(r.bones.All(t=>t!=null),r.name+" bone");
            r.sharedMaterials=r.sharedMaterials.Select(m=>mats[m.name]).ToArray();
            r.localBounds=new Bounds(new Vector3(0,1,0),Vector3.one*5f);
            if(r.name.Contains("Arc_")||r.name.Contains("SunWheel"))r.localBounds=new Bounds(Vector3.zero,Vector3.one*22f);
            r.updateWhenOffscreen=false;
        }
        foreach(Transform tr in obj.GetComponentsInChildren<Transform>())if(tr.parent==obj.transform)
            Debug.Log("MX child "+tr.name+" "+tr.localScale+" "+tr.localEulerAngles);
        anim.clip.SampleAnimation(obj,0);
        var h=Find(obj,"Head");var tail=Find(obj,"Tail0");var ft=Find(obj,"Foot_L");
        Debug.Log("MX samples "+h.position.ToString("F4")+" tail "+tail.position+" foot "+ft.position);
        Check(h.position.y>1.38 && h.position.y<1.57,"scale");
        if(tail.position.z>h.position.z)
        {
            Debug.Log("MX correct root yaw");
            var piv=new GameObject("PatrolPivot").transform;piv.SetParent(obj.transform,false);
            foreach(var tr in obj.GetComponentsInChildren<Transform>().Where(t=>t.parent==obj.transform&&t!=piv).ToList())tr.SetParent(piv,true);
            piv.localEulerAngles=new Vector3(0,180,0);
            throw new Exception("MX CHECK FBX orientation needs export adjustment");
        }
        if(!AssetDatabase.IsValidFolder(Root)) AssetDatabase.CreateFolder("Assets/Resources/DawnRail","Player");
        var prefab=PrefabUtility.SaveAsPrefabAsset(obj,Root+"/Mingxia.prefab");
        Check(prefab!=null,"save");
        Object.DestroyImmediate(obj);AssetDatabase.SaveAssets();
        var load=Resources.Load<GameObject>("DawnRail/Player/Mingxia");Check(load,"resources");
        obj=Object.Instantiate(load);
        anim=obj.GetComponent<Animation>();
        Check(anim.GetClipCount()==63,"legacy count "+anim.GetClipCount());
        var watch=new[]{"Head","Elbow_R","Hand_L","Foot_L","Foot_R","Tail3","SilkR2","Arc_R","SunWheel","Look","Ticket"}.Select(n=>Find(obj,n)).ToArray();
        int samples=0;
        foreach(var info in sheet.clips)
        {
            var state=anim[info.name];Check(state!=null,"state "+info.name);
            var c=state.clip;
            c.SampleAnimation(obj,0);var start=watch.Select(t=>t.position).ToArray();
            float maxStep=0,footSlide=0,loopErr=0;
            if (info.name.EndsWith("Idle") || info.name.EndsWith("Riposte"))
                Debug.Log("MX scale "+info.name+" Arc "+Find(obj,"Arc_L").localScale+" Sun "+Find(obj,"SunWheel").localScale);
            for(int i=0;i<=info.frames;i++)
            {
                var last=watch[0].position;
                c.SampleAnimation(obj,Mathf.Min(c.length-.000001f,i/30f));
                maxStep=Mathf.Max(maxStep,Vector3.Distance(last,watch[0].position));samples++;
                for(int j=0;j<watch.Length;j++)
                {
                    float change=(watch[j].position-start[j]).magnitude;
                    Check(change<30,info.name+" finite");
                    if(i==info.frames)loopErr=Mathf.Max(loopErr,change);
                    if(j==3||j==4)footSlide=Mathf.Max(footSlide,change);
                }
            }
            Debug.Log("MX tested "+info.name+" "+c.length+" maxHeadStep="+maxStep+" footSlide="+footSlide+" endDiff="+loopErr);
            if(info.loop)Check(loopErr<.004f,info.name+" loop");
            if(info.name.EndsWith("Idle")||info.name.EndsWith("Riposte"))Check(footSlide<.003f,info.name+" feet");
        }
        Debug.Log("MX passed clips="+sheet.clips.Length+" samples="+samples+" triangles="+obj.GetComponentsInChildren<SkinnedMeshRenderer>().Sum(s=>Enumerable.Range(0,s.sharedMesh.subMeshCount).Sum(i=>(int)s.sharedMesh.GetIndexCount(i)/3)));
        Render(obj,anim);
        Object.DestroyImmediate(obj);
    }
    static void Render(GameObject obj,Animation a)
    {
        var camera=new GameObject("Inspection").AddComponent<Camera>();
        camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=new Color(.088f,.13f,.22f);
        camera.nearClipPlane=.02f;camera.farClipPlane=40;
        var light=new GameObject("Sun").AddComponent<Light>();light.type=LightType.Directional;
        light.transform.rotation=Quaternion.Euler(43,149,0);light.intensity=.57f;
        RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat; RenderSettings.ambientLight=new Color(.26f,.28f,.35f);
        Action<string,string,float,Vector3,Vector3,float,int,int> shot=(name,clip,t,from,to,fov,w,h)=>{
            var display=Object.Instantiate(obj); obj.SetActive(false);display.SetActive(true);
            a.GetClip(clip).SampleAnimation(display,t);
            Debug.Log("MX shot "+clip+" "+t+" arm "+Find(display,"Hand_R").position+" tail "+Find(display,"Tail0").position+" eye "+Find(display,"Blink").localScale+" arc "+Find(display,"Arc_L").localScale+" sun "+Find(display,"SunWheel").localScale+" ticket "+Find(display,"Ticket").localScale);
            camera.transform.position=from;camera.transform.LookAt(to);camera.fieldOfView=fov;
            var rt=RenderTexture.GetTemporary(w,h,24);camera.targetTexture=rt;camera.Render();RenderTexture.active=rt;
            var im=new Texture2D(w,h,TextureFormat.RGB24,false);im.ReadPixels(new Rect(0,0,w,h),0,0);im.Apply();
            File.WriteAllBytes(Path.Combine(Out,name+".png"),im.EncodeToPNG());
            camera.targetTexture=null; RenderTexture.active=null; RenderTexture.ReleaseTemporary(rt); Object.DestroyImmediate(im);Object.DestroyImmediate(display);obj.SetActive(true);
        };
        shot("UnityFace","StationIdle",1.7f,new Vector3(-.17f,1.54f,.89f),new Vector3(0,1.48f,0),37,880,880);
        shot("UnityTicket","StationIdle",9,new Vector3(.28f,1.49f,1.6f),new Vector3(0,1.36f,.09f),37,880,880);
        shot("UnityArc","ArcIdle",1.7f,new Vector3(-1,1.25f,3.1f),new Vector3(0,.9f,0),34,860,1024);
        shot("UnityBack","SunIdle",1.7f,new Vector3(-.3f,1.85f,-3.4f),new Vector3(0,1,.25f),35,1280,720);
    }
}
