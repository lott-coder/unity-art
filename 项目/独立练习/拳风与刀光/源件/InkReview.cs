// Isolated Editor verification after clean import. Does not ship with the work.
using System;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using System.Linq;
using System.Collections.Generic;
public static class InkReview {
    const string D="Assets/InkArc/",F="../Frames/";
    static Camera cam;static Animator fist,cut;static Transform tip,heel;static SpriteRenderer arc,flash;
    static Texture2D frame;static TrailRenderer wake,mid;
    static int last=-1,n;static bool live;
    static List<string> rows;
    static void Open(bool b){EditorSceneManager.OpenScene(D+(b?"LiveTip":"Showcase")+".unity");}
    static void Setup(bool b){
        live=b;
        cam=Camera.main;cam.targetTexture=new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32);
        frame=new Texture2D(1920,1080,TextureFormat.RGB24,false);
        fist=GameObject.Find("Gale").GetComponent<Animator>();
        cut=GameObject.Find(b?"FreeCut":"MoonCut").GetComponent<Animator>();
        tip=cut.transform.Find("Saber/Tip");heel=cut.transform.Find("Saber/Heel");
        if(b){
            wake=tip.Find("TipWake").GetComponent<TrailRenderer>();mid=tip.Find("TipWake/Wash").GetComponent<TrailRenderer>();
        }else arc=cut.transform.Find("Arc").GetComponent<SpriteRenderer>();
        flash=tip.GetComponentInChildren<SpriteRenderer>();
        rows=new List<string>{"tick,clipFrame,heelX,heelY,tipX,tipY,glintScale,air,curl,arc,emit,count,nearest_px,wash_count,wash_nearest_px"};
        Debug.Log("INK camera "+Application.unityVersion+" "+QualitySettings.activeColorSpace+" "+SystemInfo.graphicsDeviceName+" play="+Application.isPlaying);
    }
    static string Point(Transform p){
        Vector3 xy=cam.WorldToScreenPoint(p.position);
        return (xy.x-960).ToString("F4")+","+(1080-xy.y).ToString("F4");
    }
    static float Gap(TrailRenderer r){
        float gap=1000;
        for(int i=0;i<r.positionCount;i++)gap=Math.Min(gap,Vector3.Distance(r.GetPosition(i),r.transform.position));
        return gap==1000?-1:gap*100;
    }
    static string SpriteID(SpriteRenderer sr)=>sr && sr.sprite?sr.sprite.name:"";
    static void Read(int i){
        var phase=Mathf.Repeat(cut.GetCurrentAnimatorStateInfo(0).normalizedTime,1)*120;
        string end=live?string.Format("{0},{1},{2:F4},{3},{4:F4}",wake.emitting?1:0,wake.positionCount,Gap(wake),mid.positionCount,Gap(mid)):",,,,";
        rows.Add(i+","+phase.ToString("F5")+","+Point(heel)+","+Point(tip)+","+flash.transform.localScale.x.ToString("F4")+","+
            SpriteID(fist.transform.Find("Air").GetComponent<SpriteRenderer>())+","+SpriteID(fist.transform.Find("Curl").GetComponent<SpriteRenderer>())+","+SpriteID(arc)+","+end);
    }
    static void Shot(string name,bool png=false){
        cam.Render();RenderTexture.active=cam.targetTexture;frame.ReadPixels(new Rect(0,0,1920,1080),0,0);frame.Apply();RenderTexture.active=null;
        File.WriteAllBytes(F+name+(png?".png":".jpg"),png?frame.EncodeToPNG():frame.EncodeToJPG(96));
    }
    static void Seek(float i){
        cut.Play("Base Layer.TwinSlash",0,(i+.2f)/120);fist.Play("Base Layer.DoublePunch",0,(i+.2f)/120);
        cut.Update(0);fist.Update(0);
    }
    public static void Check(){
        var refs=AssetDatabase.GetDependencies(new[]{D+"Showcase.unity",D+"LiveTip.unity"},true);
        if(refs.Any(p=>p.EndsWith(".cs")||(p.StartsWith("Assets/")&&!p.StartsWith(D))))throw new Exception("Nonlocal dependency");
        File.WriteAllLines(F+"Dependencies.txt",refs.OrderBy(s=>s).ToArray());
        Open(false);Setup(false);cut.Rebind();fist.Rebind();cut.Update(0);fist.Update(0);
        foreach(int i in Enumerable.Range(0,120)){
            Seek(i);Read(i);
            string id=i.ToString("000");
            Shot("A"+id);
            if((i>=18&&i<=47)||(i>=68&&i<=97)){
                if(i==29||i==78||i==37||i==21)Shot("Full"+id,true);
                flash.enabled=false;Shot("Edge"+id,true);arc.enabled=false;Shot("Base"+id,true);
                arc.enabled=flash.enabled=true;
            }
        }
        File.WriteAllLines(F+"Seek.csv",rows);
        Seek(29);Shot("Back",true);cut.speed=0;fist.speed=0;cut.Update(.3f);fist.Update(.3f);Shot("Hold",true);
        cut.speed=1;fist.speed=1;Seek(54);Shot("Skip",true);arc.enabled=false;Shot("Empty",true);arc.enabled=true;
        Seek(29);Shot("Again",true);
        Debug.Log("INK seek done "+refs.Length);
    }
    public static void Showcase(){Start(false);}
    public static void Tip(){Start(true);}
    static void Start(bool b){
        Open(b); SessionState.SetInt("Ink.Select",b?2:1);EditorApplication.isPlaying=true;
    }
    [InitializeOnLoadMethod]static void Hook(){
        if(SessionState.GetInt("Ink.Select",0)>0) EditorApplication.update+=Observe;
    }
    static void Observe(){
        if(!Application.isPlaying||!EditorApplication.isPlaying||last==Time.frameCount)return;
        try{
            last=Time.frameCount;
            if(!cam){Time.captureFramerate=60;Setup(SessionState.GetInt("Ink.Select",0)==2);}
            string label=live?"Tip":"Play";
            Read(n);Shot(label+n.ToString("000"));
            if(n%30==0)Debug.Log("INK "+label+" "+rows.Last());
            n++;
            if(n>=244){
                File.WriteAllLines(F+label+".csv",rows);
                SessionState.SetInt("Ink.Select",0);EditorApplication.update-=Observe;
                Debug.Log("INK "+label+" completed");EditorApplication.Exit(0);
            }
        }catch(Exception ex){Debug.LogException(ex);SessionState.SetInt("Ink.Select",0);EditorApplication.Exit(1);}
    }
}
