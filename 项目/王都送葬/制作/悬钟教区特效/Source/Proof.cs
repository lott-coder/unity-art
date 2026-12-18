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
    static float[] times={.085f,.19f,1.96f,.151f,.155f,.58f,.108f,.221f,.079f,.058f,.098f,.081f,.105f,.165f,.143f,.614f,.18f,.31f,.097f,.209f,1.8f,.149f,.125f,.486f,.346f,.453f,.216f,1.14f,.82f,.663f};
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
        cam.Render();RenderTexture.active=cam.targetTexture;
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
    static bool OnGround(string id)=>new[]{"Warning","Quake","Borrow","Crush","Reclaim","Kneel","Land"}.Contains(id);
    static V Seat(string id)=>V.up*(OnGround(id)?0:id=="Star"||id=="Seed"||id=="Ignite"||id=="Burst"?.86f:id=="Fall"?5:1.2f);
    static void Aim(string id){
        if(id=="Land")Look(new V(0,.84f,8),15,16);
        else if(id=="Kneel")Look(V.up*2.2f,26,8);
        else if(id=="Fall")Look(V.up*3.5f,10,8);
        else if(id=="Release")Look(V.up*1.2f,6.5f,14);
        else Look(V.up*(OnGround(id)?.47f:1.1f),4.7f,16);
    }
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
            else Advance(s,5);
            var end=Shot();
            lines.Add($"{id},{t},{parts.Length},{parts.Sum(q=>q.main.maxParticles)},{alive},{Diff(pic,bg)},{Diff(replay,pic).Split(',')[2]},{clear},{Alive(s)},{Diff(end,bg).Split(',')[0]}");
            Remove(s);
        }
        File.WriteAllLines(dir+"validation.csv",lines);Debug.Log("PassFX validated "+all.Length);
    }
    static long TextureUtilBytes(Texture2D tx){long k=0;for(int i=0;i<tx.mipmapCount;i++)k+=16*((Math.Max(1,tx.width>>i)+3)/4)*((Math.Max(1,tx.height>>i)+3)/4);return k;}
}
