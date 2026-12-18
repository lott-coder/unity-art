// Independent diagnostic camera and measurements. Never included in game.
using System;
using System.Collections.Generic;
using System.Linq;
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using P=UnityEngine.ParticleSystem;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
public static partial class Chimes {
    static Camera cam;static Texture2D snap;static GameObject floor;static int W,H;
    static string dir="Evidence/";
    static float[] times={1.48f,1.12f,1.91f,.155f,.131f,.137f,.57f,1.72f,.163f,.74f,.118f,.138f,.279f,.199f,.54f,.301f,.41f,.119f,.397f,.176f,.156f,.046f,.087f,.179f,4.29f,1.12f,.891f,2.145f,2.23f};
    static string[] all;
    static void Setup(int w=960,int h=540){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
        W=w;H=h;all=File.ReadAllLines(dir+"order.txt");
        cam=new GameObject("Proof").AddComponent<Camera>();
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Dye("242935");cam.fieldOfView=52;
        cam.allowHDR=false;cam.nearClipPlane=.07f;cam.farClipPlane=180;cam.depthTextureMode=DepthTextureMode.Depth;
        cam.targetTexture=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);
        snap=new Texture2D(w,h,TextureFormat.RGB24,false);
        floor=GameObject.CreatePrimitive(PrimitiveType.Plane);
        floor.transform.localScale=new V(12,1,12);
        var mat=new Material(Shader.Find("Unlit/Texture"));
        mat.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Slate.png");mat.mainTextureScale=new Vector2(22,22);
        floor.GetComponent<Renderer>().sharedMaterial=mat;
        RenderSettings.fog=false;
    }
    static void Look(V center,float dist,float pitch=17,float yaw=0){
        cam.transform.rotation=Quaternion.Euler(pitch,yaw,0);
        cam.transform.position=center-cam.transform.forward*dist;
    }
    static Color32[] Shot(string save=null){
        // Same-editor-frame legacy animation needs fresh renderer data. Use the sampled bones.
        var pairs=new List<GameObject>();
        if(hero&&foe)foreach(var g in new[]{hero,foe})if(g.activeSelf){
            var live=U.Instantiate(g);g.SetActive(false);pairs.Add(g);pairs.Add(live);
        }
        cam.Render();
        for(int k=0;k<pairs.Count;k+=2){U.DestroyImmediate(pairs[k+1]);pairs[k].SetActive(true);}
        RenderTexture.active=cam.targetTexture;
        snap.ReadPixels(new Rect(0,0,W,H),0,0);snap.Apply(false,false);
        RenderTexture.active=null;
        if(save!=null){
            var path=dir+save;Directory.CreateDirectory(Path.GetDirectoryName(path));
            if(save.EndsWith(".jpg"))File.WriteAllBytes(path,snap.EncodeToJPG(94));
            else File.WriteAllBytes(path+".png",snap.EncodeToPNG());
        }
        return snap.GetPixels32();
    }
    static P Instance(string id,V pos,int seed=314){
        var asset=AssetDatabase.LoadAssetAtPath<GameObject>(pref+id+".prefab");
        if(!asset||!asset.GetComponent<P>()) throw new Exception("Missing root "+id);
        var s=U.Instantiate(asset,pos,Quaternion.identity).GetComponent<P>();
        s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
        foreach(var ch in s.GetComponentsInChildren<P>()){
            ch.useAutoRandomSeed=false;ch.randomSeed=(uint)++seed;
            var r=ch.GetComponent<ParticleSystemRenderer>();var t=r.sharedMaterial;
            if(!ch.main.playOnAwake||!t||!t.mainTexture||!t.shader.isSupported||!r.enabled||ch.trails.enabled&&!r.trailMaterial)
                 throw new Exception("broken layer "+id+" "+ch.name);
        }
        return s;
    }
    static void Advance(P s,float dt){
        while(dt>.00001f){float a=Math.Min(dt,1/60f);s.Simulate(a,true,false,false);dt-=a;}
    }
    static void Sample(P s,float t){s.Simulate(0,true,true,false);Advance(s,t);}
    static void Remove(P s){U.DestroyImmediate(s.gameObject);}
    static int Alive(P s)=>s.GetComponentsInChildren<P>().Sum(p=>p.particleCount);
    static string Diff(Color32[] a,Color32[] b){
        int c=0,h=0,x0=W,y0=H,x1=-1,y1=-1,hi=0;
        for(int i=0;i<a.Length;i++){
            var A=a[i];var B=b[i];int d=Math.Max(Math.Abs(A.r-B.r),Math.Max(Math.Abs(A.b-B.b),Math.Abs(A.g-B.g)));
            hi=Math.Max(d,hi);if(d<=10)continue;
            int x=i%W,y=H-1-i/W;x0=Math.Min(x0,x);y0=Math.Min(y0,y);x1=Math.Max(x1,x);y1=Math.Max(y1,y);
            c++;if(A.r>=248&&A.g>=248&&A.b>=248)h++;
        }
        return $"{c},{h},{hi},{x0},{y0},{x1},{y1}";
    }
    static bool Zero(string id)=>new[]{"Riverbed","Refuge","Swell","Surge","Wade","OarHit","Sluice","Ebb","OathBrace","OathBorrow","OathLose","OathCrash","Reap","Repulse","CityDust","CastOff","SeaWake","SeaGleam"}.Contains(id);
    static V Seat(string id)=>id=="Riverbed"?new V(5,-4,-109):id=="Ebb"?new V(4,0,-105):Zero(id)?V.zero:id=="CityBell"?V.up*4.7f:id.Contains("Star")||id=="OathBurst"||id=="OathSeed"?V.up*.86f:V.up*1.13f;
    static void Aim(string id){
        if(id=="Riverbed"||id=="Ebb")Look(id=="Riverbed"?new V(-1,0,0):new V(-1,0,-2.6f),29.75f,58);
        else if(id=="Swell"||id=="Surge")Look(new V(0,.26f,0),12.13f,29,23);
        else if(id=="CityDust")Look(new V(0,4.4f,1),14.6f,9);
        else if(id=="CityBell")Look(V.up*4.7f,13.15f,5);
        else if(id=="SeaWake"||id=="CastOff"||id=="SeaGleam")Look(V.back*(id=="SeaGleam"||id=="SeaWake"?7.5f:1.4f),19.2f,29,11);
        else if(id=="OathBorrow")Look(V.up*1.43f,4.37f,16);
        else if(id=="Refuge"||id=="Sluice")Look(V.up*.21f,7.39f,31);
        else Look(V.up*(Zero(id)?.67f:1.13f),id=="Reap"||id=="Repulse"||id=="OathCrash"?4.18f:3.57f,id=="OathCrash"?31:16);
    }
    public static void Create(){Bake();Test();}
    public static void Test(){
        Setup();
        var lines=new List<string>{"name,time,layers,limit,alive,pixels10,white,maxdiff,xmin,ymin,xmax,ymax,replaymax,clear,endAlive,endVisible"};
        var textures=new List<string>{"name,format,width,height,mips,rawBytes,unityBytes"};
        foreach(var file in Directory.GetFiles(root+"Textures","*.png")){
            var tx=AssetDatabase.LoadAssetAtPath<Texture2D>(file);
            textures.Add($"{tx.name},{tx.format},{tx.width},{tx.height},{tx.mipmapCount},{TextureUtilBytes(tx)},{UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(tx)}");
        }
        File.WriteAllLines(dir+"textures.csv",textures);
        for(int i=0;i<all.Length;i++){
            string id=all[i];float t=times[i];
            Aim(id);var bg=Shot();
            var s=Instance(id,Seat(id));var parts=s.GetComponentsInChildren<P>();
            Sample(s,t);var pic=Shot("Stills/"+id);int alive=Alive(s);
            s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
            int clear=Alive(s);Sample(s,t);var replay=Shot();
            if(s.main.loop){Advance(s,4);if(Alive(s)<1)throw new Exception("Loop vanished "+id);s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);}
            else Advance(s,13);
            var end=Shot();
            lines.Add($"{id},{t},{parts.Length},{parts.Sum(q=>q.main.maxParticles)},{alive},{Diff(pic,bg)},{Diff(replay,pic).Split(',')[2]},{clear},{Alive(s)},{Diff(end,bg).Split(',')[0]}");
            Remove(s);
        }
        File.WriteAllLines(dir+"validation.csv",lines);Debug.Log("PassFX validated "+all.Length);
    }
    static long TextureUtilBytes(Texture2D tx){long k=0;for(int i=0;i<tx.mipmapCount;i++)k+=16*((Math.Max(1,tx.width>>i)+3)/4)*((Math.Max(1,tx.height>>i)+3)/4);return k;}
}
