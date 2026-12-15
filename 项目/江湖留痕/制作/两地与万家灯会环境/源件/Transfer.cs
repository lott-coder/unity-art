// Offline DCC transfer for a disposable empty editor project only. No authoring scripts ship.
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

public static class FarReview
{
    const string R="Assets/Resources/RiverBeyond/";
    static string[] maps={"YanHuiRidge","TingChaoPort","LanternFinale"};
    static string area;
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
        var m=new Material(AssetDatabase.LoadAssetAtPath<Shader>("Assets/Resources/RiverEnvironment/Paint/"+(water?"Canal":"FerryLight")+".shader"));
        m.name=name;
        if(water) {
            m.SetFloat("_Wreck",1);m.mainTexture=Tex(name+"Dawn");m.SetTexture("_DuskMap",Tex(name+"Dusk"));m.SetTexture("_Flow",AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Resources/RiverEnvironment/Paint/Ripples.png"));
        }
        else {
            m.mainTexture=Tex("Wuzhen");m.SetTexture("_Grain",AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Resources/RiverEnvironment/Paint/Ripples.png"));
            if(glow) {m.renderQueue=3020;m.SetFloat("_Scatter",1);m.SetFloat("_Write",0);m.SetFloat("_Dest",1);}
        }
        Store(m,"Paint/"+name+".mat");materials[name]=Load<Material>("Paint/"+name+".mat");
    }
    static GameObject Part(string n)
    {
        using(var rd=new BinaryReader(File.OpenRead(Path.Combine(In,area,n+".meshdata")))) {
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
            string meshPath="Meshes/"+area+"_"+n+".asset";Store(m,meshPath);
            var obj=new GameObject(n,typeof(MeshFilter),typeof(MeshRenderer));obj.transform.localPosition=origin;
            obj.GetComponent<MeshFilter>().sharedMesh=Load<Mesh>(meshPath);
            var rend=obj.GetComponent<MeshRenderer>();rend.shadowCastingMode=ShadowCastingMode.Off;rend.receiveShadows=false;
            rend.reflectionProbeUsage=ReflectionProbeUsage.Off;rend.lightProbeUsage=LightProbeUsage.Off;
            rend.sharedMaterial=materials[halo?"LampHaze":n=="Creek"||n=="Tide"?area:"BeyondWood"];
            obj.SetActive(!new[]{"MailReply","DayMatch","LateBoat","RidgeDay","OldLampTurn","LetterEnding","AnswerEnding"}.Contains(n));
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
        if(!File.Exists(".art-owner")||!File.Exists(Path.Combine(In,maps[0],"OldTrail.meshdata")))throw new Exception("Offline import only");
        if(!AssetDatabase.IsValidFolder(R+"Meshes"))AssetDatabase.CreateFolder(R.TrimEnd('/'),"Meshes");
        foreach(var name in new[]{"Wuzhen","TingChaoPortDusk","TingChaoPortDawn","YanHuiRidgeDawn","YanHuiRidgeDusk"}){
            var imp=(TextureImporter)AssetImporter.GetAtPath(R+"Paint/"+name+".png");
            imp.textureType=TextureImporterType.Default;imp.sRGBTexture=name!="Ripples";
            imp.textureCompression=TextureImporterCompression.Uncompressed;imp.maxTextureSize=2048;
            imp.alphaSource=(name=="Ripples"||name=="Wuzhen")?TextureImporterAlphaSource.FromInput:TextureImporterAlphaSource.None;
            imp.mipmapEnabled=name=="Wuzhen";imp.npotScale=TextureImporterNPOTScale.None;
            imp.filterMode=name=="Ripples"?FilterMode.Bilinear:FilterMode.Point;
            imp.wrapMode=name=="Ripples"?TextureWrapMode.Repeat:TextureWrapMode.Clamp;
            imp.isReadable=false;imp.SaveAndReimport();
        }
        Material("BeyondWood"); Material("LampHaze",true); Material(maps[0],false,true); Material(maps[1],false,true);
        var clip=new AnimationClip {name="ReturnHome",frameRate=20,legacy=true,wrapMode=WrapMode.ClampForever};
        var y=new AnimationCurve();var w=new AnimationCurve();
        for(int k=0;k<=12;k++) {
            float angle=Mathf.SmoothStep(0,1,Mathf.InverseLerp(3f,9f,k))*Mathf.PI*.5f;
            y.AddKey(k*.15f,Mathf.Sin(angle));w.AddKey(k*.15f,Mathf.Cos(angle));
        }
        foreach(var key in new[]{"x","y","z","w"})clip.SetCurve("",typeof(Transform),"localRotation."+key,key=="y"?y:key=="w"?w:AnimationCurve.Constant(0,1.8f,0));
        Store(clip,"ReturnHome.anim");
        foreach(string level in maps) {
            area=level;var root=new GameObject(area);
            var names=new Dictionary<string,GameObject>();
            foreach(string file in Directory.GetFiles(Path.Combine(In,area),"*.meshdata").OrderBy(v=>v)) {
                var n=Path.GetFileNameWithoutExtension(file);var obj=Part(n);obj.transform.SetParent(root.transform,false);
                names[n]=obj;
            }
            if(level==maps[2]){
                names["AnswerHalo"].transform.SetParent(names["AnswerEnding"].transform,true);
                var anim=names["OldLampTurn"].AddComponent<Animation>();anim.clip=Load<AnimationClip>("ReturnHome.anim");
                anim.AddClip(anim.clip,"ReturnHome");anim.playAutomatically=false;
            }
            Save(root);
        }
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
    }
    static void Shots()
    {
        Directory.CreateDirectory(Out);
        var cam=new GameObject("Orthographic",typeof(Camera)).GetComponent<Camera>();cam.orthographic=true;
        cam.transform.rotation=Quaternion.Euler(35.6f,0,0);cam.nearClipPlane=.15f;cam.farClipPlane=130;cam.clearFlags=CameraClearFlags.SolidColor;
        cam.allowMSAA=false;cam.allowHDR=false;
        foreach(string level in maps) {
            var root=(GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(level+".prefab"));
            var obj=new GameObject("Shot");root.transform.SetParent(obj.transform,false);
            var rr=root.GetComponentsInChildren<MeshRenderer>(true);
            int count=0;
            foreach(var rend in rr) {
                var m=rend.GetComponent<MeshFilter>().sharedMesh;
                if(m==null||m.vertexCount!=m.uv.Length||!rend.sharedMaterial||!rend.sharedMaterial.mainTexture||ShaderUtil.ShaderHasError(rend.sharedMaterial.shader))throw new Exception(rend.name);
                count+=m.triangles.Length/3;
            }
            Debug.Log("ART VERIFIED "+level+" "+rr.Length+" meshes "+count+" triangles "+SystemInfo.graphicsDeviceName);
            Transform town=null;
            if(level==maps[2]){
                var baseArt=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Resources/RiverEnvironment/RiverEnvironment.prefab"));
                baseArt.transform.SetParent(obj.transform,false);town=baseArt.transform.Find("QidengDu");town.Find("NightMarket").gameObject.SetActive(false);
                foreach(var n in new[]{"Guide1Gold","Guide2Jade","Guide3Jade"})town.Find(n).gameObject.SetActive(false);
            }
            var items=obj.GetComponentsInChildren<MeshRenderer>(true);
            var dict=items.Select(x=>x.sharedMaterial).Distinct().ToDictionary(x=>x,x=>new Material(x));
            foreach(var item in items)item.sharedMaterial=dict[item.sharedMaterial];
            var actors=new GameObject("Cast");actors.transform.SetParent(obj.transform);
            void Add(string id,float x,float y,float z,bool left=false){
                string prefix=id.Split('_')[0];var dir=(prefix=="Hero"&&id.Contains("Idle")||prefix=="XiaoMan"||prefix=="Black")?"QiduActors":"QiduAfter";
                var path="Assets/Resources/"+dir+"/"+prefix+".png";
                var sp=AssetDatabase.LoadAllAssetsAtPath(path).OfType<Sprite>().Single(a=>a.name==id);
                var actor=new GameObject(id,typeof(SpriteRenderer));actor.transform.SetParent(actors.transform,false);
                var sr=actor.GetComponent<SpriteRenderer>();sr.sprite=sp;sr.flipX=left;
                actor.transform.SetPositionAndRotation(new Vector3(x,y+.03f,z),cam.transform.rotation);
            }
            void Clear(){for(int j=actors.transform.childCount-1;j>=0;j--)UnityEngine.Object.DestroyImmediate(actors.transform.GetChild(j).gameObject);}
            void Effect(string n,Vector3 pt,bool front=false, float stretch=1){
                string path="Assets/"+(n=="RushWarn"?"RiverPassVFX":"RiverVFX")+"/Resources/VFX/"+n+".prefab";
                var fx=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(path));
                fx.transform.SetParent(actors.transform,false);fx.transform.position=pt-(front?cam.transform.forward*7:Vector3.zero);
                fx.transform.localScale=new Vector3(stretch,1,1);
                var animator=fx.GetComponent<Animator>();animator.enabled=false;
                var sample=animator.runtimeAnimatorController.animationClips[0];sample.SampleAnimation(fx,.76f*sample.length);
                foreach(var sr in actors.GetComponentsInChildren<SpriteRenderer>())if(sr.transform.parent==actors.transform)sr.sortingOrder=42;
            }
            void On(string name,bool state)=>root.transform.Find(name).gameObject.SetActive(state);
            void Capture(string n,float x,float y,float z,float size,float dusk=1,int w=1280,float phase=0) {
                int h=w*9/16;
                if(level==maps[0]) {On("NightBells",dusk>.5f);On("RidgeDay",dusk<=.5f);}
                if(level==maps[1]) {On("NightSong",dusk>.5f);On("DayMatch",dusk<=.5f);}
                foreach(var m in dict.Values){m.SetFloat("_Dusk",dusk);if(m.HasProperty("_Still")){m.SetFloat("_Still",1);m.SetFloat("_Phase",phase);}}
                cam.transform.position=new Vector3(x,y,z)-cam.transform.forward*54;cam.orthographicSize=size;
                var rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default);
                cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;
                Texture2D tex=new Texture2D(w,h,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();
                File.WriteAllBytes(Path.Combine(Out,n+".png"),tex.EncodeToPNG());UnityEngine.Object.DestroyImmediate(tex);
                RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
            }
            if(level==maps[0]){
                Capture("RidgeDay",0,3,4,15.7f,0,1920);Capture("RidgeNight",0,3,4,15.7f,1,1920);
                Add("Hero_Idle_NE_02",-7.3f,1.7f,-3);Add("Courier_Walk_NE_01",-6.5f,2,-1.34f);
                Capture("Escort",-9,3,-3,7.75f,0);Clear();
                Capture("Crossing",0,3,1.5f,7.75f,0);
                Add("Hero_WindStep_E_04",-.46f,3.61f,-.7f);Capture("Gap",0,2.9f,-.5f,7.75f,0);Clear();
                Add("Hero_WaterStep_NE_04",-.45f,.1f,-3);Capture("Creek",-.45f,1,-3,6.75f);Clear();
                Add("Hero_Idle_S_00",-13.5f,4.9f,2.5f);Capture("Bell",-13.5f,5.65f,2.5f,7.75f);Effect("Landing",new Vector3(-17.7f,6.46f,2.5f));Capture("BellLanding",-13.5f,5.65f,2.5f,7.75f);Clear();
                Add("Hero_Idle_SE_00",7,4,11.2f);Add("LuoYan_Idle_SE_01",11.5f,4.2f,15.3f,true);Add("Guard_Idle_SE_00",10.5f,4.2f,13,true);Add("Guard_Idle_NE_02",13,3.7f,10,true);
                Capture("Post",10,5,12,7.75f,0);Effect("Warning",new Vector3(8.12f,4.32f,12.5f));Capture("PostWarn",10,5,12,7.75f,0);Clear();Capture("Names",7.22f,5.89f,16.91f,1.95f,1);Capture("Waiting",13,5.2f,16,4.1f,0);
                On("MailWaiting",false);Capture("Empty",13,5.2f,16,4.1f,0);On("MailReply",true);Capture("Reply",13,5.2f,16,4.1f,0);
            } else if(level==maps[1]){
                Capture("PortDay",0,2,3,14.7f,0,1920);Capture("PortNight",0,2,3,14.7f,1,1920);
                Add("Hero_Idle_E_00",-11,1,0);Add("Guard_Idle_SE_01",-8.3f,1,1,true);Capture("DayMatch",-10.5f,2,0,7.75f,0);Clear();
                Add("Hero_WindStep_E_04",-1,5,10);Capture("OverWater",-2,4.7f,10,7.75f);Clear();
                Add("QuYao_Idle_SE_00",10,2.6f,11);Add("Singer_Sing_SE_04",11.78f,2.6f,10.53f,true);
                Capture("Song",11,3.8f,11,6.38f);Clear();
                Add("Hero_Idle_E_00",-1.9f,1,0);Add("XiaoMan_Idle_NE_02",-4.1f,1,-.8f);Add("Black_Idle_SE_01",4.77f,1,1.46f,true);Add("Black_Idle_SE_02",-8.03f,1,1.91f);Add("Black_Idle_NE_00",8,1,-1,true);
                Capture("Bridge",0,2,0,7.75f);Effect("Warning",new Vector3(3.98f,1.14f,.49f));Capture("BridgeWarn",0,2,0,7.75f);Clear();Add("Hero_WaterStep_NE_04",4.5f,.08f,-7.66f);Capture("Shallows",4.74f,1,-6.64f,7.75f);Clear();On("LateBoat",true);Capture("Late",11,1,-4.1f,6.7f,0);
            } else {
                Capture("Festival",0,1.35f,-1,14,1,1920);
                Capture("Pier",3,1.7f,-10,7.75f);
                Capture("Eaves",0,4,4,7.75f);
                Add("Hero_Idle_E_00",-.7f,.75f,-1.82f);Add("XiaoMan_Idle_NE_02",-3.6f,.75f,-.53f);
                Add("Guard_Idle_NE_02",4,.75f,-1,true); Add("Black_Idle_SE_02",-6.5f,.75f,1.72f);
                Capture("Street",0,1.76f,-1,7.75f);Clear();
                foreach(var front in new[]{false,true}){
                    Add("Feng_FinalWind_E_05",-3.5f,.75f,-1.6f);Add("Hero_Idle_E_00",4.34f,.75f,-1.72f,true);
                    Effect("RushWarn",new Vector3(-3.5f,.895f,-1.6f),front);
                    Capture(front?"RushFront":"RushFloor",0,1.76f,-1,7.75f);Clear();
                }
                town.Find("NameLamp").gameObject.SetActive(false);On("OldLampTurn",true);
                var lamp=root.transform.Find("OldLampTurn").gameObject;var clip=lamp.GetComponent<Animation>().clip;
                if(!clip)throw new Exception("missing animation");
                for(int i=0;i<12;i++){
                    clip.SampleAnimation(lamp,i*.15f);
                    Capture("Turn"+i.ToString("00"),1.4f,3.11f,-4.3f,1.71f,1,640);
                    Add("Shen_TurnLamp_E_"+i.ToString("00"),.289f,.75f,-3.19f);
                    Capture("Shen"+i.ToString("00"),1.4f,2.42f,-4.3f,2.95f,1,960);
                    if(i==10)Capture("Home",1.4f,2.42f,-4.3f,3.42f);
                    Clear();
                }
                Debug.Log("ART TURN "+lamp.transform.eulerAngles);
                Debug.Log("ART LENGTH "+clip.length);
                On("LetterEnding",true);Capture("Letters",0,4,4,7.75f);On("LetterEnding",false);
                On("AnswerEnding",true);Capture("Answers",3,1.7f,-10,7.75f);Capture("WideAnswers",1,1,-12,12,1,1920);
            }
            UnityEngine.Object.DestroyImmediate(obj);
        }
        Debug.Log("ART CAPTURE DONE");
    }
    public static void Run(){Write();Shots();}
    public static void Reload(){Shots();}
}
