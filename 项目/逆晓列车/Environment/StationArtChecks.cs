#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using System.Collections;
using System.Collections.Generic;
using NUnit.Framework;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using UnityEngine.TestTools;
using DawnRail.Campaign;
using Object=UnityEngine.Object;

public class StationArtChecks {
    const string Art="Assets/DawnRail/Art/Environment/";
    static string Folder=>Environment.GetEnvironmentVariable("NX_SCREEN")+"/";
    static T Asset<T>(string path) where T:Object{
        var t=AssetDatabase.LoadAssetAtPath<T>(path);Assert.IsTrue(t,path);return t;
    }
    static GameObject Prefab(string n)=>Asset<GameObject>(Art+"Prefabs/"+n+".prefab");
    static void CheckMeshes(GameObject p){
        foreach(var t in p.GetComponentsInChildren<Transform>(true)){
            Assert.AreEqual(0,GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(t.gameObject),t.name);
            if(t.TryGetComponent(out MeshFilter mf)){
                Assert.IsTrue(mf.sharedMesh&&mf.sharedMesh.vertexCount>0,t.name+" mesh");
                var r=t.GetComponent<MeshRenderer>();
                Assert.IsTrue(r&&r.sharedMaterial&&r.sharedMaterial.mainTexture&&r.sharedMaterial.shader.isSupported,t.name+" material");
                if(r.sharedMaterial.name=="NX_Enamel") Assert.IsTrue(r.sharedMaterial.GetTexture("_EmissionMap"),t.name);
            }
        }
    }
    [Test] public void AllDependenciesAndSockets(){
        var ids=AssetDatabase.FindAssets("t:Prefab",new[]{Art+"Prefabs"});
        Assert.AreEqual(35,ids.Length);
        int clips=0;
        foreach(var guid in ids){
            string path=AssetDatabase.GUIDToAssetPath(guid);
            var p=Asset<GameObject>(path);CheckMeshes(p);
            foreach(var anim in p.GetComponentsInChildren<Animation>(true)){
                Assert.IsTrue(anim.clip&&anim.clip.length>0&&!anim.enabled&&!anim.playAutomatically,anim.name);
                clips++;
            }
            foreach(string dep in AssetDatabase.GetDependencies(path,true))
                Assert.IsTrue(!dep.StartsWith("Assets/")||dep.StartsWith(Art),dep);
        }
        Assert.AreEqual(5,clips);
        foreach(var dims in new[]{("TrainRoof",6,16),("Coupler",4,2),("Skywalk",5,10),("ForkPad",7,6),("Arena",20,20),("BossArena",30,30),("LightBridge",4,10)}){
            var b=Prefab(dims.Item1).GetComponentInChildren<BoxCollider>();
            Assert.AreEqual((float)dims.Item2,b.size.x,.001);
            Assert.AreEqual((float)dims.Item3,b.size.z,.001);
            Assert.AreEqual(0f,b.transform.position.y+b.size.y*.5f,.001);
        }
    }
    Camera cam;
    void Frame(string name,Vector3 eye,Quaternion rotation,float fov=57){
        cam.transform.SetPositionAndRotation(eye,rotation);cam.fieldOfView=fov;
        var rt=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32);rt.antiAliasing=4;
        RenderTexture prev=RenderTexture.active;
        cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;
        var tex=new Texture2D(1920,1080,TextureFormat.RGB24,false);
        tex.ReadPixels(new Rect(0,0,1920,1080),0,0);tex.Apply();
        RenderTexture.active=prev;cam.targetTexture=null;
        File.WriteAllBytes(Folder+name+".png",tex.EncodeToPNG());
        Object.Destroy(tex);rt.Release();Object.Destroy(rt);
    }
    void Orbit(string name,Vector3 feet,float yaw=0,float pitch=13){
        Quaternion orbit=Quaternion.Euler(pitch,yaw,0);
        Vector3 pivot=feet+Vector3.up*1.34f;
        Vector3 offset=orbit*new Vector3(.64f,.12f,-5.15f);
        float len=offset.magnitude;
        foreach(var hit in Physics.SphereCastAll(pivot,.26f,offset.normalized,len,Physics.DefaultRaycastLayers,QueryTriggerInteraction.Ignore))
            len=Mathf.Min(len,Mathf.Max(.01f,hit.distance-.04f));
        Frame(name,pivot+offset.normalized*len,orbit);
    }
    [UnityTest] public IEnumerator RealStationPrefabs(){
        var draws=new List<string>();
        var sun=new GameObject("Key").AddComponent<Light>();sun.type=LightType.Directional;sun.shadows=LightShadows.Soft;sun.shadowStrength=.53f;
        sun.transform.rotation=Quaternion.Euler(44,-32,0);
        RenderSettings.sun=sun;RenderSettings.ambientMode=AmbientMode.Trilight;
        RenderSettings.ambientSkyColor=new Color(.62f,.69f,.94f);
        RenderSettings.ambientEquatorColor=new Color(.53f,.53f,.68f);
        RenderSettings.ambientGroundColor=new Color(.44f,.35f,.46f);
        cam=new GameObject("Lens").AddComponent<Camera>();
        cam.enabled=false;cam.nearClipPlane=.08f;cam.farClipPlane=1000;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.magenta;
        var cab=Object.Instantiate(Prefab("Cab"));var sky=Object.Instantiate(Prefab("SkyHarbor"));
        sun.color=new Color(1,.84f,.65f);sun.intensity=.86f;
        yield return null;
        Frame("Play_Cab",new Vector3(0,1.62f,-2.2f),Quaternion.Euler(6,0,0));
        Object.Destroy(cab);Object.Destroy(sky);
        yield return null;
        var type=typeof(StationCourse).Assembly.GetType("DawnRail.Campaign.TrackSignals",true);
        for(int i=1;i<=6;++i){
            sun.color=i<=2?new Color(.8f,.86f,1):i<=4?new Color(.87f,.97f,1):new Color(1,.85f,.64f);
            sun.intensity=i<=2?.95f:1.1f;
            var source=Asset<GameObject>("Assets/DawnRail/Scenes/Stations/Station0"+i+".prefab");
            var root=Object.Instantiate(source);
            CheckMeshes(root);
            var course=root.GetComponent<StationCourse>();
            Assert.IsTrue(course&&course.night&&course.clock&&course.ticket&&course.bell,"station "+i);
            Assert.IsTrue(course.sites.Length>0);
            foreach(var e in course.sites){
                Assert.IsTrue(e.gate&&e.barrier&&e.barrier.enabled);
                Assert.AreEqual(1,e.gate.GetComponentsInChildren<Collider>().Count(b=>b.enabled),"barrier");
            }
            var track=Activator.CreateInstance(type,course,true,false,0);
            void Step(string fn,params object[] args)=>type.GetMethod(fn).Invoke(track,args);
            yield return null;
            Physics.SyncTransforms();
            foreach(var landing in course.landings)
                Assert.IsTrue(Physics.Raycast(landing.center+Vector3.up*.27f,Vector3.down,.30f),"Station "+i+" "+landing.center);
            var initial=root.GetComponentsInChildren<Transform>().Where(t=>new[]{"Hands","Escapement","Rotor","Heliostats"}.Contains(t.name)).ToArray();
            var old=initial.Select(t=>t.localRotation).ToArray();Step("Tick",.22f);
            for(int j=0;j<old.Length;j++)Assert.IsTrue(Quaternion.Angle(old[j],initial[j].localRotation)>.1f);
            if(i==1){
                Orbit("Play_01",new Vector3(0,0,16),-13,5);
                Orbit("Play_Lookback",new Vector3(0,0,8),-103,10);
            }
            if(i==2)Orbit("Play_02",new Vector3(10,-.65f,77.4f),48,-7);
            if(i==3)Orbit("Play_03",new Vector3(0,0,1),-18,3);
            if(i==4)Orbit("Play_04",new Vector3(0,0,3.5f),12,3);
            if(i==5){
                Orbit("Play_05",new Vector3(4,0,55));
                Orbit("Play_Reverse",new Vector3(0,0,16),-58,-11);
            }
            if(i==6){
                Orbit("Play_06",new Vector3(0,4,154),0,-6);
                Orbit("Play_Furnace",new Vector3(0,4,74),-109,-4);
            }
            for(int j=0;j<course.switches.Length;j++){
                var t=course.switches[j].Find("Handle");var before=t.localRotation;Step("Pull",j);
                Assert.AreEqual(65f,Quaternion.Angle(t.localRotation,before),.01f);
            }
            for(int j=0;j<course.sites.Length;j++)Step("Open",j);
            Step("Tick",1f);
            foreach(var e in course.sites){
                Assert.IsFalse(e.barrier.enabled);
                Assert.IsTrue(e.gate.Find("Left").localPosition.x<-4&&e.gate.Find("Right").localPosition.x>4);
            }
            Assert.IsTrue(course.lamps.Any(l=>l.Find("Off").gameObject.activeSelf));
            Step("Checkpoint",true);
            foreach(var lamp in course.lamps)Assert.IsTrue(lamp.Find("On").gameObject.activeSelf&&!lamp.Find("Off").gameObject.activeSelf);
            Step("TakeTicket");Assert.IsFalse(course.ticket.gameObject.activeSelf);
            var bell=course.bell.Find("Bell");var b=bell.localRotation;Step("Ring");Assert.AreEqual(18f,Quaternion.Angle(bell.localRotation,b),.01f);
            if(i==5){
                var span=course.bridgeSpan.transform.Find("Span").gameObject;
                var floor=span.GetComponentInChildren<Collider>();Assert.IsTrue(floor&&floor.enabled);
                Step("Tick",4.1f);Assert.IsFalse(span.activeSelf||floor.enabled);
                Step("Tick",2.4f);Assert.IsTrue(span.activeSelf&&floor.enabled);
            }
            if(i==6){
                course.night.SetActive(false);course.sunrise.SetActive(true);
                sun.color=new Color(1,.72f,.49f);sun.intensity=1.05f;sun.transform.rotation=Quaternion.Euler(12,158,0);
                Frame("Play_FirstLight",course.arrival+new Vector3(-2,2,-6),Quaternion.Euler(-2,8,0),54);
                sun.color=new Color(1,.92f,.81f);sun.intensity=1.4f;sun.transform.rotation=Quaternion.Euler(30,158,0);
                Frame("Play_Dawn",course.arrival+new Vector3(-1,5.4f,-1),Quaternion.Euler(-8,0,0),46);
            }
            draws.Add(i+" | "+course.landings.Length+" landings, "+course.sites.Length+" gates, "+course.lamps.Length+" lamps, "+course.switches.Length+" switches, "+old.Length+" rotors");
            Object.Destroy(root);yield return null;
        }
        Object.Destroy(cam.gameObject);Object.Destroy(sun.gameObject);
        File.WriteAllLines(Folder+"PlayChecks.txt",draws);
    }
}
#endif
