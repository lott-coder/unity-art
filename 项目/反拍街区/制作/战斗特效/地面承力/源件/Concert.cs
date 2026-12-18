#if UNITY_EDITOR
// BACKBEAT isolated verification. The fixed starts mirror the character artist's HoldTake.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using Backbeat.Battle;
using Backbeat.Adventure;

public sealed class Concert : MonoBehaviour {
    static string home=>Path.GetFullPath(Path.Combine(Application.dataPath,".."));
    static string dest=>Path.Combine(home,"..","Review");
    static bool Owned=>File.Exists(home+"/../owner-BBFX-O8-01a27ce3") && File.ReadAllText(home+"/../owner-BBFX-O8-01a27ce3").Trim()==home;
    public static void Begin(){if(!Owned)throw new Exception();EditorApplication.isPlaying=true;}
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void Once(){if(Owned&&Application.isBatchMode&&File.Exists(home+"/../Concert"))new GameObject("Shooting").AddComponent<Concert>();}
    Camera lens; RenderTexture target; Texture2D photo,matte; StreamWriter log,events,images;
    FileStream movie;
    StageView view; BattleRound round; Enemy foe;
    string[] takes={"ApaiPrism","MioPrism","ApaiMiddle","MioMiddle","ApaiEarly","MioEarly","ApaiSurge","MioSurge","ApaiLeft","MioLeft","ApaiHold","MioHold","ApaiSilence","MioSilence","ApaiCrown","MioCrown","ApaiMiss","MioMiss","ApaiRise","MioRise","ApaiLand","MioLand","ApaiReturn","MioReturn","ApaiLock","MioLock","ApaiLockLeft","MioLockLeft"};
    int ix=-1,f,total;string take;bool mio,low1,low2;string branch;
    string cues="";bool finale,crown,trial,native,contact;
    Effects layer;
    bool change=>take.EndsWith("Rise")||take.EndsWith("Land");
    string original=>mio?"MioSuper":"BeatSuper";
    string CoreName=>mio?"BatO":"DriveO";
    void Start(){
        try{
            string mode=File.ReadAllText(home+"/../Concert").Trim();
            trial=mode=="trial";native=mode=="native";
            Time.captureFramerate=60;
            lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
            transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
            target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32);lens.targetTexture=target;
            photo=new Texture2D(1280,720,TextureFormat.RGB24,false);
            layer=new Effects(transform);
            log=new StreamWriter(dest+"/OnCamera.tsv");
            log.WriteLine("Take\tF\tWorld\tAge\tActive\tActorX\tFace\tX\tY\tZ\tVz\tHp\tPoise\tBroken\tCues\tBody\tEchoAge\tEcho\tFoe\tBranch\tChosen\tBed\tCamX\tHold");
            events=new StreamWriter(dest+"/Events.tsv");
            events.WriteLine("Take\tF\tAge\tCue\tMove\tDir\tAt\tHeightBefore\tCx\tCz\tZAfter\tVzAfter\tHp\tBroken");
            images=new StreamWriter(dest+"/Cels.tsv");
            images.WriteLine("Take\tF\tAge\tKey\tX\tY\tFlip\tOrder\tCelX\tCelY\tAlpha");
            Next();
        }catch(Exception ex){Fail(ex);}
    }
    void Next(){
        view?.Dispose();view=null;movie?.Close();movie=null;
        if(++ix==(trial?6:takes.Length)){
            events.Close();images.Close();log.Close();RenderTexture.ReleaseTemporary(target);
            Debug.Log("O8-PLAY-PASS "+total+" native="+native+" trial="+trial);
            enabled=false;EditorApplication.Exit(0);return;
        }
        take=takes[ix];mio=take.StartsWith("Mio");low1=low2=false;branch="";f=0;
        crown=take.EndsWith("Crown");finale=crown||take.EndsWith("Silence");
        var stage=finale?Stage.Summit:take.Contains("Surge")?Stage.Sluice:Stage.Spire;
        var tour=Backbeat.Config.GameConfig.Tour;
        var enc=Encounter.DrawTour(tour.Stops[(int)stage],new System.Random(434),finale?21:17,tour);
        var road=enc.Progress;road.Open();
        if(finale)for(int n=0;n<2;n++)if(!road.TryEngage(road.Current.TriggerX)||!road.TryClear(road.Current,0))throw new Exception("opening");
        round=new BattleRound(enc,RecordStats.BaseHp,Vinyl.None,mio?Artist.Mio:Artist.Apai,new FinalMeter{Value=100});
        var h=round.Hero;
        if(finale){
            h.Pos=new Vector2(60.4f,0);
            round.Tick(Vector2.zero,Button.None);round.Tick(Vector2.zero,Button.None);
            foe=round.Enemies.Single();
            if(foe.Role!=Role.Zero||foe.Form!=ZeroForm.Silence)throw new Exception("zero entry");
            if(crown){
                foe.Pos=new Vector2(65.2f,0);h.Pos=new Vector2(63.85f,0);
                foe.Wait=110;foe.Hp=2;foe.Face=-1;h.Face=1;
                for(int n=2;n<145&&round.FinalForm!=ZeroForm.Crown;n++)round.Tick(Vector2.zero,n==10?Button.Punch:Button.None);
                foe=round.Enemies.Single();
                if(foe.Form!=ZeroForm.Crown)throw new Exception("crown entry");
            }
        } else foe=round.Enemies[0];
        foe.Wait=6;foe.Pos=new Vector2(2.32f,0);h.Pos=new Vector2(.65f,0);foe.Sequence=1;
        if(finale){foe.Pos=new Vector2(65.2f,0);h.Pos=new Vector2(63.53f,0);foe.Face=-1;h.Face=1;foe.Wait=20;foe.Sequence=0;}
        if(take.EndsWith("Early"))foe.Poise=1;
        if(take.EndsWith("Middle"))foe.Poise=32;
        if(take.EndsWith("Hold"))foe.Poise=240;
        if(take.EndsWith("Left")){foe.Pos=-foe.Pos;h.Pos=-h.Pos;foe.Face=1;h.Face=-1;}

        if(take.EndsWith("Miss")){h.Pos=new Vector2(-5,0);foe.Wait=150;}
        if(take.EndsWith("Return")){foe.Poise=1;foe.Pos=-foe.Pos;h.Pos=-h.Pos;foe.Face=1;h.Face=-1;}
        if(take.EndsWith("Land"))foe.Poise=1;
        if(take.Contains("Lock")){foe.Poise=1;foe.LaunchLocked=true;}
        view=new StageView();
        round.Sounded+=ev=>{
            cues+=ev.Kind+"."+ev.Move+",";
            if(ev.Actor==foe&&Step.IsUltimate(ev.Move))contact=true;
            events.WriteLine(string.Join("\t",take,f,h.Age,ev.Kind,ev.Move,ev.Direction,ev.At.x,ev.Height,ev.Contact.x,ev.Contact.z,foe.Z,foe.Vz,foe.Hp,foe.Broken));
            view.Play(ev,round);
        };
        movie=File.Create(Path.Combine(dest,take+".rgb"));
    }
    void Sample(SpriteRenderer sr,string key,int age){
        if(native||key=="")return;
        string path="Backbeat/Hero/"+(mio?"MioMotion/":"Motion/")+key;
        var clip=Resources.Load<AnimationClip>(path);
        if(!clip)throw new Exception(path);
        clip.SampleAnimation(sr.gameObject,age*(1f/60f));
    }

    void Snap(string name=null){
        lens.Render();RenderTexture.active=target;
        photo.ReadPixels(new Rect(0,0,1280,720),0,0);photo.Apply();RenderTexture.active=null;
        if(name!=null)File.WriteAllBytes(Path.Combine(dest,take+"_"+name+"_"+f+".png"),photo.EncodeToPNG());
        else {var raw=photo.GetRawTextureData();movie.Write(raw,0,raw.Length);}
    }
    SpriteRenderer[] Actors()=>GameObject.FindObjectsOfType<SpriteRenderer>().Where(x=>x.enabled&&x.sprite).ToArray();
    static string Key(SpriteRenderer x)=>x.name.Replace("(Clone)","");
    void Update(){
        try{
            cues="";contact=false;
            round.Tick(Vector2.zero,f==20?Button.Ultimate:Button.None);
            transform.position=new Vector3(finale?round.CameraX:0,0,-10);
            view.Render(round,0);
            var h=round.Hero;int age=h.Age;
            layer.Begin(round.Frame);layer.End();
            var actors=Actors();
            var sr=actors.First(x=>x.name==h.Artist+"(Clone)"&&x.sharedMaterial.name!="Echo");
            var ec=actors.FirstOrDefault(x=>x.name=="Apai(Clone)"&&x.sharedMaterial.name=="Echo");
            var ant=actors.First(x=>x.name==(crown?"ZeroCrown":foe.Role.ToString())+"(Clone)");
            var bed=actors.FirstOrDefault(x=>Key(x)==original && x.transform.parent!=transform);
            if(contact && age==8)low1=low2=foe.Z<.03f&&foe.Vz<.01f;
            if(contact && age==24)low2=change?!low1:foe.Z<.18f&&foe.Vz<.01f;
            branch=!round.UltimateActive?"":low1?(low2?"UltimateGround":"UltimateRise"):(low2?"UltimateLand":"");
            Sample(sr,branch,age);
            if(ec&&low1)Sample(ec,"UltimateEchoGround",round.UltimateEchoAge);
            bool low=round.UltimateActive && (age<38?low1:low2);
            if(!native && round.UltimateActive && bed && (contact || (ix<2 && (age==21||age==27||age==41||age==47)))){
                Snap("orig");bed.enabled=false;Snap("clear");
                if(contact){
                    var kernels=actors.Where(x=>Key(x).StartsWith(CoreName)||Key(x)=="Armored"||Key(x)=="Break").ToArray();
                    foreach(var x in kernels)x.enabled=false;
                    Snap("pose");
                    foreach(var x in kernels)x.enabled=true;
                }
                bed.enabled=true;
                if(low && age>=18){
                    var save=bed.transform.position;
                    bool mid=age<38;
                    bed.transform.position+=new Vector3((mid?1.53f:1.35f)*h.Face,mid?-1.13f:mio?-1.0f:-1.57f);
                    Snap("shift");bed.transform.position=save;
                }
            }
            if(!native && !trial && low && age>=18){
                if(!bed)throw new Exception("Missing original");
                bed.enabled=false;
                if(!change && contact){
                    // Apply the proposed local mounting only to the art QA copy. Keep shared Armor/Break and all high takes intact.
                    foreach(var x in actors.Where(x=>Key(x)==CoreName+(age==24?"2":"3"))){
                        float dir=x.flipX?-1f:1f;
                        var delta=age==24 ? new Vector3((mio?-.08f:-.20f)*dir,mio?-.96f:-.68f) : new Vector3(.2f*dir,-.31f);
                        x.transform.position+=delta;
                    }
                }
                layer.Show(original+"Ground",bed.transform.position,bed.sortingOrder,h.Face,(float)age/60);
            }
            layer.End();
            var visible=Actors().Where(x=>Key(x).Contains("Super")||Key(x).StartsWith(CoreName)||Key(x)=="Armored"||Key(x)=="Break").ToArray();
            var seen=string.Join(",",visible.Where(x=>Key(x).Contains("Super")).Select(Key));
            foreach(var x in visible){
                var block=new MaterialPropertyBlock();x.GetPropertyBlock(block);
                images.WriteLine(string.Join("\t",take,f,age,Key(x),x.transform.position.x,x.transform.position.y,x.flipX,x.sortingOrder,block.GetFloat("_CelX"),block.GetFloat("_CelY"),block.GetFloat("_Exposure")));
            }
            log.WriteLine(string.Join("\t",take,f,round.Frame,age,round.UltimateActive,h.Pos.x,h.Face,foe.Pos.x,foe.Pos.y,foe.Z,foe.Vz,foe.Hp,foe.Poise,foe.Broken,cues,sr.sprite.name,ec?round.UltimateEchoAge:-1,ec?ec.sprite.name:"-",ant.sprite.name,branch,low,seen,transform.position.x,h.Held(round.Frame)));
            Snap();total++;
            if(++f>=99)Next();
        }catch(Exception ex){Fail(ex);}
    }
    void Fail(Exception ex){Debug.LogException(ex);log?.Close();movie?.Close();events?.Close();images?.Close();enabled=false;EditorApplication.Exit(3);}
}
#endif

