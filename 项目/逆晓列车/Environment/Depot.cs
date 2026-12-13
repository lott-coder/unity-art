// Offline import bench, loaded only in a private authoring project / leased clone.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using Object = UnityEngine.Object;
public static class NXDepot {
    const string root="Assets/DawnRail/Art/Environment/";
    static string dir => Environment.GetEnvironmentVariable("NX_SOURCE");
    static string review => dir+"/Review/";
    [Serializable] public class Book { public Entry[] entries; }
    [Serializable] public class Entry { public string name,group; public Part[] parts; public Box[] boxes; }
    [Serializable] public class Part { public string name,mat; public float[] p,lo,hi; public int tris; }
    [Serializable] public class Box { public string name,parent; public float[] p,s; }
    static Vector3 V(float[] p)=>new Vector3(p[0],p[1],p[2]);
    static Book book=> JsonUtility.FromJson<Book>(File.ReadAllText(dir+"/catalog.json"));
    static void Check(bool ok,string item){ if(!ok) throw new Exception("NX: "+item); }
    static T Load<T>(string path) where T: Object {
        var item=AssetDatabase.LoadAssetAtPath<T>(root+path);
        Check(item,"Missing "+path); return item;
    }
    static readonly Dictionary<string,Material> materials=new Dictionary<string,Material>();
    static Material Finish(string name){
        if(materials.TryGetValue(name,out var found))return found;
        bool sky=name!="Enamel";
        var matpath=root+"Materials/NX_"+name+".mat";
        var mat=AssetDatabase.LoadAssetAtPath<Material>(matpath);
        var shader=Shader.Find(sky?"Unlit/Texture":"Standard");Check(shader,"Shader");
        if(!mat){mat=new Material(shader);AssetDatabase.CreateAsset(mat,matpath);}
        mat.shader=shader;mat.mainTexture=Load<Texture2D>("Paint/NX_"+name+".png");
        if(!sky){
            mat.color=new Color(.81f,.81f,.81f,1);
            mat.SetFloat("_Glossiness",.23f);mat.SetFloat("_Metallic",0);
            mat.SetTexture("_EmissionMap",Load<Texture2D>("Paint/NX_Incandescence.png"));
            mat.SetColor("_EmissionColor",Color.white*.67f);
            mat.EnableKeyword("_EMISSION");mat.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;
        }
        EditorUtility.SetDirty(mat);materials[name]=mat;return mat;
    }
    static GameObject Node(string name,Transform parent,Vector3 p) {
        var o=new GameObject(name);o.transform.SetParent(parent,false);o.transform.localPosition=p;return o;
    }
    static bool Near(Vector3 a,Vector3 b)=> (a-b).sqrMagnitude<.0001f;
    static void Turn(GameObject rootObj,string part,Vector3 axis,float seconds){
        string file="NX_"+rootObj.name+"_"+part;
        var node=rootObj.transform.Find(part);
        Check(node,file);
        bool clock=rootObj.name=="ReverseDial";
        if(clock)node.localRotation=Quaternion.Euler(0,180,0);
        var path=root+"Motion/"+file+".anim";
        var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
        if(!clip){clip=new AnimationClip{legacy=true,name=file};AssetDatabase.CreateAsset(clip,path);}
        clip.ClearCurves();clip.frameRate=30;clip.wrapMode=WrapMode.Loop;
        for(int c=0;c<4;c++){
            var keys=new Keyframe[17];
            for(int j=0;j<=16;j++){
                float a=j*Mathf.PI/16f;
                float v=clock?(c==1?Mathf.Cos(a):c==0?axis.z*Mathf.Sin(a):0):c==3?Mathf.Cos(a):axis[c]*Mathf.Sin(a);
                float dv=(clock?(c==1?-Mathf.Sin(a):c==0?axis.z*Mathf.Cos(a):0):c==3?-Mathf.Sin(a):axis[c]*Mathf.Cos(a))*Mathf.PI/seconds;
                keys[j]=new Keyframe(seconds*j/16f,v,dv,dv);
            }
            clip.SetCurve("",typeof(Transform),"localRotation."+"xyzw"[c],new AnimationCurve(keys));
        }
        clip.EnsureQuaternionContinuity();EditorUtility.SetDirty(clip);
        var a0=node.gameObject.AddComponent<Animation>();
        a0.AddClip(clip,file);a0.clip=clip;a0.playAutomatically=false;a0.enabled=false;a0.wrapMode=WrapMode.Loop;
    }
    static void Motion(GameObject go){
        switch(go.name){
            case "WindVane":Turn(go,"Rotor",Vector3.back,360f/74);break;
            case "WindPad":Turn(go,"Rotor",Vector3.up,360f/135);break;
            case "ReverseDial":Turn(go,"Hands",Vector3.forward,360f/27);Turn(go,"Escapement",Vector3.back,72);break;
            case "SolarFurnace":Turn(go,"Heliostats",Vector3.forward,45);break;
        }
    }
    static void TestMotion(){
        int count=0;
        foreach(string id in new[]{"ReverseDial","SolarFurnace","WindVane","WindPad"}){
            var obj=(GameObject)PrefabUtility.InstantiatePrefab(Prefab(id));
            foreach(var anim in obj.GetComponentsInChildren<Animation>()){
                var clip=anim.clip;
                Check(clip&&clip.legacy&&clip.wrapMode==WrapMode.Loop&&!anim.playAutomatically&&!anim.enabled,id+" autoplay");
                var axis=id=="WindPad"?Vector3.up:(anim.name=="Rotor"||anim.name=="Escapement"?Vector3.back:Vector3.forward);
                for(int q=0;q<8;q++){
                    clip.SampleAnimation(anim.gameObject,q*clip.length/8);
                    Check(Quaternion.Angle(anim.transform.localRotation,(id=="ReverseDial"?Quaternion.Euler(0,180,0):Quaternion.identity)*Quaternion.AngleAxis(q*45,axis))<.15f,id+" phase "+q);
                }
                count++;
            }
            Object.DestroyImmediate(obj);
        }
        Check(count==5,"loops "+count);
    }

    public static void Make(){
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        foreach(string path in Directory.GetFiles(root+"Paint","*.png")){
            var t=(TextureImporter)AssetImporter.GetAtPath(path.Replace('\\','/'));
            t.textureType=TextureImporterType.Default;t.sRGBTexture=true;
            t.wrapMode=TextureWrapMode.Clamp;t.mipmapEnabled=true;t.maxTextureSize=4096;
            t.textureCompression=TextureImporterCompression.CompressedHQ;
            t.filterMode=FilterMode.Trilinear;t.anisoLevel=4;t.isReadable=false;
            t.SaveAndReimport();
        }
        foreach(var e in book.entries){
            string path=root+"Models/"+e.name+".fbx";
            var imp=(ModelImporter)AssetImporter.GetAtPath(path);
            imp.materialImportMode=ModelImporterMaterialImportMode.None;imp.importAnimation=false;imp.importCameras=false;
            imp.importLights=false;imp.importNormals=ModelImporterNormals.Import;imp.isReadable=false;
            imp.meshCompression=ModelImporterMeshCompression.Off;
            imp.importTangents=ModelImporterTangents.CalculateMikk;
            imp.SaveAndReimport();
            var meshes=AssetDatabase.LoadAllAssetsAtPath(path).OfType<Mesh>().ToArray();
            var obj=new GameObject(e.name);
            foreach(var part in e.parts){
                string sub=e.name+"__"+part.name;
                var mesh=meshes.Length==1?meshes[0]:meshes.FirstOrDefault(m=>m.name==sub);
                Check(mesh,"Can't find "+sub+" in "+string.Join(",",meshes.Select(m=>m.name)));
                bool matches=Near(mesh.bounds.min,V(part.lo))&&Near(mesh.bounds.max,V(part.hi));
                if(!matches) Debug.LogError($"NXSIZE {sub} {mesh.bounds.min:F3}/{mesh.bounds.max:F3} expected {V(part.lo):F3}/{V(part.hi):F3}");
                var child=Node(part.name,obj.transform,V(part.p));
                child.AddComponent<MeshFilter>().sharedMesh=mesh;
                var renderer=child.AddComponent<MeshRenderer>();
                renderer.sharedMaterial=Finish(part.mat);
                if(e.group=="Firmament"){
                    renderer.shadowCastingMode=ShadowCastingMode.Off;renderer.receiveShadows=false;
                    renderer.lightProbeUsage=LightProbeUsage.Off;renderer.reflectionProbeUsage=ReflectionProbeUsage.Off;
                    renderer.allowOcclusionWhenDynamic=false;
                }
                if(part.name=="On")child.SetActive(false);
            }
            foreach(var b in e.boxes){
                var parent=string.IsNullOrEmpty(b.parent)?obj.transform:obj.transform.Find(b.parent);
                var hit=Node(b.name,parent,V(b.p)-parent.localPosition);
                hit.AddComponent<BoxCollider>().size=V(b.s);
            }
            if(e.name=="ShutterGate" && File.Exists(root+"Prefabs/ShutterGate.prefab")){Object.DestroyImmediate(obj);continue;}
            Motion(obj);
            PrefabUtility.SaveAsPrefabAsset(obj,root+"Prefabs/"+e.name+".prefab",out bool ok);Check(ok,e.name);
            Object.DestroyImmediate(obj);
        }
        AssetDatabase.SaveAssets();
        Validate();
    }
    static GameObject Prefab(string name)=>Load<GameObject>("Prefabs/"+name+".prefab");
    public static void Validate(){
        var evidence=new List<string>{"Unity "+Application.unityVersion+" "+Application.dataPath};
        foreach(var e in book.entries){
            var p=Prefab(e.name);
            Check(p.GetComponentsInChildren<MeshRenderer>(true).Length==e.parts.Length,e.name);
            foreach(var part in e.parts){
                var t=p.transform.Find(part.name);
                Check(t&&Near(t.localPosition,V(part.p)),e.name+" "+part.name+" pivot");
                var mesh=t.GetComponent<MeshFilter>().sharedMesh;
                Check(mesh&&Near(mesh.bounds.min,V(part.lo))&&Near(mesh.bounds.max,V(part.hi)),e.name+" "+part.name+" size");
                var mat=t.GetComponent<MeshRenderer>().sharedMaterial;
                Check(mat&&mat.shader&&mat.mainTexture&&mat.shader.isSupported,e.name+" material");
                if(part.mat=="Enamel") Check(mat.GetTexture("_EmissionMap"),e.name+" emission");
            }
            foreach(var b in e.boxes){
                var t=p.transform.Find(string.IsNullOrEmpty(b.parent)?b.name:b.parent+"/"+b.name);
                var box=t.GetComponent<BoxCollider>();
                Check(box&&Near(t.position,V(b.p))&&Near(box.size,V(b.s)),e.name+" collider");
            }
            foreach(var dep in AssetDatabase.GetDependencies(AssetDatabase.GetAssetPath(p),true))
                Check(!dep.StartsWith("Assets/")||dep.StartsWith(root),dep);
            evidence.Add(e.name+"  "+string.Join(" / ",e.parts.Select(m=>m.name))+"  triangles="+e.parts.Sum(m=>m.tris)+" boxes="+e.boxes.Length);
        }
        TestMotion(); evidence.Add("OK 5 continuous clips, 8 sampled phases per clip");
        evidence.Add("OK "+book.entries.Length+" prefabs");
        File.WriteAllLines(review+"Check-"+Path.GetFileName(Path.GetDirectoryName(Application.dataPath))+".txt",evidence);
        Debug.Log("NX VERIFIED "+book.entries.Length);
    }
    public static void Review(){Validate(); Shoot();}
    static GameObject Place(string name,float x=0,float y=0,float z=0,float yaw=0){
        var p=(GameObject)PrefabUtility.InstantiatePrefab(Prefab(name));
        p.transform.SetPositionAndRotation(new Vector3(x,y,z),Quaternion.Euler(0,yaw,0));return p;
    }
    static void Open(string sky,float yaw=0){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        Place("Sky"+sky,0,0,0,yaw);
        var sun=new GameObject("Key").AddComponent<Light>();sun.type=LightType.Directional;
        sun.transform.rotation=Quaternion.Euler(44,-32,0);sun.shadows=LightShadows.Soft;sun.shadowStrength=.53f;sun.intensity=1.1f;
        RenderSettings.sun=sun;RenderSettings.ambientMode=AmbientMode.Trilight;
        RenderSettings.ambientSkyColor=new Color(.62f,.69f,.94f);
        RenderSettings.ambientEquatorColor=new Color(.53f,.53f,.68f);
        RenderSettings.ambientGroundColor=new Color(.44f,.35f,.46f);
        QualitySettings.shadows=ShadowQuality.All;
    }
    static void Frame(string file,Vector3 pos,Vector3 aim,float fov=53){
        var cam=new GameObject("Check").AddComponent<Camera>();
        cam.transform.position=pos;cam.transform.LookAt(aim);
        cam.fieldOfView=fov;cam.farClipPlane=1000;cam.nearClipPlane=.1f;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.magenta;
        var rt=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32);rt.antiAliasing=4;
        cam.targetTexture=rt;cam.Render();
        var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
        RenderTexture.active=null;cam.targetTexture=null;
        File.WriteAllBytes(review+file+".png",tex.EncodeToPNG());
        Object.DestroyImmediate(tex);Object.DestroyImmediate(cam.gameObject);rt.Release();Object.DestroyImmediate(rt);
    }
    static void Shoot(){
        Open("Harbor");Place("TrainRoof");Place("Coupler",0,0,9);Place("Skywalk",0,0,15);
        Place("Arena",0,0,30);Place("Guardrail",2.38f,0,12.5f);Place("CheckpointClock",-1.82f,0,14);
        Place("SwitchLever",2,0,3);Place("StationLamp",-2.22f,0,1);Place("ShutterGate",0,0,24);
        Frame("Route",new Vector3(1.9f,3.2f,-5.4f),new Vector3(0,.82f,4.3f),57);
        Frame("Roof",new Vector3(-10,4,-10),new Vector3(0,-1.2f,0));
        Frame("Arena",new Vector3(14,18,15),new Vector3(0,.1f,31));
        if(!book.entries.Any(e=>e.name=="Cab"))return;
        ChapFrames();
    }
    static void ChapFrames(){
        Open("Harbor");
        Light sun=RenderSettings.sun;
        sun.color=new Color(1,.84f,.65f);sun.intensity=.86f;
        Place("Cab");var eye=new Vector3(0,1.62f,-2.2f);
        Frame("Cab",eye,eye+Quaternion.Euler(6,0,0)*Vector3.forward,57);
        Open("Harbor",60);
        sun=RenderSettings.sun;sun.intensity=.95f;sun.color=new Color(.8f,.86f,1);
        Place("NightMarket",-24,-9,26);Place("TrainRoof",0,0,4);Place("TrainRoof",0,0,21.6f);Place("HarborArch",0,0,25);
        Place("ForkPad",-7.5f,.8f,17);Place("ForkPad",-7.5f,1.5f,24);Place("SouvenirTicket",-7.5f,1.5f,24,180);Place("Coupler",0,0,30.6f);
        Place("Arena",0,0,41.6f);Place("StationLamp",-2.2f,0,1);
        Frame("01_Port",new Vector3(2.37f,3.47f,11.12f),new Vector3(-3.5f,.64f,22.3f),57);
        Frame("Market",new Vector3(-3.17f,3.41f,30.7f),new Vector3(-22,-4.25f,25),56);
        Open("Harbor");Place("BossArena");Frame("Boss",new Vector3(20,24,-24),new Vector3(0,-.79f,0),57);
        Open("Harbor");Place("StagSignal",16,-.65f,78);Place("BrokenRail",17,-2,71,15);
        Place("ForkPad",10,-.65f,77.5f);Place("CheckpointClock",8.15f,-.65f,77.5f,180);Place("BossArena",4,-.65f,95.5f);
        Frame("02_Stag",new Vector3(7.9f,3.3f,65.2f),new Vector3(13,3.46f,78),56);
        Open("Cloud");Place("FreightRack",-8,-1,9);Place("TrainRoof",0,0,4);Place("Suitcases",-2.2f,0,5,30);Place("Suitcases",2.1f,0,10,-25);Place("Skywalk",0,0,17);Place("SkyIsland",32,-14,26);Place("CloudBank",-30,-12,40);
        Frame("03_Freight",new Vector3(1.24f,2.85f,-3.61f),new Vector3(-2.7f,2.91f,8.4f),57);
        Open("Cloud");Place("WindRail",-6,-.6f,15);Place("WindVane",6,-3,16);Place("SkyIsland",24,-9,46);Place("CloudBank",-25,-12,32);
        for(int i=0;i<3;i++){Place("Skywalk",0,0,1+10*i);if(i>0)Place("Skywalk",10,1.2f,1+10*i);}
        Place("ForkPad",6.5f,.6f,3);Place("ForkPad",7.5f,.6f,29);Place("Arena",0,0,42);Place("SouvenirTicket",10,1.2f,17,180);
        Frame("04_Wind",new Vector3(-1.7f,3.61f,-.71f),new Vector3(2.51f,3.2f,15),57);
        Frame("Island",new Vector3(8,4,28),new Vector3(24,-10,46),57);
        Open("Corona");Place("ReverseDial",-21,0,35,90);Place("RibArch",4,0,73);Place("LightBridge",4,0,63);Place("ForkPad",4,0,71);Place("Arena",4,0,84);Place("CheckpointClock",2.15f,0,71,180);Place("ForkPad",4,0,55);
        Frame("05_Time",new Vector3(5.2f,3.41f,56.5f),new Vector3(.5f,1.5f,70.25f),57);
        Frame("Dial",new Vector3(-3.5f,4.84f,26.5f),new Vector3(-21,6.13f,35),49);
        Open("Corona");Place("SolarFurnace",-19,-2,70,80);Place("ForkPad",-11.5f,4.6f,68);Place("SouvenirTicket",-12,4.6f,68,180);Place("ForkPad",-8,4,74);
        Frame("Furnace",new Vector3(3,8,58),new Vector3(-17,7,70),48);
        Open("Sunrise");Place("HeavenGate",0,4,162);Place("Skywalk",0,4,158);Place("ForkPad",0,4,166);Place("FinishBell",0,4,166.5f,180);Place("StationLamp",-2,4,166.5f);Place("StationLamp",2,4,166.5f);
        Frame("06_Gate",new Vector3(0,7.1f,145.5f),new Vector3(0,10.17f,162),59);
        eye=new Vector3(-2,6,158.5f);
        sun=RenderSettings.sun;sun.transform.rotation=Quaternion.Euler(12,158,0);
        Frame("DawnStart",eye,eye+Quaternion.Euler(-2,8,0)*Vector3.forward,54);
        eye=new Vector3(-1,9.4f,163.5f);sun.transform.rotation=Quaternion.Euler(30,158,0);sun.intensity=1.4f;
        Frame("DawnEnd",eye,eye+Quaternion.Euler(-8,0,0)*Vector3.forward,46);
        Open("Cloud");Place("Arena");Place("WindPad",-3,0,0);Place("FinishBell",0,0,0);Place("StationLamp",2,0,0);var on=Place("StationLamp",3,0,0);on.transform.Find("On").gameObject.SetActive(true);on.transform.Find("Off").gameObject.SetActive(false);
        Place("SwitchLever",1.42f,0,-1);Place("SouvenirTicket",-.86f,0,-1.12f);
        Frame("Devices",new Vector3(1.8f,2.4f,-7.9f),new Vector3(0,1.57f,0),44);
    }

}




