// Offline inspection of same-game art, no runtime scripts or scene changes.
using System;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEditor;
using P=UnityEngine.ParticleSystem;
using U=UnityEngine.Object;
using V=UnityEngine.Vector3;
public static partial class Chimes{
    static GameObject river,hero,foe;
    static V shoal=new V(-.48f,5.25f,98.9f),court=new V(-.59f,7,136.44f),target=new V(.43f,7,138.86f),wet=new V(.67f,5.25f,101.2f);
    static V stern=new V(0,3.27f,186)-Quaternion.Euler(0,59,0)*V.forward*5.9f;
    static Transform T(string n)=>river.transform.Find(n);
    static void Backdrop(int w,int h){
        City(w,h);fall.SampleAnimation(city,1);
        Find("RoyalGate").GetComponent<MeshRenderer>().enabled=false;Find("Approach").gameObject.SetActive(true);
        Find("Shortcut").localEulerAngles=new V(-38.6598f,0,0);
        river=U.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(place+"GraveRiver.prefab"));
        T("GateL").localEulerAngles=new V(0,-90,0);T("GateR").localEulerAngles=new V(0,90,0);
        hero=Man("Knight",shoal,18);foe=Man("Odo",wet,201);
    }
    static void Depth(float y,bool raised=false,float open=0){
        T("Tide").localPosition=T("Wake").localPosition=V.up*y;T("Wake").gameObject.SetActive(raised);
        T("Sluice").localPosition=V.up*(open*4.8f);T("Wheel").localEulerAngles=V.forward*(502*open);
    }
    static void End(int n){
        T("Ordinary").gameObject.SetActive(n==0);T("City").gameObject.SetActive(n==1);
        T("Ark").gameObject.SetActive(n!=2);T("Sea").gameObject.SetActive(n==2);
    }
    static void Party(bool yes){
        hero.SetActive(yes);foe.SetActive(yes);
    }
    static void Eye(V eye,V gaze){
        cam.fieldOfView=59;cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(gaze-eye));
    }
    static void Arm(string id){
        foreach(var n in new[]{"Greatsword","Staff","Dagger"})hero.transform.Find(n).gameObject.SetActive(n==id);
    }
    static void Pair(bool arena){
        Party(true);Arm("Greatsword");
        hero.transform.position=arena?court:shoal;foe.transform.position=arena?target:wet;
        BattleCam();cam.transform.position+=hero.transform.position;
    }
    static List<P> stack=new List<P>();
    static P Show(string id,V pos,float t,float yaw=0){
        var sys=Instance(id,pos);sys.transform.rotation=Quaternion.Euler(0,yaw,0);Sample(sys,t);stack.Add(sys);return sys;
    }
    static void Clear(){foreach(var s in stack)Remove(s);stack.Clear();}
    static List<string> readings;
    static void Take(string key,Action add){
        var bg=Shot();int n=stack.Count;add();var pic=Shot("Views/"+key);
        readings.Add(key+","+Diff(pic,bg));
        while(stack.Count>n){Remove(stack.Last());stack.RemoveAt(stack.Count-1);}
    }
    public static void Views(){
        Backdrop(1920,1080);
        readings=new List<string>{"cue,changed10,white,maxdiff,xmin,ymin,xmax,ymax"};
        Depth(5.11f);Party(false);
        Eye(new V(-13,10.4f,87.8f),new V(-12,5.36f,100));Shot("Views/WestPlain");
        Take("West",()=>Show("Riverbed",V.zero,1.48f));
        Eye(new V(-9.4f,11.6f,98.6f),new V(-7,4.2f,110));Shot("Views/UnderBase");
        Take("Under",()=>Show("Riverbed",V.zero,1.48f));
        Depth(4.395f,false,.38f);
        Take("Ebb",()=>Show("Ebb",V.up*4.395f,1.72f));
        Depth(3.24f,false,1);Shot("Views/After");Depth(5.11f,false,.37f);
        Eye(new V(13,10.4f,99.7f),new V(20,9.25f,103));Shot("Views/Stone");
        Take("Haven",()=>Show("Refuge",new V(22,8,102),1.12f));
        Eye(new V(14,9.96f,115.3f),new V(19,6.6f,111));Take("Gate",()=>Show("Sluice",new V(19,5.11f,111.5f),.57f));
        Pair(false);Free(shoal);Take("Free",()=>Show("Swell",new V(0,5.25f,100),1.91f));Pair(false);Pose(hero,"Guard",.43f);Pose(foe,"Heavy",.34f);
        T("Herald").localEulerAngles=V.forward*21;
        Take("Pull",()=>Show("Swell",new V(0,5.25f,100),1.91f));
        Depth(5.61f,true);Pose(hero,"Stumble",.22f);Pose(foe,"Heavy",.56f);Shot("Views/PursuitBase");
        Take("Pursuit",()=>Show("Surge",new V(0,5.61f,100),.11f));
        Eye(cam.transform.position,V.Lerp(shoal+V.up*1.48f,wet+V.up*1.25f,.46f));
        Take("Lock",()=>Show("Surge",new V(0,5.61f,100),.154f));
        var peaks=new List<string>{"time,changed10,white,maxdiff,xmin,ymin,xmax,ymax,above480,deltaRGBMean"};
        for(int j=0;j<=23;j++){
            float age=(j+1)/30f;
            Pose(hero,"Stumble",Mathf.Clamp01(age/.7f));Pose(foe,"Follow",Mathf.Clamp01((age-.11f)/.99f));
            var scene=Shot();Show("Surge",new V(0,5.61f,100),age);
            var img=Shot();int top=0;long total=0;
            for(int k=0;k<scene.Length;k++){
                var c=scene[k];var t=img[k];
                int delta=Mathf.Max(Mathf.Abs(t.r-c.r),Mathf.Max(Mathf.Abs(t.g-c.g),Mathf.Abs(t.b-c.b)));
                if(delta>10&&H-1-k/W<480)top++;
                total+=delta;
            }
            peaks.Add($"{age},{Diff(img,scene)},{top},{total*1.0/scene.Length:F5}");Clear();
        }
        File.WriteAllLines(dir+"Views/surge.csv",peaks);
        Pair(false);Pose(hero,"Stumble",.22f);Pose(foe,"Heavy",.56f);
        Take("Oar",()=>{Show("Surge",new V(0,5.61f,100),.26f);Show("OarHit",new V(.11f,5.61f,100.11f),.121f);});
        Depth(3.24f,false,1);Pair(true);
        Pose(hero,"Guard",.51f);Pose(foe,"Brace",.51f);
        var left=court+new V(-.21f,1.11f,-.26f);var right=target+new V(.46f,1.5f,-.36f);
        var iron=target+new V(-.67f,1.51f,-.49f);
        var drop=target+new V(-.31f,0,-1.14f);
        Show("Warning",target,1.92f);
        Take("Prepare",()=>Show("OathBrace",target,.54f));Clear();
        Take("Refused",()=>Show("OathLose",target,.119f));
        Pose(hero,"Borrow",.31f);
        Show("Quake",target,.21f);Show("Borrow",court+new V(-.12f,0,-.27f),.21f);
        Take("Together",()=>Show("OathBorrow",target,.21f));Clear();
        Take("Stored",()=>{Show("Held",left,.44f);Show("OathHeld",right,.41f);});
        Pose(hero,"Guard",.43f);Pose(foe,"Heavy",.48f);Show("Held",left,.71f);
        Shot("Views/Plain");
        Take("Threat",()=>Show("OathThreat",iron,.397f));
        Pose(foe,"Heavy",.72f);Take("Impact",()=>Show("OathCrash",drop,.176f,203));Clear();
        var redStar=target+new V(.76f,.86f,-.51f);var blueStar=court+new V(-.92f,.86f,1.36f);
        Show("Star",blueStar,.69f);
        Take("TwoStars",()=>Show("OathStar",redStar,.74f));
        Take("Flash",()=>Show("OathBurst",redStar,.138f));Clear();
        Eye(cam.transform.position,V.Lerp(court+V.up*1.48f,target+V.up*1.76f,.46f));
        Pose(hero,"Borrow",.36f);Pose(foe,"Brace",.64f);
        Take("BothBoss",()=>{Show("Quake",target,.29f);Show("Borrow",court+new V(-.12f,0,-.27f),.29f);Show("OathBorrow",target,.29f);});
        Take("OneFails",()=>{Show("OathLose",target,.153f);Show("Borrow",court+new V(-.12f,0,-.27f),.153f);});
        Pose(hero,"Light2",.44f);Take("Sweep",()=>Show("Reap",court,.156f,18));Pair(true);
        Pose(hero,"Light",.49f);Pose(foe,"Heavy",.41f);
        Take("Reap",()=>Show("Reap",court,.156f,18));
        Arm("Dagger");Pose(hero,"DaggerLight",.51f);
        Take("Stitch",()=>Show("Stitch",court+new V(.6f,1.21f,1.17f),.046f,18));
        Take("StitchEnd",()=>Show("StitchEnd",court+new V(.6f,1.21f,1.17f),.087f,18));
        Arm("Staff");Pose(hero,"StaffArt",.48f);
        Take("Repulse",()=>Show("Repulse",court,.179f,18));Party(false);
        Eye(new V(0,9.42f,139),new V(0,12.68f,154));End(1);
        Take("Still",()=>Show("CityDust",new V(0,7,148),4.29f));
        Take("Silent",()=>Show("CityDust",new V(0,7,148),12.3f));
        Take("Resound",()=>Show("CityBell",new V(0,15.5f,155.61f),1.12f));
        End(2);Eye(new V(0,10.6f,145),new V(0,7.1f,186));
        Take("Sea",()=>{Show("SeaGleam",new V(0,3.27f,186),2.23f);Show("SeaWake",stern,2.145f,59);});
        Eye(new V(0,9.42f,140),new V(0,11.29f,154));Take("EndSea",()=>{Show("SeaGleam",new V(0,3.27f,186),2.23f);Show("SeaWake",stern,2.145f,59);});
        End(1);Take("EndBell",()=>Show("CityBell",new V(0,15.5f,155.61f),1.12f));End(2);
        Eye(new V(0,13.3f,158.7f),new V(0,6.43f,186));
        Take("Depart",()=>Show("CastOff",new V(0,3.27f,186),.891f,59));
        Take("Sail",()=>{Show("SeaGleam",new V(0,3.27f,186),2.23f);Show("SeaWake",stern,2.145f,59);});
        Eye(new V(-7.1f,26.4f,175),new V(-6,3.27f,183));Take("Wake",()=>Show("SeaWake",stern,2.145f,59));
        File.WriteAllLines(dir+"Views/metrics.csv",readings);
        Debug.Log("PassFX river views");
    }
    public static void Develop(){Create();Views();}
}
