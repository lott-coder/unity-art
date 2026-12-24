using UnityEditor;
using UnityEngine;
using Object=UnityEngine.Object;
using System;
using System.IO;
public static class Review
{
    public static void Run()
    {
        YueImport.Verify();
        string folder=Path.GetFullPath("../");
        var src=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Content/StormYue/Yue.prefab");
        var camera=new GameObject("Fixed side").AddComponent<Camera>();
        camera.orthographic=true;camera.orthographicSize=.753f;camera.transform.position=new Vector3(.15f,.656f,-4);
        camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=new Color32(214,219,218,255);
        var rt=new RenderTexture(960,600,24,RenderTextureFormat.ARGB32){antiAliasing=4};camera.targetTexture=rt;
        var img=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        int count=0;
        using(var fs=File.Create(Path.Combine(folder,"Yue.rgb")))
        using(var info=File.CreateText(Path.Combine(folder,"Take.csv")))
        {
            foreach(string label in ("Intro Idle WalkF WalkF WalkB WalkB DashF DashB CrouchIn Crouch GuardLow Guard JumpStart Jump Land "+
                "LP MP HP LK MK HK CLP CMP CHP CLK CMK CHK JLP JMP JHP JLK JMK JHK Throw "+
                "QL QM QH QH* Follow DL DM DH BL BM BH Caught Tech HitLight HitHeavy Fallen Rise Lose Win").Split(' '))
            {
                string id=label.TrimEnd('*');
                int last=label.EndsWith("*")?22:Mathf.RoundToInt(60*src.GetComponent<Animation>().GetClip(id).length);
                info.WriteLine(label+","+count+","+last);
                for(int i=0;i<last;i++)
                {
                    var go=Object.Instantiate(src);var anim=go.GetComponent<Animation>();
                    anim.GetClip(id).SampleAnimation(go,i/60f);
                    camera.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0,false);
                    var v=img.GetRawTextureData();fs.Write(v,0,v.Length);
                    RenderTexture.active=null;Object.DestroyImmediate(go);count++;
                }
                Debug.Log("Yue Reel "+label+" "+count);
            }
        }
        camera.targetTexture=null;rt.Release();Object.DestroyImmediate(camera.gameObject);Object.DestroyImmediate(img);Object.DestroyImmediate(rt);
    }
}
