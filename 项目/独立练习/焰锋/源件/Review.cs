// Independent capture / validation only. No component from this file ships in the package.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using U=UnityEngine.Object;
using PS=UnityEngine.ParticleSystem;
public static class Review {
    static Camera cam;static Animator anim;static Transform blade;
    static Material hot;
    static SkinnedMeshRenderer wake;
    static PS[] sparks;
    static Mesh baked;
    static Texture2D still;
    static int width,height;
    static MaterialPropertyBlock props;
    static void Open(){EditorSceneManager.OpenScene("Assets/Cinder/Study.unity");}
    static void Start(int w=1440,int h=810){
        CinderBake.Load();
        width=w;height=h;cam=Camera.main;anim=U.FindObjectOfType<Animator>();
        wake=U.FindObjectOfType<SkinnedMeshRenderer>();blade=anim.transform.Find("EmberEdge");
        hot=blade.Find("Kindle/Fire").GetComponent<Renderer>().sharedMaterial;
        sparks=blade.GetComponentsInChildren<PS>();
        cam.targetTexture=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);
        still=new Texture2D(w,h,TextureFormat.RGB24,false);baked=new Mesh();props=new MaterialPropertyBlock();
        if(!Application.isPlaying){anim.Rebind();anim.Update(0);}
        Debug.Log("CINDER "+Application.unityVersion+" "+SystemInfo.graphicsDeviceName+" "+QualitySettings.activeColorSpace+" "+GraphicsSettings.currentRenderPipeline+" play="+Application.isPlaying);
    }
    static void View(Vector3 focus, Vector3 eye,float fov){
        cam.transform.position=focus+eye;cam.transform.LookAt(focus);cam.fieldOfView=fov;
    }
    static void Main(){ View(new Vector3(0,1.36f,.56f),new Vector3(4.75f,.14f,.28f),35); }
    static void Side(){ View(new Vector3(0,1.36f,.56f),new Vector3(3.24f,1.48f,3.48f),35); }
    static void Jewel(float t){View(blade.TransformPoint(new Vector3(0,.495f,0)+Vector3.left*.06f),new Vector3(2.61f,.11f,(t-.5f)*1.57f),32);}
    static void Set(float f){
        anim.Play("Base Layer.Downcut",0,f/96f);anim.Update(0);
    }
    static void Step(float t){
        hot.SetFloat("_Clock",t);
        foreach(var s in sparks)s.Simulate(1f/120,false,false,false);
    }
    static void Shot(string file,bool jpg=false){
        cam.Render();RenderTexture.active=cam.targetTexture;
        still.ReadPixels(new Rect(0,0,width,height),0,0);still.Apply();
        RenderTexture.active=null;
        File.WriteAllBytes("../Frames/"+file+(jpg?".jpg":".png"),jpg?still.EncodeToJPG(96):still.EncodeToPNG());
    }
    static float Phase(){ wake.GetPropertyBlock(props);return props.GetFloat("_Frame"); }
    static string Measure(float f){
        wake.BakeMesh(baked);var v=baked.vertices;float err=0;int tested=0;
        float root=Vector3.Distance(wake.transform.TransformPoint(v[0]),blade.Find("Heel").position);
        float tip=Vector3.Distance(wake.transform.TransformPoint(v[CinderBake.Across]),blade.Find("Tip").position);
        for(int i=0;i<=CinderBake.N;i++){
            float stamp=f-i*.25f;if(stamp<36||stamp>52)continue;
            CinderBake.Pose(stamp,out var p,out var q);
            for(int j=0;j<=CinderBake.Across;j++){
                var got=wake.transform.TransformPoint(v[i*(CinderBake.Across+1)+j]);
                var want=anim.transform.TransformPoint(p+q*Vector3.up*Mathf.Lerp(CinderBake.Base,CinderBake.Tip,j/(float)CinderBake.Across));
                err=Mathf.Max(err,Vector3.Distance(got,want));tested++;
            }
        }
        return string.Format(System.Globalization.CultureInfo.InvariantCulture,"{0:F5},{1:F5},{2:F6},{3:F6},{4},{5:F5}",f,Phase(),root*1000,tip*1000,tested,err*1000);
    }
    static void Warm(){
        Set(0);
        foreach(var s in sparks)s.Simulate(.86f,false,true,true);
        cam.Render();cam.Render();
    }
    static void End(){hot.SetFloat("_Clock",-1);Debug.Log("CINDER review end");}
    public static void Preview(){
        Open();Start();wake.forceMatrixRecalculationPerRender=true;Warm();
        int[] keys={0,35,37,39,42,45,47,49,52,55,59,63};
        for(int i=0;i<=126;i++){
            float f=i*.5f;Set(f);Step(i/120f+.6f);
            if(keys.Contains(i/2)&&i%2==0){
                Debug.Log("CINDER "+Measure(f));Main();Shot("A"+i/2);
                if(i==0){Jewel(.45f);Shot("Detail");}
                if(i==90){Side();Shot("B45");Main();wake.enabled=false;Shot("Off");wake.enabled=true;}
            }
        }End();
    }

    static int last=-1,seq;
    static List<string> rows;
    const string header="pose,shaderFrame,heel_mm,tip_mm,activeVertices,maxHistory_mm";
    public static void Live(){
        Open();SessionState.SetBool("Cinder.Active",true);
        EditorApplication.isPlaying=true;
    }
    [InitializeOnLoadMethod]
    static void Hook(){
        if(SessionState.GetBool("Cinder.Active",false))EditorApplication.update+=Observe;
    }
    static void Observe(){
        if(!EditorApplication.isPlaying || !Application.isPlaying || Time.frameCount==last)return;
        try{
            last=Time.frameCount;
            if(!anim){
                Time.captureFramerate=60;
                Start();rows=new List<string>{"tick,time,"+header};
                Debug.Log("CINDER animator "+anim.runtimeAnimatorController);
            }
            float f=Mathf.Repeat(anim.GetCurrentAnimatorStateInfo(0).normalizedTime,1)*96;
            string line=seq+","+Time.time.ToString("F5")+","+Measure(f);
            rows.Add(line);
            if(seq%15==0)Debug.Log("CINDER LIVE "+line);
            Main();Shot("L"+seq.ToString("000"),true);
            if(f>=39&&f<56 && seq<96) {Side();Shot("X"+seq.ToString("000"),true);}
            seq++;
            if(seq>=196){
                File.WriteAllLines("../Frames/Live.csv",rows);
                SessionState.SetBool("Cinder.Active",false);EditorApplication.update-=Observe;
                Debug.Log("CINDER LIVE OK");EditorApplication.Exit(0);
            }
        }catch(Exception ex){Debug.LogException(ex);SessionState.SetBool("Cinder.Active",false);EditorApplication.Exit(1);}
    }

    static void CheckAssets(){
        var d=AssetDatabase.GetDependencies("Assets/Cinder/Study.unity",true);
        File.WriteAllLines("../Frames/Dependencies.txt",d);
        if(d.Any(t=>t.StartsWith("Assets/")&&!t.StartsWith(CinderBake.Dir)))throw new Exception("External Assets path");
        if(wake.bones.Length!=37||wake.bones.Any(v=>!v)||wake.bones[0]!=blade)throw new Exception("Binding");
        foreach(var r in U.FindObjectsOfType<Renderer>()){
            if(!r.sharedMaterial||!r.sharedMaterial.shader||!r.sharedMaterial.shader.isSupported||ShaderUtil.ShaderHasError(r.sharedMaterial.shader))
                throw new Exception("Missing/failed: "+r.name);
        }
        Debug.Log("CINDER Assets OK "+d.Length);
    }
    public static void Finish(){
        Open();Start(1920,1080);CheckAssets();
        AssetDatabase.ExportPackage("Assets/Cinder","../Cinder.unitypackage",ExportPackageOptions.Recurse);
        wake.forceMatrixRecalculationPerRender=true;
        Warm();
        var rs=blade.Find("Kindle").GetComponentsInChildren<Renderer>();
        var steel=blade.Find("Steel").GetComponent<Renderer>().sharedMaterial;
        var samples=new List<string>{header};
        var project=new List<string>{"pose,heel_x,heel_y,tip_x,tip_y"};
        for(int k=0;k<384;k++){
            float f=k*.25f;
            Set(f);if(k%2==0)Step(f/60+.60f);
            samples.Add(Measure(f));
            if(k%4==0){
                int n=k/4;string num=n.ToString("00");
                Main();
                var heel=cam.WorldToScreenPoint(blade.Find("Heel").position);var tip=cam.WorldToScreenPoint(blade.Find("Tip").position);
                project.Add(string.Format("{0},{1:F3},{2:F3},{3:F3},{4:F3}",n,heel.x,height-heel.y,tip.x,height-tip.y));
                Shot("P"+num,true);
                if(n==0||n==34||n==36||n==37||n==42||n==45||n==48||n==52||n==55||n==60||n==61)
                    Shot("Key"+num);
                wake.enabled=false;Shot("F"+num,true);wake.enabled=true;
                foreach(var r in rs)r.enabled=false;steel.SetFloat("_Heat",0);
                Shot("D"+num,true);
                foreach(var r in rs)r.enabled=true;steel.SetFloat("_Heat",1);
                Side();Shot("S"+num,true);
                if(n==45){Shot("Angle");Main();Shot("Restored");}
                if(n%24==0)Debug.Log("CINDER study frame "+n);
            }
            if(k>=108&&k<276){
                Main();Shot("Slow"+(k-108).ToString("000"),true);
            }
        }
        File.WriteAllLines("../Frames/Rig.csv",samples);
        File.WriteAllLines("../Frames/Projection.csv",project);
        // One-variable re-entry check. Cancel into a recovery pose, then seek back.
        Set(45); Main(); Shot("On45"); Set(72);Shot("Cancel");wake.enabled=false;Shot("CancelOff");wake.enabled=true;
        Set(45);Shot("Resume");anim.speed=0;anim.Update(.2f);Shot("Hold");anim.speed=1;
        var pauses=new List<string>{"action,"+header,"hold,"+Measure(45)};
        foreach(var speed in new[]{.5f,1f,1.75f}){
            Set(33);anim.speed=speed;
            for(int step=1;step<=60;step++){
                anim.Update(1f/60);float now=33+step*speed;if(now>=63)break;
                pauses.Add(speed.ToString("F2")+"x,"+Measure(now));
            }
        }
        File.WriteAllLines("../Frames/Speed.csv",pauses);
        anim.speed=1;Set(0);foreach(var s in sparks)s.Simulate(.91f,false,true,true);
        for(int k=0;k<144;k++){
            Step(k/60f+.38f);Step(k/60f+.38f+1/120f);Jewel(.5f-.47f*Mathf.Cos(k*Mathf.PI/143));
            Shot("Glow"+k.ToString("000"),true);
            if(k==71)Shot("Jewel");
        }
        End();
    }
    public static void Verify(){
        // Start this check after Unity's -importPackage step has finished.
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        Open();Start(1920,1080);CheckAssets();wake.forceMatrixRecalculationPerRender=true;Warm();
        for(int i=0;i<=90;i++){Set(i*.5f);Step(i/120f+.60f);}
        Main();Shot("Clean"); Debug.Log("CINDER import "+Measure(45));End();
    }
}
