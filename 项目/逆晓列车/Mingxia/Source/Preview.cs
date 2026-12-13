using System;
using UnityEngine;
using System.IO;
using Object=UnityEngine.Object;
public static class MxPreview
{
    public static void Run()
    {
        string folder=Path.Combine(Environment.GetEnvironmentVariable("MX_EXPORTS"),"Frames");
        Directory.CreateDirectory(folder);
        var asset=Resources.Load<GameObject>("DawnRail/Player/Mingxia");
        var camera=new GameObject("Inspection").AddComponent<Camera>();
        camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=new Color(.094f,.133f,.219f);
        camera.nearClipPlane=.02f;camera.farClipPlane=40;
        var light=new GameObject("Sun").AddComponent<Light>();light.type=LightType.Directional;
        light.transform.rotation=Quaternion.Euler(25,153,0);light.intensity=.41f;
        var bounce=new GameObject("Bounce").AddComponent<Light>();bounce.type=LightType.Directional;
        bounce.transform.rotation=Quaternion.Euler(15,-53,0);bounce.intensity=.49f;bounce.color=new Color(.79f,.89f,1f);
        RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.34f,.32f,.38f);
        var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);
        int frame=0;
        Action<string,float,Vector3,Vector3,float,int,int> draw=(name,time,from,to,fov,x,w)=>{
            var ob=Object.Instantiate(asset);var a=ob.GetComponent<Animation>();
            a.GetClip(name).SampleAnimation(ob,time);
            camera.transform.position=from;camera.transform.LookAt(to);camera.fieldOfView=fov;
            var rt=RenderTexture.GetTemporary(w,720,24,RenderTextureFormat.Default,RenderTextureReadWrite.Default,4);
            camera.targetTexture=rt;camera.aspect=(float)w/720;camera.Render();
            RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,w,720),x,0,false);
            camera.targetTexture=null;RenderTexture.active=null;
            RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(ob);
        };
        Action save=()=>{
           tex.Apply(false);File.WriteAllBytes(Path.Combine(folder,frame.ToString("D4")+".jpg"),tex.EncodeToJPG(96));
           frame++;
           if(frame%120==0)Debug.Log("MX movie rendered "+frame);
        };
        for(int i=0;i<360;i++)
        {
            float t=i/30f;
            var from=new Vector3(-.14f+.34f*i/360,1.48f,1.57f);
            draw("StationIdle",t,from,new Vector3(0,1.33f,.08f),37,0,640);
            if(i<180)draw("ArcIdle",t,new Vector3(-.87f,1.21f,3.35f),new Vector3(0,.9f,0),34,640,640);
            else draw("SunIdle",t,new Vector3(.54f,1.76f,-3.54f),new Vector3(0,.94f,0),33,640,640);
            save();
        }
        foreach(var id in new[]{"ArcRun","ArcRun","ArcDodge","ArcParry","ArcRiposte","SunPursuit","SunLight1","SunLight2","SunLight3","SunHeavy","SunDaybreak","SunSunset","ArcSwitch","ArcLight1","ArcLight2","ArcLight3","ArcSwallow","ArcWindStep","ArcAir1","ArcAir2","ArcSlam","ArcFinish","ArcDawn","ArcVictory"})
        {
            float duration=asset.GetComponent<Animation>().GetClip(id).length;
            int stretch=id.EndsWith("Victory")||id.EndsWith("Run")?1:2;
            bool far=id.EndsWith("Dawn")||id.EndsWith("Swallow")||id.EndsWith("Daybreak");
            bool back=id.EndsWith("Run")||id.EndsWith("Dodge")||id.EndsWith("Pursuit")||far;
            Debug.Log("MX sequence "+frame+" "+id);
            for(int i=0;i<Mathf.RoundToInt(duration*30)*stretch;i++)
            {
                Vector3 from=back?new Vector3(far?1.95f:.75f,far?2.31f:1.8f,-3.5f):new Vector3(3.19f,1.46f,1.99f);
                draw(id,i/(30f*stretch),from,new Vector3(0,1f,far?.97f:.44f),36,0,1280);save();
            }
        }
        File.WriteAllText(Path.Combine(folder,"count.txt"),frame.ToString());
        Debug.Log("MX movie complete "+frame);
    }
}
