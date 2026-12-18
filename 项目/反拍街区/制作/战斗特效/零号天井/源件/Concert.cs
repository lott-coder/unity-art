#if UNITY_EDITOR
// Dedicated art QA copy. No effects are injected, only StageView reads the battle events.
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
    static bool Owned=>File.Exists(Home+"owner-BBFX-Z7-01a27ce3");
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
    int take=-1,f,t,limit,outro,formAge;
    bool quick,dry;
    string key;
    const int W=1280,H=720;
    string[] shots={"Entry","Shift","Mirror","Stand","HighJump","MissJump","EarlyJump","EdgeL","EdgeR","Inside","Outside","Exact","Break","CrashBreak","Win","Combo","Ring","Cut","Rush","CrownCut","CrownRush","Pause","Punish","FinalMio","Encore","Approach","Rear","Front","LeftShift"};
    bool first=>key=="Ring"||key=="Cut"||key=="Rush";
    bool mirrored=>key=="Rear"||key=="Mirror"||key=="EdgeR"||key=="FinalMio";
    void Start(){
        try{
            Time.captureFramerate=60;
            string mode=File.ReadAllText(Home+"Concert").Trim();
            quick=mode=="quick";dry=mode=="dry";
            lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
            transform.position=new Vector3(64,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
            lens.backgroundColor=new Color32(11,10,26,255);
            target=RenderTexture.GetTemporary(W,H,24);lens.targetTexture=target;
            photo=new Texture2D(W,H,TextureFormat.RGB24,false);
            log=new StreamWriter(Out+"Events.tsv");log.AutoFlush=true;
            frames=new StreamWriter(Out+"OnCamera.tsv");
            samples=new StreamWriter(Out+"Cels.tsv");
            samples.WriteLine("Take\tLocal\tKey\tX\tY\tW\tH\tFlip\tOrder\tCelX\tCelY\tAlpha\tMinX\tMinY\tMaxX\tMaxY");
            log.WriteLine("Take\tLocal\tWorld\tCue\tThreat\tMove\tRole\tForm\tLockX\tLine\tSecond\tHeroHp\tBossHp\tPoise");
            frames.WriteLine("Take\tLocal\tWorld\tMove\tAge\tHeroX\tHeroY\tZ\tHeroHp\tBoss\tX\tY\tHeight\tHp\tPoise\tPhase\tThreat\tClock\tDuration\tSecond\tOriginX\tMarkX\tLine\tForm\tShift\tCenter\tCamera\tActive\tPose\tBossPose\tStage\tOutro\tResult\tScore\tEnergy\tSuper\tPaused");
            Setup();
        }catch(Exception error){Abort(error);}
    }
    void Setup(){
        view?.Dispose();view=null;
        clip?.Close();clip=null;t=0;take++;outro=0;formAge=-1;
        if(take>=shots.Length){
            log.Close();frames.Close();samples.Close();lens.targetTexture=null;RenderTexture.ReleaseTemporary(target);
            Debug.Log("Z7-PLAY-PASS "+f);enabled=false;EditorApplication.Exit(0);return;
        }
        key=shots[take];
        var tour=Backbeat.Config.GameConfig.Tour;
        var enc=Encounter.DrawTour(tour.Stops[12],new System.Random(434),21,tour);
        var road=enc.Progress;road.Open();
        for(int i=0;i<2;i++)if(!road.TryEngage(road.Current.TriggerX)||!road.TryClear(road.Current,0))throw new Exception("prelude");
        if(!road.IsLast||road.Current.CenterX!=64||road.Current.Number!=23)throw new Exception("court");
        var artist=key=="Rear"||key=="HighJump"||key=="Mirror"||key=="FinalMio"||key=="Combo"||key=="EdgeR"?Artist.Mio:Artist.Apai;
        round=new BattleRound(enc,116,Vinyl.None,artist,new FinalMeter{Value=100});
        var h=round.Hero;
        h.Pos=new Vector2(key=="Approach"?57.4f:60.4f,0);
        e=round.Approaching.Single();
        if(e.Role!=Role.Zero||e.MaxHp!=520||e.MaxPoise!=135)throw new Exception("wrong form");
        limit=key=="Encore"?466:key=="Approach"?137:key=="Entry"?166:first?212:key=="Win"||key=="FinalMio"?335:key.StartsWith("Crown")?315:
            key=="Break"?177:key=="Inside"||key=="Outside"||key=="Exact"?190:key=="Pause"?184:287;
        if(!quick){
            foreach(var k in new[]{"Streets/ZeroCourt","Streets/ZeroRift","Streets/ZeroCourtLive","Enemies/Zero","Enemies/ZeroCrown"})
                if(!Resources.Load<GameObject>("Backbeat/"+k))throw new Exception("Missing "+k);
            if(!Resources.Load<AnimationClip>("Backbeat/Enemies/Motion/Zero_ZeroShift"))throw new Exception("Missing shift");
            view=new StageView();
        }
        round.Sounded+=b=>{
            var foe=round.Enemies.FirstOrDefault()??e;
            log.WriteLine($"{key}\t{t}\t{round.Frame}\t{b.Kind}\t{b.Hazard}\t{b.Move}\t{b.Actor.Role}\t{b.Form}\t{b.Lock.x:F4}\t{b.Lock.y:F4}\t{b.Second}\t{round.Hero.Hp}\t{foe.Hp}\t{foe.Poise}");
            view?.Play(b,round);
        };
        if(!quick&&!dry)clip=File.Create(Out+key+".rgb");
    }
    Button InputAt(out Vector2 d){
        d=Vector2.zero;
        var h=round.Hero;
        if(key=="Entry")return Button.None;
        if(key=="Approach"){if(t>=24&&round.Walking)d=Vector2.right;return Button.None;}
        if(t==2){
            float boss=key=="LeftShift"?57.47f:key=="EdgeL"?58.05f:key=="EdgeR"?69.95f:65.2f;
            float y=mirrored?-.84f:.84f;
            h.Pos=new Vector2(boss+(mirrored?1.35f:-1.35f),y);
            e.Pos=new Vector2(boss,y);e.Face=mirrored?1:-1;h.Face=-e.Face;
            e.Wait=first||key=="Shift"?4:110;
            if(!first)e.Hp=2;
            else {e.Sequence=key=="Ring"?0:key=="Cut"?1:2;e.Hp=245;}
        }
        if(first)return Button.None;
        if(t==10)return Button.Punch;
        if(round.ChangingZeroForm)return t%10==0?Button.Heavy:Button.None;
        if(round.FinalForm!=ZeroForm.Crown)return Button.None;
        formAge++;
        if(formAge==0){
            if(key=="CrownCut")e.Sequence=1;
            if(key=="CrownRush")e.Sequence=2;
            if(key=="Break"||key=="CrashBreak")e.Poise=1;
            if(key=="Win"||key=="FinalMio")e.Hp=2;
        }
        if(key=="CrownCut"||key=="CrownRush")return Button.None;
        if(key=="Win"||key=="FinalMio"||key=="Break")return formAge==37?Button.Punch:Button.None;
        if(key=="Combo")return formAge==25?Button.Ultimate:Button.None;
        if(key=="HighJump")return formAge==60?Button.Jump:Button.None;
        if(key=="Stand")return Button.None;
        if(key=="Inside"||key=="Outside"||key=="Exact"){
            if(formAge==7)h.Pos=new Vector2(h.Pos.x,e.Line+round.PublicRules.MuteHalf+(key=="Exact"?0:key=="Inside"?-.02f:.02f));
            return Button.None;
        }
        if((key=="Rear"||key=="Front")&&formAge<21)d=mirrored?Vector2.right:Vector2.left;
        if(formAge>=22&&formAge<43)d=mirrored?Vector2.up:Vector2.down;
        if(key=="CrashBreak"||key=="Punish"||key=="Encore"){
            if(formAge>=90&&formAge<111)d=Vector2.up;
            if(key=="CrashBreak")return formAge==115?Button.Punch:Button.None;
            if(formAge==176){if(key=="Encore")e.Hp=2;return Button.Punch;}
        }
        if(key=="MissJump")return Button.None;
        if(key=="EarlyJump")return formAge==102?Button.Jump:Button.None;
        return formAge==138?Button.Jump:Button.None;
    }
    void Update(){
        try{
            bool paused=key=="Pause"&&t>=53&&t<71;
            if(key=="Pause"&&(t==53||t==71))view?.Pause(paused);
            if(!paused){
                var pressed=InputAt(out var dir);
                if(round.Result==Result.Playing)round.Tick(dir,pressed);else outro++;
            }
            e=round.Enemies.FirstOrDefault()??e;
            transform.position=new Vector3(round.CameraX,0,-10);
            view?.Render(round,outro);
            var all=quick?new SpriteRenderer[0]:GameObject.FindObjectsOfType<SpriteRenderer>().Where(x=>x.enabled&&x.sprite).ToArray();
            var fx=all.Where(x=>x.GetComponent<Animation>()).Select(x=>x.name.Replace("(Clone)","")).OrderBy(x=>x);
            var block=new MaterialPropertyBlock();
            foreach(var image in all){
                if(!image.GetComponent<Animation>())continue;
                var pos=image.transform.position;var extent=image.bounds.size;
                image.GetPropertyBlock(block);
                var r=image.bounds;
                samples.WriteLine($"{key}\t{t}\t{image.name.Replace("(Clone)","")}\t{pos.x:F4}\t{pos.y:F4}\t{extent.x:F4}\t{extent.y:F4}\t{image.flipX}\t{image.sortingOrder}\t{block.GetFloat("_CelX"):F5}\t{block.GetFloat("_CelY"):F5}\t{block.GetFloat("_Exposure"):F2}\t{r.min.x:F5}\t{r.min.y:F5}\t{r.max.x:F5}\t{r.max.y:F5}");
            }
            var h=round.Hero;
            var body=all.FirstOrDefault(x=>x.name==h.Artist+"(Clone)"&&x.sharedMaterial.name!="Echo");
            var foe=all.FirstOrDefault(x=>x.name==(e.Form==ZeroForm.Crown?"ZeroCrown":"Zero")+"(Clone)"&&!x.GetComponent<Animation>());
            string stage=quick?"-":new[]{"ZeroCourtLive","ZeroCourt","ZeroRift","Summit"}.FirstOrDefault(n=>GameObject.Find(n+"(Clone)"))??"-";
            frames.WriteLine($"{key}\t{t}\t{round.Frame}\t{h.Move}\t{h.Age}\t{h.Pos.x:F4}\t{h.Pos.y:F4}\t{h.Z:F4}\t{h.Hp}\t{e.Role}\t{e.Pos.x:F4}\t{e.Pos.y:F4}\t{e.Z:F4}\t{e.Hp}\t{e.Poise}\t{e.Phase}\t{e.Threat}\t{e.Age}\t{e.Duration}\t{e.Second}\t{e.Origin:F4}\t{e.MarkX:F4}\t{e.Line:F5}\t{e.Form}\t{round.ZeroShiftAge}\t{round.Center}\t{round.CameraX:F3}\t{string.Join(",",fx)}\t{(body?body.sprite.name:"-")}\t{(foe?foe.sprite.name:"-")}\t{stage}\t{outro}\t{round.Result}\t{round.Score}\t{round.Energy}\t{round.Super}\t{paused}");
            if(clip!=null){
                lens.Render();RenderTexture.active=target;photo.ReadPixels(new Rect(0,0,W,H),0,0);photo.Apply();
                RenderTexture.active=null;var raw=photo.GetRawTextureData();clip.Write(raw,0,raw.Length);
            }
            f++;t++;if(t>=limit)Setup();
        }catch(Exception error){Abort(error);}
    }
    void Abort(Exception error){Debug.LogException(error);log?.Close();frames?.Close();samples?.Close();clip?.Close();enabled=false;EditorApplication.Exit(3);}
}
#endif


