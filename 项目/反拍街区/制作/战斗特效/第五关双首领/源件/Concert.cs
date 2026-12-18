#if UNITY_EDITOR
// Offline art verification in a dedicated physical copy. Records only the project's StageView.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Backbeat.Battle;
using Backbeat.Adventure;
using static Backbeat.Battle.BackbeatStage;

public class Concert : MonoBehaviour
{
    static string Home=>Path.GetFullPath(Application.dataPath+"/../../");
    static string Out=>Home+"Review/";
    static bool Owned=>File.Exists(Home+"owner-BBFX-G5-01a27ce3");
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
    int take=-1,f,t,limit,outro;
    bool quick,dry,surge;
    string key;
    const int W=1280,H=720;
    string[] shots={"Sluice","Spire","Roll","Jump","Inward","Flood","Safe","Mirror","Pair","Overlap","Coincident","Row","Axis","Column","Corner","SurgePhase","PrismPhase","SurgeBreak","PrismBreak","SurgeOut","PrismOut","SurgeCarry","PrismCarry","Retreat","Cross","Combo","RunIn","LeftFlood","SurgeOutside","SurgeInside","SurgeEdge","SurgeShelter","PrismEdge","PrismCounter"};
    void Start(){
        try{
            Time.captureFramerate=60;
            string mode=File.ReadAllText(Home+"Concert").Trim();
            quick=mode=="quick";dry=mode=="dry";
            lens=gameObject.AddComponent<Camera>();lens.enabled=false;lens.orthographic=true;lens.orthographicSize=5;
            transform.position=new Vector3(0,0,-10);lens.clearFlags=CameraClearFlags.SolidColor;
            lens.backgroundColor=new Color32(11,10,26,255);
            target=RenderTexture.GetTemporary(W,H,24);lens.targetTexture=target;
            photo=new Texture2D(W,H,TextureFormat.RGB24,false);
            string prefix=Out;
            log=new StreamWriter(prefix+"Events.tsv");log.AutoFlush=true;
            frames=new StreamWriter(prefix+"OnCamera.tsv");
            samples=new StreamWriter(prefix+"Cels.tsv");
            samples.WriteLine("Take\tLocal\tKey\tX\tY\tW\tH\tFlip\tOrder\tCelX\tCelY\tAlpha\tMinX\tMinY\tMaxX\tMaxY");
            log.WriteLine("Take\tLocal\tWorld\tCue\tThreat\tMove\tRole\tOriginX\tMarkX\tLine\tSecond\tWall\tHeroHp\tBossHp\tPoise");
            frames.WriteLine("Take\tLocal\tWorld\tMove\tAge\tHeroX\tHeroY\tZ\tHeroHp\tBoss\tX\tY\tHeight\tHp\tPoise\tPhase\tThreat\tClock\tDuration\tSecond\tOriginX\tMarkX\tLine\tCount\tZone1\tZone2\tActive\tPose\tBossPose\tStage\tOutro");
            Setup();
        }catch(Exception error){Abort(error);}
    }
    void Setup(){
        view?.Dispose();view=null;
        clip?.Close();clip=null;t=0;take++;outro=0;
        if(take>=shots.Length){
            log.Close();frames.Close();samples.Close();lens.targetTexture=null;RenderTexture.ReleaseTemporary(target);
            Debug.Log("PLAY-PASS "+f);enabled=false;EditorApplication.Exit(0);return;
        }
        key=shots[take];
        surge=key.StartsWith("Surge")||new[]{"Sluice","Roll","Jump","Inward","Flood","Safe","Retreat","RunIn","LeftFlood"}.Contains(key);
        var stage=surge?Stage.Sluice:Stage.Spire;
        var tour=Backbeat.Config.GameConfig.Tour;
        var enc=Encounter.DrawTour(tour.Stops[(int)stage],new System.Random(434),17,tour);
        enc.Progress.Open();
        bool baseCase=key=="Sluice"||key=="Spire";
        var artist=key=="Axis"||key=="Jump"||key=="Inward"||key=="Combo"||key=="PrismPhase"?Artist.Apai:Artist.Mio;
        round=new BattleRound(enc,RecordStats.BaseHp,Vinyl.None,artist,new FinalMeter{Value=100});
        if(round.Walking||round.Enemies.Count!=1||round.Center!=0||round.Road.Segments.Count!=1)throw new Exception("wrong stage");
        e=round.Enemies[0];
        if(e.Role!=(surge?Role.Surge:Role.Prism))throw new Exception("wrong headliner");
        var h=round.Hero;
        limit=baseCase?194:124;
        if(!baseCase){
            e.Wait=6;e.Pos=new Vector2(2.32f,0);h.Pos=new Vector2(-2.94f,0);
            if(key=="Inward"||key=="Axis"||key=="Column"){e.Hp=e.MaxHp/2;limit=218;}
            if(key=="Axis"||key=="Row"||key=="Column"||key=="Flood"||key=="Safe"||key=="RunIn"||key=="LeftFlood")e.Sequence=1;
            if(key=="Mirror")h.Pos=new Vector2(-3.82f,.8f);
            if(key=="Overlap")h.Pos=new Vector2(-.64f,.3f);
            if(key=="Coincident")h.Pos=new Vector2(0,-.4f);
            if(key=="Corner")h.Pos=new Vector2(-7.22f,2.79f);
            if(key=="Safe")h.Pos=new Vector2(-.48f,.3f);
            if(key=="SurgeOutside"||key=="SurgeInside"||key=="SurgeEdge"||key=="SurgeShelter"){
                e.Sequence=1;
                e.Pos=new Vector2(key=="SurgeEdge"||key=="SurgeShelter"?5.75f:0,0);
                h.Pos=new Vector2(key=="SurgeOutside"?-2.87f:key=="SurgeInside"?-2.83f:key=="SurgeEdge"?1f:5,.45f);
            }
            if(key=="PrismEdge"){e.Sequence=1;h.Pos=new Vector2(-3.05f,-2.97f);}
            if(key=="PrismCounter"){e.Sequence=1;h.Pos=new Vector2(.92f,0);}
            if(key=="Retreat"){e.Pos=new Vector2(-3.2f,0);e.Face=1;h.Pos=new Vector2(1.39f,0);h.Face=-1;}
            if(key=="LeftFlood"){e.Pos=new Vector2(-4.63f,0);e.Face=1;h.Pos=new Vector2(2.56f,0);h.Face=-1;}
            if(key=="Cross"||key=="Combo"){h.Pos=new Vector2(.65f,0);e.Sequence=1;}
            if(key.EndsWith("Phase")||key.EndsWith("Break")||key.EndsWith("Out")||key.EndsWith("Carry")){
                h.Pos=new Vector2(.65f,0);
                if(key.EndsWith("Phase"))e.Hp=e.MaxHp/2+2;
                if(key.EndsWith("Break")||key.EndsWith("Carry"))e.Poise=1;
                if(key.EndsWith("Out")){e.Hp=2;limit=102;}
                if(key.EndsWith("Carry")){h.Pos=new Vector2(2.27f,0);e.Pos=new Vector2(4.46f,0);}
            }
        }
        if(!quick){
            if(!Resources.Load<GameObject>("Backbeat/Streets/"+stage))throw new Exception("Missing "+stage);
            if(!Resources.Load<GameObject>("Backbeat/Enemies/"+e.Role))throw new Exception("Missing "+e.Role);
            view=new StageView();
        }
        round.Sounded+=b=>{
            log.WriteLine($"{key}\t{t}\t{round.Frame}\t{b.Kind}\t{e.Threat}\t{b.Move}\t{b.Actor.Role}\t{e.Origin:F3}\t{e.MarkX:F3}\t{e.Line:F3}\t{e.Second}\t{b.Wall}\t{round.Hero.Hp}\t{e.Hp}\t{e.Poise}");
            view?.Play(b,round);
        };
        if(!quick&&!dry)clip=File.Create(Out+key+".rgb");
    }
    Button InputAt(out Vector2 d){
        d=Vector2.zero;
        if(key.EndsWith("Carry")){round.SetHeavyHeld(t>=10&&t<46);return t==10?Button.Heavy:Button.None;}
        if(key.EndsWith("Break")||key.EndsWith("Out")||key.EndsWith("Phase"))return t==15?Button.Punch:Button.None;
        switch(key){
            case "Jump":case "Inward":
                if(t>=59&&t<104)d=Vector2.right;
                if(key=="Inward"&&t>=109&&t<116)d=Vector2.right;
                if(t==59)return Button.Jump;
                if(key=="Inward"&&t==190)return Button.Punch;
                break;
            case "RunIn": if(t>=22&&t<56)d=Vector2.right;break;
            case "Flood":case "Pair":case "Row":if(t==48)return Button.Jump;break;
            case "Axis":case "Column":
                if(t>=21&&t<43)d=Vector2.up;
                if(t>=67&&t<82)d=Vector2.right;
                if(key=="Axis"&&t>=100&&t<127)d=Vector2.right;
                if(key=="Column"&&t==125)return Button.Jump;
                break;
            case "Mirror": if(t>=31&&t<55)d=Vector2.down;break;
            case "PrismCounter":
                if(t>=32&&t<48)d=Vector2.down;
                if(t>=69&&t<85)d=Vector2.up;
                if(t==86)return Button.Punch;
                break;
            case "Combo":return t==20?Button.Ultimate:Button.None;
            case "Cross":return t==11||t==25?Button.Punch:t==39?Button.Kick:Button.None;
        }
        return Button.None;
    }

    static string Zone(Rect a)=>$"{a.center.x:F4} {a.center.y:F4} {a.width:F4} {a.height:F4}";
    void Update(){
        try{
            var pressed=InputAt(out var dir);
            if(round.Result==Result.Playing)round.Tick(dir,pressed);else outro++;
            view?.Render(round,outro);
            var zones=e.Telegraph&&BattleRound.IsGateHazard(e.Threat)?BattleRound.GateZones(e,round.Center,round.PublicRules,BattleTuning.Current.Hazard(e.Threat)):default;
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
            var foe=all.FirstOrDefault(x=>x.name==e.Role+"(Clone)");
            frames.WriteLine($"{key}\t{t}\t{round.Frame}\t{h.Move}\t{h.Age}\t{h.Pos.x:F4}\t{h.Pos.y:F4}\t{h.Z:F4}\t{h.Hp}\t{e.Role}\t{e.Pos.x:F4}\t{e.Pos.y:F4}\t{e.Z:F4}\t{e.Hp}\t{e.Poise}\t{e.Phase}\t{e.Threat}\t{e.Age}\t{e.Duration}\t{e.Second}\t{e.Origin:F4}\t{e.MarkX:F4}\t{e.Line:F4}\t{zones.Count}\t{Zone(zones.First)}\t{Zone(zones.Second)}\t{string.Join(",",fx)}\t{(body?body.sprite.name:"-")}\t{(foe?foe.sprite.name:"-")}\t{round.Encounter.Stage}\t{outro}");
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



