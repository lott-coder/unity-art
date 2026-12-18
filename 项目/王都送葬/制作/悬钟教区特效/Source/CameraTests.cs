// Camera tests mirror project optics. The floor, occluder and luminance swatches are test fixtures.
using UnityEditor;
using UnityEngine;
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
using P=UnityEngine.ParticleSystem;
public static partial class Chimes {
    static void BattleCam(bool free=false){
        cam.fieldOfView=59;cam.nearClipPlane=.085f;
        V pivot=new V(0,1.48f,0);
        var dir=Quaternion.Euler(free?12:16,0,0)*V.forward;
        var eye=pivot-dir*(free?4.35f:5.25f);
        var gaze=free?pivot+dir*1.4f:V.Lerp(pivot,new V(.35f,1.25f,2.37f),.46f);
        cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(gaze-eye));
    }
    static void CastleCam(float t){
        cam.fieldOfView=68;
        float b=Mathf.SmoothStep(0,1,(t-4.5f)/1.4f),a=Mathf.SmoothStep(0,1,(t-.8f)/3.5f);
        var dir=Quaternion.Euler(12,0,0)*V.forward;
        var eye=V.Lerp(new V(-25+3*a,12-5*a,-20+12*a),new V(0,1.48f,-10.65f)-dir*4.35f,b);
        var gaze=V.Lerp(new V(3,13-11*a,3+11*a),new V(0,1.48f,-10.65f)+dir*1.4f,b);
        cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(gaze-eye));
    }
    static void TestAt(string id,float t,string file,V at,List<string> lines){
        var bg=Shot();var s=Instance(id,at);Sample(s,t);
        var pic=Shot(file);
        lines.Add($"{file},{t},{Diff(pic,bg)}");
        Remove(s);
    }
    public static void Angles(){
        Setup(1920,1080);
        var lines=new List<string>{"sample,time,changed10,white,maxdiff,xmin,ymin,xmax,ymax"};
        var anchor=new V(.35f,1.18f,2.37f);
        BattleCam();
        foreach(var id in new[]{"Armor","Flesh","Block","Parry","Break","Execute","Borrow","Spend","Drink","Reclaim","Ignite","Burst"}){
            float t=times[Array.IndexOf(all,id)];
            TestAt(id,t,"Camera/"+id,OnGround(id)?V.zero:(id=="Ignite"||id=="Burst"?new V(.35f,.86f,2.37f):anchor),lines);
        }
        var a=Instance("Warning",new V(.44f,0,.72f));
        var b=Instance("Star",new V(1.61f,.86f,1.5f));
        var c=Instance("Miss",new V(-.13f,1.38f,1.77f));
        Sample(a,1.963f);Sample(b,1.15f);Sample(c,.068f);
        var baseImg=Shot("Camera/CrowdBase");
        var hit=Instance("Armor",anchor);Sample(hit,.058f);var mix=Shot("Camera/Crowd");
        lines.Add($"Crowd,.058,{Diff(mix,baseImg)}");
        foreach(var s in new[]{a,b,c,hit})Remove(s);
        BattleCam(true);
        TestAt("Warning",1.96f,"Camera/Warning",V.zero,lines);
        TestAt("Quake",.17f,"Camera/Quake",V.zero,lines);
        TestAt("Warning",1.96f,"Camera/Edge",new V(3.8f,0,.7f),lines);
        floor.transform.rotation=Quaternion.Euler(-21.8014f,0,0);
        var g=Instance("Warning",V.zero);g.transform.rotation=floor.transform.rotation;
        Sample(g,1.93f);Shot("Camera/Incline");
        Remove(g);floor.transform.rotation=Quaternion.identity;
        Look(new V(0,.71f,0),4.4f,8,74);
        TestAt("Borrow",.172f,"Camera/Side",V.zero,lines);
        floor.SetActive(false);
        foreach(var t in new[]{"181c26","bfcad5"}){
            cam.backgroundColor=Dye(t);Look(new V(0,1,0),4.35f,12);
            var objs=new List<P>();
            int j=0;
            foreach(var id in new[]{"Armor","Flesh","Block","Parry","Break","Execute"}){
                var s=Instance(id,new V((j++-2.5f)*1.35f,1.02f,0));Sample(s,times[Array.IndexOf(all,id)]);objs.Add(s);
            }
            Shot("Camera/Wall"+t);foreach(var s in objs)Remove(s);
        }
        cam.backgroundColor=Dye("242935");floor.SetActive(true);
        var blocker=GameObject.CreatePrimitive(PrimitiveType.Cube);
        blocker.transform.position=new V(0,1.2f,-.4f);blocker.transform.localScale=new V(2.3f,2.5f,.08f);
        var mat=new Material(Shader.Find("Unlit/Color"));mat.color=Dye("3f4853");
        blocker.GetComponent<Renderer>().sharedMaterial=mat;
        TestAt("Parry",.106f,"Camera/Depth",new V(0,1.2f,.7f),lines);U.DestroyImmediate(blocker);
        var bridge=Instance("Land",V.zero);
        foreach(float t in new[]{4.56f,4.98f,5.38f,5.89f}){
            CastleCam(t);Sample(bridge,t-4.25f);Shot("Camera/T"+Mathf.RoundToInt(t*100));
        }
        Remove(bridge);
        BattleCam();
        var ignite=Instance("Ignite",new V(.35f,.86f,2.37f));
        var bare=Shot();
        for(int i=0;i<=36;i++){
            var t=i/60f;Sample(ignite,t);var pic=Shot();
            lines.Add($"Active{i},{t},{Diff(pic,bare)}");
        }
        Remove(ignite);
        File.WriteAllLines(dir+"angles.csv",lines);Debug.Log("PassFX angles");
    }
}
