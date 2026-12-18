// Read-only contribution tests in the private art copy.
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using System;
using System.Linq;
using System.Text;
using System.IO;
using Obj=UnityEngine.Object;

public static class DepthAudit {
 public static void Verify(){
  if(File.ReadAllText("owner.txt").Trim()!="MasterDuet70d8-20261224")throw new Exception("owner");
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  var cam=new GameObject("Proof").AddComponent<Camera>();
  cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.magenta;
  var log=new StringBuilder("Stage\tPart\tSort\tVisible pixels changed @ 960 x 540\tpixels in field y=275..458\n");
  var kit=JsonUtility.FromJson<DuetPress.Kit>(File.ReadAllText("kit.json"));
  foreach(var r in kit.runs){
   var go=DuetPress.Place(r.n);
   var main=go.GetComponent<Animator>();
   var players=go.GetComponentsInChildren<Animator>();
   foreach(var player in players){player.Rebind();player.Update(0);}
   for(int i=0;i<=r.ticks;i++)foreach(var a in players)a.Update(1/60f);
   Func<byte[]> cap=()=>DuetPress.Capture(cam,0,960,540,0,null);
   var frame=cap();
   foreach(var player in players){player.speed=0;player.Update(.63f);}
   if(!frame.SequenceEqual(cap()))throw new Exception("pause "+r.n);
   foreach(var view in go.GetComponentsInChildren<SpriteRenderer>()){
    if(view.transform.parent.parent.name.Contains("Wing"))continue;
    view.enabled=false;
    var test=cap();view.enabled=true;
    int total=0,ground=0;
    for(int j=0;j<test.Length;j+=3)if(frame[j]!=test[j]||frame[j+1]!=test[j+1]||frame[j+2]!=test[j+2]){
     ++total;
     var y=539-j/2880;
     if(y>=275&&y<=458)++ground;
    }
    if(ground>0&&view.transform.parent.parent.name!="Ground")throw new Exception("floor intrusion "+view.name);
    log.AppendLine(r.n+"\t"+view.transform.parent.name+"\t"+view.sortingOrder+"\t"+total+"\t"+ground);
   }
   foreach(var a in players){a.speed=1;a.Update(.201f);}
   if(frame.SequenceEqual(cap()))throw new Exception("resume "+r.n);
   foreach(var a in players){a.Rebind();a.Update(0);}
   var restart=cap();
   var replay=DuetPress.Place(r.n);
   go.SetActive(false);
   foreach(var a in replay.GetComponentsInChildren<Animator>()){a.Rebind();a.Update(0);}
   if(!restart.SequenceEqual(cap()))throw new Exception("replay "+r.n);
   Obj.DestroyImmediate(go);Obj.DestroyImmediate(replay);
   Debug.Log("No intrusion, paused & replayed "+r.n);
  }
  File.WriteAllText(Path.Combine(Environment.GetEnvironmentVariable("BB_OUT"),"各层贡献.tsv"),log.ToString());
 }
}

