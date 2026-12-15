// Offline DCC transfer for a disposable empty editor project only. No authoring scripts ship.
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

public static class ImportRiver
{
    const string R="Assets/Resources/RiverEnvironment/";
    static string In=Path.GetFullPath("../Mesh/");
    static string Out=Path.GetFullPath("../Shots/");
    static Dictionary<string,Material> materials=new Dictionary<string,Material>();
    static Vector3 V(BinaryReader r)=>new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());
    static T Load<T>(string path) where T:UnityEngine.Object=>AssetDatabase.LoadAssetAtPath<T>(R+path);
    static Texture2D Tex(string name)=>Load<Texture2D>("Paint/"+name+".png");
    static void Store(UnityEngine.Object o,string path)
    {
        var target=AssetDatabase.LoadMainAssetAtPath(R+path);
        if(target==null)AssetDatabase.CreateAsset(o,R+path);
        else { EditorUtility.CopySerialized(o,target); EditorUtility.SetDirty(target); }
    }
    static void Material(string name,bool glow=false,bool water=false)
    {
        var m=new Material(Load<Shader>("Paint/"+(water?"Canal":"FerryLight")+".shader"));
        m.name=name;
        if(water) {
            m.mainTexture=Tex("CanalDawn");m.SetTexture("_DuskMap",Tex("CanalDusk"));m.SetTexture("_Flow",Tex("Ripples"));
        }
        else {
            m.mainTexture=Tex("Wuzhen");m.SetTexture("_Grain",Tex("Ripples"));
            if(glow) {m.renderQueue=3020;m.SetFloat("_Scatter",1);m.SetFloat("_Write",0);m.SetFloat("_Dest",1);}
        }
        Store(m,"Paint/"+name+".mat");materials[name]=Load<Material>("Paint/"+name+".mat");
    }
    static GameObject Part(string n)
    {
        using(var rd=new BinaryReader(File.OpenRead(Path.Combine(In,n+".meshdata")))) {
            int count=rd.ReadInt32(),len=rd.ReadInt32();var origin=V(rd);
            var vs=new Vector3[count];var uv=new Vector2[count];var am=new List<Vector3>(count);var pm=new List<Vector3>(count);
            var ix=new int[len];bool halo=n.EndsWith("Halo");
            for(int i=0;i<count;i++){
                vs[i]=V(rd);var q=new Vector2(rd.ReadSingle(),rd.ReadSingle());
                uv[i]=halo?new Vector2((644.5f+119*q.x)/1024,(516.5f+119*q.y)/1024):q;
                am.Add(V(rd));pm.Add(V(rd));
            }
            for(int i=0;i<len;i++)ix[i]=rd.ReadInt32();
            Mesh m=new Mesh();m.name=n;if(count>65535)m.indexFormat=IndexFormat.UInt32;
            m.vertices=vs;m.uv=uv;m.SetUVs(1,am);m.SetUVs(2,pm);m.triangles=ix;m.RecalculateNormals();m.RecalculateBounds();
            string meshPath="Meshes/"+n+".asset";Store(m,meshPath);
            var obj=new GameObject(n,typeof(MeshFilter),typeof(MeshRenderer));obj.transform.localPosition=origin;
            obj.GetComponent<MeshFilter>().sharedMesh=Load<Mesh>(meshPath);
            var rend=obj.GetComponent<MeshRenderer>();rend.shadowCastingMode=ShadowCastingMode.Off;rend.receiveShadows=false;
            rend.reflectionProbeUsage=ReflectionProbeUsage.Off;rend.lightProbeUsage=LightProbeUsage.Off;
            rend.sharedMaterial=materials[halo?"LampHaze":n=="Water"?"Canal":n=="RoofRow"?"VisibleRoof":n=="Market"||n=="NightMarket"?"Stalls":"DyedWood"];
            obj.SetActive(!new[]{"DayMarket","KeptSkiffs","Reunion","Guide1Jade","Guide2Gold","Guide3Gold"}.Contains(n));
            return obj;
        }
    }
    static void Save(GameObject o)
    {
        var saved=PrefabUtility.SaveAsPrefabAsset(o,R+o.name+".prefab");if(saved==null)throw new Exception("Save failed");
        UnityEngine.Object.DestroyImmediate(o);
    }
    static void Write()
    {
        if(!File.Exists(".art-owner")||!File.Exists(Path.Combine(In,"Street.meshdata")))throw new Exception("Offline import only");
        if(!AssetDatabase.IsValidFolder(R+"Meshes"))AssetDatabase.CreateFolder(R.TrimEnd('/'),"Meshes");
        foreach(var name in new[]{"Wuzhen","CanalDusk","CanalDawn","Ripples"}){
            var imp=(TextureImporter)AssetImporter.GetAtPath(R+"Paint/"+name+".png");
            imp.textureType=TextureImporterType.Default;imp.sRGBTexture=name!="Ripples";
            imp.textureCompression=TextureImporterCompression.Uncompressed;imp.maxTextureSize=2048;
            imp.alphaSource=(name=="Ripples"||name=="Wuzhen")?TextureImporterAlphaSource.FromInput:TextureImporterAlphaSource.None;
            imp.mipmapEnabled=name=="Wuzhen";imp.npotScale=TextureImporterNPOTScale.None;
            imp.filterMode=name=="Ripples"?FilterMode.Bilinear:FilterMode.Point;
            imp.wrapMode=name=="Ripples"?TextureWrapMode.Repeat:TextureWrapMode.Clamp;
            imp.isReadable=false;imp.SaveAndReimport();
        }
        Material("DyedWood");Material("VisibleRoof");Material("Stalls");Material("LampHaze",true);Material("Canal",false,true);
        var actors=new Dictionary<string,GameObject>();
        foreach(var path in Directory.GetFiles(In,"*.meshdata").OrderBy(x=>x)){
            var n=Path.GetFileNameWithoutExtension(path);actors[n]=Part(n);
        }
        string[] ship={"BurntCabin","Hull","BrokenMast","DeckHalo","Shoals"};
        var town=new GameObject("QidengDu");var deck=new GameObject("SunkenJunk");
        foreach(var item in actors) {
            var n=item.Key;var obj=item.Value;
            if(n=="Ferry"||n=="Water"){Save(obj);continue;}
            if(n=="RiverLightHalo"||n=="NameLampHalo"||n.StartsWith("Guide")&&n.EndsWith("Halo")){
                var parent=n.Replace("Halo",n.StartsWith("Guide")?"Gold":"");
                obj.transform.SetParent(actors[parent].transform,true);
            }
            else obj.transform.SetParent(ship.Contains(n)?deck.transform:town.transform,true);
        }
        Save(town);Save(deck);AssetDatabase.SaveAssets();
        var root=new GameObject("RiverEnvironment");
        foreach(string n in new[]{"QidengDu","SunkenJunk","Water"}) {
            var o=(GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(n+".prefab"),root.transform);
            o.transform.localPosition=Vector3.zero;
            if(n=="SunkenJunk")o.SetActive(false);
        }
        Save(root);AssetDatabase.SaveAssets();AssetDatabase.Refresh();
    }
    static void Check()
    {
        Directory.CreateDirectory(Out);
        var root=(GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>("RiverEnvironment.prefab"));
        var items=root.GetComponentsInChildren<MeshRenderer>(true);
        int triangles=0;
        foreach(var rend in items){
            var mesh=rend.GetComponent<MeshFilter>().sharedMesh;
            if(mesh==null||mesh.uv.Length!=mesh.vertexCount||!rend.sharedMaterial||!rend.sharedMaterial.mainTexture||ShaderUtil.ShaderHasError(rend.sharedMaterial.shader))throw new Exception(rend.name);
            triangles+=mesh.triangles.Length/3;
        }
        Debug.Log("ART VERIFIED "+items.Length+" meshes, "+triangles+" triangles. "+SystemInfo.graphicsDeviceName);
        var cam=new GameObject("RiverTest",typeof(Camera)).GetComponent<Camera>();cam.orthographic=true;
        cam.transform.rotation=Quaternion.Euler(35.6f,0,0);cam.nearClipPlane=.15f;cam.farClipPlane=130;cam.clearFlags=CameraClearFlags.SolidColor;cam.allowMSAA=false;cam.allowHDR=false;
        var single=items.Select(x=>x.sharedMaterial).Distinct().ToDictionary(x=>x,x=>new Material(x));
        foreach(var rend in items)rend.sharedMaterial=single[rend.sharedMaterial];
        Transform Town(string n)=>root.transform.Find("QidengDu/"+n);
        void Capture(string n,float x,float y,float z,float size,float dusk=1,int w=1280,float phase=0) {
            int h=w*9/16;
            foreach(var m in single.Values){m.SetFloat("_Dusk",dusk);if(m.HasProperty("_Still")){m.SetFloat("_Wreck",root.transform.Find("SunkenJunk").gameObject.activeSelf?1:0);m.SetFloat("_Still",1);m.SetFloat("_Phase",phase);}}
            Town("NightMarket").gameObject.SetActive(dusk>.5f);Town("DayMarket").gameObject.SetActive(dusk<=.5f);
            foreach(var name in new[]{"Guide1Gold","Guide2Jade","Guide3Jade"})Town(name).gameObject.SetActive(dusk>.5f);
            if(n=="Jump"){Town("Guide1Gold").gameObject.SetActive(false);Town("Guide2Jade").gameObject.SetActive(false);}
            cam.transform.position=new Vector3(x,y,z)-cam.transform.forward*54;cam.orthographicSize=size;
            var rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default);
            cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;
            Texture2D tex=new Texture2D(w,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();
            File.WriteAllBytes(Path.Combine(Out,n+".png"),tex.EncodeToPNG());UnityEngine.Object.DestroyImmediate(tex);
            RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
        }
        Capture("Harbour",1,1,-1,14,1,1920);Capture("Start",0,1.85f,-3,7.75f);Capture("Day",0,1.85f,-3,7.75f,0);
        Capture("Intro",1.4f,1.93f,-4.3f,3.42f);Capture("Rooftops",0,5.25f,7,7.75f);
        Capture("Landing",3,1.83f,-13,7.75f);Capture("Light",9.65f,.21f,-16.4f,1.83f);
        root.transform.Find("SunkenJunk").gameObject.SetActive(true);
        Capture("Deck",3,1.65f,-28,7.45f);Capture("Boat",2,2,-28,10.55f,1,1920);
        Capture("Arena",15,2.05f,0,6.15f);Capture("Shore",-15,.78f,-2,6.15f,0);
        Capture("SparDay",15,2.05f,0,6.15f,0);Capture("DeckDay",3,1.65f,-28,7.45f,0);
        root.transform.Find("SunkenJunk").gameObject.SetActive(false);Town("Reunion").gameObject.SetActive(true);Capture("Reunion",-3,2.01f,2.8f,4.3f,0);Town("Reunion").gameObject.SetActive(false);
        Town("KeptSkiffs").gameObject.SetActive(true);Capture("Skiff",2,1.73f,-13,4.3f,0);Town("KeptSkiffs").gameObject.SetActive(false);
        if(Directory.Exists("Assets/TrialActors")) {
            var cast=new List<GameObject>();
            void Add(string id,Vector3 feet,bool left=false) {
                var path="Assets/TrialActors/"+id.Split('_')[0]+".png";
                var sprite=AssetDatabase.LoadAllAssetsAtPath(path).OfType<Sprite>().Single(t=>t.name==id);
                var a=new GameObject(id,typeof(SpriteRenderer));var sr=a.GetComponent<SpriteRenderer>();sr.sprite=sprite;sr.flipX=left;
                a.transform.SetPositionAndRotation(feet+Vector3.up*.025f,cam.transform.rotation);cast.Add(a);
            }
            void Clear(){foreach(var a in cast)UnityEngine.Object.DestroyImmediate(a);cast.Clear();}
            Add("Shen_Hang_SE_06",new Vector3(.62f,.75f,-4.3f));Capture("Hang",1.4f,1.93f,-4.3f,3.42f);Clear();
            Add("Hero_Idle_NE_01",new Vector3(0,.75f,-3));Add("XiaoMan_Idle_SE_00",new Vector3(-1.35f,.75f,-2.37f));
            Add("Vendor_Idle_SE_00",new Vector3(9,.75f,1.6f),true);Add("Kin_Idle_S_01",new Vector3(-3,1.01f,2.8f));
            Capture("NightCast",0,1.85f,-3,7.75f);Clear();
            Add("Hero_Idle_SE_01",new Vector3(0,1.4f,9.27f));Capture("Hidden",0,2.5f,9.27f,7.75f,1,768);
            foreach(var m in single.Values)if(m.HasProperty("_Feet"))m.SetVector("_Feet",new Vector4(0,1.4f,9.27f,1));
            Capture("Visible",0,2.5f,9.27f,7.75f,1,768);Clear();
            foreach(var m in single.Values)if(m.HasProperty("_Feet"))m.SetVector("_Feet",Vector4.zero);
            Add("Hero_Run_E_03",new Vector3(-2.1f,4.13f,7));Add("XiaoMan_Jump_E_03",new Vector3(-4.45f,4.83f,7));
            Town("Guide1Gold").gameObject.SetActive(false);Town("Guide2Jade").gameObject.SetActive(false);Town("Guide2Gold").gameObject.SetActive(true);
            Capture("Jump",-.9f,5.25f,7,7.75f);Clear();Town("Guide2Gold").gameObject.SetActive(false);
            root.transform.Find("SunkenJunk").gameObject.SetActive(true);
            Add("Hero_ReadySword_NE_01",new Vector3(1,1,-30));Add("XiaoMan_Idle_NE_01",new Vector3(-.4f,1,-30.8f));Add("Feng_Idle_SE_01",new Vector3(6,1,-26),true);
            for(int i=0;i<3;i++)Add("Black_Idle_SE_00",new Vector3(-1.4f+3.25f*i,1,-27.4f+(i==1?2:0)),i>0);
            Capture("Fight",3,1.65f,-28,7.45f);Clear();root.transform.Find("SunkenJunk").gameObject.SetActive(false);
        }
        Capture("BeforeLoop",9.65f,.21f,-16.4f,1.83f,1,640,15.95f);
        Capture("Loop",9.65f,.21f,-16.4f,1.83f,1,640,16);
        Capture("AfterLoop",9.65f,.21f,-16.4f,1.83f,1,640,.05f);
        Capture("First",9.65f,.21f,-16.4f,1.83f,1,640,0);
        if(File.Exists("../LoopTest")) for(int frame=0;frame<192;frame++)Capture("T"+frame.ToString("D3"),9.65f,.21f,-16.4f,1.83f,1,640,frame/12f);
        Capture("Mid",9.65f,.21f,-16.4f,1.83f,1,640,8);
        foreach(var m in single.Values)if(m.HasProperty("_DuskMap"))m.SetTexture("_DuskMap",AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/WaterOnly.png"));
        Capture("WithoutReflection",3,1.83f,-13,7.75f);
        Debug.Log("ART CAPTURE DONE");
        UnityEngine.Object.DestroyImmediate(root);UnityEngine.Object.DestroyImmediate(cam.gameObject);
    }
    public static void Run(){Write();Check();}
    public static void ReadBack(){Check();}
}
