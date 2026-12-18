using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using P=UnityEngine.ParticleSystem;
using U=UnityEngine.Object;
using V=UnityEngine.Vector3;
public static partial class Chimes{
    class Cue{
        public string id;
        public float start,end;
        public V pos;
        public P sys;
        public float clock;
        public Cue(string name,float at,float x=0,float y=1.08f,float z=0,float until=100){
            id=name;start=at;end=until;pos=new V(x,y,z);
        }
        public void Tick(float t){
            if(t<start||t>=end){if(sys){Remove(sys);sys=null;}return;}
            if(!sys){sys=Instance(id,pos);sys.Simulate(0,true,true,false);}
            float age=t-start;
            float a=Mathf.Min(age,.35f);
            if(id=="Dash")sys.transform.position=pos+V.forward*(a*14.5f);
            if(id=="Charge")sys.transform.position=pos+new V(.07f,Mathf.Sin(age*3.54f)*.56f-.43f*age,0);
            Advance(sys,age-clock);clock=age;
        }
    }
    static int frame;
    static readonly List<string> chapters=new List<string>();
    static HashSet<string> seen=new HashSet<string>();
    static void Clip(string title,int frames,V center,float distance,float angle,float yaw,params Cue[] items){
        chapters.Add($"{frame},{frame+frames},{title}");
        cam.fieldOfView=52;
        Look(center,distance,angle,yaw);
        foreach(var item in items)seen.Add(item.id);
        for(int j=0;j<frames;j++){
            float t=(j+1)/30f;
            foreach(var item in items)item.Tick(t);
            Shot("Frames/"+(frame++).ToString("D4")+".jpg");
        }
        foreach(var q in items)if(q.sys)Remove(q.sys);
    }
    public static void Reel(){
        Setup(1280,720);frame=0;
        var h=V.up*1.07f;
        Clip("01|步震|链紧    ·    钟偏    ·    石缝预警    ·    落足",107,V.up*.84f,3.65f,19,0,
            new Cue("Chain",.2f,-1.29f,1.45f),new Cue("Swing",1.56f,1.26f,1.55f),
            new Cue("Warning",.2f,0,0),new Cue("Quake",2.40f,0,0));
        Clip("02|借步|承接    ·    持有    ·    释放",74,V.up*.8f,2.95f,13,0,
            new Cue("Borrow",.22f,0,0),new Cue("Held",.56f,0,1.14f,0,1.68f),new Cue("Spend",1.68f,0,1.14f));
        Clip("03|失效|护手上的金屑落尽",53,h,1.97f,9,0,
            new Cue("Held",.01f,0,1.1f,0,.74f),new Cue("Expire",.74f,0,1.1f));
        Clip("04|接触|挥空    ·    甲胄    ·    身体    ·    盾挡",94,h,2.29f,10,0,
            new Cue("Miss",.35f),new Cue("Armor",1.05f),new Cue("Flesh",1.76f),new Cue("Block",2.46f));
        Clip("05|破绽|精准格挡    ·    破势    ·    处决",92,h,2.72f,15,0,
            new Cue("Parry",.32f),new Cue("Break",1.18f),new Cue("Execute",2.04f));
        Clip("06|压棺|收束    ·    下砸",64,V.up*.68f,3.18f,19,-10,
            new Cue("Charge",.24f,.09f,1.18f,0,1.03f),new Cue("Crush",1.03f,0,0));
        Clip("07|穿丧|错身    ·    追击",54,V.up*.9f,4,11,-76,
            new Cue("Dash",.29f,0,1,-2.44f),new Cue("Follow",1.05f,0,1.18f,1.74f));
        Clip("08|挽星|星火留置    ·    3.15 秒后引爆",133,V.up*.78f,3.81f,22,0,
            new Cue("Seed",.18f,0,.86f),new Cue("Star",.18f,0,.86f,0,3.33f),new Cue("Burst",3.33f,0,.86f));
        Clip("09|挽星|提前引爆    ·    双弧交错",68,V.up*.78f,3.81f,22,0,
            new Cue("Seed",.14f,0,.86f),new Cue("Star",.14f,0,.86f,0,1.13f),new Cue("Ignite",1.13f,0,.86f));
        Clip("10|归火|灵烛    ·    用药    ·    拾回遗烬",122,V.up*.93f,2.99f,12,0,
            new Cue("Light",.19f,0,.67f),new Cue("Drink",1.64f),new Cue("Reclaim",2.68f,0,0));
        Clip("11|城倾|主链崩开",49,h,4.27f,12,0,new Cue("Release",.11f));
        Clip("12|城倾|屈膝扬尘    ·    塔身脱灰",102,V.up*3.27f,24.68f,11,-18,
            new Cue("Kneel",.1f,0,0),new Cue("Fall",1.26f,-5.4f,9,-7));
        Clip("13|城倾|桥面落定    ·    让出轴线",70,new V(0,.7f,8),16,14,-5,new Cue("Land",.19f,0,0));
        File.WriteAllLines(dir+"chapters.csv",chapters);
        if(seen.Count!=30)throw new Exception("Unshown assets");
        Debug.Log("PassFX reel frames "+frame);
    }
}
