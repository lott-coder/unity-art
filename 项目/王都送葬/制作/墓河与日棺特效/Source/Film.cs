// Offline 30 fps presentation. Cinematic cues are manually positioned for review.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEngine;
using V=UnityEngine.Vector3;
using P=UnityEngine.ParticleSystem;
public static partial class Chimes{
    class Note{
        public string key;public V pos;public float start,end,yaw,cursor;
        public P fx;
        public Note(string k,float t,V at,float to=100,float y=0){key=k;pos=at;start=t;end=to;yaw=y;}
        public void Step(float t){
            if(t<start||t>=end){Stop();return;}
            if(!fx){
                fx=Instance(key,pos);
                fx.transform.rotation=Quaternion.Euler(0,yaw,0);
                fx.Simulate(0,true,true,false);
            }
            fx.transform.position=pos;Advance(fx,t-start-cursor);cursor=t-start;
        }
        public void Stop(){if(fx)Remove(fx);fx=null;}
    }
    static int seq;
    static List<string> timing=new List<string>();
    static HashSet<string> covered=new HashSet<string>();
    static void Cut(int frames,string title,Action<float> act,params Note[] cues){
        timing.Add($"{seq},{seq+frames},{title}");
        foreach(var c in cues)covered.Add(c.key);
        for(int j=0;j<frames;j++){
            float t=(j+1)/30f;act(t);
            foreach(var c in cues)c.Step(t);
            Shot("Frames/"+(seq++).ToString("D4")+".jpg");
        }
        foreach(var c in cues)c.Stop();
        Debug.Log("PassFX shot "+seq+" "+title);
    }
    static float R(float t)=>Mathf.Clamp01(t);
    static float Ease(float t)=>Mathf.SmoothStep(0,1,t);
    static void Lock(bool arena){
        var f=arena?court:shoal;var e=arena?target:wet;
        Eye(f+V.up*1.48f-(Quaternion.Euler(16,0,0)*V.forward)*5.25f,V.Lerp(f+V.up*1.48f,e+V.up*(arena?1.76f:1.25f),.46f));
    }
    public static void Film(){
        Backdrop(1280,720);Party(false);Depth(5.11f);
        Cut(63,"01|墓河|积水下的铜环引向合流处",t=>{
            Eye(new V(-13,10.4f,86.4f+t*1.05f),new V(-11.87f,5.38f,99.5f));
        },new Note("Riverbed",0,V.zero));
        Cut(48,"02|高处|石台银纹常亮",t=>Eye(new V(14.11f+t,10.4f,99.3f),new V(20,9.18f,103)),new Note("Refuge",0,new V(22,8,102)));
        Pair(false);Lock(false);
        Cut(109,"03|低滩|抽水   /   落足   /   追击视线",t=>{
            var a=t-2.2f;T("Herald").localEulerAngles=V.forward*(a<0?21*Mathf.Sin(5*t):0);
            Depth(5.11f+.5f*Ease((a+.105f)/.105f)*(1-Ease((a-.35f)/.43f)),a>=0&&a<.59f);
            Pose(hero,a<0?"Guard":"Stumble",a<0?R(.26f+t*.23f):R(a/.7f));
            Pose(foe,a<.11f?"Brace":"Follow",a<.11f?R(.13f+.32f*t):R((a-.11f)/.99f));
        },new Note("Swell",0,new V(0,5.25f,100)),new Note("Surge",2.2f,new V(0,5.61f,100)),new Note("OarHit",2.53f,new V(.15f,5.61f,100.04f)),new Note("Wade",2.44f,shoal+new V(.18f,.36f,-.13f)));
        Party(false);
        Cut(44,"04|开闸|闸板抬升   /   出水",t=>{
            Eye(new V(14,9.96f,115.3f),new V(19,6.6f,111));Depth(5.11f,false,Ease(t/1.53f));
        },new Note("Sluice",.06f,new V(19,5.11f,111.5f)));
        var drain=new Note("Ebb",0,V.up*5.11f);
        Cut(162,"05|退水|退至低水位   /   露出石路",t=>{
            float y=5.11f-1.87f*Ease(t/4.5f);Depth(y,false,1);drain.pos=V.up*y;
            Eye(new V(-9.4f,11.6f,98.6f),new V(-7,4.2f,110));
        },new Note("Riverbed",0,V.zero,1.93f),drain);
        Pair(true);Lock(true);
        var blue=court+new V(-.92f,.86f,1.36f);var ruby=target+new V(1.37f,.86f,-.51f);
        var pass=new Note("OathPass",.94f,target);
        Cut(99,"06|无昼   /   留星|蓝白星心与绛色菱眼   /   错身   /   临爆",t=>{
            Pose(hero,"Guard",t%1f);if(t<.94f||t>1.31f)Pose(foe,"Idle",t%1);else Pose(foe,"Run",R((t-.94f)/.37f));
            foe.transform.position=target+new V(.12f,0,-1.65f)*Ease((t-.94f)/.37f);pass.pos=foe.transform.position+new V(-.39f,1.11f,-.27f);
        },new Note("Star",0,blue),new Note("OathSeed",.13f,ruby),new Note("OathStar",.28f,ruby,2.49f),pass,new Note("StarSnap",2.22f,ruby),new Note("OathBurst",2.49f,ruby));
        Pair(true);Lock(true);
        var left=court+new V(-.21f,1.11f,-.26f);var right=target+new V(.46f,1.5f,-.36f);
        var iron=target+new V(-.67f,1.51f,-.49f);var drop=target+new V(-.31f,0,-1.14f);
        Cut(69,"07|稳身被打断|换剑铁屑   /   足边双弧   /   碎屑散开",t=>{
            Pose(hero,"Guard",t%1f);Pose(foe,t<1.66f?"Brace":"Hurt",t<1.66f?R(t*.57f):R((t-1.66f)/.8f));
        },new Note("OathDraw",.15f,iron),new Note("OathBrace",.67f,target,1.66f),new Note("OathLose",1.66f,target));
        var warning=new Note("OathThreat",3.64f,iron,4.42f);
        Cut(168,"08|同拍借步|玩家举金拱   /   无昼落三钉   /   强化重砸",t=>{
            if(t<2.2f)Pose(hero,"Guard",R(t*.39f));else Pose(hero,"Borrow",R((t-2.2f)/.69f));
            Pose(foe,t<3.24f?"Brace":"Heavy",t<3.24f?R(t*.32f):R((t-3.24f)/2.06f));
            warning.pos=iron+V.up*(.34f*Ease((t-3.64f)/.49f)-.88f*Ease((t-4.23f)/.19f));
        },new Note("Warning",0,target),new Note("OathBrace",1.34f,target,2.2f),new Note("Quake",2.2f,target),
          new Note("Borrow",2.2f,court+new V(-.12f,0,-.27f)),new Note("OathBorrow",2.2f,target),
          new Note("Held",2.58f,left),new Note("OathHeld",2.68f,right,3.64f),warning,new Note("OathCrash",4.42f,drop,100,203));
        Pair(true);Lock(true);
        Cut(41,"09|截丧|出手的腰线   /   收势前退光",t=>{
            Pose(hero,"Light2",R((t-.14f)/.93f));Pose(foe,"Heavy",.22f+t*.39f);
        },new Note("Reap",.395f,court,100,18));
        Arm("Dagger");var point=court+new V(.6f,1.21f,1.17f);
        Cut(37,"10|缝影|贴身三刺   /   末刺交叉",t=>{
            float a=t-.21f;
            Pose(hero,"DaggerLight",R(Mathf.Repeat(Mathf.Max(0,a-.116f),.167f)/.167f+(a>.615f?.88f:0)));Pose(foe,"Heavy",.24f+t*.36f);
        },new Note("Stitch",.342f,point,100,18),new Note("Stitch",.509f,point+V.up*.062f,100,18),
          new Note("StitchEnd",.656f,point+V.up*.016f,100,18));
        Arm("Staff");
        Cut(45,"11|还光|钟口向外扩开   /   保留上身动作",t=>{
            Pose(hero,"StaffArt",R((t-.16f)/.72f));Pose(foe,"Heavy",.17f+t*.42f);
        },new Note("Repulse",.429f,court,100,18));
        Party(false);End(1);
        Cut(536,"12|留钟王都|悬尘落定   /   静场   /   回钟",t=>{
            var a=Ease(t/13.6f);Eye(new V(0,9.24f+.18f*a,143-4*a),new V(0,10.4f+2.28f*a,154));
        },new Note("CityDust",0,new V(0,7,148)),new Note("CityBell",14.12f,new V(0,15.5f,155.61f)));
        End(2);
        Cut(241,"13|送钟黑海|远舟水线   /   尾迹向近岸散开   /   海面余光",t=>{
            float a=Ease(t/7.7f);
            Eye(V.Lerp(new V(0,13.3f,158.7f),new V(0,9.42f,140),a),
                V.Lerp(new V(0,6.43f,186),new V(0,11.29f,154),a));
        },new Note("CastOff",.08f,new V(0,3.27f,186),100,59),new Note("SeaWake",.24f,stern,100,59),
          new Note("SeaGleam",1.08f,new V(0,3.27f,186)));
        File.WriteAllLines(dir+"chapters.csv",timing);
        if(all.Except(covered).Any())throw new Exception("Missing film item");
        Debug.Log("PassFX film "+seq+" frames");
    }
    public static void Final(){Verify();Film();}
}
