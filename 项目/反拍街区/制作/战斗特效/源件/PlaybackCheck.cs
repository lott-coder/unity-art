#if UNITY_EDITOR
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Backbeat.Battle;

// Test-only fixture for a private disposable project. Uses unedited BattleRound, StageView, CastView & Effects.
public class PlaybackCheck : MonoBehaviour
{
    static string folder => Path.GetFullPath(Application.dataPath+"/../../Review/");
    static bool Local => File.Exists(folder+"../owner-BBFX-01a27ce3");
    public static void Begin()
    {
        if (!Local) throw new Exception("Isolated checkout only");
        EditorApplication.isPlaying=true;
    }
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void Enter()
    {
        if(!Local || !Application.isBatchMode)return;
        new GameObject("RehearsalCamera").AddComponent<PlaybackCheck>();
    }
    Camera lens;
    RenderTexture target;
    Texture2D photo;
    FileStream stream;
    StreamWriter audit;
    StageView view;
    BattleRound round;
    Enemy foe;
    int shot=-1,tick,frame,next;
    string[] names={"Backbeat","Break","Windmill","Bounce","LowWave","Double","Rush","Hammer","Quake","Win"};
    int[] counts={108,120,120,148,124,170,96,138,156,129};
    string[] keys={"JJiJ","KJK","JKK","JJKsJJK","","","","","","J"};
    int photoAt=-1;
    string eventName;
    void Start()
    {
        Time.captureFramerate=60;
        lens=gameObject.AddComponent<Camera>();lens.enabled=false;
        lens.orthographic=true;lens.orthographicSize=5;
        transform.position=new Vector3(0,0,-10);
        lens.clearFlags=CameraClearFlags.SolidColor;lens.backgroundColor=new Color32(13,11,28,255);
        target=RenderTexture.GetTemporary(1280,720,24);
        lens.targetTexture=target;
        photo=new Texture2D(1280,720,TextureFormat.RGB24,false);
        stream=File.Create(folder+"reel.rgb");
        audit=new StreamWriter(folder+"Play.tsv");audit.AutoFlush=true;
        audit.WriteLine("Frame\tShot\tTick\tBattle\tCue\tMove\tEcho\tPhase\tSecond\tFoot");
        Setup();
    }
    void Setup()
    {
        if(shot>=0)view.Dispose();
        shot++;tick=next=0;photoAt=-1;
        if(shot==names.Length)
        {
            stream.Close();audit.Close();
            lens.targetTexture=null;RenderTexture.ReleaseTemporary(target);
            Debug.Log("BBFX-PLAY-OK "+frame);
            enabled=false;EditorApplication.Exit(0);return;
        }
        round=new BattleRound();
        ((List<Enemy>)round.Enemies).Clear();
        round.Hero.Pos=new Vector2(shot==4?-3.2f:-1.5f,0);
        if(shot>=4)typeof(BattleRound).GetProperty("Wave").SetValue(round,shot==4 || shot==6 || shot==7?2:3);
        Role role=shot==1?Role.Bass:shot==4?Role.Treble:shot==5 || shot>=8?Role.Drop:shot==7?Role.Bass:Role.Skater;
        foe=round.Spawn(role,300,shot==4?5.3f:shot==5?3.7f:shot==6?1.11f:-.05f,0,shot>=4?14:180);
        if(shot==1){foe.Phase=Phase.Guard;foe.Duration=125;}
        if(shot==2)round.Spawn(Role.Skater,300,-3.22f,.39f,180);
        if(shot==5 || shot==8)foe.Hp=147;
        if(shot==8)foe.Sequence=1;
        if(shot==9){foe.Hp=6;foe.Wait=240;}
        if(shot==7)foe.Wait=1;
        view=new StageView();
        round.Sounded+=b=>{
            audit.WriteLine($"{frame}\t{names[shot]}\t{tick}\t{round.Frame}\t{b.Kind}\t{b.Move}\t{b.Shadow}\t{foe.Phase}\t{foe.Second}\t{b.At}");
            view.Play(b,round);
            if(b.Kind==Cue.Dodge || b.Kind==Cue.TakeHit || b.Kind==Cue.Win || b.Kind==Cue.Pincer || b.Kind==Cue.Break || b.Kind==Cue.Swap || b.Kind==Cue.Bounce ||
                b.Kind==Cue.Fire || b.Kind==Cue.Double || b.Kind==Cue.Warn || b.Move==Move.Windmill && b.Kind==Cue.Hit)
            {
                eventName=names[shot]+"_"+b.Kind+(foe.Second?"_2":"");
                photoAt=tick+(b.Kind==Cue.Win?13:b.Kind==Cue.Warn?15:b.Kind==Cue.Fire&&shot==4?18:2);
            }
        };
    }
    Button Key()
    {
        if(shot==6 && tick==48)return Button.Slide;
        if(shot==8 && tick==54)return Button.Jump;
        if(shot==4 && tick==83)return Button.Jump;
        if(shot==5 && tick==65)return Button.Jump;
        if(next>=keys[shot].Length || tick<14 || round.Freeze!=0)return Button.None;
        var hero=round.Hero;
        if(hero.Move!=Move.None && !hero.CanChain)return Button.None;
        if(hero.Move!=Move.None && hero.Age+1<Step.For(hero.Move).Link && keys[shot][next]!='i' && keys[shot][next]!='s')return Button.None;
        if(shot==3 && next>=4 && tick<58)return Button.None;
        switch(keys[shot][next++])
        {
            case 'J':return Button.Light;
            case 'K':return Button.Heavy;
            case 'i':return Button.Echo;
            case 's':return Button.Jump;
        }
        return Button.None;
    }
    void Update()
    {
        try
        {
            var aim=(shot==5 && tick>=87 && tick<103)?Vector2.down:shot==6 && tick==48?Vector2.right:Vector2.zero;
            round.Tick(aim,Key());view.Render(round,round.Result==Result.Playing?0:Mathf.Max(0,tick-19));
            lens.Render();RenderTexture.active=target;
            photo.ReadPixels(new Rect(0,0,1280,720),0,0);photo.Apply();
            RenderTexture.active=null;
            if(photoAt==tick) File.WriteAllBytes(folder+eventName+".png",photo.EncodeToPNG());
            var bytes=photo.GetRawTextureData();
            stream.Write(bytes,0,bytes.Length);
            frame++;tick++;
            if(tick==counts[shot])Setup();
        }
        catch(Exception e)
        {
            Debug.LogException(e);stream?.Close();audit?.Close();EditorApplication.Exit(4);
        }
    }
}
#endif
