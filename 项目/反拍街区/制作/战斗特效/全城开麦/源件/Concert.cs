#if UNITY_EDITOR
// A camera-only test harness for a self-contained physical copy. No campaign, HUD or input driver modifications.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Backbeat.Battle;
using Backbeat.Adventure;
public class Concert : MonoBehaviour
{
    static string Home=>Path.GetFullPath(Application.dataPath+"/../../");
    static string Out=>Home+"Review/";
    static bool Owned=>File.Exists(Home+"owner-BBFX-LIVE-01a27ce3");
    public static void Begin(){if(!Owned)throw new Exception("Isolated copy only");EditorApplication.isPlaying=true;}
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void Enter(){if(Owned&&Application.isBatchMode&&File.Exists(Home+"Concert"))new GameObject("Inspection camera").AddComponent<Concert>();}
    Camera lens;
    RenderTexture target;
    Texture2D photo;
    FileStream clip;
    StreamWriter log,frames,samples;
    StageView view;
    BattleRound round;
    Enemy e;
    int take=-1,f,t,limit;
    bool quick,dry;
    string nameKey;
    const int W=1280,H=720;
    string[] shots={"Early","Beat","Late","Charge","Perfect","Wall","Body","Return","Slide","Power","Rush","DriveO","MioO","MissO","MissU","Air","AirHeavy","Sweep","LJ","Rise","Hook","Cut","Anchor","Twin","Ring","Mute","Reverse","Follow","Edge","MissJ","DropHold","JJK","Tap","AirK","Charge31","Charge32","Charge44","Charge45","K15","K16","K28","K29","Mix","LowEscape","Dock","Theater","MissBatO","JumpCut","JumpWave","SkipHook","MioLeft","DriveLeft"};
    void Start(){
        try{
            Time.captureFramerate=60;
            var pairs=new[]{"Beat","Wall","Body","Return","Slide","Power","Rush","Sweep","MioO","Follow"};
            shots=shots.Concat(pairs.Select(s=>s+"_off")).ToArray();
            string mode=File.ReadAllText(Home+"Concert").Trim();
            quick=mode=="quick";dry=mode=="dry";
            lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
            transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
            lens.backgroundColor=new Color32(11,10,26,255);
            target=RenderTexture.GetTemporary(W,H,24);lens.targetTexture=target;
            photo=new Texture2D(W,H,TextureFormat.RGB24,false);
            log=new StreamWriter(Out+"Events.tsv");log.AutoFlush=true;
            frames=new StreamWriter(Out+"OnCamera.tsv");
            samples=new StreamWriter(Out+"Cels.tsv");
            samples.WriteLine("Take\tLocal\tKey\tX\tY\tW\tH\tFlip\tOrder\tCelX\tCelY\tAlpha");
            log.WriteLine("Take\tLocal\tWorld\tCue\tMove\tAge\tDisc\tFacing\tContact\tActor\tRole\tWall\tPerfectCharge");
            frames.WriteLine("Take\tLocal\tWorld\tMove\tAge\tCharging\tCount\tBeatReady\tBeatAge\tHero\tHeight\tEnemy\tZ\tPhase\tThreat\tFacing\tActive\tPose\tCrossPose\tStage");
            Setup();
        }catch(Exception error){Abort(error);}
    }
    Enemy Add(Role r,float x,float y=0,int wait=450)=>round.Spawn(r,340,x,y,wait);
    void Setup(){
        view?.Dispose();view=null;clip?.Close();clip=null;t=0;take++;
        if(take>=shots.Length){
            log.Close();frames.Close();samples.Close();lens.targetTexture=null;RenderTexture.ReleaseTemporary(target);
            Debug.Log("PLAY-PASS "+f);enabled=false;EditorApplication.Exit(0);return;
        }
        nameKey=shots[take];
        string k=nameKey.Split('_')[0];bool hazard=take>=20&&take<=26||k=="LowEscape"||k=="Dock"||k=="Theater"||k=="JumpCut"||k=="JumpWave"||k=="SkipHook";
        bool paired=k=="Anchor"||k=="Twin"||k=="Theater"||k=="Dock";
        limit=hazard?(k=="Reverse"?198:paired?210:109):k=="Charge"||k=="Wall"||k=="Body"||k=="Beat"?126:k=="Early"||k=="Late"||k=="MissJ"?74:102;
        if(k=="Hook"||k=="LowEscape"||k=="SkipHook")limit=139;
        var which=k=="Power"||k=="Rush"||k=="DriveO"||k=="MissO"||k=="DriveLeft"?Artist.Apai:Artist.Mio;
        var stage=new[]{Stage.Street,Stage.Alley,Stage.Roof,Stage.Platform,Stage.Radio}[Array.IndexOf(shots,k)%5];
        if(k=="Beat"||k=="Late"||k=="Early")stage=Stage.Street;
        if(k=="MissU"||k=="Perfect"||k=="Charge")stage=Stage.Platform;
        if(k=="DriveO"||k=="MissO")stage=Stage.Radio;
        if(k=="MissBatO")stage=Stage.Platform;
        if(hazard||k=="Mix"||k=="MioLeft"||k=="DriveLeft"){
            stage=k=="Hook"||k=="LowEscape"||k=="SkipHook"?Stage.Harbor:k=="Cut"||k=="JumpCut"?Stage.Overpass:
                k=="Anchor"?Stage.Rink:k=="Dock"?Stage.Dock:k=="Twin"?Stage.Mirror:k=="Theater"||k=="JumpWave"?Stage.Theater:
                k=="Mix"||k=="MioLeft"||k=="DriveLeft"?Stage.Plaza:Stage.Summit;
        }
        var tour=Backbeat.Config.GameConfig.Tour;
        var stop=tour.Stops[(int)stage];
        var enc=stage<=Stage.Radio?Encounter.Draw(stage,new System.Random(644)):
            Encounter.DrawTour(stop,new System.Random(644),11+(stop.Step-5)*3,tour);
        enc.Progress?.Open();
        Vinyl records=0;
        switch(k){
            case "Beat":records=Vinyl.Retune|Vinyl.Sustain;break;
            case "Wall": records=Vinyl.Soundboard;break;
            case "Body": records=Vinyl.Barricade;break;
            case "Return":records=Vinyl.LowCut|Vinyl.ReturnTicket;break;
            case "Mix":records=Vinyl.EncoreShow|Vinyl.Afterglow|Vinyl.Barricade;break;
            case "Slide":records=Vinyl.SlideBase;break;
            case "Power":records=Vinyl.Overload;break;
            case "Rush":records=Vinyl.Breakwater;break;
            case "MioO":records=Vinyl.Afterglow;break;
            case "Follow":records=Vinyl.EncoreShow;break;
            case "Sweep":records=Vinyl.Amplifier;break;
        }
        var fm=new FinalMeter{Value=k=="Sweep"?0:100};
        if(nameKey.EndsWith("_off"))records=Vinyl.None;
        round=new BattleRound(enc,RecordStats.BaseHp,records,which,fm);
        if(round.Walking||round.Center!=0)throw new Exception("Test gate must be closed at world zero");
        ((List<Enemy>)round.Enemies).Clear();
        float x=hazard?2.35f:0;
        float hero=hazard?-2.4f:-1.98f;
        if(k=="Wall"){hero=3.14f;x=5.26f;}
        if(k=="Edge"){hero=-3.14f;x=-5.26f;round.Hero.Face=-1;}
        if(k=="MissU"||k=="MissO"||k=="MissJ"||k=="MissBatO")x=5.78f;
        if(k=="MioLeft"||k=="DriveLeft"){hero=1.98f;round.Hero.Face=-1;}
        if(k=="Slide"||k=="Rush"||k=="LJ"||k=="Rise")x=1.34f;
        if(k=="Air"||k=="AirHeavy"||k=="AirK")x=-.62f;
        if(k=="Ring"){hero=-1.2f;x=1.73f;}
        round.Hero.Pos=new Vector2(hero,0);
        var role=k=="Hook"||k=="LowEscape"||k=="SkipHook"?Role.Hooker:k=="Cut"||k=="JumpCut"?Role.Cutter:k=="Anchor"||k=="Dock"?Role.Anchor:k=="Twin"||k=="Theater"||k=="JumpWave"?Role.Twin:hazard?Role.Zero:
            k=="DropHold"?Role.Bass:Role.Skater;
        e=Add(role,x,0,hazard?4:500);
        if(k=="Mix"){Add(Role.Skater,.08f,.61f);Add(Role.Cutter,3.7f,-1,6);}
        if(k=="Return")Add(Role.Skater,-.21f,1.63f);
        if(k=="Body")Add(Role.Skater,3.58f);
        if(k=="Beat")Add(Role.Skater,.42f,1.44f);
        if(k=="Mute")e.Sequence=1;
        if(k=="Reverse")e.Sequence=2;
        if(paired||k=="Reverse")e.Hp=159;
        if(k=="DropHold"){e.Phase=Phase.Guard;e.Duration=235;}
        if(!quick)view=new StageView();
        round.Sounded+=b=>{
            log.WriteLine($"{nameKey}\t{t}\t{round.Frame}\t{b.Kind}\t{b.Move}\t{round.Hero.Age}\t{b.Record}\t{b.Direction}\t{b.Contact:F2}\t{b.At:F2}\t{b.Actor.Role}\t{b.Wall}\t{b.PerfectCharge}");
            view?.Play(b,round);
        };
        if(!quick&&!dry)clip=File.Create(Out+nameKey+".rgb");
    }
    Button InputAt(int tick){
        int a=tick-10;
        switch(nameKey){
            case "K15":case "K16":case "K28":case "K29":
                return a==0?Button.Punch:a==int.Parse(nameKey.Substring(1))+2?Button.Kick:Button.None;
            case "Charge31":case "Charge32":case "Charge44":case "Charge45":
                round.SetHeavyHeld(a>=0&&a<int.Parse(nameKey.Substring(6))+1);return a==0?Button.Heavy:Button.None;
            case "Tap":return a==0?Button.Heavy:Button.None;
            case "AirK":return a==0?Button.Jump:a==16?Button.Kick:Button.None;
            case "JJK":return a==0||a==13?Button.Punch:a==26?Button.Kick:Button.None;
            case "MissJ":case "Late":return a==0?Button.Punch:Button.None;
            case "Early":return a==0?Button.Punch:a==14?Button.Kick:Button.None;
            case "Beat":return a==0?Button.Punch:a==22?Button.Kick:a==37?Button.Heavy:Button.None;
            case "DropHold":case "Sweep":return a==0?Button.Kick:a==15?Button.Punch:a==30?Button.Kick:Button.None;
            case "Air":case "AirHeavy":return a==0?Button.Jump:a==4?Button.Punch:a==16?Button.Punch:a==30?(nameKey=="Air"?Button.Kick:Button.Heavy):Button.None;
            case "LJ":case "Rise":return a==0?Button.Slide:a==4?(nameKey=="LJ"?Button.Punch:Button.Kick):a==25&&nameKey=="LJ"?Button.Kick:Button.None;
            case "Return":return a==0?Button.Punch:a==10?Button.Echo:Button.None;
            case "Rush":case "Slide":return a==0?Button.Slide:a==4?Button.Heavy:Button.None;
            case "Charge":case "Perfect":case "Wall":case "Body":case "MissU":case "Power":case "Edge":
                round.SetHeavyHeld(a>=0&&a<(nameKey=="Charge"?51:36));return a==0?Button.Heavy:Button.None;
            case "MioLeft":case "DriveLeft":case "MissBatO":case "Mix":case "MioO":case "DriveO":case "MissO":case "Follow":return a==0?Button.Ultimate:a==55&&nameKey=="Follow"?Button.Jump:Button.None;
            case "JumpCut":case "JumpWave":case "SkipHook":
            case "Ring":return tick==48?Button.Jump:Button.None;
        }
        return Button.None;
    }
    void Update(){
        try{
            var group=nameKey;
            nameKey=group.Split('_')[0];
            var key=InputAt(t);
            nameKey=group;
            var dir=key==Button.Slide?Vector2.right:(nameKey=="Cut"||nameKey=="LowEscape")&&t>=26&&t<45?Vector2.up:Vector2.zero;
            round.Tick(dir,key);
            view?.Render(round,0);
            var all=quick?new SpriteRenderer[0]:GameObject.FindObjectsOfType<SpriteRenderer>().Where(x=>x.enabled&&x.sprite).ToArray();
            var fx=all.Where(x=>x.GetComponent<Animation>()).Select(x=>x.name.Replace("(Clone)","")).OrderBy(x=>x);
            var block=new MaterialPropertyBlock();
            foreach(var image in all){
                if(!image.GetComponent<Animation>())continue;
                var pos=image.transform.position;var extent=image.bounds.size;
                image.GetPropertyBlock(block);
                samples.WriteLine($"{nameKey}\t{t}\t{image.name.Replace("(Clone)","")}\t{pos.x:F3}\t{pos.y:F3}\t{extent.x:F3}\t{extent.y:F3}\t{image.flipX}\t{image.sortingOrder}\t{block.GetFloat("_CelX"):F5}\t{block.GetFloat("_CelY"):F5}\t{block.GetFloat("_Exposure"):F2}");
            }
            var hero=round.Hero;
            var artists=all.Where(x=>x.name==hero.Artist+"(Clone)"&&x.transform.parent.name=="Dancer");
            var body=artists.FirstOrDefault(x=>x.sharedMaterial.name!="Echo");
            var mirror=artists.FirstOrDefault(x=>x.sharedMaterial.name=="Echo");
            frames.WriteLine($"{nameKey}\t{t}\t{round.Frame}\t{hero.Move}\t{hero.Age}\t{round.Charging}\t{round.ChargeFrames}\t{round.BeatReady}\t{round.BeatAge}\t{hero.Pos:F2}\t{hero.Z:F2}\t{e.Pos:F2}\t{e.Z:F2}\t{e.Phase}\t{e.Threat}\t{e.Face}\t{string.Join(",",fx)}\t{(body?body.sprite.name:"-")}\t{(mirror?mirror.sprite.name:"-")}\t{round.Encounter.Stage}");
            if(clip!=null){
                lens.Render();RenderTexture.active=target;photo.ReadPixels(new Rect(0,0,W,H),0,0);photo.Apply();
                RenderTexture.active=null;var b=photo.GetRawTextureData();clip.Write(b,0,b.Length);
            }
            f++;t++;if(t>=limit)Setup();
        }catch(Exception error){Abort(error);}
    }
    void Abort(Exception error){Debug.LogException(error);log?.Close();frames?.Close();samples?.Close();clip?.Close();enabled=false;EditorApplication.Exit(3);}
}
#endif
