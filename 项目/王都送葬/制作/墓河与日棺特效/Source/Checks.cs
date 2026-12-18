// Isolated Editor clock tests. Never included in the target project.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEngine;
using P=UnityEngine.ParticleSystem;
using V=UnityEngine.Vector3;
public static partial class Chimes{
    public static void Checks(){
        Setup(960,540);
        var log=new List<string>{"id,entryTime,entry10,peakTime,peak10,tailTime,tail10,pausedMax,cleared10,resumed10,loopMinCount,loopMin10"};
        for(int i=0;i<all.Length;i++){
            string id=all[i];Aim(id);var bg=Shot();var s=Instance(id,Seat(id));float t=times[i];
            float early=id=="CityDust"?.86f:Mathf.Min(t*.48f,.27f);
            float last=new[]{3.56f,3.69f,2.11f,.46f,.35f,.338f,1.16f,3.46f,.245f,1.55f,.23f,.461f,.34f,.478f,1.14f,.555f,1.285f,.259f,.687f,.424f,.291f,.101f,.182f,.38f,8.24f,2.56f,2.47f,3.77f,5.12f}[i];
            Func<float,string> read=(v)=>{Sample(s,v);return Diff(Shot(),bg).Split(',')[0];};
            var a=read(early);var c=read(last);Sample(s,t);var main=Shot();
            s.Pause(true);var check=Shot();var dm=Diff(main,check).Split(',')[2];
            s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
            var cleared=Diff(bg,Shot()).Split(',')[0];
            s.gameObject.SetActive(false);s.gameObject.SetActive(true);
            s.Stop(true,ParticleSystemStopBehavior.StopEmittingAndClear);
            s.Play(true);Advance(s,t);
            var resumed=Diff(bg,Shot()).Split(',')[0];
            int min=-1,loop=-1;
            if(s.main.loop){
                min=100000;loop=W*H;
                float past=0;s.Simulate(0,true,true,false);
                foreach(var q in s.GetComponentsInChildren<P>().Where(v=>v.emission.burstCount>0)
                    .SelectMany(v=>new[]{v.main.duration,v.main.duration*2}).Distinct().OrderBy(v=>v)){
                    foreach(float k in new[]{q-.0167f,q,q+.0167f}){
                        if(k<past)continue;Advance(s,k-past);past=k;
                        min=Mathf.Min(Alive(s),min);loop=Mathf.Min(loop,int.Parse(Diff(bg,Shot()).Split(',')[0]));
                    }
                }
            }
            var live=Diff(main,bg).Split(',')[0];
            log.Add($"{id},{early},{a},{t},{live},{last},{c},{dm},{cleared},{resumed},{min},{loop}");
            Remove(s);
        }
        File.WriteAllLines(dir+"timing.csv",log);Debug.Log("PassFX inspected "+all.Length);
    }
    public static void Verify(){Develop();Checks();}
}
