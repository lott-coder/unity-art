// Offline capture only. Reads an unmodified, isolated snapshot of the project's Stage.
using UnityEditor;
using UnityEngine;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using River;
using Object=UnityEngine.Object;
public static partial class StageTest
{
    static Stage stage;
    static Chapter g;
    static Camera cam;
    static RenderTexture src,rt;
    static Texture2D read;
    static int width,height;
    static List<GameObject> active=new List<GameObject>();
    static Vector2 H,centre;
    static float t;
    static int mode;
    
    static readonly string dir="../Proof/";
    static void Init(int w,int h){
        width=w;height=h;
        var go=new GameObject("FX_Check");
        cam=new GameObject("Camera",typeof(Camera),typeof(Lens)).GetComponent<Camera>();
        cam.enabled=false;
        cam.GetComponent<Lens>().enabled=false;
        src=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);
        rt=new RenderTexture(w,h,0,RenderTextureFormat.ARGB32);
        cam.targetTexture=src;cam.aspect=(float)w/h;
        read=new Texture2D(w,h,TextureFormat.RGB24,false);
        stage=new Stage(go.transform,cam);go.transform.Find("人物与行舟").gameObject.SetActive(false);
        
    }
    static void Set(int id) {
        g=new Chapter(new Archive("../SandboxSave"),_=>{});
        var battle=id==1?Encounter.Ring:id==2?Encounter.Deck:id==3?Encounter.Bank:Encounter.None;
        centre=id==0?new Vector2(1,7.1f):Town.Center(battle);
        g.page=id==0?Page.Walk:Page.Fight;
        g.shake=false;
        g.j.feet=centre;g.j.night=id!=3;
        if(id!=0) {
            g.fight=new Battle(battle,g.j,centre,_=>{});
            foreach(var e in g.fight.enemies)e.wind=0;
            if(id==2){
                var shift=new[]{new Vector2(1.09f,-.2f),new Vector2(-2.6f,1.02f),new Vector2(-2.24f,-2.18f),new Vector2(3.3f,-2.25f),new Vector2(2.64f,2.29f)};
                for(int j=0;j<5;j++)g.fight.enemies[j].pos=centre+shift[j];
            }
        }
        stage.Draw(g,1);
    }
    static GameObject Put(string n,Vector2 p,float lift,float age,float scale=1,float yaw=0,float sx=1,bool face=false,bool incline=false){
        if(age<0)return null;
        var prefab=Resources.Load<GameObject>("VFX/"+n);
        var clip=prefab.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
        bool warn=n=="Warning"||n=="BossWarning";
        if(!clip.isLooping&&!warn&&age>=clip.length)return null;
        var o=Object.Instantiate(prefab);
        active.Add(o);
        o.transform.position=Town.World(p,lift)+(face?Brush.Front*.28f:Vector3.zero);
        o.transform.rotation=face?cam.transform.rotation:Quaternion.Euler(incline?(p.y>7.15f?17.22f:-17.22f):0,yaw,0);
        o.transform.localScale=new Vector3(sx,1,1)*scale;
        var anim=o.GetComponent<Animator>();
        anim.enabled=false;
        clip.SampleAnimation(o,clip.isLooping?age%clip.length:Mathf.Min(clip.length,age));
        if(mode==1) o.transform.Find("Light").gameObject.SetActive(false);
        if(mode==2&&warn)foreach(var sr in o.GetComponentsInChildren<SpriteRenderer>())sr.sortingOrder=3;
        if(mode==3&&warn)o.SetActive(false);
        return o;
    }
    static void Warn(int ix,Vector2 dest,float prog){
        if(prog<0||prog>=1)return;
        var e=g.fight.enemies[ix]; var d=dest-e.pos;
        Put(e.boss?"BossWarning":"Warning",dest,.145f,prog,e.Reach);
        if(d.magnitude>.3f)Put("Thread",e.pos,.16f,t,1,-Mathf.Atan2(d.y,d.x)*Mathf.Rad2Deg,d.magnitude);
        Put("Threat",e.pos,e.boss?3.04f:2.71f,t,1,0,1,true);
    }
    static void Contact(string n,int ix,float age){
        var e=g.fight.enemies[ix];
        Put(n,e.pos,.93f,age,1,0,1,true);
    }
    static void Clear(){
        foreach(var o in active)Object.DestroyImmediate(o);
        active.Clear();
    }
    static void Sample(int shot,float time,int variant=0){
        Clear();mode=variant;t=time;g.clock=1+time; H=centre;
        if(shot==0){
            var origin=centre+new Vector2(-3.1f,-.93f);
            var turn=centre+new Vector2(-.4f,.23f);
            var end=centre+new Vector2(3.37f,.88f);
            H=t<.26f?Vector2.Lerp(origin,turn,t/.26f):Vector2.Lerp(turn,end,(t-.26f)/.33f);
            g.j.feet=H;g.air=t<.59f?.44f*(1-t/.59f):0;
            if(t<.59f){
                Put("Landing",t<.26f?turn:end,.465f,t,1.13f,0,1,false,false);
                Put("Trail",H,.67f+g.Lift,t%.17f,1,t<.26f?-27:-5,.76f);
            }
            Put("Leap",origin,.12f,t,1,-27,1,false,true);
            Put("Turn",turn,1.94f,t-.26f);
            Put("Land",end,.36f,t-.59f,1,0,1,false,true);
            float save=g.air;g.air=0;
            stage.Draw(g,1);g.air=save;
        }
        else {
            if(shot==1){
                H=centre+Vector2.right*(t>=.16f?.68f:-1.76f);
                Warn(0,centre+new Vector2(.1f,.12f),t/.65f);
                Put("Trail",H,.73f,t-.16f,1,0,.62f);
                Put("Sword",H,.92f,t-.16f);
                Contact("Touch",0,t-.16f);
                Put("SwordReturn",H,.86f,t-.4f);
                Contact("Touch",0,t-.4f);
                Put("Switch",H+Vector2.right*.35f,1,t-.55f);
                Put("Saber",H,.64f,t-.63f);
                Contact("Break",0,t-.65f);
            }
            if(shot==2){
                Warn(0,centre+new Vector2(-.64f,.01f),t/.8f);
                Warn(4,centre+new Vector2(-.44f,.14f),(t-.22f)/.94f);
                Warn(3,centre+new Vector2(1.72f,-.76f),(t-.38f)/.8f);
                Put("Landing",centre+new Vector2(-1.42f,-1.93f),.14f,t);
                Put("Gather",centre+new Vector2(.78f,.04f),.26f,t-.05f);
                Put("Saber",H,.61f,t-.42f);
                Contact("Touch",0,t-.42f);
                Contact("Break",2,t-.42f);
                Put("Palm",centre+new Vector2(-.64f,.01f),.29f,t-.8f,1.48f);
                Put("Hurt",centre,1.09f,t-.8f,1,0,1,true);
            }
            if(shot==3||shot==4){
                Put(shot==4?"Huifeng":"Reed",H,.47f,t-.1f);
                Put("Coda",H,mode==4?1.42f:2.77f,t-.33f,1,0,1,true);
                if(shot==4){
                    Warn(4,centre+new Vector2(-1.61f,.46f),t/.94f);
                    Put("Landing",centre+new Vector2(-1.21f,-1.9f),.125f,t);
                }
                Contact("Break",0,t-.12f);
                Contact("Break",1,t-.13f);
            }
            g.fight.hero=H;stage.Draw(g,1);
        }
        Composite(shot);
    }
    static void Grab(string name,bool jpg=false){
        cam.Render();
        Graphics.Blit(src,rt,cam.GetComponent<Lens>().wash);
        RenderTexture.active=rt;read.ReadPixels(new Rect(0,0,width,height),0,0);read.Apply(false);
        RenderTexture.active=null;
        File.WriteAllBytes(dir+name+(jpg?".jpg":".png"),jpg?read.EncodeToJPG(96):read.EncodeToPNG());
    }
    static void One(int id,float time,string name,int mode=0){
        Set(id==4?2:id); Sample(id,time,mode);Grab(name);
    }
    public static void RefreshOrder(){
        foreach(var d in Mount.All){
            string path=Mount.Root(d.name);
            var o=PrefabUtility.LoadPrefabContents(path);
            var sr=o.transform.Find("Ink").GetComponent<SpriteRenderer>();
            if(sr.sortingOrder!=d.order){
                sr.sortingOrder=d.order;
                PrefabUtility.SaveAsPrefabAsset(o,path);
            }
            PrefabUtility.UnloadPrefabContents(o);
        }
        AssetDatabase.SaveAssets();
        Check();
    }
    public static void Check(){
        Mount.Verify();
        Init(1920,1080);
        One(1,.19f,"Market");One(1,.19f,"MarketOff",1);
        One(1,.645f,"MarketSaber");
        One(0,.319f,"Roof");
        One(0,.666f,"Land");
        One(2,.47f,"DeckEarly",2);
        One(2,.47f,"Deck");
        One(2,.47f,"DeckNoLight",1);
        One(2,.47f,"DeckNoWarn",3);
        One(4,.23f,"River");One(1,.70f,"Broken");One(2,.17f,"Gather");
        One(4,.39f,"Coda");One(4,.39f,"CodaMatched",4);
        One(3,.23f,"Bank");
        Set(2);Sample(2,1.5f);Grab("Hold");
        Clear();Grab("Released");
        Debug.Log("Stage check completed");
    }
    public static void Plates(){
        Init(1280,720);
        foreach(int shot in new[]{1,2,4}){
            Set(shot==4?2:shot);
            var file=shot==1?"Arena":"Deck";
            var bg=new Texture2D(2,2,TextureFormat.RGBA32,false);
            bg.LoadImage(File.ReadAllBytes(file+".png"));
            var s=Sprite.Create(bg,new Rect(0,0,bg.width,bg.height),new Vector2(.5f,.5f),720/(cam.orthographicSize*2),0,SpriteMeshType.FullRect);
            var back=new GameObject("Plate",typeof(SpriteRenderer));
            var sr=back.GetComponent<SpriteRenderer>();sr.sprite=s;sr.sortingOrder=-1000;
            foreach(var a in GameObject.Find("FX_Check").GetComponentsInChildren<MeshRenderer>())a.enabled=false;
            for(int i=0;i<32;i++){
                Sample(shot,i/30f);
                var at=shot==1?new Vector3(15,2.05f,0):new Vector3(3,1.65f,-28);
                cam.transform.position=at-cam.transform.forward*54;
                back.transform.position=at+cam.transform.forward*32;
                back.transform.rotation=cam.transform.rotation;
                cam.Render();
                RenderTexture.active=src;read.ReadPixels(new Rect(0,0,width,height),0,0);read.Apply(false);
                RenderTexture.active=null;
                File.WriteAllBytes(dir+"Plates/"+shot+"_"+i.ToString("D2")+".png",read.EncodeToPNG());
            }
            Clear();
            Object.DestroyImmediate(back);Object.DestroyImmediate(s);Object.DestroyImmediate(bg);
        }
    }
    public static void Film(){
        Init(1280,720);
        Directory.CreateDirectory(dir+"Film");
        foreach(int shot in new[]{1,0,2,3,4}){
            Set(shot==4?2:shot);
            for(int i=0;i<32;i++){
                Sample(shot,i/30f);
                Grab("Film/"+shot+"_"+i.ToString("D2"),true);
            }
        }
        Clear();
    }
}
