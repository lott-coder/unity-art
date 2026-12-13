using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using System;
using System.IO;
using System.Linq;
// A separate view of final, serialized clips used for the contact sheet in this art workspace.
public static partial class DawnForge
{
    public static void Reel()
    {
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        var lib=JsonUtility.FromJson<Library>(File.ReadAllText(Path.Combine(build,"Dawn.json")));
        Directory.CreateDirectory(Path.Combine(build,"Renders"));
        cam=new GameObject("Lens").AddComponent<Camera>();
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color32(21,23,51,255);
        cam.orthographic=true;cam.nearClipPlane=.03f;cam.farClipPlane=98;
        rt=new RenderTexture(516,344,24,RenderTextureFormat.ARGB32){antiAliasing=4};
        cam.targetTexture=rt;tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        string[] names={"ArcTrail","SunTrail","Parry","Pursuit","PerfectDodge","Switch","WindStep","Swallow","Dawn",
                        "Parryable","Danger","WindLanes","Ring","Raven","RailSeal","Landing","Pendulum","SideWind"};
        foreach(var name in names){
            var f=lib.effects.First(x=>x.name==name);
            var obj=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(pf+name+".prefab"));
            var a=obj.GetComponent<Animation>();var p=f.view;
            cam.orthographicSize=p[3]*1.04f;
            var q=Quaternion.Euler(p[4],p[5],0);
            cam.transform.SetPositionAndRotation(new Vector3(p[0],p[1],p[2])-q*Vector3.forward*35,q);
            if(name=="RailSeal"||name=="WindLanes")obj.transform.localScale=new Vector3(1,1,30);
            if(name=="Raven")obj.transform.localScale=new Vector3(1.44f,1,13);
            if(name=="Pursuit"||name=="Switch"){
                obj.transform.localScale=new Vector3(1,1,5);
                cam.transform.position+=Vector3.forward*2;
                cam.orthographicSize=1.84f;
            }
            if(name=="Parry") obj.transform.Find("Accent").gameObject.SetActive(false);
            for(int i=0;i<36;i++){
                int state=f.clips.Length==1?0:i<12?0:i<20?1:2;
                var c=a.GetClip(f.clips[state].name);
                float t=f.clips.Length==1?(i+.15f)/36:i<12?(i+.2f)/12:i<20?(i-12+.2f)/8:(i-20+.2f)/16;
                c.SampleAnimation(obj,c.length*t);
                Shot("Seq_"+name+"_"+i.ToString("D2"));
            }
            UnityEngine.Object.DestroyImmediate(obj);
        }
        cam.targetTexture=null;rt.Release();
        Debug.Log("DAWN REEL COMPLETE");
    }
}
