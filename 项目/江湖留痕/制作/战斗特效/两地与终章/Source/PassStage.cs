// Art-only D3D11 samples for the isolated workbench.
using UnityEditor;
using UnityEngine;
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static class PassStage {
    static Camera cam;
    static RenderTexture rt;
    static Texture2D capture;
    static GameObject town;
    static Dictionary<string,Sprite> cast=new Dictionary<string,Sprite>();
    static List<GameObject> live=new List<GameObject>();
    static MaterialPropertyBlock block=new MaterialPropertyBlock();
    static Vector3 center;
    static float t;
    static int mode;
    static string path="../Proof/";
    static void Init(int w,int h){
        cam=new GameObject("PassLens",typeof(Camera)).GetComponent<Camera>();
        cam.enabled=false;cam.orthographic=true;cam.transform.rotation=Quaternion.Euler(35.6f,0,0);
        cam.nearClipPlane=.15f;cam.farClipPlane=130;cam.clearFlags=CameraClearFlags.SolidColor;cam.allowMSAA=false;cam.allowHDR=false;
        cam.backgroundColor=new Color(.086f,.14f,.22f);
        rt=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);
        cam.targetTexture=rt;cam.aspect=w/(float)h;
        capture=new Texture2D(w,h,TextureFormat.RGB24,false);
        town=Object.Instantiate(Resources.Load<GameObject>("RiverEnvironment/RiverEnvironment"));
        foreach(string dir in new[]{"QiduActors","QiduAfter"})foreach(var s in Resources.LoadAll<Sprite>(dir))cast[s.name]=s;
        Debug.Log("Cast "+cast.Count+" Spear="+cast.ContainsKey("Hero_Spear_E_04"));
    }
    static Vector3 P(float x,float z=0,float y=0)=>center+new Vector3(x,y,z);
    static Vector3 Shift(Vector3 a,float x,float z=0,float y=0)=>a+new Vector3(x,y,z);
    static void Clear(){foreach(var o in live)Object.DestroyImmediate(o);live.Clear();}
    static int Frame(float p,int count)=>Mathf.Clamp((int)(p*count),0,count-1);
    static void Figure(string id,Vector3 pos,string act="Idle",int i=0,string dir="E",bool flip=false,int order=41){
        string name=id+"_"+act+"_"+dir+"_"+i.ToString("D2");
        if(!cast.ContainsKey(name))throw new Exception(name);
        var o=new GameObject(name,typeof(SpriteRenderer));live.Add(o);
        var sr=o.GetComponent<SpriteRenderer>();sr.sprite=cast[name]; sr.sortingOrder=order;sr.flipX=flip;
        o.transform.position=pos;o.transform.rotation=cam.transform.rotation;
    }
    static GameObject FX(string name,Vector3 p,float age,float sx=1,float sz=1,float angle=0,bool face=false){
        if(age<0)return null;
        var a=Resources.Load<GameObject>("VFX/"+name);
        var clip=a.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
        if(!clip.isLooping&&age>=clip.length)return null;
        var o=Object.Instantiate(a);live.Add(o);
        o.transform.position=p-(name=="RushWarn"&&mode!=4?cam.transform.forward*7f:Vector3.zero);
        o.transform.rotation=face?cam.transform.rotation:Quaternion.Euler(0,angle,0);
        o.transform.localScale=new Vector3(sx,1,sz);
        o.GetComponent<Animator>().enabled=false;
        clip.SampleAnimation(o,clip.isLooping?age%clip.length:age);
        if(mode==1)o.transform.Find("Light").gameObject.SetActive(false);
        if(mode==2&&name=="RushWarn")o.transform.Find("Ink").GetComponent<SpriteRenderer>().sortingOrder=5;
        if(mode==3&&name=="RushWarn")o.SetActive(false);
        return o;
    }
    static void Light(bool night,bool wreck,Vector3 feet){
        town.transform.Find("QidengDu/NightMarket").gameObject.SetActive(night);
        town.transform.Find("QidengDu/DayMarket").gameObject.SetActive(!night);
        town.transform.Find("SunkenJunk").gameObject.SetActive(wreck);
        block.Clear();
        block.SetFloat("_Dusk",night?1:0);block.SetFloat("_Wreck",wreck?1:0);block.SetFloat("_Still",1);block.SetFloat("_Phase",t);
        block.SetVector("_Feet",new Vector4(feet.x,feet.y,feet.z,1));
        foreach(var r in town.GetComponentsInChildren<MeshRenderer>(true))r.SetPropertyBlock(block);
    }
    static void Render(int shot,float time,int variant=0){
        Clear(); t=time;mode=variant;
        bool deck=shot==1;
        bool night=shot!=0&&shot!=3&&shot!=6;
        center=shot==0?new Vector3(15,1.4f,0):deck?new Vector3(3,1,-28):shot==2?new Vector3(2.54f,4.12f,7.13f):shot==3?new Vector3(6.52f,.048f,-18.80f):new Vector3(.12f,.75f,-1.21f);
        cam.orthographicSize=deck?7.45f:shot==2||shot==3?7.75f:6.15f;
        cam.transform.position=P(0,0,.77f)-cam.transform.forward*54;
        Vector3 hero;
        if(shot==0){
            float input=t-.10f;
            hero=P(Mathf.Lerp(-2.76f,-1.97f,Mathf.SmoothStep(0,1,input/.21f)));
            Figure("Hero",hero,input<0||input>.42f?"ReadySpear":"Spear",input<0||input>.42f?0:Frame(input/.42f,11),"E",false,42);
            Figure("XiaoMan",P(-3.79f,1.81f),"Idle",1,"SE");
            for(int i=0;i<3;i++){
                float s=input-.154f-i*.028f;
                var q=Vector3.Lerp(P(-.44f+i*1.06f,(i-1)*1.24f),P(1.42f+i*.68f,(i-1)*.75f),Mathf.SmoothStep(0,1,s/.22f));
                Figure("Guard",q,s>=0&&s<.38f?"Pushed":"Idle",s>=0&&s<.38f?Frame(s/.38f,7):0,"E",true,41-i%2);
                FX("SpearTouch",Shift(q,-.22f,0,.86f),s);
            }
            FX("Spear",Shift(hero,0,0,.77f),input-.126f,1.06f);
            FX("SpearPush",P(Mathf.Lerp(.04f,2.28f,Mathf.SmoothStep(0,1,(input-.15f)/.21f)),0,.46f),input-.15f);
        }else if(shot==1){
            float v=t-.12f;
            hero=P(Mathf.Lerp(-3.05f,2.42f,Mathf.SmoothStep(0,1,(v-.032f)/.181f)));
            Figure("Hero",hero,v<0||v>.48f?"ReadyDagger":"Dagger",v<0||v>.48f?0:Frame(v/.48f,13),"E",v>.48f,42);
            Figure("XiaoMan",P(3.6f,1.24f),"Idle",3,"SE",true);
            for(int j=0;j<3;j++)Figure("Black",P(-1.66f+1.47f*j,j==1?1.09f:-.17f),"Wind",Frame(t/.8f,7),"SE",false,40);
            FX("DaggerPass",Shift(hero,0,0,.72f),v-.12f,Mathf.Max(.1f,(hero.x-center.x+3.05f)/4));
            FX("Dagger",Shift(hero,mode==5?.61f:0,0,1.01f),v-.2585f,1,1,180);
            FX("DaggerBack",Shift(hero,0,0,.62f),v-.3692f,1,1,180);
            FX("DaggerTouch",P(1.27f,-.24f,1.05f),v-.2585f,1,1,180);
            FX("DaggerTouch",P(1.38f,-.23f,.71f),v-.3692f,1,1,180);
        }else if(shot==2||shot==3){
            bool air=shot==2;string n=air?"Wind":"Water";
            float v=t-.12f;float u=Mathf.Clamp01(v/.44f);
            float height=(air?1.57f:.13f)*Mathf.Sin(u*Mathf.PI);
            float span=air?6.72f:5.1f;
            float start=air?-3.36f:-2.06f;
            hero=P(start+u*span,0,height);
            Figure("Hero",hero,v>=0&&v<.44f?n+"Step":"Idle",v>=0&&v<.44f?Frame(u,8):0,"E",false,42);
            if(u<1)FX("Landing",P(start+span,0,air?.38f:.1f),t);
            FX(n+"Step",P(start,0,air?.37f:.08f),v);
            if(v>=.043f&&v<=.54f)
                FX(n+"Trail",P(start+u*span,0,air?.32f+height*.73f:.126f),Mathf.Max(0,(v-.05f)*.61f),Mathf.Min(1.17f,u*span/4));
            FX(n+"Land",P(start+span,0,air?.35f:.092f),v-.44f);
        }else{
            float u=Mathf.Clamp01((t-.94f)/.27f);
            float ang=shot==5?12:shot==6?-8:0;
            float length=shot==5?7:shot==6?10:8;
            float wide=shot==5?1.6f:shot==6?2.55f:2;
            Vector3 axis=Quaternion.Euler(0,ang,0)*Vector3.right;
            Vector3 start=center-axis*(length/2);
            Vector3 boss=start+axis*(length*Mathf.SmoothStep(0,1,u));
            hero=P(.65f,-2.05f);
            Figure("Hero",hero,"ReadySword",Frame(t/1.6f,8),"NE",true,42);
            Figure("XiaoMan",P(-.87f,2.02f),"Idle",3,"SE",false,40);
            Figure("Feng",boss,t<.94f?"FinalWind":t<1.21f?"FinalAttack":"Idle",t<.94f?Frame(t/.94f,9):t<1.21f?Frame(u,7):0,"E",false,41);
            if(t<.94f){
                FX("RushWarn",Shift(start,0,0,.145f),t/.94f,length/8,wide/2,ang);
                FX("Threat",Shift(boss,0,0,3.1f),t,1,1,0,true);
            }
            if(shot==4){
                Figure("Black",P(2.45f,1.76f),"Wind",5,"SE",true,40);
                FX("Saber",Shift(hero,0,0,.62f),t-.44f);
                FX("Warning",P(2.02f,-.98f,.137f),t/.84f,1.48f,1.48f);
                if(t<.84f)FX("Threat",P(2.45f,1.76f,2.71f),t,1,1,0,true);
                FX("Landing",P(-1.95f,-2.48f,.14f),t);
            }
            FX("Rush",Shift(boss,0,0,.56f),t-.94f,1,wide/2,ang);
            FX("RushEnd",Shift(start+length*axis,0,0,.22f),t-1.21f,1,wide/2,ang);
        }
        Light(night,deck,hero);
    }
    static void Grab(string file,bool movie=false){
        cam.Render();RenderTexture.active=rt;capture.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);capture.Apply(false);
        RenderTexture.active=null;
        File.WriteAllBytes(path+file+(movie?".jpg":".png"),movie?capture.EncodeToJPG(97):capture.EncodeToPNG());
    }
    public static void BuildTest(){Mount.Build(); Check();}
    public static void Check(){
        Mount.Verify();Init(1920,1080);
        void Snap(int k,float t,string n,int m=0){Render(k,t,m);Grab(n);}
        Snap(0,.327f,"Spear"); Snap(1,.306f,"Pass");Snap(1,.403f,"Cut");Snap(1,.403f,"FarHand",5);Snap(1,.508f,"Return");
        Snap(2,.335f,"Wind"); Snap(2,.647f,"WindLand");Snap(3,.338f,"Water");Snap(3,.635f,"WaterLand");
        Snap(4,.509f,"Sign",4);Snap(4,.509f,"Overlap");Snap(4,.509f,"Under",2);Snap(4,.509f,"Unlit",1);Snap(4,.509f,"Off",3);
        Snap(5,.826f,"Street");Snap(6,.26f,"Day");Snap(5,1.042f,"Dash");Snap(5,1.29f,"Stop");Snap(5,.01f,"Begin");Snap(5,.915f,"Ready");
        Clear();
    }
    public static void Film(){
        Init(1280,720);Directory.CreateDirectory(path+"Film");
        for(int i=0;i<6;i++)for(int f=0;f<(i>=4?48:30);f++){
            Render(i,f/30f);Grab("Film/"+i+"_"+f.ToString("D2"),true);
        }
        Clear();
    }
}
