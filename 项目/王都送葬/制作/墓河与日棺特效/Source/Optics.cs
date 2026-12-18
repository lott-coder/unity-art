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
    static void BattleCam(bool free=false){
        cam.fieldOfView=59;cam.nearClipPlane=.085f;
        V pivot=new V(0,1.48f,0);
        var dir=Quaternion.Euler(free?12:16,0,0)*V.forward;
        var eye=pivot-dir*(free?4.35f:5.25f);
        var gaze=free?pivot+dir*1.4f:V.Lerp(pivot,new V(.35f,1.25f,2.37f),.46f);
        cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(gaze-eye));
    }
    static GameObject Man(string id,V feet,float yaw){
        var g=U.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Procession/Resources/Characters/"+id+".prefab"),feet,Quaternion.Euler(0,yaw,0));
        g.name=id;
        if(id=="Knight"){
            g.transform.Find("Greatsword").gameObject.SetActive(true);
            foreach(var part in new[]{"Dagger","Flask","Staff"})g.transform.Find(part).gameObject.SetActive(false);
        }
        return g;
    }
    static void Pose(GameObject g,string clip,float p){
        var anim=g.GetComponent<Animation>();
        var c=anim.GetClip(clip);
        if(!c)throw new Exception("Missing "+clip+" on "+g.name);
        var pos=g.transform.position;var rot=g.transform.rotation;
        c.SampleAnimation(g,c.length*p);
        foreach(var sm in g.GetComponentsInChildren<SkinnedMeshRenderer>())sm.updateWhenOffscreen=true;
        g.transform.SetPositionAndRotation(pos,rot);
    }
}
