// Offline editor experiment. Run only in a fresh, empty Built-in project.
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor;
using UnityEditor.SceneManagement;
using System;
using System.IO;
using System.Collections.Generic;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using Object=UnityEngine.Object;

public static class CapeTest {
    static string Out = Path.GetFullPath(Path.Combine(Application.dataPath,"../out"));
    static Camera cam;
    static Light sun;
    static Material sky, mirror;
    static Dictionary<string,Material> palette=new Dictionary<string,Material>();
    static Color Tint(string hex) {Color c; if(!ColorUtility.TryParseHtmlString("#"+hex,out c))throw new Exception(hex);return c;}
    static Material Paint(string hex) {
        if(!palette.ContainsKey(hex)){
            bool glow=hex.StartsWith("+");
            Material m=new Material(Shader.Find(glow?"Unlit/Color":"Standard"));
            m.color=Tint(glow?hex.Substring(1):hex);
            if(!glow){
                m.SetFloat("_Glossiness",.12f);
                m.SetFloat("_GlossyReflections",0);m.EnableKeyword("_GLOSSYREFLECTIONS_OFF");
                m.SetFloat("_SpecularHighlights",0);m.EnableKeyword("_SPECULARHIGHLIGHTS_OFF");
            }
            palette.Add(hex,m);
        }
        return palette[hex];
    }
    static GameObject Shape(PrimitiveType kind,V p,V dimensions,string hex){
        var go=GameObject.CreatePrimitive(kind);go.name=hex;
        go.transform.position=p; go.transform.localScale=dimensions;
        go.GetComponent<Renderer>().sharedMaterial=hex=="Mirror"?mirror:Paint(hex);
        return go;
    }
    static GameObject Box(float x,float y,float z,float a,float b,float c,string hex){
        return Shape(PrimitiveType.Cube,new V(x,y,z),new V(a,b,c),hex);
    }
    static void Rod(V a,V b,float r,string hex){
        var t=Shape(PrimitiveType.Cylinder,(a+b)/2,new V(r*2,(a-b).magnitude*.5f,r*2),hex);
        t.transform.up=(b-a).normalized;
    }
    static void Column(V basePt,float y0,float y1,float bottom,float top,string hex,int count=32){
        var pts=new List<V>();var tri=new List<int>();
        for(int k=0;k<count;k++){
            float a=k*2*PI/count;V u=new V(Sin(a),0,Cos(a));
            pts.Add(bottom*u+V.up*y0);pts.Add(top*u+V.up*y1);
            int i=k*2,j=(i+2)%(count*2);tri.AddRange(new[]{i,j,i+1,i+1,j,j+1});
            if(k>0&&k<count-1)tri.AddRange(new[]{0,j,i,1,i+1,j+1});
        }
        Mesh mesh=new Mesh();mesh.SetVertices(pts);mesh.SetTriangles(tri,0);mesh.RecalculateNormals();
        var go=new GameObject(hex,typeof(MeshFilter),typeof(MeshRenderer));go.transform.position=basePt;
        go.GetComponent<MeshFilter>().sharedMesh=mesh;go.GetComponent<Renderer>().sharedMaterial=Paint(hex);
    }
    static void Beacon(V a){
        const string cream="FFF1CA",ink="243349",red="F65327",copper="CC884D";
        Column(a,-1,.5f,1.66f,1.37f,ink);
        Column(a,.5f,.68f,1.42f,1.4f,copper);
        Column(a,.68f,2.35f,1.25f,1.12f,cream);
        Column(a,2.35f,3.85f,1.12f,1.01f,red);
        Column(a,3.85f,5.4f,1.01f,.90f,cream);
        Column(a,5.4f,5.72f,.93f,1.3f,red);
        Column(a,5.72f,5.89f,1.36f,1.36f,ink);
        Column(a,5.89f,6.28f,.80f,.80f,red);
        Column(a,6.28f,7.17f,.71f,.71f,"+FFE996",12);
        Column(a,7.17f,7.29f,.96f,.96f,ink);
        Column(a,7.29f,7.84f,1,.18f,red,12);
        Column(a,7.84f,8.62f,.055f,.025f,ink,8);
        Shape(PrimitiveType.Sphere,a+V.up*7.97f,V.one*.30f,copper);
        for(int i=0;i<16;i++){
            Func<int,float,V> ring=(j,r)=>a+new V(Cos(j*PI/8)*r,0,Sin(j*PI/8)*r);
            V b=ring(i,1.25f);Rod(b+V.up*5.88f,b+V.up*6.56f,.022f,ink);
            foreach(float y in new[]{6.17f,6.55f})Rod(b+V.up*y,ring(i+1,1.25f)+V.up*y,.025f,ink);
            if(i%2==0)Rod(ring(i,.76f)+V.up*6.22f,ring(i,.76f)+V.up*7.2f,.046f,ink);
        }
        for(int k=0;k<3;k++){
            V b=a+new V(0,1.34f+k*1.57f,-(1.22f-k*.13f));
            Box(b.x,b.y,b.z,.38f,.78f,.16f,ink);
            Box(b.x,b.y,b.z-.096f,.21f,.56f,.045f,"+FFBC5E");
            Box(b.x,b.y-.39f,b.z-.08f,.56f,.09f,.22f,copper);
        }
    }
    static void Post(V a){
        Column(a,0,.15f,.24f,.22f,"293543",12);
        Column(a,.15f,.98f,.15f,.12f,"7F4435",12);
        Column(a,.69f,.80f,.145f,.145f,"F2B059",12);
        Column(a,.94f,1.06f,.18f,.18f,"233946",12);
        Column(a,1.06f,1.1f,.15f,.15f,"CE8748",12);
    }
    static void Cable(V a,V b,float sag){
        V old=a;
        for(int i=1;i<=18;i++){
            float t=i/18f;V pt=V.Lerp(a,b,t)-V.up*(4*t*(1-t)*sag);
            Rod(old,pt,.024f,"BA7746");old=pt;
        }
    }
    static void Pier(){
        var rnd=new System.Random(705);
        string[] flags={"AFA08C","AC9786","BAA28B","B09B8C","C3AB91","B8A292"};
        for(int z=-7;z<=1;z++)for(int x=-6;x<=5;x++)
            Box(x*1.62f+(z%2==0?0:.81f),-.28f,z,1.61f,.56f,.992f,flags[rnd.Next(flags.Length)]);
        for(int x=-5;x<=5;x++)Box(x*1.7f,.062f,1.66f,1.69f,.15f,.34f,"E5C396");
        for(int k=0;k<9;k++){
            float x=-3.1f-k*.34f;
            Box(x,-.46f,k+2.15f,4.2f,1.2f,1.02f,flags[rnd.Next(flags.Length)]);
            Box(x+2.05f,.18f,k+2.15f,.22f,.18f,1.02f,"E5C396");
        }
        Beacon(new V(-5.25f,0,8.2f));
        for(int i=0;i<28;i++){
            float x=(float)rnd.NextDouble()*13-13,z=10+(float)rnd.NextDouble()*9;
            Column(new V(x,-.75f,z),-1,1.8f*(float)rnd.NextDouble(),1.48f,.67f,"726177",6);
        }
        for(int i=0;i<5;i++){
            V a=new V(-1.16f-i*.68f,.27f,2.15f+i*2);
            Post(a);if(i>0)Cable(a+V.up*.76f,a+new V(.68f,.76f,-2),.32f);
        }
        V first=new V(3.1f,0,1),last=new V(6.38f,0,1);Post(first);Post(last);
        Cable(first+V.up*.77f,last+V.up*.77f,.46f);
        Post(new V(-4.13f,0,-.39f));Post(new V(-6.62f,0,-.39f));
        Cable(new V(-4.13f,.78f,-.39f),new V(-6.62f,.78f,-.39f),.34f);
        // The twins deliberately stand on the same slab.
        Box(.55f,.066f,-.65f,3.82f,.126f,1.96f,"D0BCA3");
        Shape(PrimitiveType.Sphere,new V(-.35f,.879f,-.65f),V.one*1.5f,"AAAAAA");
        Shape(PrimitiveType.Sphere,new V(1.43f,.879f,-.65f),V.one*1.5f,"Mirror");
    }
    static V Dir(float az,float el){
        return Quaternion.Euler(-el,az,0)*V.forward;
    }
    static Cubemap Capture(V dir){
        sky.SetVector("_ToSun",dir);
        int mask=cam.cullingMask;cam.cullingMask=0;
        Cubemap cube=new Cubemap(512,TextureFormat.RGBA32,false);
        if(!cam.RenderToCubemap(cube))throw new Exception("Sky capture failed");
        cam.cullingMask=mask;return cube;
    }
    static void Save(string name,int w=1280,int h=720){
        var rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
        var old=RenderTexture.active;
        cam.targetTexture=rt;cam.Render();
        RenderTexture.active=rt;
        var tex=new Texture2D(w,h,TextureFormat.RGB24,false);
        tex.ReadPixels(new Rect(0,0,w,h),0,0,false);tex.Apply(false);
        File.WriteAllBytes(Path.Combine(Out,name+".png"),tex.EncodeToPNG());
        Object.DestroyImmediate(tex);RenderTexture.active=old;
        cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);
    }
    static void Ambient(bool on){
        RenderSettings.ambientMode=AmbientMode.Trilight;
        RenderSettings.ambientSkyColor=on?Tint("94B5F5"):Color.black;
        RenderSettings.ambientEquatorColor=on?Tint("867997"):Color.black;
        RenderSettings.ambientGroundColor=on?Tint("794F48"):Color.black;
    }
    public static void Run(){
        if(!File.Exists(Path.GetFullPath(Application.dataPath+"/../CapeLab.flag")))throw new Exception("Requires a separate lab folder");
        Directory.CreateDirectory(Out);
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        Lightmapping.giWorkflowMode=Lightmapping.GIWorkflowMode.OnDemand;
        Debug.Log("CAPE "+Application.unityVersion+" "+QualitySettings.activeColorSpace+" "+SystemInfo.graphicsDeviceName+" "+SystemInfo.graphicsDeviceType);
        QualitySettings.antiAliasing=4;QualitySettings.pixelLightCount=4;
        QualitySettings.shadows=ShadowQuality.All;QualitySettings.shadowDistance=45;
        QualitySettings.shadowResolution=ShadowResolution.VeryHigh;QualitySettings.shadowCascades=2;
        cam=new GameObject("Study camera").AddComponent<Camera>();
        cam.transform.position=new V(0,2.23f,-7.56f);
        cam.transform.rotation=Quaternion.Euler(-1.45f,0,0);
        cam.fieldOfView=48;cam.nearClipPlane=.12f;cam.farClipPlane=150;
        cam.allowHDR=false;cam.allowMSAA=true;
        cam.renderingPath=RenderingPath.Forward;cam.clearFlags=CameraClearFlags.Skybox;
        sky=new Material(Shader.Find("Cape/Evening"));
        mirror=new Material(Shader.Find("Cape/ReferenceMirror"));
        if(ShaderUtil.ShaderHasError(sky.shader)||ShaderUtil.ShaderHasError(mirror.shader))throw new Exception("Shader error");
        RenderSettings.skybox=sky; RenderSettings.fog=false;
        RenderSettings.reflectionIntensity=0;
        Ambient(true);
        sun=new GameObject("Apricot").AddComponent<Light>();
        sun.type=LightType.Directional;
        sun.color=Tint("FFD18D");sun.intensity=1.67f;
        sun.shadows=LightShadows.Soft;sun.shadowStrength=.96f;
        sun.shadowBias=.032f;sun.shadowNormalBias=.22f;
        RenderSettings.sun=sun;
        V dir=Dir(23,16),opposite=Dir(-49,16);
        sun.transform.rotation=Quaternion.LookRotation(-dir);
        Pier();
        var stale=Capture(Dir(-105,34));
        var right=Capture(dir);
        mirror.SetTexture("_Env",right);
        // Non-shadowing local bounce, isolated from the ambient test.
        var bounce=new GameObject("Cool bounce").AddComponent<Light>();
        bounce.type=LightType.Point;bounce.range=9.6f;bounce.color=Tint("A6D8FF");bounce.intensity=.83f;
        bounce.transform.position=new V(-2.6f,3.55f,-2.15f);
        bounce.enabled=false;
        Save("aligned");
        sun.transform.rotation=Quaternion.LookRotation(-opposite);Save("wrong");
        sun.transform.rotation=Quaternion.LookRotation(-dir);Ambient(false);Save("dark");Ambient(true);
        sun.shadows=LightShadows.None;Save("flat");sun.shadows=LightShadows.Soft;
        mirror.SetTexture("_Env",stale);Save("old");mirror.SetTexture("_Env",right);
        sun.enabled=false;Save("skyOnly");sun.enabled=true;
        sun.shadowBias=1.8f;Save("bias");sun.shadowBias=.032f;
        Save("repeat");
        bounce.enabled=true;Save("fill");
        bounce.intensity=4;Save("flood");
        bounce.intensity=.83f;
        if(File.Exists(Path.Combine(Out,"motion.flag"))){
            for(int i=0;i<=192;i++){
                sky.SetFloat("_Phase",i*PI/96);
                var cube=Capture(dir);mirror.SetTexture("_Env",cube);
                Save("loop"+i.ToString("D3"),960,540);
                Object.DestroyImmediate(cube);
            }
            sky.SetFloat("_Phase",0);mirror.SetTexture("_Env",right);cam.cullingMask=0;
            cam.fieldOfView=76;
            for(int i=0;i<=144;i++){
                cam.transform.rotation=Quaternion.Euler(-14,i*2.5f,0);
                Save("pan"+i.ToString("D3"),768,432);
            }
            for(int i=0;i<=4;i++){
                cam.transform.rotation=Quaternion.Euler(-90+45*i,0,0);Save("tilt"+i,640,640);
            }
        }
        Object.DestroyImmediate(stale);Object.DestroyImmediate(right);
        Debug.Log("CAPE done");
    }
}

