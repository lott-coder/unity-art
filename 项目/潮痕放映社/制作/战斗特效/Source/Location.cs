// Asset-level art proof using read-only copies of the separately authored stage pieces.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using Obj=UnityEngine.Object;
public static partial class Splice{
    static GameObject role(string path,V p,float yaw){
        var src=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Tide/Art/"+path+".prefab");
        if(!src)return null;
        var go=Obj.Instantiate(src,p,Quaternion.Euler(0,yaw,0));
        go.GetComponent<Animation>().enabled=false;
        instances.Add(go);return go;
    }
    static void pose(GameObject go,string name,float ms){
        if(!go)return;
        var a=go.GetComponent<Animation>();
        var clip=name==""?a.clip:a.GetClip(name);
        ok(clip,"Unknown clip "+go.name+" "+name);
        clip.SampleAnimation(go,Clamp(ms*.001f,0,clip.length));
    }
    static V socket(GameObject go,string node,V fallback=default){
        if(!go)return fallback;
        var tr=go.GetComponentsInChildren<Transform>(true).FirstOrDefault(z=>z.name==node);
        ok(tr,"Unknown socket "+go.name+" "+node);
        return tr.position;
    }
    static GameObject guest(string id,float side){
        var p=foe(side,0,0);
        return role("Enemies/"+id,p,Quaternion.LookRotation(hero-p).eulerAngles.y);
    }
    static void castTest(int shot,float t){
        bool big=shot==2||shot==4;
        string set=new[]{"FloodedBoxOffice","MoonGallery","DawnScreen","MoonGallery","DawnScreen","FloodedBoxOffice"}[shot];
        var loc=role("Environment/Prefabs/"+set,O,0);
        pose(loc,"",4400+t);
        var cheng=role("Characters/ChengCheng/ChengCheng",hero,20);
        GameObject e=null,other=null;
        camera(new V(5.46f,big?1.08f:1.25f,-5.52f),new V(.19f,big?1.03f:.73f,-.43f),big?43.5f:35);
        if(shot==0||shot==2){
            bool whale=shot==2;float x=t-534;
            e=guest(whale?"ScreenWhale":"TicketGull",whale?0:-1.5f);
            if(!whale){other=guest("ReelCrab",1.5f);pose(other,"Idle",t);}
            pose(e,x<=0?(whale?"M52_1":"M11_1"):whale?"M52_1":"ParryEnd",x<=0?800+800*x/(whale?1540:1200):whale?800+x:x);
            pose(cheng,whale?"Dodge":x<0?"Guard":"Parry",whale?Max(0,132+x):x<0?265:x+35);
            V a=socket(e,"FX_Cast"),b=socket(cheng,"ReelFace",arm);
            if(whale) {
                if(cheng){pose(cheng,"Dodge",0);b=socket(cheng,"ReelFace");pose(cheng,"Dodge",Max(0,132+x));}
                attack(x,577.5f,a,b,true);
                place("Dodge",x+28,hero);
            }else{
                if(cheng&&x>=0){pose(cheng,"Guard",265);b=socket(cheng,"ReelFace");pose(cheng,"Parry",x+35);}
                attack(x,450,a,b);
                V hit=socket(e,"FX_Hit");
                place("Parry",x+28,b,hit-b);travel("Rebound",x+12,b,hit);
            }
            place("Capture",x-27,b,new V(-.7f,0,.65f));
        }else if(shot==4){
            e=guest("TicketMaster",0);
            pose(cheng,"Heavy",t);float k=t-485;
            pose(e,k<0?"Idle":"Break",k<0?t:k);
            V b=socket(e,"FX_Hit");
            travel("HeavyWhip",k+315,socket(cheng,"FilmOut",hand),b);
            place("Break",k+28,b,-Z);
        }else{
            bool yellow=shot==3,blue=shot==1;
            float k=t-540;
            e=guest(blue?"LampJelly":"ReelCrab",blue?-1.5f:1.5f);
            other=guest(yellow?"LampJelly":"TicketGull",blue?1.5f:-1.5f);
            pose(e,k<0?"Idle":"Hit",k<0?t:k);
            pose(other,k<0||!yellow?"Idle":"Hit",k<0||!yellow?t:k);
            pose(cheng,"Project",t);
            V b=socket(e,"FX_Hit"),v=socket(other,"FX_Hit");
            travel(yellow?"YellowSweep":blue?"BlueCast":"RedCast",k+(yellow?350:300),socket(cheng,"ReelFace",arm),yellow?new V(0,1,2.5f):b);
            if(yellow){
                place("YellowHit",k+28,b);place("YellowHit",k+28,v);
            }else if(blue){
                place("Hit",k+28,b);V at=socket(cheng,"ChestPoint",chest);
                travel("BlueReturn",k+12,b,at);place("BlueShield",k+28-235,at);
            }else place("RedMark",k+28,b);
        }
        if(t==400)Debug.Log("SAMPLE "+set+" "+e.name+" cast="+socket(e,"FX_Cast")+" hit="+socket(e,"FX_Hit")+" hero="+(cheng?cheng.name:"position only"));
    }
    static void light(){
        RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;
        RenderSettings.ambientLight=new Color(.4f,.43f,.55f);
        RenderSettings.fog=false;
    }
    public static void Match(){
        light();setup(1600,900);
        for(int i=0;i<6;i++)foreach(int t in new[]{340,400,485,556,618,693,946}){
            castTest(i,t);snap("test"+i+"_"+t);clear();
        }
        finish();Debug.Log("MATCH PASS");
    }
    public static void Sequence(){
        light();setup(1280,720);Directory.CreateDirectory("Trial");
        int f=0;
        foreach(int i in new[]{0,5,1,3,4,2})for(int j=0;j<72;j++){
            castTest(i,j*1000f/60);
            cam.Render();RenderTexture.active=rt;cap.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);cap.Apply(false);
            RenderTexture.active=null;File.WriteAllBytes("Trial/"+f++.ToString("D4")+".jpg",cap.EncodeToJPG(96));clear();
        }
        finish();Debug.Log("TRIAL PASS");
    }
}
