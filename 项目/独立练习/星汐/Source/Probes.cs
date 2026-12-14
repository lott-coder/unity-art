using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.VFX;
using UnityEditor;
using UnityEditor.SceneManagement;
using System.IO;
public static class Probes
{
    static Camera cam;
    static VisualEffect cloud;
    static int tick;
    static int test;
    static int[] caps={512,32768};
    static string name;
    public static void Test(){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
        Debug.Log("PROBE "+Application.unityVersion+" "+SystemInfo.graphicsDeviceName+" compute="+SystemInfo.supportsComputeShaders+" buffers="+SystemInfo.maxComputeBufferInputsVertex+" "+QualitySettings.activeColorSpace);
        cam=new GameObject("Camera").AddComponent<Camera>();
        cam.transform.position=new Vector3(0,.45f,-8);
        cam.clearFlags=CameraClearFlags.SolidColor;
        cam.backgroundColor=new Color(.026f,.046f,.1f);
        cam.orthographic=true; cam.orthographicSize=2.35f;
        cam.targetTexture=new RenderTexture(960,540,24,RenderTextureFormat.ARGB32);
        var dial=GameObject.CreatePrimitive(PrimitiveType.Quad);
        dial.transform.localScale=Vector3.one*3.8f;
        dial.transform.position=new Vector3(0,.45f,0);
        var sg=AssetDatabase.LoadAssetAtPath<Shader>("Assets/Star/Dial.shadergraph");
        Debug.Log("PROBE SG "+sg+" supported "+sg.isSupported+" errors "+ShaderUtil.ShaderHasError(sg));
        dial.GetComponent<Renderer>().sharedMaterial=new Material(sg);
        Capture("Dial");
        Object.DestroyImmediate(dial);
        Capture("Blank");
        EditorApplication.update+=Step;
    }
    static void Capture(string label){
        cam.Render(); RenderTexture.active=cam.targetTexture;
        var pic=new Texture2D(960,540,TextureFormat.RGB24,false);
        pic.ReadPixels(new Rect(0,0,960,540),0,0); pic.Apply();
        File.WriteAllBytes("Frames/"+label+".png",pic.EncodeToPNG());
        RenderTexture.active=null; Object.DestroyImmediate(pic);
    }
    static void Step(){
        try{
            if (tick==0){
                name="Mist"+caps[test]; cloud=new GameObject(name).AddComponent<VisualEffect>();
                cloud.visualEffectAsset=AssetDatabase.LoadAssetAtPath<VisualEffectAsset>("Assets/Star/"+name+".vfx");
                cloud.resetSeedOnPlay=false; cloud.startSeed=73201; cloud.Reinit(); cloud.pause=true;
                Debug.Log("PROBE "+name+" "+cloud.visualEffectAsset);
            }
            if(tick>7 && tick<=67) cloud.Simulate(1f/60,1);
            cam.Render();
            if (tick>68) System.Threading.Thread.Sleep(12);
            if (tick==7||tick==36||tick==67||tick==78||tick==120||tick==160) {
                Capture(name+"_"+tick);
                Debug.Log("PROBE "+name+" "+"step "+tick+" alive "+cloud.aliveParticleCount+" culled "+cloud.culled);
            }
            if(++tick>162){
                tick=0; Object.DestroyImmediate(cloud.gameObject);
                if(++test==2) { EditorApplication.update-=Step; EditorApplication.Exit(0); }
            }
            EditorApplication.QueuePlayerLoopUpdate();
        }catch(System.Exception e){Debug.LogException(e); EditorApplication.Exit(1);}
    }
}