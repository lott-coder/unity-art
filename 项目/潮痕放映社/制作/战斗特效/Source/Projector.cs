using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using V=UnityEngine.Vector3;
using static UnityEngine.Mathf;
using Obj=UnityEngine.Object;
public static partial class Splice{
    const string test="SplicePlay_1043";
    static int n;
    static GameObject[] shots;
    static bool[] advances;
    static void ok(bool condition,string detail){
        if(!condition)throw new Exception(detail);
    }
    public static void Play(){
        SessionState.SetBool(test,true);
        EditorApplication.EnterPlaymode();
    }
    [InitializeOnLoadMethod]static void Arm(){
        if(!SessionState.GetBool(test,false))return;
        EditorApplication.playModeStateChanged+=sc=>{
            if(sc==PlayModeStateChange.EnteredPlayMode){
                SessionState.SetBool(test,false);
                n=0;EditorApplication.update+=TickPlay;
            }
        };
    }
    static void TickPlay(){
        try {
            if(!EditorApplication.isPlaying)return;
            if(n==0){
                Time.captureFramerate=60;
                var jobs=Jobs();
                shots=jobs.Select(j=>make(j.id)).ToArray();
                advances=new bool[shots.Length];
                setup(960,540);
                camera(new V(1.64f,.96f,-4.46f),O,31);
                for(int i=0;i<shots.Length;i++){
                    var go=shots[i];var a=go.GetComponent<Animation>();
                    ok(a&&a.clip&&a.playAutomatically&&a.clip.legacy&&Abs(a.clip.length*1000-jobs[i].ms)<.05f,"bad clip "+go.name);
                    var rs=go.GetComponentsInChildren<SkinnedMeshRenderer>();
                    ok(rs.Length==3&&rs.All(r=>r.sharedMesh && r.sharedMesh.blendShapeCount==1 && r.sharedMaterial && r.sharedMaterial.mainTexture && r.sharedMaterial.shader.isSupported),"bad renderer "+go.name);
                    if(jobs[i].id!="Parry")go.transform.position=100*V.right;
                }
                Debug.Log("PLAY START "+Time.frameCount);
            }else{
                for(int i=0;i<shots.Length;i++){
                    var go=shots[i];var r=go.GetComponentInChildren<SkinnedMeshRenderer>();
                    float p=r.GetBlendShapeWeight(0);
                    if(p>0.01f&&p<99.99f)advances[i]=true;
                    if(n==75){
                        ok(advances[i]&&p>99.99f,"did not auto-play and finish "+go.name+" "+p);
                        Debug.Log("PLAY PASS "+go.name+" "+p);
                    }
                }
                if(n==3||n==9||n==26)snap("auto"+n);
                if(n==76){
                    var go=shots[3]; var a=go.GetComponent<Animation>();
                    go.SetActive(false);go.SetActive(true);
                    a.Stop();a.Play(a.clip.name);a[a.clip.name].time=.042f;a[a.clip.name].speed=0;a.Sample();
                }
                if(n==84){
                    var go=shots[3];
                    var r=go.GetComponentInChildren<SkinnedMeshRenderer>();
                    ok(Abs(r.GetBlendShapeWeight(0)-100*42/285f)<.01f,"pause not held "+r.GetBlendShapeWeight(0));
                    snap("reuse");
                    go.GetComponent<Animation>().enabled=false;seek(go,201);
                    ok(Abs(r.GetBlendShapeWeight(0)-100*201/285f)<.01f,"manual sample failed");
                    Debug.Log("PAUSE REUSE SEEK PASS "+Time.frameCount);
                    EditorApplication.update-=TickPlay;
                    EditorApplication.Exit(0);
                }
            }
            n++;
        }catch(Exception e){Debug.LogException(e);EditorApplication.update-=TickPlay;EditorApplication.Exit(1);}
    }
}
