using System;
using UnityEngine;
using UnityEngine.TestTools;
using System.Linq;
using NUnit.Framework;
using System.Collections;
using System.IO;
using Object=UnityEngine.Object;
public sealed class MxPlayback
{
    [UnityTest]
    public IEnumerator VerifyMingxia()
    {
        var asset=Resources.Load<GameObject>("DawnRail/Player/Mingxia");
        Assert.IsNotNull(asset);
        var model=Object.Instantiate(asset);
        var a=model.GetComponent<Animation>();
        Assert.IsNotNull(a);
        Assert.AreEqual(63,a.GetClipCount());
        var bones=model.GetComponentsInChildren<Transform>().Where(t=>t!=model.transform).ToDictionary(t=>t.name);
        var skins=model.GetComponentsInChildren<SkinnedMeshRenderer>();
        Assert.AreEqual(14,skins.Length);
        foreach(var r in skins)
        {
            Assert.IsNotNull(r.sharedMesh);
            Assert.IsTrue(r.sharedMaterials.All(m=>m&&m.shader&&m.mainTexture));
            Assert.IsTrue(r.bones.All(b=>b!=null));
        }
        yield return null;
        a.Stop();
        int total=0;
        foreach(AnimationState clip in a)
        {
            int frames=Mathf.RoundToInt(clip.length*30);
            Assert.Greater(frames,0);
            clip.enabled=true;clip.weight=1;clip.speed=0;clip.normalizedTime=0;
            a.Sample();
            var initial=bones.Values.Select(b=>b.position).ToArray();
            var left=bones["Foot_L"].position;
            var right=bones["Foot_R"].position;
            float feet=0;
            for(int i=0;i<=frames;i++)
            {
                clip.normalizedTime=Mathf.Min(.999999f,(float)i/frames);a.Sample();
                feet=Mathf.Max(feet,(bones["Foot_L"].position-left).magnitude,(bones["Foot_R"].position-right).magnitude);
                Assert.Less(bones["Head"].position.magnitude,2.1f,clip.name);
                if(clip.name.EndsWith("Idle") && i==270)
                {
                    Assert.Greater(bones["Ticket"].localScale.x,.9f,clip.name);
                    Assert.Greater(bones["Hand_R"].position.y,1.18f,clip.name);
                }
                if(clip.name.EndsWith("Idle") && i==30)Assert.Less(bones["Blink"].localScale.z,.1f,clip.name);
                total++;
            }
            if(clip.wrapMode==WrapMode.Loop)
                Assert.Less(bones.Values.Select((b,j)=>(b.position-initial[j]).magnitude).Max(),.002f,clip.name);
            if(clip.name.EndsWith("Idle")||clip.name.EndsWith("Riposte"))
            {
                Assert.Less(feet,.001f,clip.name);
                Debug.Log("MX PLANTED "+clip.name+" "+feet+" m");
            }
            clip.enabled=false;
        }
        foreach(string id in new[]{"SunIdle","StationIdle","ArcIdle","SunSwitch","SunPursuit","ArcSwitch","ArcPursuit","SunIdle","ArcIdle"})
        {
            a.Play(id);
            var state=a[id];state.speed=0;state.normalizedTime=id.EndsWith("Idle")?.13f:.9999f;
            a.Sample();
            Assert.AreEqual(id.StartsWith("Arc"),bones["Arc_L"].localScale.x>.97f,id);
            Assert.AreEqual(id.StartsWith("Arc"),bones["Arc_R"].localScale.x>.97f,id);
            Assert.AreEqual(id.StartsWith("Sun"),bones["SunWheel"].localScale.x>.97f,id);
            yield return null;
        }
        Assert.Less(bones["Tail0"].position.z,bones["Head"].position.z);
        var mesh=new Mesh();
        var boot=skins.Single(s=>s.name=="Skin_MarchBoots");
        boot.BakeMesh(mesh);
        float floor=mesh.vertices.Min(v=>boot.transform.TransformPoint(v).y);
        Assert.Less(Mathf.Abs(floor),.002f,"boot sole");
        Debug.Log("MX PLAY clips=63 frames="+total+" boots="+floor);
        Object.Destroy(mesh);Object.Destroy(model);
        yield return null;
    }
}
