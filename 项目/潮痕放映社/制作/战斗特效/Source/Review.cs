using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using C=UnityEngine.Color;
using Obj=UnityEngine.Object;
public static partial class Splice{
    static Camera cam;
    static Texture2D cap;
    static RenderTexture rt;
    static void setup(int w,int h){
        cam=new GameObject("Stand camera").AddComponent<Camera>();
        cam.clearFlags=CameraClearFlags.SolidColor;
        cam.backgroundColor=col(0x294363);
        cam.nearClipPlane=.04f;
        cam.farClipPlane=90;
        cam.allowHDR=false;
        cam.allowMSAA=true;
        rt=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);rt.antiAliasing=4;
        cam.targetTexture=rt;cap=new Texture2D(w,h,TextureFormat.RGB24,false);
        Directory.CreateDirectory("Captures");
    }
    static void camera(V eye,V look,float fov){
        cam.transform.position=eye;cam.transform.LookAt(look);cam.fieldOfView=fov;
    }
    static void snap(string id){
        cam.Render();RenderTexture.active=rt;
        cap.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);cap.Apply(false);
        RenderTexture.active=null;
        File.WriteAllBytes("Captures/"+id+".png",cap.EncodeToPNG());
    }
    static void finish(){
        cam.targetTexture=null;rt.Release();Obj.DestroyImmediate(cap);Obj.DestroyImmediate(cam.gameObject);
    }
    static GameObject make(string id){
        var go=AssetDatabase.LoadAssetAtPath<GameObject>(Root+"Prefabs/"+id+".prefab");
        if(!go)throw new Exception(id+" absent");
        return Obj.Instantiate(go);
    }
    static void seek(GameObject go,float ms){
        var an=go.GetComponent<Animation>();an.clip.SampleAnimation(go,ms*.001f);
    }
    public static void Review(){
        setup(768,432);
        foreach(var j in Jobs()){
            bool travel=j.contact>0;
            if(travel) camera(new V(4.3f,1.65f,-2.2f),Z*2.5f,29);
            else camera(new V(1.34f,1.02f,-4.85f),j.id=="Heal"?Y*.9f:O,j.id=="BossChange"?43:26);
            GameObject go=null;
            int stage=0;
            foreach(float t in new[]{.1f,travel?.64f:.267f,travel?.92f:.52f,.82f,1f}){
                float ms=stage<3 && travel?j.contact*t:j.ms*t;
                if(go)Obj.DestroyImmediate(go);go=make(j.id);
                seek(go,ms);var r=go.GetComponentInChildren<SkinnedMeshRenderer>();
                if(Abs(r.GetBlendShapeWeight(0)-100f*ms/j.ms)>.1f)throw new Exception("Bad sample "+j.id+" "+r.GetBlendShapeWeight(0)+" at "+ms);
                snap(j.id+stage++);
            }
            Obj.DestroyImmediate(go);
        }
        finish(); Debug.Log("ALL SAMPLES OK");
    }
}
