// Temporary PlayMode verification only. No game code or procedural scenery.
#if UNITY_EDITOR
using System;
using System.Linq;
using System.IO;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using NUnit.Framework;
using UnityEngine.TestTools;
using Object=UnityEngine.Object;

namespace DawnRail.VFX.Tests
{
    public class ArtCheck
    {
        const string Root="DawnRail/VFX/";
        readonly string output=Environment.GetEnvironmentVariable("DAWN_VFX_REPORT");
        readonly List<GameObject> all=new List<GameObject>();
        readonly List<string> rows=new List<string>();
        Camera camera;
        RenderTexture rt;
        Texture2D tex;
        [SetUp] public void Setup()
        {
            if(string.IsNullOrEmpty(output))Assert.Ignore("Art verification run only.");
            Directory.CreateDirectory(output);
            rows.Clear();
        }
        [TearDown] public void Cleanup()
        {
            foreach(var g in all)if(g)Object.DestroyImmediate(g);
            all.Clear();
            if(camera) Object.DestroyImmediate(camera.gameObject);
            if(rt){RenderTexture.active=null;rt.Release();Object.DestroyImmediate(rt);}
            if(tex)Object.DestroyImmediate(tex);
        }
        Animation Load(string key,Vector3 pos,Vector3 scale,Quaternion rotation)
        {
            var model=Resources.Load<GameObject>(Root+key);
            Assert.IsTrue(model,"missing "+key);
            var go=Object.Instantiate(model,pos,rotation);
            all.Add(go);
            go.transform.localScale=scale;
            var a=go.GetComponent<Animation>();
            Assert.IsTrue(a&&a.clip,key);
            a.playAutomatically=false;a.Stop();
            return a;
        }
        static void Sample(Animation a,string clip,float t)
        {
            var state=a[clip];
            Assert.NotNull(state,a.name+" "+clip);
            if(!state.enabled) {
                a.Stop(); state.enabled=true;state.weight=1;state.speed=0;
                state.wrapMode=WrapMode.ClampForever;
            }
            state.normalizedTime=t;a.Sample();
        }
        void Lens(int w,int h)
        {
            camera=new GameObject("Inspect").AddComponent<Camera>();camera.enabled=false;
            camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=new Color32(21,23,51,255);
            camera.fieldOfView=57;camera.nearClipPlane=.05f;camera.farClipPlane=700;
            rt=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32){antiAliasing=4};
            camera.targetTexture=rt;tex=new Texture2D(w,h,TextureFormat.RGB24,false);
        }
        int Render(string name)
        {
            camera.Render();
            RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);
            tex.Apply();RenderTexture.active=null;
            if(name!=null)File.WriteAllBytes(Path.Combine(output,name+".png"),tex.EncodeToPNG());
            if(rt.width>1000 && name==null)return 0;
            var pixels=tex.GetPixels32();int count=0;
            foreach(var p in pixels)if(p.r>54||p.g>57||p.b>85)count++;
            return count;
        }
        [Test] public void LoadAndSampleAll()
        {
            var allAssets=Resources.LoadAll<GameObject>("DawnRail/VFX");
            Assert.AreEqual(34,allAssets.Length);
            int states=0;
            var prefabs=allAssets.OrderBy(i=>i.name).ToArray();
            foreach(var prefab in prefabs)
            {
                var key=prefab.name;
                Assert.AreEqual(0,prefab.GetComponentsInChildren<MonoBehaviour>(true).Length);
                var a=Load(key,Vector3.zero,Vector3.one,Quaternion.identity);
                var renderers=a.GetComponentsInChildren<MeshRenderer>();
                Assert.Greater(renderers.Length,0,key);
                foreach(var r in renderers){
                    var m=r.GetComponent<MeshFilter>().sharedMesh;
                    Assert.IsTrue(m && m.vertexCount>0,key);
                    Assert.IsTrue(r.sharedMaterial && r.sharedMaterial.shader.isSupported && r.sharedMaterial.mainTexture,key);
                    Assert.AreEqual("Sprites/Default",r.sharedMaterial.shader.name);
                }
                string[] clips=a.GetClipCount()==3 ? new[]{"Tell","Lock","Active"}:
                    new[]{key=="Ticket"||key=="Checkpoint"?"Loop":"Play"};
                Assert.AreEqual(clips[0],a.clip.name,key);
                foreach(var clip in clips){
                    Assert.IsTrue(a.GetClip(clip).legacy);
                    Assert.IsTrue(a[clip].length>.05f);
                    for(int i=0;i<=8;i++){
                        Sample(a,clip,i/8f);
                        foreach(var r in renderers) Assert.IsFalse(float.IsNaN(r.bounds.center.x),key);
                    }
                    states++;
                }
                var accent=a.transform.Find("Accent");
                if(accent){
                    accent.gameObject.SetActive(false);Sample(a,clips[0],.21f);
                    Assert.Greater(a.GetComponentsInChildren<MeshRenderer>().Length,0,key);
                }
                a.gameObject.SetActive(false);
                rows.Add(key+"   "+string.Join(" / ",clips)+"   renderers="+renderers.Length);
            }
            Assert.AreEqual(56,states);
            rows.Add("PASS 34 prefabs / "+states+" clips");
            File.WriteAllLines(Path.Combine(output,"Loaded.txt"),rows.ToArray());
        }
        [Test] public void TimingAndGaps()
        {
            var a=Load("Ring",Vector3.zero,new Vector3(5.4f,1,5.4f),Quaternion.identity);
            foreach(float t in new[]{.12f,.25f,.5f,.75f,1f}){
                Sample(a,"Active",t);
                float r=t*5.4f;
                float outer=a.transform.Find("LeadingEdge").lossyScale.x;
                float inner=a.transform.Find("TrailingEdge").lossyScale.x;
                Assert.AreEqual(r+.48f,outer,.01f);
                Assert.AreEqual(r-.48f,inner,.01f);
                rows.Add($"Ring t={t:0.00} inner={inner:0.000} outer={outer:0.000}");
            }
            foreach(var name in new[]{"WindLanes","RailSeal"}){
                var go=Load(name,Vector3.zero,new Vector3(1,1,30),Quaternion.identity);
                foreach(var clip in new[]{"Tell","Lock","Active"}){
                    Sample(go,clip,.5f);
                    foreach(var r in go.GetComponentsInChildren<MeshFilter>()){
                        var mesh=r.sharedMesh;var points=mesh.vertices;var tri=mesh.triangles;
                        for(int i=0;i<tri.Length;i+=3){
                            float x=r.transform.TransformPoint(points[tri[i]]).x;
                            int lane=name=="RailSeal"?(x<0?-1:1):Mathf.RoundToInt(x/5);
                            for(int j=0;j<3;j++){
                                float q=r.transform.TransformPoint(points[tri[i+j]]).x;
                                if(name=="RailSeal")Assert.GreaterOrEqual(q*lane,2.59f);
                                else Assert.LessOrEqual(Mathf.Abs(q-lane*5),1.23f);
                            }
                        }
                    }
                    rows.Add(name+" "+clip+" gap pass");
                }
            }
            var sw=Load("Swallow",Vector3.zero,Vector3.one,Quaternion.identity);
            foreach(var t in new[]{.078f,.289f,.5f,.711f,.922f}){
                Sample(sw,"Play",t);
                float z=sw.transform.Find("Port").localPosition.z;
                Assert.AreEqual(8.5f-(8.5f-.23f)*Mathf.Abs(t-.5f)/.422f,z,.02f);
                rows.Add("Swallow "+t+" z="+z);
            }
            var p=Load("Pursuit",Vector3.zero,new Vector3(1,1,6.8f),Quaternion.identity);
            Assert.AreEqual(1.5f,p["Play"].length,.001f);
            Sample(p,"Play",.5f);Assert.AreEqual(6.8f,p.transform.Find("Target").GetComponent<Renderer>().bounds.center.z,.02f);
            rows.Add("Pursuit 1.5 s, target z=6.80 m");
            File.WriteAllLines(Path.Combine(output,"Geometry.txt"),rows.ToArray());
        }
        [UnityTest] public IEnumerator ContactAndReduced()
        {
            Lens(1920,1080);
            var q=Quaternion.Euler(13,0,0);
            camera.transform.SetPositionAndRotation(Vector3.up*1.34f+q*new Vector3(.64f,.12f,-5.15f),q);
            int pixelCount=1920*1080;
            var parry=Load("Parry",new Vector3(.13f,1.07f,.67f),Vector3.one,q);
            Sample(parry,"Play",.09f);
            yield return null;
            int bright=Render("Contact");
            parry.transform.Find("Accent").gameObject.SetActive(false); Sample(parry,"Play",.09f);
            int reduced=Render("Reduced");
            rows.Add("Contact pixels above background threshold "+bright+" reduced "+reduced+" / "+pixelCount);
            Assert.Greater(reduced,300);Assert.Greater(bright,reduced);Assert.Less(bright,pixelCount*.08f);
            Sample(parry,"Play",1);
            int leftover=Render("After");
            Assert.Less(leftover,30,"Parry did not fade out");
            rows.Add("Parry tail pixels "+leftover);
            parry.gameObject.SetActive(false);
            foreach(var key in new[]{"Dash","Raven","WindLanes","RailSeal","Ring","Fan","Landing"}){
                bool longLane=key=="WindLanes"||key=="RailSeal";
                Vector3 pos=longLane?new Vector3(0,.035f,-6):new Vector3(.76f,.035f,3.7f);
                var scale=longLane?new Vector3(1,1,30):key=="Dash"?new Vector3(2.2f,1,6):key=="Raven"?new Vector3(1.44f,1,13):new Vector3(4,1,4);
                var a=Load(key,pos,scale,longLane?Quaternion.identity:Quaternion.Euler(0,191,0));
                foreach(var cl in new[]{"Tell","Lock","Active"}){
                    Sample(a,cl,.54f);
                    int area=Render(key+"-"+cl);
                    Assert.Greater(area,350,key+" "+cl);
                    rows.Add(key+" "+cl+" pixels "+area);
                }
                a.gameObject.SetActive(false);
            }
            var sky=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DawnRail/Art/Environment/Prefabs/SkyHarbor.prefab");
            if(sky)all.Add(Object.Instantiate(sky));
            var light=new GameObject("Review light").AddComponent<Light>();all.Add(light.gameObject);
            light.type=LightType.Directional; light.transform.rotation=Quaternion.Euler(44,-32,0);light.intensity=1.1f;
            light.shadows=LightShadows.Soft;light.shadowStrength=.53f;
            RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Trilight;
            RenderSettings.ambientSkyColor=new Color(.62f,.69f,.94f);
            RenderSettings.ambientEquatorColor=new Color(.53f,.53f,.68f);
            RenderSettings.ambientGroundColor=new Color(.44f,.35f,.46f);
            var env=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DawnRail/Art/Environment/Prefabs/Arena.prefab");
            if(env){
                var deck=Object.Instantiate(env);all.Add(deck);rows.Add("Arena loaded");
            }
            var actors=new List<Animation>();
            foreach(var key in new[]{"Player/Mingxia","Enemies/Puppet","Enemies/Keeper"}){
                var model=Resources.Load<GameObject>("DawnRail/"+key);
                Assert.IsTrue(model,key);
                bool hero=key.StartsWith("Player");
                var body=Object.Instantiate(model,hero?Vector3.zero:key.EndsWith("Puppet")?new Vector3(-1.63f,0,3.58f):new Vector3(.93f,0,1.84f),hero?Quaternion.identity:Quaternion.Euler(0,key.EndsWith("Puppet")?155:207,0));
                all.Add(body);var anim=body.GetComponent<Animation>();string pose=hero?"ArcRiposte":key.EndsWith("Keeper")?"Parried":"ScissorsWindup";
                anim.playAutomatically=false;anim.Stop(); actors.Add(anim);
                Assert.NotNull(anim[pose],key+" "+pose);
                if(anim&&anim[pose]!=null)Sample(anim,pose,.24f);
                rows.Add(key+" loaded");
            }
            yield return null;
            var dir=new Vector3(.93f,.16f,1.84f);
            parry.transform.position=Vector3.up+dir.normalized*.68f;
            var track=Load("Pursuit",Vector3.up,new Vector3(1,1,dir.magnitude),Quaternion.LookRotation(dir));
            var warn=Load("Fan",new Vector3(-1.63f,.035f,3.58f),new Vector3(2.85f,1,2.85f),Quaternion.Euler(0,155,0));
            var tag=Load("Parryable",new Vector3(-1.63f,2.55f,3.58f),Vector3.one,q);
            Sample(tag,"Lock",.71f);Sample(warn,"Lock",.71f);Sample(track,"Play",.36f);
            parry.gameObject.SetActive(true);
            Sample(parry,"Play",.18f);yield return null;Render("Melee-Reduced");
            parry.transform.Find("Accent").gameObject.SetActive(true);
            Sample(parry,"Play",.18f);yield return null;Render("Melee-Normal");
            parry.gameObject.SetActive(false);Render("Melee-Track");
            actors[2].transform.position=new Vector3(3.2f,0,5.4f);
            Vector3 longDelta=actors[2].transform.position+Vector3.up*.19f;
            track.transform.rotation=Quaternion.LookRotation(longDelta);
            track.transform.localScale=new Vector3(1,1,longDelta.magnitude);
            Sample(track,"Play",.61f);yield return null;Render("Melee-Range");
            actors[2].transform.position=new Vector3(.93f,0,1.84f);
            Sample(actors[0],"ArcLight2",.51f);
            Sample(actors[1],"ScissorsWindup",.75f);
            Sample(actors[2],"Stagger",.48f);
            track.gameObject.SetActive(false);
            var slash=Load("ArcTrail",Vector3.up,Vector3.one,Quaternion.identity);
            Sample(slash,"Play",.43f);yield return null;Render("Melee-Arc");
            slash.gameObject.SetActive(false);
            Sample(actors[0],"SunHeavy",.51f);
            var heavy=Load("SunTrail",Vector3.up,Vector3.one,Quaternion.identity);
            Sample(heavy,"Play",.42f);yield return null;Render("Melee-Sun");
            heavy.gameObject.SetActive(false);warn.gameObject.SetActive(false);tag.gameObject.SetActive(false);
            Sample(actors[0],"ArcIdle",.51f);
            actors[1].gameObject.SetActive(false);actors[2].gameObject.SetActive(false);
            foreach(var key in new[]{"WindLanes","RailSeal"}) {
                var lane=Load(key,new Vector3(key=="WindLanes"?2.5f:0,.035f,-11),new Vector3(1,1,30),Quaternion.identity);
                Sample(lane,"Lock",.9f);yield return null;Render("Melee-"+key);
                lane.gameObject.SetActive(false);
            }
            var left=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DawnRail/Art/Environment/Prefabs/CheckpointClock.prefab");
            var right=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/DawnRail/Art/Environment/Prefabs/SouvenirTicket.prefab");
            if(left&&right) {
                var spot=new Vector3(-1.9f,.035f,1.9f);var ticket=new Vector3(1.9f,0,1.85f);
                all.Add(Object.Instantiate(left,spot,Quaternion.Euler(0,180,0)));
                all.Add(Object.Instantiate(right,ticket,Quaternion.Euler(0,168,0)));
                var clock=Load("Checkpoint",spot,Vector3.one,Quaternion.identity);
                var tk=Load("Ticket",ticket+Vector3.up*.035f,Vector3.one,Quaternion.identity);
                Sample(clock,"Loop",.32f);Sample(tk,"Loop",0);yield return null;
                float actual=all[all.Count-3].GetComponentInChildren<Renderer>().bounds.center.y;
                float effect=tk.transform.Find("Orbit").position.y;
                rows.Add($"Ticket y={actual:0.000} Orbit y={effect:0.000}");
                Assert.AreEqual(actual,effect,.04f,"ticket center");
                Render("Station");
                clock.gameObject.SetActive(false);tk.gameObject.SetActive(false);all[all.Count-3].SetActive(false);
                var saved=Load("Saved",spot,Vector3.one,Quaternion.identity);
                var pickup=Load("Pickup",ticket+Vector3.up*.035f,Vector3.one,Quaternion.identity);
                Sample(saved,"Play",.45f);Sample(pickup,"Play",.32f);Render("Station-Active");
            }
            File.WriteAllLines(Path.Combine(output,"Camera.txt"),rows.ToArray());
        }
    }
}
#endif
