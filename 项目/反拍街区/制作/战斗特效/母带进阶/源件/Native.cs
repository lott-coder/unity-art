#if UNITY_EDITOR
// Isolated native combat probe. Only stance, stance wait and the first attack request are fixed.
// This observation path never invokes Effects.Show and never changes StageView or the game.
using UnityEditor;
using UnityEngine;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using System.IO;
using Backbeat.Battle;
using Backbeat.Adventure;
public sealed class Native:MonoBehaviour{
 static string home=>Path.GetFullPath(Path.Combine(Application.dataPath,".."));
 static string work=>home+"/../";
 static bool Own=>File.ReadAllText(work+"owner-BBFX-M10-01a27ce3").Trim()==home;
 public static void Begin(){if(!Own)throw new Exception("ownership");EditorApplication.isPlaying=true;}
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
 static void Attach(){if(Application.isBatchMode&&Own&&File.ReadAllText(work+"Concert").Trim()=="native")new GameObject("Observe").AddComponent<Native>();}
 string[] rows;int i=-1,t,n;string take;
 StreamWriter evt,trace;StageView view;BattleRound sim;Enemy e;
 void Awake(){try{
  var lens=gameObject.AddComponent<Camera>();lens.orthographic=true;lens.orthographicSize=5;
  transform.position=new Vector3(0,0,-10);QualitySettings.vSyncCount=0;Application.targetFrameRate=-1;Time.captureFramerate=60;
  var src=File.ReadAllLines(work+"takes.tsv");rows=src.Concat(src.Where(a=>a.StartsWith("LyraWell")||a.StartsWith("VoltWings"))).ToArray();
  evt=new StreamWriter(work+"Review/SimEvents.tsv");trace=new StreamWriter(work+"Review/Sim.tsv");
  evt.WriteLine("Take\tFrame\tCue\tRole\tThreat\tHp\tSecond");
  trace.WriteLine("Take\tFrame\tPhase\tThreat\tAge\tDuration\tSecond\tLockX\tLockY\tLeft\tRight\tHalf\tEdge\tHeroX\tHeroY\tHP\tHeld\tEX\tEY\tEZ\tHZ\tFace\tSprites");
  Next();
 }catch(Exception ex){Fail(ex);}}
 void Next(){
  if(view!=null){view.Show(false);view.Dispose();}trace.Flush();evt.Flush();
  if(++i>=rows.Length){trace.Close();evt.Close();Debug.Log("M10-PLAY-PASS native "+rows.Length);enabled=false;EditorApplication.Exit(0);return;}
  string[] a=rows[i].Split('\t');string k=a[0];t=0;take=k+(i>=10?"Follow":"");Debug.Log("TAKE "+take);
  n=int.Parse(a[2])+int.Parse(a[3])+(i>=10?105:13);
  sim=new BattleRound(null,RecordStats.BaseHp,Vinyl.None,Artist.Rin,new FinalMeter());
  ((List<Enemy>)sim.Enemies).Clear();
  sim.Hero.Pos=new Vector2(k=="VoltWings"?4.1f:k=="BafflePulse"||k=="InkJet"?-.33f:1.04f,.25f);sim.Hero.Face=-1;
  e=sim.Spawn((Role)int.Parse(a[1]),890,k=="LyraString"||k=="VoltDive"?-6.55f:k=="VoltWings"?-.8f:-3.05f,.25f,550);
  if(i>=10)e.Hp=341;view=new StageView();
  sim.Sounded+=b=>{evt.WriteLine(string.Join("\t",take,sim.Frame,b.Kind,b.Actor.Role,b.Hazard,sim.Hero.Hp,b.Second));view.Play(b,sim);};
  typeof(BattleRound).GetMethod("Warn",BindingFlags.Instance|BindingFlags.NonPublic).Invoke(sim,new object[]{e,(Threat)Enum.Parse(typeof(Threat),k),false});
 }
 void Update(){try{
  if(t!=0)sim.Tick(Vector2.zero,Button.None);
  view.Render(sim,0);
  var a=BattleRound.IsCoastHazard(e.Threat)?BattleRound.CoastArea(e,sim.Center,sim.PublicRules,sim.Tuning.Hazard(e.Threat)):default;
  var keys=GameObject.FindObjectsOfType<SpriteRenderer>().Where(sr=>sr.enabled&&sr.sprite&&sr.TryGetComponent<Animation>(out var clip)&&clip.clip).Select(sr=>sr.name.Replace("(Clone)",""));
  trace.WriteLine(string.Join("\t",take,sim.Frame,e.Phase,e.Threat,e.Age,e.Duration,e.Second,a.Lock.x,a.Lock.y,a.From,a.To,a.Half,e.Edge,sim.Hero.Pos.x,sim.Hero.Pos.y,sim.Hero.Hp,e.Held(sim.Frame),e.Pos.x,e.Pos.y,e.Z,sim.Hero.Z,e.Face,string.Join(",",keys)));
  if(++t>=n)Next();
 }catch(Exception ex){Fail(ex);}}
 void Fail(Exception ex){Debug.LogException(ex);evt?.Close();trace?.Close();enabled=false;EditorApplication.Exit(3);}
}
#endif

