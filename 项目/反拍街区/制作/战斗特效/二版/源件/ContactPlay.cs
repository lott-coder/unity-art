#if UNITY_EDITOR
// Stand-alone batch camera and fixed-input tests. This fixture lives outside the game.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Backbeat.Battle;
using Backbeat.Adventure;
public class ContactPlay : MonoBehaviour
{
    static string Home => Path.GetFullPath(Application.dataPath+"/../../");
    static string Folder => Home+(File.Exists(Home+"Compare")?"Matched/":"Review/");
    static bool Owned => File.Exists(Home+"owner-BBFX-R2-01a27ce3");
    public static void Begin()
    {
        if(!Owned)throw new Exception("Private copy only");
        EditorApplication.isPlaying=true;
    }
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void Enter()
    {
        if (Owned && Application.isBatchMode && File.Exists(Home+"PlayBoard"))
            new GameObject("Test camera").AddComponent<ContactPlay>();
    }
    Camera lens;
    RenderTexture target;
    Texture2D photo;
    FileStream output;
    StreamWriter audit,records;
    StageView view;
    BattleRound round;
    Enemy foe;
    int frame,t,shot=-1,step,prev,outro;
    bool test,control;
    const int W=1280,H=720;
    string[] scene={"Hammer","Scoop","AirHammer","Guard","Echo","Pitch","Float","Twister","Sync","Miss","Armor","Brawl",
                    "Sample","Cross","Refund","SideKick","Interrupt","Finish","Grounded","Left","PitchOnly","SpringOnly","FinalHit"};
    string[] input={"JJULJJ","LKSJU","SJU","KJK","JJIJ","JJKSJJK","JJKSJJLL","JKK","LU","U","U","JJU",
                    "JJIJ","JJIJ","JJIJ","KJK","J","U","JJK","U","JJKSJJK","JJKSJJK","U"};
    int[] duration={133,100,90,105,113,178,133,119,115,68,72,107,93,93,93,97,58,77,84,80,110,178,87};
    Vinyl[] mix={0,0,0,Vinyl.Distortion,Vinyl.DoubleSample|Vinyl.CrossTrack|Vinyl.Rewind,Vinyl.PitchUp|Vinyl.Springboard,Vinyl.Float,Vinyl.VinylTwister,Vinyl.Syncopation,0,0,0,
                 Vinyl.DoubleSample,Vinyl.CrossTrack,Vinyl.Rewind,0,0,0,0,0,Vinyl.PitchUp,Vinyl.Springboard,0};
    string Title=>scene[shot]+(control?"_off":"");
    void Start()
    {
        try{
            Time.captureFramerate=60;
            test=File.Exists(Home+"quick");
            lens=gameObject.AddComponent<Camera>();lens.enabled=false;
            lens.orthographic=true;lens.orthographicSize=5;
            transform.position=new Vector3(0,0,-10);
            lens.clearFlags=CameraClearFlags.SolidColor;lens.backgroundColor=new Color32(13,11,28,255);
            target=RenderTexture.GetTemporary(W,H,24);
            lens.targetTexture=target;
            photo=new Texture2D(W,H,TextureFormat.RGB24,false);
            audit=new StreamWriter(Folder+"Events.tsv");audit.AutoFlush=true;
            records=new StreamWriter(Folder+"OnCamera.tsv");
            audit.WriteLine("Frame\tTake\tLocal\tBattle\tCue\tMove\tDisc\tShadow\tDirection\tContact\tHero\tFoe");
            records.WriteLine("Frame\tTake\tLocal\tVisible\tHeroPose");
            Setup();
        }catch(Exception e){Debug.LogException(e);EditorApplication.Exit(3);}
    }
    Enemy Add(Role type,float x,float y=0,int wait=400)
        =>round.Spawn(type,330,x,y,wait);
    void Setup()
    {
        if(shot>=0){view.Dispose();output?.Close();}
        if(shot>=0 && shot<12 && mix[shot]!=0 && !control)control=true;
        else {shot++; control=false;}
        t=step=outro=0;prev=-500;
        if(shot==scene.Length)
        {
            audit.Close();records.Close();lens.targetTexture=null;RenderTexture.ReleaseTemporary(target);
            Debug.Log("R2-PLAY-OK "+frame);
            enabled=false;EditorApplication.Exit(0);return;
        }
        int group=shot>=12 && shot<=14?4:shot>=20?5:shot;
        var stage=new[]{Stage.Street,Stage.Alley,Stage.Roof,Stage.Platform,Stage.Radio}[group%5];
        var enc=Encounter.Draw(stage,new System.Random(644));
        round=new BattleRound(enc,140,control?Vinyl.None:mix[shot]);
        ((List<Enemy>)round.Enemies).Clear();
        round.Hero.Pos=new Vector2(shot==8?-2.7f:-1.58f,0);
        float x=shot==1?1.27f:shot==8?-1.25f:shot==9?3.62f:shot==2?-.47f:-.13f;
        foe=Add(shot==3?Role.Bass:shot==10?Role.Drop:Role.Skater,x,0,shot==8||shot==16?0:500);
        if(shot==3){foe.Phase=Phase.Guard;foe.Duration=141;Add(Role.Skater,2.67f,.29f);}
        if(group==4)Add(Role.Skater,-.13f,1.6f);
        if(shot==7)Add(Role.Skater,-3.2f,.84f);
        if(shot==8)Add(Role.Skater,1.44f);
        if(shot==11){Add(Role.Skater,.01f,.59f);Add(Role.Treble,5.6f,1.89f,5);Add(Role.Bass,2.56f,-1.7f);}
        if(shot==17 || shot==22)foe.Hp=15;
        if(shot==17)Add(Role.Bass,4.77f,-1.32f);
        if(shot==18)foe.LaunchLocked=true;
        if(shot==19){round.Hero.Pos=new Vector2(1.58f,0);round.Hero.Face=-1;foe.Face=1;}
        view=new StageView();
        round.Sounded+=b=>{
            audit.WriteLine($"{frame}\t{Title}\t{t}\t{round.Frame}\t{b.Kind}\t{b.Move}\t{b.Record}\t{b.Shadow}\t{b.Direction}\t{b.Contact:F2}\t{round.Hero.Pos:F2}\t{foe.Pos:F2}");
            view.Play(b,round);
        };
        if(!test)output=File.Create(Folder+Title+".rgb");
    }
    Button Press()
    {
        if(shot==8)return t==29?Button.Slide:t==59?Button.Heavy:Button.None;
        var keys=input[shot].Replace(" ","");
        if(step>=keys.Length || t<12 || round.Freeze>0)return Button.None;
        var h=round.Hero;
        char c=keys[step];
        if(shot==2 && step==1 && t<15)return Button.None;
        if(shot==2 && step==2 && t<28)return Button.None;
        if(shot==6 && step==7 && t-prev<11)return Button.None;
        if(h.SlideTicks>0 && (c=='J'||c=='K') && h.SlideTicks>12)return Button.None;
        if(h.Move!=Move.None){
            if(!h.CanChain || h.Age<Step.For(h.Move).Strike)return Button.None;
            if(c!='I' && c!='S' && c!='L' && h.Age+1<Step.For(h.Move).Link)return Button.None;
        }
        if((shot==5||shot>=20) && step==5 && t-prev<12)return Button.None;
        prev=t;step++;
        switch(c){
            case 'J':return Button.Punch;
            case 'K':return Button.Kick;
            case 'U':return Button.Heavy;
            case 'S':return Button.Jump;
            case 'I':return Button.Echo;
            case 'L':return Button.Slide;
        }
        return Button.None;
    }
    void Update()
    {
        try
        {
            var b=Press();
            var dir=b==Button.Slide?(shot==6 && step==8?Vector2.left:Vector2.right):Vector2.zero;
            if(round.Result==Result.Playing)round.Tick(dir,b);
            else outro++;
            view.Render(round,outro);
            var sprites=GameObject.FindObjectsOfType<SpriteRenderer>().Where(x=>x.enabled&&x.sprite);
            var fx=sprites.Where(x=>x.GetComponent<Animation>()).Select(x=>x.name.Replace("(Clone)","")).OrderBy(n=>n);
            var body=sprites.FirstOrDefault(x=>x.name.StartsWith("Apai"));
            records.WriteLine($"{frame}\t{Title}\t{t}\t{string.Join(',',fx)}\t{(body?body.sprite.name:"-")}");
            if(!test){
                lens.Render();RenderTexture.active=target;
                photo.ReadPixels(new Rect(0,0,W,H),0,0);photo.Apply();
                RenderTexture.active=null;
                var bytes=photo.GetRawTextureData();
                output.Write(bytes,0,bytes.Length);
            }
            frame++;t++;
            if(t==duration[shot])Setup();
        }
        catch(Exception e){Debug.LogException(e);output?.Close();audit?.Close();records?.Close();EditorApplication.Exit(4);}
    }
}
#endif
