// Observatory, isolated render-only copy of current project assets. Never ship.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using P=UnityEngine.ParticleSystem;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
public static partial class Chimes {
    const string place="Assets/Procession/Resources/Procession/Environment/";
    static GameObject city;static AnimationClip fall;
    static V hinge=new V(0,8,12);
    static Transform Find(string path)=>city.transform.Find(path);
    static void City(int w,int h){
        Setup(w,h);floor.SetActive(false);
        cam.fieldOfView=59;cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.clearFlags=CameraClearFlags.Skybox;
        city=U.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(place+"HangingParish.prefab"));
        RenderSettings.skybox=AssetDatabase.LoadAssetAtPath<Material>(place+"Eclipse.mat");
        fall=AssetDatabase.LoadAssetAtPath<AnimationClip>(place+"Genuflection.anim");
        fall.SampleAnimation(city,0);
        QualitySettings.shadowDistance=80;QualitySettings.shadows=ShadowQuality.All;QualitySettings.pixelLightCount=5;
        RenderSettings.ambientMode=AmbientMode.Trilight;
        RenderSettings.ambientSkyColor=new Color(.42f,.5f,.64f);RenderSettings.ambientEquatorColor=new Color(.32f,.35f,.42f);
        RenderSettings.ambientGroundColor=new Color(.21f,.19f,.21f);
        RenderSettings.fog=true;RenderSettings.fogMode=FogMode.ExponentialSquared;
        RenderSettings.fogDensity=.0102f;RenderSettings.fogColor=new Color(.43f,.487f,.566f);
        Debug.Log("PassFX city "+city.name+" "+fall.name+" "+RenderSettings.skybox.name);
    }
    static P War(string name,V at,float t,int seed=314){
        var s=Instance(name,at,seed);Sample(s,t);return s;
    }
    static void Free(V feet){
        BattleCam(true);cam.transform.position+=feet;
    }
    static void Site(float t){
        CastleCam(t);cam.transform.position+=hinge;
        fall.SampleAnimation(city,Mathf.SmoothStep(0,1,(t-.8f)/3.5f));
        Find("Approach").gameObject.SetActive(t>=4.25f);
        Find("Shackle/Bound").gameObject.SetActive(false);Find("Shackle/Released").gameObject.SetActive(true);
    }
    static void Steps(){
        var pts=new List<P>();
        var arch=new V(-15,0,-21);Free(arch);
        Find("Warning/Slack").gameObject.SetActive(false);Find("Warning/Taut").gameObject.SetActive(true);
        Find("WarningBells/Toll0").localEulerAngles=new V(0,0,23);
        var test=War("Warning",arch,1.96f);Shot("Parish/AtPlayer");Remove(test);
        for(int c=-1;c<=1;c++)
        for(int k=0;k<3;k++){
            var at=arch+new V(c*2.48f,0,3.13f+k*2.03f);
            var s=War("Warning",at,1.96f,418+17*c+k);s.transform.localRotation=Quaternion.Euler(0,37*c+k*73,0);
            Sample(s,1.96f);pts.Add(s);
        }
        Shot("Parish/Shelter");
        Free(new V(-15,0,-16));Shot("Parish/Loaded");
        foreach(var x in pts)Remove(x);pts.Clear();
        Find("Warning/Slack").gameObject.SetActive(true);Find("Warning/Taut").gameObject.SetActive(false);
        for(int c=-1;c<=1;c++)for(int k=0;k<3;k++)
           pts.Add(War("Quake",arch+new V(c*2.48f,0,3.13f+k*2.03f),.163f,514+17*c+k));
        Shot("Parish/Footfall");var b=War("Borrow",new V(-15,0,-16),.155f);Shot("Parish/Borrow");Remove(b);
        foreach(var x in pts)Remove(x);
        var a=new V(.35f,8,-7.65f);
        BattleCam();cam.transform.position+=new V(0,8,-10);
        var star=War("Burst",a,.149f);Shot("Parish/StarLow");Remove(star);
        star=War("Burst",a+V.up*.86f,.149f);Shot("Parish/StarRaised");Remove(star);
    }
    public static void Town(){
        City(1920,1080);Steps();
        var land=Instance("Land",hinge);
        foreach(float t in new[]{4.56f,4.98f,5.38f,5.89f}){
            Site(t);Sample(land,t-4.25f);Shot("Parish/T"+Mathf.RoundToInt(t*100));
        }
        Remove(land);
        Debug.Log("PassFX actual parish");
    }
    public static void Bridge(){
        City(1280,720);
        Find("Shackle/Bound").gameObject.SetActive(true);
        Find("Shackle/Released").gameObject.SetActive(false);
        var events=new[]{new Cue("Release",0,0,8.87f,3),new Cue("Kneel",.8f,32,-25,37),new Cue("Fall",1.96f,0,22.4f,18.2f),new Cue("Land",4.25f,0,8,12)};
        var hero=Man("Knight",new V(0,8,1.35f),0);for(int j=0;j<183;j++){
            float t=(j+1)/30f;Site(t);Pose(hero,"Idle",t%1f);
            if(j==23)events[1].pos=Find("Bearer/Vow/Shin").position; if(j==58)events[2].pos=Find("Tower").TransformPoint(new V(0,16,0));
            foreach(var e in events)e.Tick(t);
            Shot("Bridge/"+j.ToString("D4")+".jpg");
        }
        Debug.Log("PassFX bridge");
    }
}
